# Feyd89/NemoChonk-Nano-95B-A7B-Preview-Vision-capy-flash

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Vision-capy-flash es un artefacto listo para servir del modelo Mistral 5 Nano - NemoChonk 95B (Preview) de Mistral, empaquetado por el usuario Feyd89 para el motor de inferencia capy-flash v0.19.1 o superior. Se trata de un modelo de arquitectura MoE (mixture of experts) de 95.000 millones de parametros totales con unos 7.000 millones activos, capacitado para entrada de texto e imagen y salida de texto, orientado a despliegue en una o dos GPU consumer de 16 GB de VRAM.

La pieza clave de este artefacto es la integracion de la torre de vision Pixtral del release original, cuantizada en BF16 (3,3 GB) y no cuantizada, junto con los pesos de texto en MXFP4 (expertos) y MXFP8 (proyecciones densas), mas capas en BF16 o FP32. El formato propietario `.ninfer` esta disenado para el servidor capy-flash, que hace streaming de la torre de vision desde RAM paginada a la GPU por etapas, dejando la VRAM libre para los expertos.

Su relevancia radica en que permite ejecutar un modelo multimodal de 95B parametros con ventana de contexto larga en hardware de consumo (probado en RTX 5070 Ti), algo poco comun en modelos MoE de este tamano. Es una release preview, con las limitaciones propias de una version temprana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con torre de vision Pixtral y capa MTP |
| Parametros totales | 95.000 millones (95B) |
| Parametros activos | aproximadamente 7.000 millones (A7B) |
| Longitud de contexto | no disponible en la informacion proporcionada (se mencionan conversaciones de ~9.800 tokens con seis capturas) |
| Tipos de cuantizacion | MXFP4 (expertos), MXFP8 (proyecciones densas), BF16/FP32 (resto), BF16 (torre de vision) |
| Idiomas soportados | no disponibles |
| Licencia | Mistral 5 Ecosystem Open-Weight License (MIT modificada) |
| Formato de pesos | `.ninfer` (formato propietario de capy-flash, dos ficheros: principal y `.part-0001`) |

## Arquitectura y entrenamiento

El modelo base es Mistral 5 Nano - NemoChonk 95B (Preview), un transformer de tipo mixture of experts con 95B parametros totales y aproximadamente 7B activos por token. Incluye una capa MTP (multi-token prediction) que propone tokens candidatos para decodificacion especulativa; el artefacto incluye un fichero `draft_shortlist.txt` con los tokens desde los que la capa MTP genera propuestas. La torre de vision es Pixtral, con su proyector, en BF16.

Los pesos de texto se mantienen byte a byte iguales al artefacto de texto original: expertos en MXFP4, proyecciones densas en MXFP8, y el resto de capas en BF16 o FP32. La torre de vision y su proyector se anaden sin cuantizar (3,3 GB). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. El artefacto se genera con la herramienta `add_vision.py` del repositorio capy-flash, que verifica cada objeto por SHA-256 contra la fuente.

## Capacidades

- Generacion de texto y razonamiento con control de esfuerzo ("reasoning effort", configurable como `low` en las pruebas).
- Comprension de imagenes: entrada de imagen y texto, salida de texto (pipeline `image-text-to-text`).
- Procesamiento de multiples imagenes en un mismo mensaje (probado con tres imagenes y con seis capturas en una conversacion).
- Lectura de texto en imagenes, graficos de barras y rejillas de numeros de alta resolucion (hasta 2400x1300).
- Conversaciones multi-turno con contexto largo (probado con ~9.800 tokens y seis capturas).
- Decodificacion especulativa mediante capa MTP con lista de candidatos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente con soporte visual: el modelo puede gestionar conversaciones multi-turno donde el usuario envia capturas de pantalla o fotos de productos, manteniendo contexto de miles de tokens gracias a su ventana larga y a la capacidad de procesar varias imagenes por mensaje.
- Extraccion de datos de documentos y graficos: lectura de valores en graficos de barras, rejillas numericas y texto en imagenes de hasta 1.540 px por lado, util para digitalizar informes o tablas escaneadas.
- Analisis de interfaces de usuario: interpretacion de capturas de pantalla en flujos de QA o soporte tecnico, donde el modelo lee codigos, mensajes de error o elementos de UI dentro de una conversacion larga con varias capturas.
- Asistente multimodal en estacion de trabajo local: despliegue en una o dos GPU de 16 GB para prototipado de aplicaciones vision-lenguaje sin depender de APIs en la nube, con latencias de 0,8 a 3,8 segundos por peticion segun el caso.
- Procesamiento por lotes de imagenes con texto asociado: catalogacion o descripcion de imagenes combinando la torre Pixtral con el modelo de texto en el mismo servidor capy-flash, expuesto mediante API compatible con OpenAI.
- Investigacion sobre cuantizacion MXFP4/MXFP8 en modelos MoE: el artefacto sirve como referencia reproducible (con verificacion SHA-256) para estudiar el impacto de la cuantizacion en un MoE de 95B con vision.
- Evaluacion de decodificacion especulativa: la capa MTP y el fichero de candidatos permiten medir el rendimiento de la propuesta especulativa en hardware consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision en la informacion disponible. El autor indica explicitamente que las mediciones son comprobaciones funcionales, no un benchmark, y que no ha medido la precision del modelo en imagenes.

