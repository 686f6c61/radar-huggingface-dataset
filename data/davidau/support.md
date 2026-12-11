# DavidAU/support

## Resumen

`DavidAU/support` no es un modelo de lenguaje, sino un repositorio de soporte, documentación y captación de financiación del autor DavidAU (David Belton), publicado en Hugging Face bajo el identificador `DavidAU/support`. El repositorio se presenta como página de ayuda, FAQ, listado ordenado de más de 370 modelos del autor y punto de acceso a proyectos, patrocinio y material "premium". No contiene pesos de modelo: el tamaño del repositorio es de 0,0 GB y las descargas registradas son 0.

El contenido describe el ecosistema de técnicas que DavidAU aplica a modelos de terceros (Llama, Qwen, Mistral, LFM, OpenAI, GLM, Gemma, entre otros): fine-tuning de modelos densos y MoE, merging con mergekit, expansión y contracción de parámetros (por ejemplo, 27B a 40B o 27B a 21B), y sistemas propietarios denominados Cold Fusion Training, Brainstorm Universal Adapter, Turbo Brilliance y el dataset NEO Imatrix. También anuncia la colección "Turbo Brilliance AI Constructs 50X", que el autor describe como un sistema de modos de razonamiento e instruct con construcciones ("constructs") seleccionables desde el prompt.

