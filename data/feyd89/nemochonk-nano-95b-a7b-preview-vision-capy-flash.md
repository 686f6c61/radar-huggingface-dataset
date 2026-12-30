# Feyd89/NemoChonk-Nano-95B-A7B-Preview-Vision-capy-flash

## Resumen
NemoChonk-Nano-95B-A7B-Preview-Vision-capy-flash es un artefacto listo para servir que combina el modelo de texto Mistral 5 Nano - NemoChonk 95B (Preview) de Mistral, en su cuantizacion MXFP4/MXFP8 del repositorio de Feyd89, con la torre de vision Pixtral de la version completa del modelo. El resultado es un modelo multimodal imagen-texto a texto, empaquetado en el formato nativo `.ninfer` para el runtime capy-flash (v0.19.1 o superior), que permite inferencia local de un MoE de 95B parametros en uno o dos GPU de 16 GB.

El autor es Feyd89 y el modelo base es `mistralai/NemoChonk-Nano-95B-A7B-Preview`. El principal valor pr&aacute;ctico es que reduce los requisitos de hardware de un modelo de 95B parametros a un entorno de consumo: uno o dos GPU sm_120 (probado en RTX 5070 Ti) con 16 GB de VRAM cada uno y 48-64 GB de RAM del sistema. La licencia es la Mistral 5 Ecosystem Open-Weight License, una variante modificada de MIT que exige atribucion.

Con 222 descargas y publicado en diciembre de 2026, el artefacto es una alternativa especializada para despliegue local, con soporte experimental de imagenes (solo en mensajes de usuario y redimensionadas a 1.540 px maximo por lado), y no sustituye al modelo base oficial para propsitos de evaluacion o produccion a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mistral 5 Nano, con torre de vision Pixtral) + capa MTP para decodificacion especulativa |
| Parametros totales | 95.000 M (aproximado, nombre del modelo) |
| Parametros activos | 7.000 M (aproximado, sufijo A7B) |
| Longitud de contexto | no disponible (heredada del modelo base; el artefacto soporta al menos 9.800 tokens con 6 imagenes) |
| Tipos de cuantizacion | MXFP4 en expertos, MXFP8 en proyecciones densas, BF16/FP32 en el resto; torre de vision en BF16 sin cuantizar; activaciones en A16 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (MIT modificada, requiere atribucion) |
| Formato de pesos | `.ninfer` (dos archivos: `nemochonk_nano_95b_a7b_mxfp4_a16_vision.ninfer` y `.part-0001`), tamano total 61.988.024.064 bytes (~62 GB) |
| Tamano del repo | 62,0 GB |
| Descargas / likes | 222 / 0 |
| Fecha de creacion | 2026-12-22 |

## Arquitectura y entrenamiento
El modelo base Mistral 5 Nano - NemoChonk 95B (Preview) es un transformer con arquitectura Mixture of Experts: 95B parametros totales y aproximadamente 7B activos por token. Incorpora una capa de Multi-Token Prediction (MTP) para decodificacion especulativa sobre una lista corta de tokens (`draft_shortlist.txt`). El artefacto mantiene exactamente los bytes del artefacto de texto original: expertos cuantizados a MXFP4, proyecciones densas a MXFP8 y el resto en BF16/FP32, con activaciones A16.

