# FlagRelease/Magi-2-BF16-kunlunxin-FlagOS

## Resumen

MAGI-2 es un modelo fundacional de generación conjunta de audio y vídeo a partir de texto, desarrollado por Sand.ai (三呆科技) y publicado el 29 de diciembre de 2026. Genera vídeo y audio sincronizados; permite fijar el primer fotograma y aceptar imágenes, vídeos y audio como referencias. Su arquitectura es de tipo mezcla de expertos (MoE), con 482.259.460.480 parámetros totales y unos 27.000 millones activados por token.

Esta ficha corresponde a la distribución **FlagRelease/Magi-2-BF16-kunlunxin-FlagOS**, una adaptación multichip del modelo original impulsada por la comunidad FlagOS (ZhongZhi/众智), que porta los pesos BF16 a aceleradores de siete fabricantes (T-Head, NVIDIA, MetaX, Hygon, Huawei Ascend, Moore Threads y Kunlunxin). La variante de Kunlunxin se ejecuta sobre 16 tarjetas P800 y se distribuye con imagen Docker e instrucciones de despliegue listas para usar.

La relevancia radica en que demuestra la portabilidad de un modelo multimodal de gran escala entre pilas de software propietarias manteniendo el rendimiento: en el subconjunto de 30 entradas de VBench++, la versión FlagOS obtiene 87,96 frente a 87,77 de la versión nativa para NVIDIA. Además, en dos nodos con 16 H100, la versión optimizada por FlagOS reduce un 21,5% el tiempo mediano (P50) de generación de un vídeo de 10 segundos en 720p con audio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de difusión para generación conjunta de audio y vídeo |
| Parámetros totales | 482.259.460.480 (~482 B) |
| Parámetros activos | ~27 B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 (pesos publicados en BF16; no se documentan otras cuantizaciones) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repositorio de 965,1 GB) |

## Arquitectura y entrenamiento

MAGI-2 emplea una arquitectura de mezcla de expertos (MoE) con 482.259 millones de parámetros totales y aproximadamente 27.000 millones activados por token. Según la model card, el modelo genera vídeo y audio de forma conjunta: tras 16 pasos de eliminación de ruido (denoising) produce vídeo en 540p o 720p junto con audio estéreo a 44,1 kHz. No se detalla en la información disponible el diseño interno de los bloques de atención, el esquema de difusión exacto ni la composición del conjunto de entrenamiento.

Tampoco se documentan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card sí indica que el modelo puede condicionarse con el primer fotograma, así como con imágenes, vídeos y audio como entradas de referencia. Como innovación de despliegue, la versión FlagOS sustituye los operadores y la pila de comunicación por FlagGems y FlagCX para ejecutar los mismos pesos BF16 sobre aceleradores de distintos fabricantes.

## Capacidades

- Generación conjunta de vídeo y audio a partir de indicaciones de texto (tarea text-to-audio-video).
- Salida de vídeo en resoluciones 540p y 720p con audio estéreo a 44,1 kHz tras 16 pasos de denoising.
- Condicionamiento por primer fotograma: el usuario puede fijar la imagen inicial del vídeo.
- Entradas de referencia multimodales: imágenes, vídeos y audio.
- Soporte multilingüe de indicaciones en chino e inglés.
- Generación de vídeos de al menos 10 segundos (dato del benchmark con 16 H100: 10 s en 720p con audio).
- Ejecución mediante servidor HTTP local con API de generación (`/generate`, tarea `t2av`).
- Portabilidad multichip: misma pila de pesos BF16 sobre aceleradores de siete fabricantes.
- No se documentan en la información disponible capacidades de razonamiento, código, tool calling ni agentes; el modelo es de generación multimedia.

## Casos de uso

- **Publicidad y piezas promocionales de formato corto**: generar clips de 10 segundos en 720p con audio sincronizado a partir de un texto de producto, fijando el primer fotograma con una imagen de marca para mantener coherencia visual.
- **Prototipado rápido de vídeo con audio**: en estudios de animación o previsualización, producir borradores con audio estéreo 44,1 kHz a partir de guiones, ajustando el primer fotograma para fijar la puesta en escena antes de la producción final.
- **Generación de contenido para redes sociales**: crear vídeos verticales u horizontales con indicaciones en chino o inglés, aprovechando las entradas de referencia de imagen y audio para reutilizar material existente.
- **Doblaje y reemplazo de pista sonora en vídeo de referencia**: alimentar un vídeo y un audio de referencia para producir una nueva versión con audio sincronizado, útil en localización de contenidos.
- **Creación de fondos animados con sonido para escenarios virtuales**: generar clips de entorno con audio ambiental integrado para simulaciones, juegos o experiencias interactivas donde el sonido ambiente debe coincidir con la escena.
- **Despliegue soberano sobre aceleradores no NVIDIA**: en organizaciones con infraestructura Kunlunxin (16 P800) u otros aceleradores cubiertos por FlagOS, ejecutar el mismo modelo que la versión de referencia usando la imagen Docker y los scripts de arranque distribuido proporcionados.
- **Evaluación comparativa de pilas de software de IA**: emplear el par de versiones (NVIDIA original y Kunlunxin-FlagOS) para medir el coste de portabilidad, usando VBench++ como criterio de calidad.

## Benchmarks y rendimiento