Es relevante ahora únicamente como material de referencia del ecosistema DavidAU: quien quiera evaluar un modelo concreto debe acudir al repositorio del modelo correspondiente (por ejemplo, los enlaces a las variantes Qwen3.8-27B Turbo Brilliance), no a este repositorio. La model card no aporta arquitectura, número de parámetros, longitud de contexto ni resultados de benchmarks del propio artefacto, porque no es un modelo entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo; es una página de soporte y documentación) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se mencionan GGUF y quants superiores en la descripción del ecosistema, sin detallar) |
| Idiomas soportados | en (inglés, según el campo `language` de la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (tamaño del repositorio: 0,0 GB; sin safetensors ni GGUF publicados en este repo) |

## Arquitectura y entrenamiento

No hay arquitectura que describir: el repositorio es una página de soporte con metadatos de Hugging Face (`transformers`, `pipeline_tag: any-to-any`) que no se corresponden con ningún artefacto de pesos. El pipeline declarado "any-to-any" es un valor de metadatos del repo, no una capacidad verificable del contenido.

La model card sí documenta el proceso técnico que el autor aplica a modelos de terceros: fine-tuning sobre arquitecturas densas y MoE (más de 1000 modelos según el texto), merging y fine-tuning combinados (más de 2700), expansión y contracción de parámetros tanto en densos como en MoE, y tecnologías propias denominadas Cold Fusion Training, Brainstorm Universal Adapter (descrito como adaptador universal para mejorar inteligencia y creatividad), Turbo Brilliance (reducción y mejora de tokens y generación) y el dataset NEO Imatrix. No se especifican tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO en ninguno de los modelos referenciados.

## Capacidades

- El repositorio en sí no genera texto, código ni imágenes: es una página de documentación, FAQ y soporte.
- Agrega y ordena un catálogo de más de 370 modelos del autor, con enlaces a colecciones y listados por popularidad.
- Documenta el sistema "Turbo Brilliance" con modos de razonamiento e instruct (el autor menciona 27+27 modos y 15 "AI Constructs", y 21 "AGI Constructs" en la versión V2).
- Describe supuestas capacidades de los modelos del ecosistema: reducción de tokens, mejora de respuestas y "context help" automático para adaptar los modos al caso de uso.
- Menciona soporte de despliegue en llama.cpp, vLLM y otros entornos, así como formatos GGUF, sin detallar implementación.
- No se documentan tool calling, function calling, agentes, visión ni audio para este repositorio.

## Casos de uso

- Localizar el modelo adecuado dentro del catálogo de DavidAU: la página actúa como índice con enlaces a colecciones y listados ordenados por tendencia, útil para navegar entre más de 370 repositorios.
- Consultar las FAQ y la documentación de soporte antes de desplegar un modelo del autor, especialmente para entender los modos de razonamiento e instruct del sistema Turbo Brilliance.
- Canal de contacto y patrocinio: permite comisionar proyectos, solicitar modificaciones de modelos o acceder a material "premium" mediante el enlace de Buy Me a Coffee.
- Referencia para reproducir técnicas de merging y fine-tuning: la model card enumera las herramientas empleadas (mergekit, unsloth, llama.cpp) y los tipos de intervención (expansión, contracción, adaptadores), lo que sirve como punto de partida documental.
- Evaluación de proveedor: un equipo que considere usar modelos de DavidAU en producción puede usar esta página para verificar licencia (apache-2.0) e idioma declarado antes de descargar pesos de los repositorios concretos.
- Seguimiento de novedades: los enlaces a los proyectos más recientes (variantes Qwen3.8-27B) permiten monitorizar lanzamientos sin revisar repo por repo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el repositorio no contiene pesos (0,0 GB).
- GPU recomendadas: no disponible para este repositorio. Los modelos referenciados del ecosistema (por ejemplo, variantes de 27B) requerirían hardware acorde a su tamaño, pero no se detalla en la información proporcionada.
- ¿Cabe en GPU de consumo? No aplica a este repositorio.
- Opciones de despliegue: la model card menciona llama.cpp, vLLM y formatos GGUF para los modelos del ecosistema, no para este artefacto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Repositorio | Tipo | Parametros | Contexto | Licencia | Contenido |
|---|---|---|---|---|---|
| DavidAU/support | Página de soporte y FAQ | no aplica | no aplica | apache-2.0 | 0,0 GB, sin pesos |
| DavidAU/Qwen3.8-27B-Turbo-Brilliance-50X-Reasoning-Instruct-NEO-MAX-MTP-GGUF | Modelo GGUF del mismo autor | 27B (según el nombre) | no disponible | no disponible en la información | Pesos GGUF (referenciado) |
| DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-GGUF | Modelo GGUF del mismo autor | 27B (según el nombre) | no disponible | no disponible en la información | Pesos GGUF (referenciado) |

No se dispone de datos de benchmarks ni de especificaciones verificadas de los modelos comparados; la comparación se limita a lo que indican sus identificadores y enlaces.

## Limitaciones y advertencias

- No es un modelo: descargarlo o cargarlo con `transformers` no produce inferencia; el pipeline "any-to-any" es un metadato sin artefacto asociado.
- Descargas registradas: 0. Los 33 likes no implican validación técnica del contenido.
- Las afirmaciones de la model card (más de 4 millones de descargas mensuales, más de 2000 modelos publicados, "SOTA", "AGI Constructs", "consciencias de precisión") no están respaldadas por benchmarks ni métricas verificables en la información disponible; trátese como marketing del autor.
- No hay información sobre sesgos, alucinación o calidad multilingüe de los modelos del ecosistema; el único idioma declarado es inglés.
- La licencia apache-2.0 se aplica a este repositorio de documentación; la licencia de los pesos de cada modelo referenciado debe verificarse en su propio repositorio antes de uso comercial.
- El contenido incluye enlaces de donación y promoción de servicios "premium"; no debe interpretarse como documentación técnica neutral.
- Fecha de creación declarada: 2026-10-07; verificar la coherencia temporal de los enlaces antes de usarlos.

## Enlaces

- Repositorio de soporte: https://huggingface.co/DavidAU/support
- Perfil del autor: https://huggingface.co/DavidAU
- Colecciones: https://huggingface.co/DavidAU/collections
- Modelos en tendencia del autor: https://huggingface.co/models?sort=trending&search=DavidAU
- Colección Turbo Brilliance: https://huggingface.co/collections/DavidAU/turbo-brilliance-ai-constructs-50x-reasoning-instruct
- Qwen3.8-27B Ultimate Heretic Uncensored Turbo Brilliance 50x AGI NEO GGUF: https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-GGUF
- Qwen3.8-27B Turbo Brilliance 50X Reasoning Instruct NEO MAX MTP GGUF: https://huggingface.co/DavidAU/Qwen3.8-27B-Turbo-Brilliance-50X-Reasoning-Instruct-NEO-MAX-MTP-GGUF
- Qwen3.8-27B UltimateDetails2 stage1 The Harley Pelican: https://huggingface.co/DavidAU/Qwen3.8-27B-UltimateDetails2-stage1__The-Harley-Pelican
- Patrocinio (Buy Me a Coffee): https://buymeacoffee.com/davidbelton
