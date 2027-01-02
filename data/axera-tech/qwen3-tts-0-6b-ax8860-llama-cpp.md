# AXERA-TECH/Qwen3-TTS-0.6B-AX8860-llama.cpp

## Resumen

Qwen3-TTS-0.6B-AX8860-llama.cpp es un paquete de inferencia listo para placa que permite ejecutar el modelo de sintesis de voz (TTS) Qwen3-TTS-12Hz-0.6B-Base sobre la NPU de cuatro nucleos del SoC Axera AX8860. Lo publica AXERA-TECH, fabricante del chip, y combina pesos en formato GGUF, kernels compilados para la NPU y un binario estatico de llama.cpp (`llama-tts`) con el backend `ggml-axera`.

El modelo resuelve la sintesis de voz con clonacion de hablante en dispositivos de borde (embebidos, camaras, altavoces inteligentes) sin GPU y sin acceso a la nube. Es relevante porque demuestra una via completa para llevar un modelo de ~602 millones de parametros a una NPU de bajo consumo, con un factor de tiempo real (RTF) de 0,35 en el mejor caso.

La arquitectura subyacente es la de Qwen3-TTS, un modelo tipo talker (transformer autoregresivo sobre tokens de audio) acompanado de un code predictor, un decodificador de codec (vocoder), un codificador de hablante y un codificador de voz para el modo de clonacion ICL. El paquete en si no es un modelo nuevo, sino una cuantizacion y portabilidad del modelo base de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo talker (Qwen3-TTS) con code predictor y vocoder; inferencia sobre llama.cpp + ggml-axera (NPU AX8860) |
| Parametros totales | 602.341.376 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (en el runtime de placa) |
| Tipos de cuantizacion | BF16 en los GGUF; conversion en carga a MXFP8 (talker y code predictor) y BF16 (vocoder) |
| Idiomas soportados | zh, en, de, it, pt, es, ja, ko, fr, ru (segun el argumento de idioma del script) |
| Licencia | no disponible en los metadatos del Hub |
| Formato de pesos | GGUF (BF16): `qwen3-tts-0.6b-bf16.gguf` (1,1 GB) y `mmproj-qwen3-tts-0.6b-bf16.gguf` (773 MB) |

## Arquitectura y entrenamiento

El modelo base Qwen3-TTS-12Hz-0.6B-Base se estructura como un "talker" autoregresivo que genera tokens de audio a 12 Hz, auxiliado por un code predictor que emite una trama por llamada con top-k resuelto en tiempo de ejecucion y por un decodificador de codec que produce 72 tramas por invocacion. Para la clonacion con transcripcion se emplea un codificador de voz que convierte la grabacion de referencia en tokens de voz que se insertan en el prompt (modo ICL), mientras que un codificador de hablante aporta un vector x-vector.

El paquete de AXERA-TECH anade cuatro kernels de NPU (prefill del talker, decode del talker con la cabeza de codec, code predictor y vocoder) junto con `manifest.json`. Los kernels no contienen pesos: se cargan desde los GGUF y se transforman en tiempo de carga (MXFP8 para talker y code predictor, BF16 para el vocoder). El runtime usa llama.cpp en el fork `ZHEQIUSHUI/llama.cpp` (rama `axera-dev`, commit `6613735ce`), con `-ngl 99 -c 4096` y top-k limitado a 50. Los datos de entrenamiento, tokens y si hubo RLHF/DPO no estan disponibles en la informacion proporcionada.

## Capacidades

- Sintesis de voz (TTS) a partir de texto en chino, ingles, aleman, italiano, portugues, espanol, japones, coreano, frances y ruso.
- Clonacion de voz (voice cloning) en dos modos: solo con grabacion de referencia (x-vector) o con grabacion mas transcripcion (ICL, `--tts-ref-text`), recomendado para mayor fidelidad de timbre y tono.
- Generacion de hasta 2000 tramas (aproximadamente 160 s de audio) por invocacion.
- Muestreo con temperature 0.9 y top-k 50 por defecto; el decodificado voraz produce habla mas larga y con pausas.
- No hay indicios en la documentacion de tool calling, razonamiento multi-paso, vision ni agentes: el paquete esta orientado a la inferencia de TTS.
- Validacion de fidelidad: texto en chino e ingles re-sintetizado y transcrito con Qwen3-ASR coincide literalmente con el texto original, tanto en greedy como en muestreo y en ambos modos de clonacion.

## Casos de uso

- Altavoces y asistentes de borde: integracion en un dispositivo con AX8860 para sintetizar respuestas de un asistente local con clonacion de la voz del usuario, sin depender de la nube.
- Locucion de avisos en comercio o industria: generar mensajes de megafonia en varios idiomas (hasta 10) en una placa que substituye a un PC con GPU.
- Clonacion personalizada de voz para campanas de marketing: clonar una voz autorizada (se requiere grabacion de referencia con derechos) para producir locuciones cortas de hasta 160 s.
- Accesibilidad: dar voz sintetica a aplicaciones de lectura en pantalla sobre dispositivos empotrados o kioscos, con idioma seleccionable.
- Evaluacion de modelos de voz en investigacion: utilizar el backbone GGUF y el fork `ggml-axera` como referencia para portar modelos TTS a NPU de cuatro nucleos.
- Prototipado de clonacion con pocos segundos: escribir un pipeline de control con `run.sh` para iterar sobre grabaciones de uno a veinte segundos y medir RTF en placa.
- Privacidad por diseno: procesar contenido de usuario que no puede salir del dispositivo (sanitario, legal) con la inferencia toda local.

