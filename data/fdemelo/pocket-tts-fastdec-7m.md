# fdemelo/pocket-tts-fastdec-7m

## Resumen

pocket-tts-fastdec-7m es un decodificador neuronal alternativo para el modelo de sintesis de voz Pocket-TTS de Kyutai, concretamente para la variante en ingles `english_7m_refl_2026-10`. No es un modelo TTS completo: sustituye unicamente el decodificador Mimi que convierte los latentes de 32 dimensiones generados por el flow LM en audio a 24 kHz. El autor, fdemelo, lo distribuye como un paquete que se acopla a los pesos originales de Kyutai, que el usuario debe descargar por separado.

El problema que resuelve es de eficiencia en el borde: el decodificador Mimi original emplea un transformer causal de 4 capas a 200 Hz con atencion sobre 50 pasos, lo que resulta demasiado costoso para CPUs muy limitadas como una Raspberry Pi Zero W. El nuevo decodificador reemplaza esa etapa por cinco capas residuales puramente convolucionales que operan a 12,5 Hz, con un SEANet podado en canales, reduciendo el coste de 435 MMAC/s a 114 MMAC/s en los modelos de 7m y 18m.

El resultado contiene solo 2,05 M de parametros (8,2 MB en fp32) y permite que Pocket-TTS funcione aproximadamente en tiempo real en una Raspberry Pi Zero W. La calidad baja de forma moderada: UTMOS22 pasa de 4,40 a 4,23 en las 12 frases Harvard con la voz `alba`, con una perdida media de unos 0,25 UTMOS sobre seis voces del catalogo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador convolucional causal (5 capas residuales: LayerNorm, conv causal depthwise k=4, LayerNorm, MLP 256→512→256) mas cabecera de sub-frames y SEANet causal podado |
| Parametros totales | 2,05 M (solo el decodificador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa latentes a 12,5 Hz con estado de streaming explicito) |
| Tipos de cuantizacion | fp32 en PyTorch; Q8_0 en el motor loom/ggml |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (`decoder.safetensors` + `config.json`) |

## Arquitectura y entrenamiento

El decodificador sustituye cuatro componentes del Mimi original: la proyeccion del cuantizador (32→128) pasa a ser una capa `Linear(32→256)`; el upsampling x16 a 200 Hz se reemplaza por una cabecera que predice 16 sub-frames de 128 canales por frame latente, con una convolucion depthwise de suavizado; el transformer causal de 4 capas a 200 Hz se cambia por 5 capas residuales a 12,5 Hz; y el SEANet de anchura base 24 (canales 192/96/48/24) se reemplaza por un SEANet causal podado con canales 128/64/32/16 y hidden 32/16/8, manteniendo el mismo esquema de strides 6/5/4 y una unidad residual por etapa.

El modelo se ha destilado a partir del decodificador Mimi original de Kyutai; la model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset de destilacion. Se conservan sin cambios el flow LM y sus latentes, el tokenizer, los embeddings de voz y el encoder Mimi, de modo que el clonado de voz desde audio sigue funcionando. El decodificador es estrictamente causal y mantiene un estado de streaming explicito: la decodificacion por trozos produce el mismo audio que la decodificacion completa, con una diferencia maxima de 3e-6 (verificado en `tests/`). Los pesos del cuantizador, upsampler, transformer y SEANet del profesor se descartan al cargar el modelo.

## Capacidades

- Sintesis de voz en ingles a 24 kHz a partir de texto, integrada en el pipeline de Pocket-TTS (flow LM mas decodificador).
- Decodificacion en streaming por trozos con identidad bit a bit respecto a la decodificacion completa.
- Compatibilidad con las voces del catalogo de Pocket-TTS (`alba`, `marius`, `javert`, entre otras).
- Clonado de voz desde un fichero wav, ya que el encoder Mimi original se mantiene intacto.
- Inferencia en CPU muy limitada, incluida Raspberry Pi Zero W, con motor loom/ggml y pesos Q8_0.
- Reutilizable con los modelos ingleses `refl_2026-10` de 2m, 7m y 18m, que comparten normalizacion de latentes.
- Interfaz de linea de comandos (`pocket-tts-fastdec generate`) y API Python (`load_model`, `attach_fast_decoder`).
- No soporta tool calling, agentes, vision ni audio de entrada mas alla del prompt de voz para clonado.

## Casos de uso