Si se publican tiempos de extremo a extremo medidos con capy-flash v0.19.1 en RTX 5070 Ti 16 GB, Ryzen 9 9900X y 96 GB DDR5-5600, con temperatura 0 y esfuerzo `low`:

| Peticion | Dos GPU | Una GPU |
|---|---|---|
| Imagen 900x300 con una linea de texto | 0,8-1,1 s | 1,5-1,7 s |
| Grafico de 1000x800 | 1,4 s | 2,2 s |
| Imagen de 2400x1300 | 1,7 s | 2,8 s |
| Tres imagenes en un mensaje | 2,0 s | 3,8 s |
| Seis capturas y 9.800 tokens desde cero | 3,8 s | 6,1 s |

Las ocho respuestas de la prueba fueron correctas en ambos configuraciones. La decodificacion de texto es aproximadamente un 1 % mas lenta con `--vision` que sin ella.

## Requisitos de hardware

- VRAM: una o dos GPU `sm_120` con 16 GB de VRAM cada una (probado en RTX 5070 Ti; no se requiere peer-to-peer).
- GPU recomendadas: RTX 5070 Ti (probada); cualquier GPU `sm_120` de 16 GB o superior deberia ser compatible segun el autor.
- Cabe en GPU consumer: si, en una o dos GPU de 16 GB de la generacion `sm_120`.
- CPU: AVX-512 (F/BW/VL, BF16) o AVX2 + FMA.
- RAM: el servidor consumio 61 GiB con dos GPU y 57 GiB con una, en una maquina de 96 GB; 64 GB es muy justo y no se ha probado con imagenes.
- Disco: 62 GB.
- Driver: NVIDIA con soporte CUDA 13.1 (R580 o superior), Linux x86_64.
- Despliegue: exclusivamente mediante capy-flash v0.19.1 o superior (servidor con API compatible con OpenAI); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de tiempos medidos en la seccion de benchmarks; la torre de vision se codifica en streaming desde RAM paginada, por etapas, solo mientras se procesa una imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Vision-capy-flash | 95B totales / ~7B activos | no disponible | si (Pixtral) | Mistral 5 Ecosystem Open-Weight (MIT modificada) | Hugging Face, formato `.ninfer` |
| Feyd89/NemoChonk-Nano-95B-A7B-Preview-capy-flash (version solo texto) | 95B totales / ~7B activos | no disponible | no | misma | Hugging Face, 3,3 GB menos |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / ~7B activos | no disponible | si (Pixtral) | misma | Hugging Face, pesos originales |

No se dispone de datos de benchmarks que permitan comparar el rendimiento con modelos de otras familias.

## Limitaciones y advertencias

- Es una release preview: el autor advierte de que la salida no es reproducible bit a bit entre ejecuciones.
- No soporta salida estructurada (structured output).
- Las imagenes solo se aceptan en mensajes de usuario y se redimensionan a un maximo de 1.540 pixeles por lado.
- La precision en imagenes no ha sido medida por el autor; las pruebas son funcionales.
- El formato `.ninfer` es propietario de capy-flash; no hay conversion documentada a GGUF, safetensors ni otros formatos.
- Requiere hardware especifico: GPU `sm_120`, CUDA 13.1, driver R580+, CPU con AVX-512 o AVX2+FMA, y 62 GB de disco.
- Con 64 GB de RAM el despliegue es muy justo y no se ha probado con imagenes.
- La licencia es la Mistral 5 Ecosystem Open-Weight License, una MIT modificada con obligaciones de atribucion ("Attribution notice: 2026 - Mistral"); debe revisarse `LICENSE.md` antes de uso comercial.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada.
- Idiomas soportados: no disponibles.
- El fichero `draft_shortlist.txt` debe mantenerse junto al artefacto para el funcionamiento de la capa MTP.

## Enlaces

- Hugging Face: https://huggingface.co/Feyd89/NemoChonk-Nano-95B-A7B-Preview-Vision-capy-flash
- Version solo texto: https://huggingface.co/Feyd89/NemoChonk-Nano-95B-A7B-Preview-capy-flash
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio capy-flash: https://github.com/ValerioDolci/capy-flash
- Pull request de soporte de vision: https://github.com/ValerioDolci/capy-flash/pull/162
- Licencia: `LICENSE.md` en el repositorio de Hugging Face
