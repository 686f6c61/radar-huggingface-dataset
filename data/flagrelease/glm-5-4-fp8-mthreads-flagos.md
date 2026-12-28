# FlagRelease/GLM-5.4-FP8-mthreads-FlagOS

## Resumen

FlagRelease/GLM-5.4-FP8-mthreads-FlagOS es la adaptación oficial de FlagOS (comunidad de Zhongzhi) del modelo GLM-5.4 de Zhipu AI, empaquetada para su despliegue en GPUs Moore Threads (MTT S5000) con pesos cuantizados en MXFP8 (group-32). Se trata de la edición que la comunidad FlagOS publica junto a las variantes de Hygon y Huawei Ascend, con el objetivo de facilitar el despliegue privado y la inferencia a gran escala sobre hardware no-NVIDIA.

GLM-5.4 es el modelo insignia de Zhipu AI y el primero en adoptar la arquitectura Loop Transformer recurrente: aplica dos rondas de cómputo recurrente sobre las 28 capas centrales de la red para incrementar la profundidad computacional efectiva sin aumentar el número de parámetros. Con 753.985.860.610 parámetros totales (~754B), Zhipu afirma que alcanza la capacidad de inteligencia de un modelo de 2-3T de escala.

Su relevancia inmediata es de doble naturaleza: por un lado, es el primer GLM con arquitectura Loop Transformer y capacidades ampliadas de codificación visual (generación de código que llama a herramientas especializadas para vídeo, desarrollo de juegos, modelado 3D y diseño mecánico); por otro, esta ficha documenta la disponibilidad de un contenedor reproducible de FlagOS-Mthreads para su despliegue en dos nodos con 16 aceleradores MTT S5000 de 80 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop Transformer (transformer recurrente, dos rondas de cómputo sobre las 28 capas centrales) |
| Parametros totales | 753.985.860.610 (~754B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 (group-32), checkpoint formal distribuido por el proveedor autorizado |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards indexados con index.json); repositorio de 780.3 GB |
| Tipo de tensor | glm_loop |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

GLM-5.4 utiliza la arquitectura Loop Transformer, una innovación de Zhipu AI que aplica dos rondas de computación recurrente sobre las 28 capas intermedias de la red. Este diseño permite incrementar la profundidad computacional efectiva sin incrementar el recuento de parámetros, lo que según la documentación de Zhipu permite que un modelo de 754B alcance el nivel de inteligencia asociado a modelos de 2-3T. El tensor de tipo `glm_loop` refleja esta arquitectura recurrente en el formato del checkpoint.

Los detalles sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF/DPO/RL) y métodos de entrenamiento específicos no están disponibles en la información proporcionada. El checkpoint publicado por FlagRelease corresponde a la versión formal MXFP8 group-32 de Zhipu y no es intercambiable con checkpoints preview ni con conversiones W8A8 previas, algo que el lanzador verifica explícitamente comprobando configuración e índice.

## Capacidades

- Generación de texto y razonamiento general en chino e inglés.
- Generación de código con "generalized coding": escribe código y llama a herramientas especializadas para completar tareas de mayor complejidad.
- Capacidades visuales y de programación visual: diseño de vídeo, desarrollo de juegos, modelado 3D y diseño mecánico, según la documentación del autor.
- Tareas de horizonte largo (long-horizon) y recreación visual, con resultados destacados en un benchmark propio de 200 casos reales de codificación.
- Soporte de tool calling / function calling para invocar herramientas especializadas.
- Capacidades multilingües limitadas a chino (zh) e inglés (en) según los metadatos de la model card.
- Despliegue en modo servidor HTTP compatible con la API OpenAI (`/v1/chat/completions`) y con clientes como AnythingLLM.

## Casos de uso

- **Despliegue privado en infraestructura doméstica china**: la edición FlagOS-Mthreads está pensada para empresas que operan sobre GPUs Moore Threads y necesitan instalar el modelo en su propia red. El contenedor incluye scripts de inferencia con parámetros preconfigurados de hardware y software que permiten arrancar en minutos en dos nodos con 16 MTT S5000.
- **Inferencia a gran escala en Token Factory**: la adaptación oficial se integró en el servicio Token Factory sobre supernodos Ascend 910C de Qingmao Intelligence, lo que valida el modelo para operación comercial de gran volumen con cuantización MXFP8.
- **Generación de código asistida para pipelines de desarrollo**: el modelo llama a herramientas especializadas durante el razonamiento, lo que permite integrarlo en flujos de generación de código con dependencias, ejecución de scripts y verificación de artefactos.
- **Programación visual (recreación de UI y escenas)**: el modelo puede recrear interfaces y escenas visuales a partir de descripciones, útil para prototipado de productos y pruebas de diseño automatizadas.
- **Creación de vídeo y desarrollo de juegos como tarea de horizonte largo**: la documentación reporta resultados destacados en tareas de horizonte largo, aplicables a generación de assets o lógica de juego encadenada.
- **Modelado 3D y diseño mecánico asistido**: el modelo escribe el código de las herramientas CAD o de scripting necesarias para producir geometrías o planos paramétricos.
- **Asistente técnico bilingüe chino-inglés**: al estar entrenado en ambos idiomas y soportar API compatible con OpenAI, encaja en asistentes empresariales de atención técnica en mercados asiáticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona únicamente un benchmark propio de 200 casos de codificación en escenarios reales (programación visual, recreación visual y tareas de horizonte largo) sin cifras concretas.