- Sintesis de voz en dispositivos embebidos: el decodificador de 2,05 M de parametros y 8,2 MB permite generar audio en una Raspberry Pi Zero W a velocidad cercana al tiempo real (4,8 s de audio en 4,7 s con GPU VC4 y 5,8 s en CPU para el modelo 7m), habilitando asistentes locales sin conexion.
- Lectores de pantalla y accesibilidad de bajo consumo: integrable en hardware sin acelerador dedicado para convertir texto en voz en tiempo real con una perdida de calidad acotada (0,25 UTMOS de media).
- Sistemas de anuncios o interfaz por voz en kioscos y electrodomesticos: el streaming por trozos con estado causal permite empezar a reproducir audio antes de completar la frase, reduciendo la latencia percibida.
- Clonado de voz personalizado en local: al conservarse el encoder Mimi, se puede registrar un wav del usuario y generar respuestas con su timbre sin enviar datos a la nube.
- Prototipado e investigacion en TTS eficiente: sirve como referencia de destilacion de decodificadores vocales y como base para experimentar con arquitecturas convolucionales causales en lugar de transformers.
- Sustitucion directa en instalaciones existentes de Pocket-TTS: `attach_fast_decoder` permite parchear un modelo ya cargado, de modo que un pipeline en produccion puede cambiar el decodificador sin reentrenar el resto de la pila.
- Generacion de audio para agentes conversacionales en el borde: combinado con un LLM pequeno, permite construir un asistente de voz completamente local en hardware de menos de 10 EUR de coste.

## Benchmarks y rendimiento

Calidad medida con UTMOS22 sobre 12 frases Harvard, voz `alba`, PyTorch fp32:

| Metrica | Decodificador original | Este decodificador |
|---|---|---|
| UTMOS22 (voz `alba`, 12 frases) | 4,40 | 4,23 |
| UTMOS22 (media de 6 voces, 72 enunciados) | referencia | aproximadamente -0,25 |
| Word error rate (Whisper base.en) | referencia | dentro del ruido respecto al original |
| Ruido de semilla | no disponible | aproximadamente ±0,03 UTMOS |

Velocidad en Raspberry Pi Zero W (motor loom/ggml, pesos Q8_0, 4,8 s de audio; no son cifras de PyTorch):

| Modelo | GPU VC4 | CPU |
|---|---|---|
| 2m | 3,1 s | 3,9 s |
| 7m | 4,7 s | 5,8 s (aproximadamente tiempo real) |
| 18m | 8,5-9 s | 8,5-9 s |

No se han publicado resultados de benchmarks estandar de TTS (MOS subjetivo, MCD, SECS) en la informacion disponible.

## Requisitos de hardware

- VRAM: el decodificador ocupa 8,2 MB en fp32; el consumo total depende de los pesos de Pocket-TTS que se carguen (2m, 7m o 18m), no detallados en la model card.
- GPU recomendadas: no se especifican; el modelo esta pensado para CPU. En Raspberry Pi Zero W funciona con GPU VC4 y con CPU.
- Cabe en cualquier GPU de consumo e incluso en microcontroladores con suficiente memoria para el resto de la pila; el cuello de botella es el flow LM de Pocket-TTS, no el decodificador.
- Despliegue: paquete Python `pocket_tts_fastdec` sobre PyTorch 2.5 o superior y `pocket-tts>=4.0.1`; motor loom/ggml con pesos Q8_0 para el borde; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en Raspberry Pi Zero W, 4,8 s de audio en 4,7 s (VC4) o 5,8 s (CPU) con el modelo 7m; el modelo 2m tarda 3,1 s y 3,9 s respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros del decodificador | Frecuencia de operacion | Coste computacional | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pocket-tts-fastdec-7m | 2,05 M | 12,5 Hz | 114 MMAC/s | cc-by-4.0 | Hugging Face, requiere pesos de Kyutai |
| Decodificador Mimi original (Pocket-TTS 7m/18m) | no disponible | 200 Hz (transformer) mas SEANet | 435 MMAC/s | la de Pocket-TTS | Hugging Face (kyutai/pocket-tts, gated) |
| Decodificador Mimi original (Pocket-TTS 2m) | no disponible | 200 Hz (transformer) mas SEANet | 249 MMAC/s | la de Pocket-TTS | Hugging Face (kyutai/pocket-tts, gated) |

No se dispone de datos de otros decodificadores TTS comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El decodificador es deliberadamente con perdida: algunas voces pierden mas calidad que otras; la model card cita `marius` como ejemplo de mayor degradacion.
- Solo se ha probado con los modelos ingleses `refl_2026-10` de 2m, 7m y 18m de Pocket-TTS; no se garantiza compatibilidad con otras variantes.
- No es un modelo autonomo: requiere descargar y aceptar los terminos de `kyutai/pocket-tts`, que esta sujeto a gating.
- Solo soporta ingles; no hay capacidades multilingues.
- Riesgo de alucinacion acustica y artefactos propios de un decodificador destilado, especialmente en voces no representadas en el catalogo de evaluacion.
- La licencia cc-by-4.0 permite uso comercial con atribucion, pero los pesos base de Kyutai tienen sus propias condiciones que deben respetarse por separado.
- El rendimiento en el borde se ha medido con el motor loom/ggml y Q8_0; las cifras en PyTorch no se publican.
- La fecha de creacion del repositorio (2026-11-09) y la referencia al paper arXiv:2509.06926 deben verificarse antes de citarlos en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fdemelo/pocket-tts-fastdec-7m
- Modelo base Pocket-TTS: https://huggingface.co/kyutai/pocket-tts
- Paper referenciado: https://arxiv.org/abs/2509.06926
- Muestras de audio: https://huggingface.co/fdemelo/pocket-tts-fastdec-7m/tree/main/samples
