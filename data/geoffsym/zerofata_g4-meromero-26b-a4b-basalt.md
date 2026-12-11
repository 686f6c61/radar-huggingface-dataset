# geoffsym/zerofata_G4-MeroMero-26B-A4B-basalt

## Resumen

zerofata_G4-MeroMero-26B-A4B-basalt es un empaquetado optimizado del modelo zerofata/G4-MeroMero-26B-A4B, un fine-tune del google/gemma-4-26B-A4B-it, preparado para el motor de inferencia Basalt. Lo publica el usuario geoffsym en Hugging Face y sigue la misma receta de conversion que jesdga/Gemma-4-Basalt: expertos enrutados en NVFP4, atención, MLP y cabeza en FP8, torre de visión en BF16 y un drafter de decodificación especulativa basado en google/gemma-4-26B-A4B-it-assistant.

El modelo es un transformer de tipo mezcla de expertos (MoE) con 26.000 millones de parámetros totales y aproximadamente 4.000 millones activos por token, según la nomenclatura A4B. Su pipeline es image-text-to-text, por lo que acepta entradas multimodales de imagen y texto. La ventana de contexto declarada en la configuración de ejemplo alcanza los 262.144 tokens, y el pack completo ocupa 17,16 GiB (18.425.226.201 bytes).

Su relevancia práctica es que permite ejecutar un modelo MoE multimodal de 26B con contexto de 256K en una GPU de consumo de gama media-alta con 16 GB de VRAM, como una RTX 5060 Ti, gracias a la cuantización NVFP4 de los expertos y al motor Basalt. La contrapartida es que requiere hardware NVIDIA Blackwell (sm_120) y la versión 0.6.0 o superior de Basalt, lo que limita su portabilidad frente a formatos como GGUF o safetensors estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (imagen-texto), basado en google/gemma-4-26B-A4B-it |
| Parametros totales | 26B |
| Parametros activos | 4B (aproximado, segun nomenclatura A4B) |
| Longitud de contexto | 262.144 tokens (configuracion de ejemplo) |
| Tipos de cuantizacion | NVFP4 en expertos enrutados, FP8 en atencion/MLP/head, BF16 en torre de vision, KV cache FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pack propietario `.basalt` (motor Basalt); no safetensors ni GGUF |
| Tamano del pack | 17,16 GiB (18.425.226.201 bytes) |
| SHA-256 | 3ef0d0274deae0dadb326c3c158d269b32c325b2fbd2be953d1d6f1b494981fe |
| Hardware requerido | NVIDIA Blackwell (sm_120) |
| Motor requerido | Basalt 0.6.0+ (build con 0.6.2.560.g9c51e137b) |

## Arquitectura y entrenamiento

El modelo subyacente es google/gemma-4-26B-A4B-it, un transformer con mezcla de expertos y capacidades multimodales de imagen y texto. El fine-tune zerofata/G4-MeroMero-26B-A4B parte de ese checkpoint y este pack lo convierte al formato Basalt aplicando cuantizacion selectiva: los expertos enrutados se almacenan en NVFP4, mientras que las capas de atención, MLP y la cabeza de salida se mantienen en FP8 y la torre de visión en BF16. El KV cache se sirve en FP16.

La innovacion tecnica principal del pack es la integracion de un drafter de decodificacion especulativa (google/gemma-4-26B-A4B-it-assistant), que en las mediciones del autor alcanza un 55,2% de tasa de aceptacion de tokens borrador. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original dentro de la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text), con torre de vision dedicada en BF16.
- Contexto largo de hasta 262.144 tokens, util para documentos extensos o conversaciones prolongadas.
- Decodificacion especulativa integrada mediante drafter, que acelera la generacion en el motor Basalt.
- Soporte multimodal dinamico de vision (`--vision dynamic` en la configuracion de servicio).
- Capacidades de codigo, matematicas, tool calling o agentes: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Analisis de documentos extensos con imagenes intercaladas: el contexto de 262.144 tokens permite cargar manuales, informes o expedientes completos junto con sus figuras y hacer preguntas sobre el conjunto sin truncar.
- Asistencia conversacional de largo aliento: la ventana de 256K y la decodificacion especulativa permiten mantener sesiones multi-turno extensas con baja latencia en una GPU de 16 GB.
- Procesamiento de capturas y documentos escaneados: al ser image-text-to-text, puede extraer y razonar sobre contenido de imagenes en flujos de digitalizacion.
- Despliegue en estaciones de trabajo con una sola GPU Blackwell: el pack de 17,16 GiB cabe en 16 GB de VRAM con reserva de 1 GiB segun la configuracion del autor, lo que habilita prototipado local de un MoE de 26B.
- Investigacion sobre cuantizacion NVFP4: sirve como referencia reproducible para medir el impacto de NVFP4 en expertos frente a FP8 en atencion y MLP.
- Evaluacion de decodificacion especulativa: el drafter integrado y la metrica de tasa de aceptacion permiten estudiar el rendimiento de speculative decoding en produccion.
- Fine-tuning posterior o destilacion: al estar bajo Apache 2.0, puede servir de base para adaptaciones internas, siempre que se respete la dependencia del motor Basalt.