| Métrica | MAGI-2-Nvidia-Origin | MAGI-2-Kunlunxin-FlagOS |
|---|---|---|
| VBench++ (subconjunto de 30 entradas) | 87,77 | 87,96 |

No se han publicado en la información disponible otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros). El dato de rendimiento de despliegue indicado en la model card es una reducción del 21,5% en el tiempo mediano (P50) de generación de un vídeo de 10 s en 720p con audio en dos nodos con 16 NVIDIA H100 usando la versión optimizada por FlagOS.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explícita. Orientativamente, con pesos BF16 y ~482 B de parámetros totales el repositorio ocupa 965,1 GB, lo que exige agregación de memoria entre múltiples aceleradores; no cabe en una única GPU convencional.
- **GPU recomendadas**: 16 tarjetas Kunlunxin P800 en dos nodos para la variante FlagOS documentada (con variables BKCL y RDMA); en la comparación de rendimiento se emplean dos nodos con 16 NVIDIA H100.
- **Cabe en consumer GPU**: no. El tamaño del modelo y del repositorio (965,1 GB) descartan ejecución en tarjetas de consumo (RTX 4090, etc.) con los datos disponibles.
- **Opciones de despliegue**: imagen Docker de FlagOS (`harbor.baai.ac.cn/flagrelease-public/magi2-kunlunxin001-...`), despliegue distribuido de dos nodos con `magi2-p800 serve 0` y `serve 1`, variables `USE_FLAGGEMS=1`, `LIGHTX2V_FL_GLOBAL_GEMS=1`, `MAGI2_OFFLOAD_EXPERTS=0`; descarga de pesos vía ModelScope. No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo (la imagen incluye SGLang 0.5.18 y sglangfl 0.1.0 en su etiqueta).
- **Latencia y throughput**: no disponible en términos absolutos; la model card solo reporta una mejora relativa del 21,5% en P50 en la configuración de 16 H100.
- **Sistema operativo y entorno validado**: Ubuntu 22.04.4 LTS, Docker 24.0.7, driver y SDK 5.19.0.0, Python 3.10, PyTorch 2.9, XRT 1.0.2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2 (Kunlunxin-FlagOS) | ~482 B totales, ~27 B activos | No disponible | VBench++ 87,96 (subconjunto de 30) | Apache 2.0 | Pesos BF16 en Hugging Face y ModelScope, imagen Docker Kunlunxin |
| MAGI-2 original (Sand.ai, referencia NVIDIA) | ~482 B totales, ~27 B activos | No disponible | VBench++ 87,77 (subconjunto de 30) | Apache 2.0 | Pesos y código de inferencia publicados por Sand.ai |
| Alternativas de generación de vídeo con audio | No disponible | No disponible | No disponible | No disponible | No disponible |

En la información disponible no se identifican otros modelos comparables de generación conjunta de audio y vídeo de escala similar con datos utilizables; la única comparativa documentada es la del propio MAGI-2 en sus dos variantes (NVIDIA nativa y Kunlunxin-FlagOS).

## Limitaciones y advertencias

- **Sesgos**: no se documentan análisis de sesgos en la información disponible; al ser entrenado con datos en chino e inglés, puede reflejar sesgos presentes en esos corpúsculos.
- **Riesgo de alucinación y artefactos**: no se documenta evaluación de fidelidad temporal o de sincronización audio-vídeo fuera del subconjunto de 30 entradas de VBench++; conviene validar la salida antes de uso en producción.
- **Cobertura de idiomas**: solo se declaran chino e inglés; las indicaciones en castellano u otros idiomas no están garantizadas.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial y redistribución, siempre que se conserven los avisos de licencia y atribución; debe verificarse la licencia de los pesos originales de Sand.ai.
- **Requisitos de infraestructura**: el despliegue exige 16 aceleradores P800 (u otra configuración multichip compatible con FlagOS) y 965,1 GB de almacenamiento; no es viable en un único equipo ni en GPU de consumo.
- **Dependencias específicas de chip**: la imagen y los parámetros (BKCL, RDMA NICs, `--device=/dev/xpuN`) están fijados a Kunlunxin; otros aceleradores requieren su propia imagen FlagOS.
- **Madurez**: la variante se publicó pocos días antes de esta ficha (creada el 29 de diciembre de 2026) y registra un número muy bajo de descargas; debe considerarse en fase temprana para producción.
- **Datos incompletos**: no se publican número de parámetros de contexto, composición del dataset, ni benchmarks más allá de VBench++, por lo que no puede evaluarse plenamente la calidad frente a otros sistemas.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/Magi-2-BF16-kunlunxin-FlagOS
- Descarga de pesos vía ModelScope: `modelscope download --model FlagRelease/MAGI-2-BF16-kunlunxin-FlagOS`
- Imagen Docker FlagOS: `harbor.baai.ac.cn/flagrelease-public/magi2-kunlunxin001-gems0.0.0-tree0.7.1-cx0.0.0-pluginnone-vllmnone-sglang0.5.18-sglangfl0.1.0-cp310-pt29-xrt102-x64-515.58:202612301338`
- Proyecto FlagOS: repositorio de la pila FlagScale/FlagGems/FlagCX (no se proporciona URL en la información disponible)
- AnythingLLM (integración documentada): https://anythingllm.com/
- Repositorio del modelo original MAGI-2 de Sand.ai: no disponible en la información proporcionada; paper y blog oficiales no disponibles.
