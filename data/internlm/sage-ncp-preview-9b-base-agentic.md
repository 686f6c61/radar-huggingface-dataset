# internlm/Sage-NCP-Preview-9B-Base-Agentic

## Resumen

Sage-NCP-Preview-9B-Base-Agentic es un modelo de lenguaje base de 8,90 mil millones de parametros desarrollado por InternLM (Shanghai AI Laboratory), entrenado sobre una mezcla de trayectorias de agente y datos de conocimiento general. Su rasgo diferenciador es la arquitectura Next Concept Prediction (NCP): combina la prediccion clasica de siguiente token con la prediccion de conceptos, donde cada concepto agrupa bloques de cuatro tokens y se representa mediante 32 codebooks cuantizados.

El modelo parte del checkpoint Base-Long de la familia Sage-NCP-Preview-9B y anade 19.000 pasos adicionales de entrenamiento (hasta el paso 22.000) sobre trazas de agente, conservando la ventana de contexto de 262.144 tokens y la configuracion YaRN. Esta orientado a escenarios agenticos donde la aplicacion anfitriona ejecuta las llamadas a herramientas y el modelo genera las acciones y razonamientos en formato de trayectoria.

Es relevante ahora por dos motivos: la arquitectura hibrida de capas Gated DeltaNet (atencion lineal) y Multi-head Latent Attention (MLA), que hace viable un contexto de 256K en un modelo de menos de 9B, y su publicacion bajo licencia Apache 2.0, que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SageNCPForCausalLM (hibrida: Gated DeltaNet + MLA, con encoder, predictor de conceptos y decoder) |
| Parametros totales | 8.896.602.394 (8,90B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (extension por YaRN, factor 32x desde 8.192) |
| Tipos de cuantizacion | no disponible (pesos almacenados en FP32; inferencia de referencia en BF16) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con codigo personalizado, `trust_remote_code=True`) |

Dimensiones adicionales de arquitectura:

| Propiedad | Valor |
|---|---|
| Dimension oculta / feed-forward | 4.096 / 12.288 |
| Capas encoder de tokens | 8 |
| Capas predictor de conceptos | 16 |
| Capas decoder de tokens | 8 |
| Gated DeltaNet | 16 cabeceras query/key, 32 cabeceras value, 128 dimensiones por cabecera |
| MLA | 24 cabeceras, rango de query 1.536, rango key/value 512 |
| Filas de embedding de tokens | 248.320 |
| Codebooks del predictor | 32 codebooks x 128 vectores de 128 dimensiones (vector de concepto de 4.096 dimensiones) |
| Bloque de capas | 3 capas Gated DeltaNet + 1 capa MLA por bloque de 4 |

## Arquitectura y entrenamiento

La arquitectura combina prediccion de siguiente token con Next Concept Prediction. Cada concepto representa un bloque de cuatro tokens: el encoder promedia los estados ocultos de los tokens 1-4 para formarlo y el predictor estima la representacion de concepto de los tokens 5-8; el decoder usa esa prediccion para generar esos cuatro tokens secuencialmente. El predictor emplea 32 codebooks, cada uno con 128 vectores de 128 dimensiones; una cabeza independiente puntua los vectores de cada codebook y calcula una suma ponderada, cuya concatenacion produce un vector de concepto de 4.096 dimensiones. Cada bloque de cuatro capas consta de tres capas Gated DeltaNet seguidas de una capa MLA, con conexiones residuales aprendidas que mezclan estados entre capas y transportan informacion del encoder y del predictor al decoder.

El entrenamiento consta de un pretraining inicial de 20 billones de tokens, seguido de entrenamiento continuado con mayor proporcion de codigo, matematicas y preguntas de tipo cientifico. El modelo Base se produjo promediando tres checkpoints intermedios de mid-training. A partir de Base-Long en el paso 3.000 se entrenaron 19.000 pasos adicionales con una mezcla de trayectorias de agente y datos de conocimiento general, guardando el checkpoint final en el paso 22.000. La card no menciona RLHF ni DPO: el modelo es una variante Base, sin post-entrenamiento de alineacion conversacional. Para continuar una trayectoria de agente, el host incluye las acciones y observaciones previas en el prompt y ejecuta las llamadas a herramientas.

