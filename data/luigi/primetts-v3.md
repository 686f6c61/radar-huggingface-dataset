# Luigi/PrimeTTS-v3

## Resumen

PrimeTTS v3 (nombre interno `PrimeCALM-16k`) es un sistema de síntesis de voz (TTS) y clonación de voz zero-shot, bilingüe en mandarín de Taiwán (`zh-TW`) e inglés, publicado por el usuario Luigi en Hugging Face. Su rasgo diferencial es que no depende de PyTorch en tiempo de inferencia: todo el pipeline se distribuye como grafo ONNX cuantizado en INT8 con una huella total de inferencia de unos 52 MB, más un codificador de voz opcional de 39,4 MB para clonación sin PyTorch.

La arquitectura es un modelo autorregresivo latente continuo que opera a 12,5 Hz (80 ms por trama, 1.280 muestras a 16 kHz), con un backbone transformer de atención multi-query de 8 capas y `d_model=448`, una cabeza de difusión shortcut de 1 o 2 pasos y un decodificador acústico causal en streaming. Está pensado explícitamente para CPU de borde y WebAssembly en navegador (`onnxruntime-web`), con velocidades declaradas de 6,5× tiempo real en un SoC ARMv9 Cortex-A510 y 61,7× en un ARMv9 Grace.