## Benchmarks y rendimiento

Mediciones del autor en una RTX 5060 Ti de 16 GB (64 GB DDR4, headless) con Basalt 0.7.1.327.g516d7ade4:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptacion del drafter | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262.144 | fp16 | 2.048 | 1725,2 | 111,2 | 55,2% | 11,41 | 11,08 | `--vision dynamic` |

No se han publicado en la informacion disponible resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) para este pack ni para el modelo base.

## Requisitos de hardware

- VRAM estimada: 11,41 GiB en la configuracion medida con contexto de 262.144 tokens y KV en FP16, sobre una RTX 5060 Ti de 16 GB.
- RAM del sistema: 11,08 GiB en la misma medicion.
- GPU recomendadas: cualquier GPU NVIDIA Blackwell (sm_120); el autor valida con RTX 5060 Ti de 16 GB. Otras GPUs Blackwell con mas VRAM deberian funcionar, pero no se han publicado mediciones.
- GPU no compatibles: arquitecturas anteriores a Blackwell (Ampere, Ada Lovelace, Hopper) no estan soportadas por el motor Basalt en esta version, segun los requisitos declarados.
- Cabe en GPU de consumo: si, en RTX 5060 Ti de 16 GB y previsiblemente en otras Blackwell de 16 GB o mas.
- Opciones de despliegue: exclusivamente el motor Basalt (`basalt-inference serve`), version 0.6.0 o superior. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 1725,2 t/s en prefill y 111,2 t/s en decode con contexto de 262.144 y profundidad de prompt de 2.048.
- Reserva de VRAM recomendada por el autor: 1024 MiB (`--vram-reserve-mib 1024`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| geoffsym/zerofata_G4-MeroMero-26B-A4B-basalt | 26B totales, ~4B activos | 262.144 | `.basalt` (NVFP4/FP8) | Apache 2.0 | NVIDIA Blackwell |
| google/gemma-4-26B-A4B-it | 26B totales, ~4B activos | no disponible | safetensors | Gemma (terminos propios) | Amplio |
| zerofata/G4-MeroMero-26B-A4B | 26B totales, ~4B activos | no disponible | safetensors | Apache 2.0 | Amplio |
| jesdga/Gemma-4-Basalt | 26B totales, ~4B activos | no disponible | `.basalt` | no disponible | NVIDIA Blackwell |

El pack se distingue de los checkpoints originales por el formato propietario y la cuantizacion NVFP4, que reducen el peso a 17,16 GiB, a cambio de exigir hardware Blackwell y el motor Basalt. Frente a jesdga/Gemma-4-Basalt, la diferencia es el fine-tune de partida (MeroMero en lugar del Gemma base).

## Limitaciones y advertencias

- Dependencia estricta de hardware NVIDIA Blackwell (sm_120); no funciona en GPUs anteriores.
- Requiere el motor Basalt 0.6.0 o superior; el pack no es utilizable con vLLM, llama.cpp, Ollama, TGI ni transformers estandar.
- Formato propietario `.basalt`: no es interoperable con safetensors ni GGUF, lo que complica la portabilidad y el versionado.
- La cuantizacion NVFP4 en expertos y FP8 en atencion/MLP puede introducir degradacion de calidad respecto al modelo en BF16; no se han publicado evaluaciones de calidad que lo cuantifiquen.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredan los del modelo base Gemma 4 y el fine-tune MeroMero.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingue mas alla de la del modelo base.
- Popularidad muy baja (1 descarga, 0 likes en el momento de la consulta), lo que implica escasa validacion comunitaria.
- Aunque la licencia es Apache 2.0, conviene verificar los terminos del modelo base Gemma 4 y del fine-tune MeroMero antes de uso comercial.
- El rendimiento medido corresponde a una unica configuracion de hardware y contexto; no hay datos de escalado a otras GPUs.

## Enlaces

- Hugging Face: https://huggingface.co/geoffsym/zerofata_G4-MeroMero-26B-A4B-basalt
- Modelo base del pack: https://huggingface.co/zerofata/G4-MeroMero-26B-A4B
- Modelo original de Google: https://huggingface.co/google/gemma-4-26B-A4B-it
- Drafter de decodificacion especulativa: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Pack de referencia con la misma receta: https://huggingface.co/jesdga/Gemma-4-Basalt
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Documentacion de Basalt para Gemma 4: https://github.com/jesdga95/basalt/blob/main/docs/models/gemma4.md