## Capacidades

- Generacion de texto autoregresiva en ingles y chino.
- Prediccion de conceptos (NCP) como mecanismo interno de modelado; no es una capacidad expuesta directamente al usuario.
- Soporte de flujos agenticos: la card describe el procedimiento para continuar trayectorias incluyendo acciones y observaciones previas en el prompt, con la aplicacion anfitriona ejecutando las llamadas a herramientas.
- Procesamiento de contexto largo: ventana de 262.144 tokens con YaRN.
- Conocimiento general y preguntas de tipo cientifico: evaluado en C-Eval (52 asignaturas, 1.346 preguntas) y NQ-Open (3.610 preguntas sin pasajes recuperados).
- Capacidad conversacional limitada: al ser un checkpoint Base orientado a agente, no incluye entrenamiento de instruct/chat alineado; para ello existe la variante Instruct de la familia.
- Capacidades de vision, audio y thinking mode: no disponibles segun la informacion proporcionada.

## Casos de uso

- Agentes de uso de herramientas en produccion: el modelo genera acciones y razonamientos en formato de trayectoria mientras el host ejecuta las herramientas y devuelve observaciones; los checkpoints Agentic estan entrenados especificamente con esta mezcla.
- Analisis de repositorios y ficheros extensos: con 262.144 tokens de contexto, un agente puede mantener en el prompt un arbol de proyecto, varios ficheros fuente y el historial de acciones sin truncar, lo que funciona bien para tareas de refactorizacion multi-fichero.
- Pipelines de revision de codigo automatizada: aprovechando la mezcla de entrenamiento con mayor proporcion de codigo y matematicas, el modelo puede generar parches o diagnosticos sobre diffs largos dentro de un flujo CI/CD donde el host aplica los cambios.
- Sistemas de navegacion web agentica: trayectorias de varias decenas de pasos donde cada accion y cada observacion (HTML reducido, texto de pagina) se acumulan en el contexto; el modelo decide la siguiente accion y el host la ejecuta.
- Punto de partida para fine-tuning especifico de agentes: al ser un Base con licencia Apache 2.0, se puede adaptar con SFT o LoRA a dominios concretos (soporte, operaciones, analisis financiero) sin restricciones de uso comercial.
- Procesamiento de documentos largos en ingles y chino: clasificacion, extraccion o resumen de informes extensos y corpus bilingues donde la ventana de 256K evita estrategias de chunking complejas.
- Investigacion en arquitecturas hibridas: la combinacion Gated DeltaNet + MLA + NCP es un caso de estudio reproducible para medir coste y calidad de atencion lineal frente a atencion completa en contextos muy largos.

## Benchmarks y rendimiento

La model card publica unicamente una comparativa antes y despues del entrenamiento con trayectorias de agente. Ambas evaluaciones se realizaron con ventana de 8.192 tokens, en BF16 y con cinco ejemplos por prompt (few-shot), en escala 0-100.

| Checkpoint | C-Eval (accuracy) | NQ-Open (F1) |
|---|---:|---:|
| Base-Long | 70,88 | 26,51 |
| Base-Agentic (este modelo) | 69,02 | 23,39 |