## Benchmarks y rendimiento

| Metrica (AX8860, SDK V0.5.1, NPU 4 nucleos) | Resultado |
|---|---|
| Audio generado en la prueba | 28,2 s de habla en chino |
| Tiempo de sintesis total | 12,96 s (RTF 0,46) |
| Tiempo sin la primera conversion del vocoder | RTF 0,35; 27 ms por trama equivalente a 80 ms de audio |
| Code predictor por trama | 7,3 ms |
| Talker decode por trama | 3,7 ms |
| Coste de carga y conversion de pesos (una vez por proceso) | ~14 s (0,6 B) / ~25 s (1,7 B) |
| Codificacion de la grabacion de referencia en CPU | ~10 s para una referencia de 22 s |
| Conversion inicial de pesos del vocoder | ~3 s (incluida en el tiempo de sintesis) |

No se han publicado resultados de benchmarks de calidad subjetiva (MOS, semejanza de hablante) en la informacion proporcionada.

## Requisitos de hardware

- Plataforma: Axera AX8860 con NPU de 4 nucleos; SDK V0.5.0 o posterior (probado en V0.5.1).
- Memoria: no se explicita un minimo de RAM del sistema; los dos GGUF suman 1,1 GB + 773 MB y en tiempo de carga se transforman a MXFP8/BF16.
- No cabe en GPU de consumo convencional: la inferencia depende del runtime `ggml-axera` y de los kernels de NPU; no hay ruta documentada para CUDA o ROCm.
- Despliegue: binario estatico `llama-tts` en `bin/` con `run.sh`; requiere `LD_LIBRARY_PATH=/opt/lib` y `GGML_AXERA_KERNEL_DIR=<repo>/kernels`. Opciones alternativas como Ollama, vLLM o TGI no se mencionan.
- Latencia y rendimiento: RTF 0,35-0,46 y 27 ms por trama de 80 ms en el modelo 0,6 B; el 1,7 B comparte kernels aunque no se aportan cifras.
- La NPU queda monopolizada por cuatro nucleos; no conviene lanzar otros programas de NPU en paralelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue en borde |
|---|---|---|---|---|
| Qwen3-TTS-0.6B en AX8860 (este paquete) | 0,6 B | 4096 | no disponible | NPU AX8860 (4 nucleos), llama.cpp + ggml-axera |
| Qwen/Qwen3-TTS-12Hz-0.6B-Base (original) | 0,6 B | no disponible | no disponible | GPU/CPU con stack propio; sin kernels de NPU |
| Qwen3-TTS-12Hz-1.7B-Base | ~1,7 B (inferido por el README) | no disponible | no disponible | no se detalla; el paquete menciona ~25 s de carga |

Las cifras de calidad no son comparables porque no se han publicado benchmarks en la informacion disponible. La diferencia practica del paquete AXERA-TECH es el soporte nativo de NPU y los pesos en GGUF con conversión en carga; los modelos originales de Qwen son de cuerpo completo y su despliegue en borde estaria limitado a plataformas con GPU o CPU de altas prestaciones.

## Limitaciones y advertencias

- No hay licencia declarada en el Hub: antes de uso comercial, conviene consultar la licencia del modelo base Qwen/Qwen3-TTS-12Hz-0.6B-Base (no disponible en la informacion proporcionada).
- El vocoder y el codificador de voz se ejecutan en CPU y el primero en NPU: el coste de inicializacion (~14-25 s de carga + ~3 s de conversion del vocoder + ~10 s para codificar una referencia de 22 s) no es despreciable en aplicaciones en tiempo real.
- La NPU queda ocupada de forma exclusiva por los cuatro nucleos; no es posible co-ejecutar otras cargas de NPU.
- Contexto limitado a 4096 tokens y top-k maximo 50; salidas limitadas a 2000 tramas (~160 s).
- Decodificacion voraz (`--temp 0`) genera habla alargada y pausada; se recomienda mantener el muestreo por defecto.
- El tramo de validacion son palabras y oraciones cortas en chino e ingles; no hay validacion publicada sobre idiomas de la lista aleman, italiano, portugues, espanol, japones, coreano, frances y ruso en pruebas hechas con este paquete.
- Se requiere una grabacion de referencia de pocos segundos con derechos: el repositorio no incluye audio y la clonacion de voz impropia tiene implicaciones legales y eticas.
- No se aportan datos sobre sesgos o alucinaciones en la informacion disponible; al ser un TTS, el riesgo de alucinacion se manifiesta como pronunciacion incorrecta o texto omitido en caso de fallos de decodificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3-TTS-0.6B-AX8860-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Fork de llama.cpp con soporte de NPU Axera: https://github.com/ZHEQIUSHUI/llama.cpp (rama `axera-dev`, commit `6613735ce`)
