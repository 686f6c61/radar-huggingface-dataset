# kingjones777/Qwen3.5-9B-Post-Reasoning-SuperRoc-GGUF

## Resumen

Qwen3.5-9B-Post-Reasoning-SuperRoc-GGUF es una cuantizacion en formato GGUF, con precision ROCm-FP4, del modelo richmondsin/Qwen3.5-9B-Post-Reasoning, publicada por el usuario kingjones777. El objetivo declarado es ofrecer una variante optimizada para Super Roc, un motor de inferencia local orientado al chip Strix Halo (Ryzen AI Max+ 395, arquitectura gfx1151), de modo que el modelo pueda ejecutarse con velocidades de procesamiento de prompt y generacion aprovechando la memoria unificada de 128 GB de esa plataforma.

El paquete incluye dos ficheros: el GGUF principal de pesos (`Q4_0-ROCmFP4-FAST-imatrix`, 5,36 GB) y un proyector multimodal (`mmproj` en BF16, 0,92 GB), lo que confirma que el pipeline es image-text-to-text, es decir, el modelo base admite entrada de imagen ademas de texto. El modelo procede de la familia Qwen3.5 con 9B de parametros segun la nomenclatura del autor, aunque el recuento de parametros no esta verificado en la ficha de Hugging Face.

Su relevancia radica en que documenta metricas de rendimiento especificas por hardware (1878,1 tok/s de prompt a 1K, 40,61 tok/s de generacion a 1K, 114,29 tok/s a 8K) y una perplejidad medida de 8,30 frente a 8,20 del Q4_K_M estandar, lo que permite evaluar el compromiso entre compresion y calidad en un despliegue local sin GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Qwen3.5; no se detalla en la informacion) |
| Parametros totales | 9B segun nomenclatura del modelo; recuento sin verificar |
| Parametros activos | no disponible |
| Longitud de contexto | 131072 tokens (contexto cargado en la medicion del autor) |
| Tipos de cuantizacion | Q4_0 con formato ROCm-FP4 (imatrix); proyector mmproj en BF16 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / ggml) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base: no se especifica si es un transformer denso, un MoE o una arquitectura hibrida, ni el numero de capas, dimensiones de atencion o mecanismo de atencion. El modelo base es richmondsin/Qwen3.5-9B-Post-Reasoning, una variante de la familia Qwen3.5 con 9B de parametros que, por su nombre, incorpora un ajuste posterior orientado a razonamiento ("Post-Reasoning"). Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta publicacion concreta es la cuantizacion: se emplea un formato ROCm-FP4 (derivado del trabajo del proyecto ROCmFPX) con cuantizacion Q4_0 e imatrix, orientado a acelerar la inferencia en GPUs AMD mediante kernels especificos. El autor reporta una perplejidad de 8,30 en un documento tecnico en ingles de 11K tokens con contexto de 4096, frente a 8,20 del Q4_K_M estandar del mismo modelo, lo que indica una degradacion de calidad muy pequena a cambio de un formato optimizado para ROCm. El modelo soporta modo de razonamiento controlable mediante `chat_template_kwargs.enable_thinking` (etiquetas think), desactivado por defecto en el comando de ejemplo.

## Capacidades

- Generacion de texto y razonamiento: el modelo base es una variante "Post-Reasoning" de Qwen3.5, con modo de pensamiento activable por peticion (etiquetas think).
- Vision: el pipeline es image-text-to-text y el paquete incluye un proyector multimodal `mmproj` en BF16; el autor reporta "Vision: pass" en sus pruebas.
- Tool calling / function calling: el autor reporta 7/8 llamadas correctas en modo requerido y 7/8 en modo automatico.
- Razonamiento multi-paso y agentes: soportado por el modo de pensamiento y el tool calling; no hay mas detalles en la informacion.
- Generacion de codigo: se midio a 41,2 tok/s de media en dos prompts de codigo.
- Multilingue: no se especifican idiomas soportados en la informacion disponible.
- Cache de prompt: el motor Super Roc reporta reutilizacion de cache (6961 de 6986 tokens en el segundo turno).

## Casos de uso

- Asistente local con vision en un equipo Strix Halo: el paquete incluye el proyector multimodal, por lo que puede procesar imagenes y texto en un unico flujo (descripcion de capturas, extraccion de datos de documentos escaneados) sin depender de la nube, aprovechando los 128 GB de memoria unificada del Ryzen AI Max+ 395.
- Agente con tool calling en local: con 7/8 llamadas correctas en las pruebas del autor, es adecuado para flujos de automatizacion que invocan APIs o funciones (consulta de bases de datos, gestion de ficheros) en entornos con requisitos de privacidad.
- Asistencia a la programacion: a 41,2 tok/s de generacion de codigo, puede integrarse en editores o pipelines locales para autocompletado, explicacion de codigo y generacion de tests, con contexto de hasta 131072 tokens para repositorios grandes.
- Procesamiento de documentos tecnicos largos: la ventana de 131072 tokens y la perplejidad medida sobre un documento tecnico de 11K tokens lo hacen apto para resumen, extraccion y preguntas sobre manuales o informes extensos.
- Razonamiento con modo think controlable: al poder activar o desactivar el razonamiento por peticion, permite usar respuestas rapidas para consultas simples y modo de pensamiento para problemas matematicos o logicos complejos.
- Despliegue en estaciones de trabajo AMD sin CUDA: gracias a los kernels ROCm-FP4 y al motor Super Roc (con builds de vista previa para RDNA 3, RDNA 3.5 y RDNA 4), es una opcion para equipos con GPUs AMD integradas o dedicadas donde no hay soporte CUDA.
- Chat multi-turno con cache de prompt: la reutilizacion de cache (6961/6986 tokens en el turno 2) reduce el coste de conversaciones largas, util en atencion al cliente o asistentes personales locales.