La innovacion de este artefacto concreto es la incorporacion de la torre de vision Pixtral y su proyector, tomados en BF16 del release oficial (3,3 GB, sin cuantizar). La torre se carga en RAM paginada y se transmite a la GPU por etapas solo durante la codificacion de imagenes, de modo que la VRAM queda libre para los expertos. El resto de los detalles de entrenamiento (dataset, tokens, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades
- Generacion de texto y razonamiento en modo conversacional (soporta "reasoning effort" configurable).
- Comprension de imagenes (image-text-to-text) por la torre Pixtral: lectura de texto en imagenes, interpretacion de graficos y diagramas, entrada multi-imagen (probado con 3 imagenes en un mensaje y 6 capturas en un contexto de ~9.800 tokens).
- Conversaciones multi-turno con contexto largo y cache de contexto.
- Decodificacion especulativa con capa MTP y lista corta de drafts (hasta la capa MTP).
- Salida estructurada (structured output) disponible desde capy-flash v0.20.0.
- API compatible con OpenAI (`/v1/chat/completions`) para texto e imagenes via `image_url`.
- Idiomas: no disponibles.

## Casos de uso
- Atencion al cliente con imagenes: el modelo gestiona conversaciones multi-turno con capturas de pantalla o fotos de producto, respondiendo con texto; la torre Pixtral permite leer texto de las imagenes y el contexto soporta miles de tokens.
- Analisis de capturas y graficos en local: lectura de valores de graficos de barras y tablas numericas (probado con 2400x1300 y cuatro valores de barras) en entornos sin subir datos a la nube, gracias al despliegue local en GPU consumer.
- Asistente de documentacion visual: extraer codigo o valores de capturas en un flujo de conversacion largo (probado con un contexto de ~9.800 tokens y 6 capturas), util para revision de tickets o incidencias con screenshots.
- Procesamiento documental de bajo volumen: redimensionar y procesar imagenes de hasta 1.540 px por lado, con latencia de 0,8 a 6,1 s por peticion segun el numero de imagenes y el hardware, adecuado para pipelines internos.
- Prototipado de agentes multimodales en un solo equipo: la API OpenAI-compatible permite conectar herramientas (tool calling, en la medida en que lo herede del base) y ejecutar agentes multi-paso con contexto largo sin infraestructura cloud.
- Evaluacion e investigacion de MoE de 95B cuantizado: comparar calidad y velocidad de MXFP4/MXFP8 en GPU sm_120 frente a precision completa, con la posibilidad de reproducir el artefacto mediante `tools/capy_flash/add_vision.py`.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que las pruebas son "funcionales, no un benchmark" y que no ha medido la precision del modelo en imagenes. Se ha medido la latencia de extremo a extremo en una RTX 5070 Ti 16 GB (Ryzen 9 9900X, 96 GB DDR5-5600, temperature 0, effort low):

| Peticion | Dos GPU | Una GPU |
|---|---|---|
| Una imagen 900x300, una linea de texto | 0,8-1,1 s | 1,5-1,7 s |
| Un grafico 1000x800 | 1,4 s | 2,2 s |
| Una imagen 2400x1300 | 1,7 s | 2,8 s |
| Tres imagenes en un mensaje | 2,0 s | 3,8 s |
| Seis capturas y 9.800 tokens | 3,8 s | 6,1 s |

El decode de texto es aproximadamente un 1 % mas lento con `--vision` que sin ella. Con dos GPU y 44 GiB libres de RAM el decode es un ~10 % mas lento que con 96 GB.

## Requisitos de hardware
- VRAM: dos GPU de 16 GB (RTX 5070 Ti probada) o una GPU de 16 GB. Para una GPU se necesitan 55 GiB de RAM libres (64 GB totales); para dos GPU, 48 GB de RAM son suficientes con capy-flash v0.22.1 o superior.
- GPU compatibles: NVIDIA con arquitectura `sm_120` (RTX 5070 Ti probada), driver CUDA 13.1 (R580 o superior). No requiere peer-to-peer entre GPU.
- No cabe en GPU consumer de generaciones anteriores por la exigencia `sm_120`; si cabria en una RTX 5070 Ti o superior de esa arquitectura.
- CPU: AVX-512 (F/BW/VL, BF16) o AVX2 + FMA.
- Disco: 62 GB libres (69 GB libres para reconstruir el artefacto).
- Despliegue: exclusivamente capy-flash v0.19.1 o superior (runtime `ninfer`); no se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: tiempos por peticion entre 0,8 y 6,1 s segun el caso y el hardware (ver tabla de benchmarks); el autor no proporciona tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Vision-capy-flash (este) | 95B totales / 7B activos (aprox.) | no disponible | Mistral 5 Ecosystem Open-Weight | HF, formato `.ninfer` (runtime capy-flash) |
| Feyd89/NemoChonk-Nano-95B-A7B-Preview-capy-flash | 95B totales / 7B activos (aprox.) | no disponible | Mistral 5 Ecosystem Open-Weight | HF, `.ninfer`, 3,3 GB menor que la version con vision |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / 7B activos (aprox.) | no disponible | mistral-5-ecosystem-open-weight-license | HF, pesos originales |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (Pixtral) | 95B totales / 7B activos (aprox.) | no disponible | mistral-5-ecosystem-open-weight-license | HF, formato de release oficial |

No se dispone de datos de otros modelos comparables de cuantizacion para este mismo base en la informacion proporcionada.

## Limitaciones y advertencias
- Las imagenes solo se aceptan en mensajes de usuario y se redimensionan a 1.540 px maximo por lado.
- La salida no es reproducible bit a bit entre ejecuciones.
- Version preview: no apta para produccion critica sin validacion previa.
- La salida estructurada solo esta disponible desde capy-flash v0.20.0.
- Depende de hardware con arquitectura `sm_120` y CUDA 13.1; no funciona en GPU anteriores (Ampere, Ada, Hopper).
- El runtime capy-flash es el unico soportado; no hay integracion documentada con vLLM, llama.cpp, Ollama ni TGI.
- Licencia Mistral 5 Ecosystem Open-Weight (MIT modificada) con obligacion de atribucion ("Attribution notice: 2026 - Mistral") y obligaciones adicionales del fichero `LICENSE.md`; revisar antes de uso comercial.
- No se ha medido la precision del modelo en imagenes; las pruebas del autor son funcionales.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; el modelo base puede no cubrir castellano u otros idiomas especificos.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Feyd89/NemoChonk-Nano-95B-A7B-Preview-Vision-capy-flash
- Modelo base oficial: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Artefacto de texto (sin vision): https://huggingface.co/Feyd89/NemoChonk-Nano-95B-A7B-Preview-capy-flash
- Licencia: https://huggingface.co/Feyd89/NemoChonk-Nano-95B-A7B-Preview-Vision-capy-flash/blob/main/LICENSE.md
- Runtime capy-flash: https://github.com/ValerioDolci/capy-flash
- Pull request de soporte de imagenes: https://github.com/ValerioDolci/capy-flash/pull/162