Su relevancia actual es práctica: ofrece clonación de voz zero-shot a partir de 3-5 s de audio de referencia con un prefijo KV-cache compacto (`.pvoice`, 58-127 KB), streaming con latencia de primer audio de decenas de milisegundos y un runtime en C11, lo que lo hace candidato para despliegues embebidos y experiencias de voz 100 % en cliente. El repositorio tiene un tamaño de 0,3 GB y, en el momento de la consulta, 0 descargas y 1 like.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo autorregresivo latente continuo (`PrimeCALM-16k`): encoder de fonemas Conformer bidireccional + backbone transformer MQA de 8 capas con RoPE + cabeza de difusión shortcut (LSD) + decodificador causal ConvNeXt con MB-iSTFT/PQMF |
| Parametros totales | No disponible (el autor publica tamanos de fichero ONNX, no recuento de parametros: backbone INT8 23,15 MB / FP32 88,2 MB; encoder de fonemas 5,07 MB; cabeza LSD 7,65 MB; decodificador 13,92 MB; encoder de voz 39,42 MB INT8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible. La ventana de referencia de voz esta limitada a `PV ≤ 62` tramas, es decir, aproximadamente 4,96 s de audio a 12,5 Hz |
| Tipos de cuantizacion | INT8 (backbone, G2P polifonico y encoder de voz) y FP32 (encoder de fonemas, cabeza LSD, decodificador y variantes de backbone/G2P) |
| Idiomas soportados | Mandarín de Taiwán (`zh-TW`) e ingles (`en`), con normalizacion de entidades y conversion S2TW en el frontend |
| Licencia | POSL v1.0 (`posl-1.0`, etiquetada como `other` en Hugging Face); el encoder de voz derivado de `kyutai/mimi` se declara bajo CC-BY-4.0 |
| Formato de pesos | ONNX (INT8 y FP32); prefijos de locutor en formato binario `.pvoice` (KV-cache FP16) |

## Arquitectura y entrenamiento

El pipeline se organiza en seis etapas encadenadas. Primero, un frontend G2P propio (`prime-g2p-tw`, compuesto por `poly_int8.onnx` de 1,66 MB y `oov_int8.onnx` de 0,56 MB) realiza normalizacion de entidades, conversion de chino simplificado a tradicional, sandhi tonal de `一`/`不` en mandarin de Taiwán, desambiguacion neural de polifonos y G2P de OOV en ingles con CMUdict, produciendo un conjunto unificado de 88 simbolos Bopomofo/ARPABET. Despues, un encoder de fonemas bidireccional Conformer/Conv de 5,07 MB proyecta `(phone_ids, tone_ids, lang_ids)` a embeddings contextuales de dimension 448.

El nucleo es un backbone transformer de 8 capas con atencion multi-query (`d_model=448`, 7 cabezas de consulta, 1 cabeza KV, `head_dim=64`, RoPE) y un puntero de alineamiento monotono aprendido de tres vias (`delta ∈ {0, 1, 2}`, `max_stay=8`, token EOS real). La identidad del locutor se inyecta como prefijo de KV-cache (`[8, 2, PV, 64]` en FP16, `PV ≤ 62` tramas, 58-127 KB en disco). La cabeza LSD predice latentes acusticos continuos de 32 dimensiones a 12,5 Hz con flujo rectificado de 1 paso (por defecto) o 2 pasos, con temperatura de muestreo recomendada de 0,45. El decodificador `PrimeDec-16k` es un ConvNeXt causal con estado (12 estados de streaming), banco de filtros MB-iSTFT de 4 bandas y PQMF, que emite 80 ms de PCM a 16 kHz por trama, acompanado de una normalizacion de sonoridad en streaming activada por voz (`-20 dBFS` objetivo, limitador de picos con rodilla suave `<= 0,98`). El encoder de voz es un `kyutai/mimi` congelado a 12,5 Hz con cuello `LinearVAEBottleneck` 512→32 bajo POSL v1.0.

La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO; esa informacion es no disponible. Si se documentan mecanismos de innovacion: alineamiento monotono aprendido, prefijo KV-cache como representacion de locutor, difusion shortcut de 1 paso y un runtime en C11 sin dependencias de PyTorch.

## Capacidades

- Generacion de voz en streaming a 16 kHz con tramas de 80 ms y latencia de primer audio de decenas de milisegundos.
- Sintesis bilingüe mandarin de Taiwán (`zh-TW`) e ingles, incluyendo enunciados mixtos.
- Clonacion de voz zero-shot a partir de una referencia de 3-5 s, con recorte VAD por p95-RMS, seleccion de la mejor ventana sonora de 4,96 s y normalizacion RMS a `-20 dBFS`.
- Frontend de texto con normalizacion de entidades, conversion S2TW, sandhi tonal de `一`/`不`, desambiguacion de polifonos y G2P de OOV en ingles.
- Estabilizacion de sonoridad en streaming y limitador de picos.
- Ejecucion sin PyTorch: runtime en C11 para CPU y `onnxruntime-web` para navegador (WASM).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio de entrada distinto de la referencia de voz, ni modo de razonamiento.

## Casos de uso

- Clonacion de voz en el navegador: la demo `Luigi/PrimeTTS-v3-Streaming` ejecuta el pipeline completo en cliente con `onnxruntime-web`, de modo que una aplicacion web puede ofrecer voces personalizadas sin enviar audio a servidores.
- Asistentes de voz embebidos en dispositivos de borde: con 52 MB de huella INT8 y RTF de 0,1544 en un Cortex-A510 de 4 hilos, el modelo cabe en SoC de bajo coste y alimenta interfaces de voz locales en mandarin de Taiwán e ingles.
- Lectura de contenido en tiempo real: el streaming por tramas de 80 ms y la normalizacion de sonoridad en streaming permiten narrar texto largo con sonoridad estable (deriva medida de 0,44 dB entre los primeros y los ultimos 5 s en 10 locutores no vistos).
- Localizacion de contenido multilingüe: la conversion S2TW y el G2P bilingüe permiten generar locuciones en mandarin de Taiwán e ingles desde el mismo texto, incluyendo audios mixtos.
- Sistemas de atencion por voz con multiples sesiones: se documentan 4 flujos concurrentes en 4×1 hilo con 83,6-115,8 ms de latencia de primer audio y unos 103 MB de RSS por flujo.
- Generacion de audiolibros y doblaje con voz de referencia: el prefijo `.pvoice` de 58-127 KB permite almacenar y reutilizar perfiles de locutor de forma compacta, sin reentrenamiento.
- Integracion en aplicaciones de escritorio o servidor ligero: el runtime C11 evita arrastrar PyTorch y reduce el coste de despliegue en contenedores pequenos.

## Benchmarks y rendimiento

Calidad bilingüe (`eval_v3_60`, con `.pvoice` no visto `zhtw_default.pvoice`):

| Runtime y configuracion | CER ↓ (Breeze-ASR-25) | WavLM Spk Cos ↑ | UTMOS ↑ | Tasa EOS ↑ |
|---|---:|---:|---:|---:|
| C11 `int8` (LSD 1 paso) | 0,0859 | 0,840 | 3,011 | 100,0 % |
| C11 `int8` (LSD 2 pasos) | 0,1097 | 0,845 | 3,009 | 100,0 % |
| Python `int8` (LSD 1 paso) | 0,1049 | 0,839 | 3,022 | 100,0 % |
| Python / C11 `fp32` (LSD 2 pasos) | 0,1038 | 0,834 | 3,007 | 100,0 % |

Clonacion de voz zero-shot y estabilidad en streaming (10 locutores no vistos, INT8, 1 paso):

| Ajuste (INT8 `backbone` + `voice_enc.int8`, LSD 1 paso) | WavLM SpkCos ↑ | Decaimiento temprano → tardio ↓ | UTMOS ↑ | CER de Whisper ↓ | Deriva primeros 5 s vs ultimos 5 s ↓ | EOS ↑ |
|---|---:|---:|---:|---:|---:|---:|
| 10 locutores EN no vistos (`temp=0,45`, recomendado) | 0,9166 | -0,0034 | 3,489 | 0,0489 | 0,44 dB | 100 % |
| 10 locutores EN no vistos (`temp=0,70`, valor previo) | 0,9106 | -0,0183 | 3,268 | 0,0520 | 0,46 dB | 100 % |
| Mixto `zh-TW`/EN con referencia normal (`temp=0,45`) | 0,7835 | No disponible | 2,142 | 0,0652 | <= 1,4 dB | 100 % |
| Mixto `zh-TW`/EN con referencia a -18 dB (`temp=0,45`) | 0,7816 | No disponible | 2,217 | No disponible | <= 0,9 dB | 100 % |

Velocidad de streaming en CPU de borde (runtime C11, INT8, LSD 1 paso):

| Plataforma | Hilos | TTFA | RTF | Underrun | RSS pico |
|---|---:|---:|---:|---:|---:|
| Amlogic S905X5 (ARMv9 Cortex-A510) | 4 | 33,9 ms | 0,1544 (6,5× RT) | 0,0 ms | 108,9 MB |
| Amlogic S905X5 (4 flujos concurrentes) | 4×1 | 83,6-115,8 ms | 0,27-0,34 por flujo | 0,0 ms | ~103 MB por flujo |
| ARMv9 Grace CPU | 4 | 3,4 ms | 0,0162 (61,7× RT) | 0,0 ms | 102,9 MB |

## Requisitos de hardware

- Huella de inferencia INT8 de unos 52 MB (ONNX y tablas G2P); con clonacion de voz se anaden 39,4 MB de `voice_enc.int8.onnx`.
- Memoria residente medida: 108,9 MB en Amlogic S905X5 y 102,9 MB en ARMv9 Grace con el runtime C11 en INT8.
- No se especifica VRAM para GPU; el diseno objetivo es CPU de borde y WebAssembly, y la model card no publica requisitos de GPU ni resultados en A100, H100 o RTX 4090.
- Opciones de despliegue documentadas: runtime C11 propio, ejecucion en Python (se mencionan resultados de Python INT8/FP32) y navegador mediante `onnxruntime-web`. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un pipeline TTS ONNX.
- Latencia y throughput conocidos: TTFA de 33,9 ms y RTF de 0,1544 en Cortex-A510; TTFA de 3,4 ms y RTF de 0,0162 en Grace; cuatro flujos concurrentes con TTFA de 83,6-115,8 ms.

## Comparativa con modelos similares

La model card no incluye comparativas con otros sistemas TTS y la busqueda web disponible no aporta datos tecnicos de alternativas, por lo que la comparativa cuantitativa es no disponible. Como referencia estructural, los sistemas TTS ONNX de borde o en navegador suelen diferir en licencia, huella de memoria y soporte de clonacion; aqui solo se dispone de los datos de este modelo:

| Aspecto | PrimeTTS v3 | Alternativas de la misma categoria |
|---|---|---|
| Parametros | No disponibles (52 MB INT8 de inferencia) | No disponible |
| Contexto / referencia | `.pvoice` de hasta ~4,96 s (62 tramas) | No disponible |
| Calidad declarada | CER 0,0859 y UTMOS 3,011 en `eval_v3_60` | No disponible |
| Licencia | POSL v1.0; encoder de voz CC-BY-4.0 | No disponible |
| Disponibilidad | Hugging Face (ONNX) y GitHub `vieenrose/prime-tts` rama `v3` | No disponible |

## Limitaciones y advertencias

- Sesgos: no se documentan analisis de sesgos en la model card; el entrenamiento no se describe, por lo que se desconocen sesgos de genero o acento en las voces clonadas.
- Alucinacion: en TTS el riesgo equivalente es la mala pronunciacion o la omision de texto en entradas fuera de dominio; los CER declarados (0,0859 en bilingüe, 0,0489-0,0652 en clonacion) son errores residuales medidos con ASR, no nulos.
- Cobertura de idioma: solo mandarin de Taiwán e ingles. El chino se maneja en variante taiwanesa con sandhi tonal especifico, de modo que el mandarin continental no esta verificado.
- Ventana de voz de referencia: el prefijo `.pvoice` se limita a 62 tramas (~4,96 s); audio de referencia mas largo debe recortarse y la calidad de clonacion depende del recorte VAD.
- Licencia: POSL v1.0 (etiquetada como `other`), no es una licencia estandar; hay que revisar `LICENSE` antes de uso comercial. El encoder de voz derivado de `kyutai/mimi` se declara CC-BY-4.0, con requisitos de atribucion.
- Calidad de clonacion cross-lingual: con una referencia en ingles y salida mixta `zh-TW`/EN, el UTMOS baja a 2,142-2,217 y la similitud de locutor a ~0,78, sensiblemente por debajo del caso intra-idioma (3,489 y 0,9166).
- Recomendaciones operativas: la model card indica `temp=0,45` como valor por defecto recomendado y advertir que con 0,70 aparecen mayores efectos de decaimiento y menor calidad percibida.
- Ausencia de datos: no hay informacion sobre composicion del dataset, sesgos, ni resultados en GPU; el codigo y los pesos se publican como runtime y bundle ONNX, con 0 descargas registradas en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/Luigi/PrimeTTS-v3
- Demo en streaming: https://huggingface.co/spaces/Luigi/PrimeTTS-v3-Streaming
- Codigo fuente y runtime (rama v3): https://github.com/vieenrose/prime-tts/tree/v3
- Verificacion de la demo web: https://github.com/vieenrose/prime-tts/blob/v3/v3/web-demo/DEMO_VERIFICATION.md