## Benchmarks y rendimiento

Metricas medidas por el autor en Ryzen AI Max+ 395 (128 GB), Super Roc 0.20.2, una peticion a la vez, 2026-11-24:

| Metrica | Valor |
|---|---|
| Tiempo de carga (s) | 7 |
| Prompt tok/s (p1k) | 1878,1 |
| Prompt tok/s (p8k) | 1957,7 |
| Generacion tok/s (p1k) | 40,61 |
| Generacion tok/s (p8k) | 114,29 |
| Generacion de codigo tok/s | 41,2 (media de 2 prompts) |
| Tool calls (requerido / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 (cacheado / prompt) | 6961 / 6986 tokens |
| Contexto cargado | 131072 tokens |
| Vision | pass |
| Drafter | off |
| Perplejidad (doc tecnico ingles 11K, contexto 4096) | 8,30 (Q4_K_M estandar: 8,20) |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el fichero principal ocupa 5,36 GB y el proyector 0,92 GB, por lo que se necesita algo mas de 6,3 GB solo para los pesos; con contexto de 131072 tokens el consumo de KV cache anade varios GB adicionales (no cuantificado en la informacion).
- GPU objetivo: Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada, plataforma para la que esta tuneado Super Roc.
- Otras GPUs AMD: builds de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201); sin velocidades publicadas. Si la GPU tiene menos memoria que el modelo, puede mantener capas en memoria del sistema a menor velocidad.
- GPUs NVIDIA: no disponible (el formato ROCm-FP4 esta orientado a AMD; no se documenta soporte CUDA).
- Opciones de despliegue: Super Roc (motor propio para Strix Halo), integracion con Lemonade (`lemonade pull` / `lemonade chat`), y en general llama.cpp/ggml como base (el proyecto se construye sobre llama.cpp/ggml con licencia MIT). Ollama, vLLM o TGI no se mencionan en la informacion.
- Latencia y throughput: ver tabla de benchmarks (40,61 tok/s de generacion a 1K; 114,29 tok/s a 8K; carga en 7 s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Post-Reasoning-SuperRoc-GGUF (esta ficha) | 9B (sin verificar) | 131072 tokens | Perplejidad 8,30; 40,61 tok/s gen. en Strix Halo | Apache 2.0 | Hugging Face, GGUF |
| richmondsin/Qwen3.5-9B-Post-Reasoning | 9B (sin verificar) | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Q4_K_M estandar del mismo modelo | 9B (sin verificar) | no disponible | Perplejidad 8,20 | Apache 2.0 (segun este repo) | GGUF |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros (9B) procede de la nomenclatura del modelo y no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- La cuantizacion Q4_0/ROCm-FP4 introduce una degradacion de calidad medible: perplejidad 8,30 frente a 8,20 del Q4_K_M estandar en el mismo documento de prueba.
- El formato ROCm-FP4 esta orientado a GPUs AMD; el soporte en otras plataformas (NVIDIA, CPU) no esta documentado y las velocidades en RDNA 3/3.5/4 son de vista previa y sin mediciones publicadas.
- Las metricas publicadas corresponden a una unica configuracion (Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.2, una peticion simultanea) y no deben extrapolarse a otros entornos.
- El tool calling reporta 7/8 aciertos, es decir, hay un caso de fallo por cada ocho llamadas en las pruebas del autor.
- No se documentan idiomas soportados, sesgos conocidos ni tasa de alucinacion; al tratarse de un modelo de razonamiento, el modo think puede aumentar la latencia y el consumo de tokens si se activa.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus terminos deben verificarse en el repositorio de origen (richmondsin/Qwen3.5-9B-Post-Reasoning).
- El motor Super Roc y los builds de vista previa para otras GPUs son proyectos independientes con su propio soporte; el despliegue en produccion depende de su estabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Qwen3.5-9B-Post-Reasoning-SuperRoc-GGUF
- Modelo base: https://huggingface.co/richmondsin/Qwen3.5-9B-Post-Reasoning
- Repositorio Super Roc: https://github.com/kingjones30/superroc
- Builds de vista previa AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes de compatibilidad: https://github.com/kingjones30/superroc/issues/4
- Documentacion de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