Detalles de evaluacion segun la card: C-Eval cubre las 1.346 preguntas de validacion en 52 asignaturas, seleccionando la letra de respuesta mas probable (empates resueltos por orden de opcion). NQ-Open cubre 3.610 preguntas sin pasajes recuperados, con decodificacion voraz y limite de 256 tokens generados, puntuando la primera linea no vacia y tomando el mayor F1 normalizado por tokens entre las respuestas de referencia. El entrenamiento sobre trayectorias de agente produce una caida moderada de 1,86 puntos en C-Eval y 3,12 puntos en F1 en NQ-Open respecto a Base-Long: es el coste del ajuste a la distribucion agentica.

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: 8,90B parametros en BF16 equivalen aproximadamente a 17,8 GB de pesos; con overhead de estados de cache y activaciones, el minimo practico ronda 22-24 GB. El repo ocupa 35,6 GB, compatible con pesos en FP32.
- GPU recomendadas: A100 40GB u 80GB, H100 80GB, o GPUs de consumo de 24 GB o mas (RTX 4090, RTX 5090 segun disponibilidad) para BF16 en una sola unidad.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con BF16 ajustado y contextos moderados; para contextos largos cercanos a los 262.144 tokens, la cache de estados hace recomendable hardware con mas memoria o esquemas de cuantizacion, aunque la card no documenta cuantizaciones disponibles.
- Opciones de despliegue: la card documenta Transformers (torch 2.9.1, transformers 5.18.0, accelerate 1.12.0, flash-linear-attention 0.5.1, fla-core 0.5.1) y secciones dedicadas a LMDeploy y vLLM. La implementacion de Transformers espera entradas sin padding y recalcula el prefijo completo en cada paso de decodificacion (`use_cache=False` en el ejemplo), lo que implica latencia alta por token fuera de LMDeploy/vLLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sage-NCP-Preview-9B-Base-Agentic | 8,90B | 262.144 | Hibrida Gated DeltaNet + MLA + NCP | Apache 2.0 | Hugging Face, transformers con codigo remoto |
| Sage-NCP-Preview-9B-Base-Long | no disponible | 262.144 | Hibrida NCP | Apache 2.0 | Hugging Face |
| Sage-NCP-Preview-9B-Instruct | no disponible | no disponible | Hibrida NCP | Apache 2.0 | Hugging Face |
| Sage-NCP-Preview-9B-Agent | no disponible | no disponible | Hibrida NCP | Apache 2.0 | Hugging Face |

Los unicos comparables documentados en la informacion disponible pertenecen a la propia familia Sage-NCP-Preview-9B (Base, Base-Long, Instruct, Agent y Blender), todos anunciados en la coleccion del autor. No hay datos de rendimiento publicados que permitan comparar con modelos de otras familias de tamano similar.

## Limitaciones y advertencias

- Riesgo de alucinacion: es un checkpoint Base sin alineacion conversacional (no hay RLHF ni DPO documentados); en NQ-Open sin pasajes recuperados obtiene un F1 de 23,39, lo que indica una fiabilidad limitada para responder preguntas de conocimiento sin contexto de apoyo.
- Trade-off del entrenamiento agentico: el ajuste con trayectorias de agente reduce el rendimiento en conocimiento general respecto a Base-Long (C-Eval 69,02 frente a 70,88; NQ-Open F1 23,39 frente a 26,51).
- Idiomas: solo ingles y chino; no hay soporte documentado para espanol ni otros idiomas.
- Licencia: Apache 2.0, sin restricciones de uso comercial conocidas; incluye obligaciones habituales de atribucion y aviso de cambios.
- Codigo personalizado: requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio del autor en el entorno de inferencia.
- Implementacion de referencia lenta: la ruta de Transformers recalcula el prefijo completo en cada paso y desactiva la cache, por lo que no es adecuada para produccion sin LMDeploy o vLLM; los pesos se almacenan en FP32.
- Dependencias delicadas: requiere versiones muy concretas (torch 2.9.1, transformers 5.18.0, flash-linear-attention 0.5.1) y variables de entorno `SAGE_NCP_*` para desactivar rutas optimizadas.
- Rol del host en flujos agenticos: el modelo no ejecuta herramientas por si mismo; necesita una aplicacion anfitriona que ejecute las llamadas y devuelva las observaciones.
- Sesgos: no disponibles en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base-Agentic
- Variante Base: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base
- Variante Base-Long: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base-Long
- Variante Instruct: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Instruct
- Variante Agent: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Agent
- Variante Blender: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Blender
- Coleccion de checkpoints: https://huggingface.co/collections/internlm/sage-ncp-preview-9b-6b2b82c737ef6b5d09c34811
- Fichero de requisitos: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base-Agentic/blob/main/requirements.txt
- Referencia arXiv indicada en los tags: arxiv:2609.10715