## Requisitos de hardware

- **Configuración oficial del contenedor**: 2 servidores × 8 MTT S5000 de 80 GB (16 aceleradores en total), con RDMA operativo entre nodos y directorio compartido escribible.
- **VRAM estimada**: el repositorio de pesos ocupa 780.3 GB en MXFP8; la inferencia requiere repartir el modelo entre los 16 aceleradores (unos 49 GB de pesos por dispositivo, más overhead de activaciones y KV cache sobre los 80 GB disponibles).
- **Sistema operativo y software**: Ubuntu 22.04.5 LTS, Docker 24.0.9 con runtime Mthreads, driver MUSA 5.2.0-server, MUSA 4.3.8 y torch_musa 2.9.0.post1 dentro del contenedor.
- **Cabe en GPU de consumo**: no. El tamaño del checkpoint y la configuración multi-nodo descartan GPU de consumo (RTX 4090, etc.).
- **Opciones de despliegue**: imagen públicamente referenciada `harbor.baai.ac.cn/flagrelease-public/flagrelease-mthreads-release-model_glm-5.4-fp8-non-pd-tree...`; pesos descargables mediante `modelscope download --model FlagRelease/GLM-5.4-FP8-mthreads-FlagOS`; servidor HTTP en los puertos 18454 (API) y 31424 (inicialización distribuida); integración documentada con AnythingLLM. No se documentan vLLM, TGI, llama.cpp ni Ollama.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4 (FlagRelease, esta ficha) | ~754B | no disponible | Loop Transformer | Apache 2.0 | Checkpoint MXFP8, despliegue vía contenedor FlagOS-Mthreads |
| GLM-5.4 nativo (Zhipu AI) | ~754B | no disponible | Loop Transformer | Apache 2.0 | Distribución oficial por proveedor autorizado |
| Edición FlagOS Ascend Token Factory (GLM-5.4) | ~754B | no disponible | Loop Transformer | Apache 2.0 | Contenedor para Ascend 910C (supernodos) |
| Edición FlagOS Hygon (GLM-5.4) | ~754B | no disponible | Loop Transformer | Apache 2.0 | Contenedor para Hygon |

Las tres últimas son ediciones del mismo modelo sobre distintas plataformas de cómputo; no se dispone de datos de modelos competidores de escala comparable (2-3T o ~750B) ni de sus benchmarks en la información disponible.

## Limitaciones y advertencias

- **Hardware altamente específico**: esta edición solo está validada para MTT S5000 de 80 GB en configuración de 2×8 nodos con RDMA; desplegarla en otro hardware no está soportado por el contenedor publicado.
- **Checkpoint no intercambiable**: el lanzador verifica el checkpoint formal MXFP8 group-32; checkpoints preview o conversiones W8A8 no son compatibles y fallarán al arrancar.
- **Idiomas**: solo chino e inglés según la model card; no hay soporte declarado para castellano.
- **Contexto**: la longitud de contexto no está documentada en la información disponible, lo que impide planificar cargas de trabajo de contexto largo.
- **Riesgo de alucinación**: no hay datos publicados de evaluaciones de fiabilidad, alucinación o benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que el rendimiento debe validarse internamente antes de producción.
- **Licencia Apache 2.0**: permite uso comercial, pero conviene revisar los términos del checkpoint formal distribuido por el proveedor autorizado, que es el único que el lanzador acepta.
- **Red insegura por defecto**: la documentación advierte de usar el servicio solo en una red de confianza o detrás de una puerta de enlace autenticada; el servidor expone la API sin autenticación de serie.
- **Tamaño del repositorio**: 780.3 GB; requiere planificación de almacenamiento y, probablemente, descarga por shards.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/GLM-5.4-FP8-mthreads-FlagOS
- Imagen de contenedor FlagOS-Mthreads (referencia en la model card): `harbor.baai.ac.cn/flagrelease-public/flagrelease-mthreads-release-model_glm-5.4-fp8-non-pd-tree_0.8.0.mthreads-gems_0.0.0.g9893806-cx_0.14.0-python_3.10.12-torch_musa-2.9.0.post1-pcp_musa4.3.8-gpu_mthreads001-arc_amd64-driver_5.2.0-server:202612240828`
- AnythingLLM: https://anythingllm.com/
- No se han publicado papers, blogs técnicos, repositorios ni demos adicionales en la información disponible.
