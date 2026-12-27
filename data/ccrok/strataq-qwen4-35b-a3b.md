# ccrok/StrataQ-Qwen4-35B-A3B

## Resumen
StrataQ-Qwen4-35B-A3B es un adaptador de memoria a largo plazo de tipo tensor puro, publicado por el usuario ccrok bajo licencia MIT, que se acopla a los modelos congelados Qwen/Qwen4-35B-A3B y Qwen/Qwen4-35B-A3B-FP8. No es un modelo de lenguaje independiente: es un adaptador de calibración QSA (Stratified QSA Evolving Tensor Memory) de 20,3 M de parámetros y 38,77 MiB en BF16 que se aplica sobre 10 capas concretas del backbone ({3, 7, 11, 15, 19, 23, 27, 31, 35, 39}) sin modificar ningún parámetro del modelo base.

El problema que aborda es la memoria de largo plazo sin base de datos RAG externa ni almacenamiento de texto crudo: mantiene un estado activo en GPU L1 de 54.784 tokens comprimidos (hasta 313,59 MiB, por debajo de 320 MiB) y un banco de páginas L2 en RAM del host con consolidación evolutiva. El autor reporta 94,0 % en LoCoMo, 70,0 % en BEAM-10M (11,43 M de tokens) y 100,0 % en un benchmark propio de registros temporales acumulativos.

Su relevancia es doble: por un lado, propone una aproximación de memoria paramétrica para contextos de decenas de millones de tokens; por otro, la model card advierte explícitamente de que casi todo el desarrollo se realizó de forma autónoma por IA (Gemini 4 / Antigravity) y que no se garantiza la ausencia de errores en datos o lógica, lo que exige auditoría independiente antes de cualquier uso en producción. El repositorio de pesos aparece con 0,0 GB de tamaño y 0 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador QSA (Stratified QSA Evolving Tensor Memory) sobre backbone transformer Qwen4 con memoria tensorial; capas calibradas {3, 7, 11, 15, 19, 23, 27, 31, 35, 39} |
| Parametros totales | 20.321.460 en el adaptador (38,77 MiB, BF16); parámetros totales del backbone Qwen4-35B-A3B no disponibles en la informacion proporcionada |
| Parametros activos | No disponible (el nombre del modelo base sugiere 3B activos, dato no confirmado en la informacion proporcionada) |
| Longitud de contexto | Ventana de trabajo del backbone 64K–1M según el perfilado automático; ventana reciente L2 configurable de 131K (`compact`) a 2,1M (`max_1m`); documentos evaluados de hasta 22,89 M de tokens |
| Tipos de cuantizacion | Backbone en FP8 y BF16; estado L1 en INT4 asimétrico (núcleo) e INT2 KIVI (fondo); adaptador entrenado en BF16 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors BF16 (`best_strataq_adapter.safetensors`) más `best_adapter_config.json` (3,6 KiB) |

## Arquitectura y entrenamiento
El sistema se compone de dos piezas: un backbone Qwen4-35B-A3B congelado, en versión FP8 o BF16, con cero parámetros mutados, y un adaptador QSA de 20,3 M de parámetros entrenado en BF16 que actúa como memoria tensorial de largo plazo. La memoria se organiza en dos niveles: un estado L1 activo en VRAM de 54.784 tokens comprimidos (hasta 313,59 MiB, con núcleo Asym-INT4 y fondo KIVI INT2) y un banco de páginas L2 en la RAM del host que almacena exclusivamente páginas tensoriales numéricas, sin `.text` ni `.token_ids`. La consolidación es de horizonte rodante: una cabecera `HEAD`, una etapa A de adelgazamiento de anclas por debajo de 2 ms y una etapa B de fusión delta de registro de cambios en reposo.

El perfilado automático está desacoplado en dos ejes: el eje 1 ajusta L2 según la RAM del host (de `compact` 131K a `max_1m` 2,1M de ventana reciente) y el eje 2 ajusta L1 según VRAM y ventana de contexto (`canonical_320mib` por defecto entre 64K y 1M). El adaptador mantiene compatibilidad hacia atrás con los formatos de cable `memt_qwen4` / `memt-qwen4` / `memt-*`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. El autor declara una implementación clean-room de MIT inspirada en la especificación matemática publicada de MemT-1.0 (arXiv:2610.26825v3, proyecto MemTensor/MemT-1.0), sin copiar código PolyForm y sin ser un fork.

## Capacidades
- Memoria a largo plazo verificada sin base de datos RAG externa y sin almacenamiento de texto crudo en las páginas de memoria.
- Recuperación y razonamiento causal sobre contextos de hasta 22,89 M de tokens en un único documento (benchmark propio StrataQ-NovelBench-20M v2).
- Consolidación evolutiva de memoria (`evolving`), con seguimiento de identidad y alias declarado en un 80,99 % en el holdout de cinco libros sin conocimiento previo.
- Registros temporales acumulativos intercalados con eventos ± y promesas futuras: 12/12 (100,0 %) en el benchmark declarado.
- Compatibilidad drop-in con backbones Qwen4-35B-A3B y Qwen4-35B-A3B-FP8 en interfaces públicas Apache-2.0 de Qwen4, transformers y SGLang; llamadas a herramientas y function calling heredadas del backbone, no documentadas en la información disponible.
- Preservación declarada de capacidades del backbone: 11/11 suites de Artificial Analysis sin regresión (delta de 0,0 %, bit-exact) según el autor.
- Idiomas: inglés y chino, no especificados más allá de eso.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido, ni detalles de soporte multi-agente.

## Casos de uso
- Asistentes de conversación de largo recorrido: el estado L1 de 54.784 tokens comprimidos y las páginas L2 permiten sostener historiales de usuario de cientos de miles de tokens sin reenviar el texto crudo, con un consumo de VRAM acotado por debajo de 320 MiB adicionales sobre el backbone.
- Análisis de documentos masivos: con hasta 22,89 M de tokens en un único documento según las evaluaciones del autor, el sistema encaja en revisión de expedientes legales, contratos encadenados o libros completos donde no cabe un contexto lineal y no se quiere desplegar un vector store separado.
- Seguimiento de eventos temporales: el benchmark de registros temporales acumulativos con eventos ± y promesas futuras sugiere uso en sistemas de monitorización que deben recordar qué cambió y cuándo (cambios de estado, compromisos, vencimientos).
- Auditoría de cumplimiento sobre trazas largas: al no almacenar texto crudo, las páginas L2 reducen la exposición de datos personales en el banco de memoria; conviene validar esta propiedad con pruebas propias antes de usarla como argumento de privacidad.
- Investigación en memoria paramétrica: es una implementación MIT y clean-room de la especificación MemT-1.0, útil para reproducir y comparar recuperación sobre LoCoMo, LongMemEval-S, HaluMem, BEAM y benchmarks propios.
- Evaluación de sistemas con contextos millonarios: el perfilado en dos ejes (RAM para L2, VRAM para L1) facilita desplegar configuraciones `compact` y `max_1m` sobre la misma GPU y comparar compromiso entre coste y ventana.
- Integración en pipelines existentes: la compatibilidad con los formatos `memt_qwen4` / `memt-qwen4` y las interfaces de transformers y SGLang permite sustituir adaptadores previos sin reescribir la capa de inferencia.

## Benchmarks y rendimiento
Los datos siguientes proceden de la model card del autor, ejecutados en una NVIDIA RTX PRO 6000 Blackwell de 96 GB con `DeepSeekJudge` y `memory_read=False` (0,0 %) como condición base. No hay verificación independiente en la información disponible.

| Benchmark | Escala de contexto | Verbatim FP8 | Evolving FP8 | Verbatim BF16 | Baseline externo publicado |
|---|---|---|---|---|---|
| LoCoMo | ~25K tokens | 94,0 % | 90,0 % | 94,0 % | Hindsight 92,0 % · Honcho 89,9 % · MemOS 88,83 % · OpenViking 82,86 % |
| PersonaMem-v2 | ~34K tokens | 72,0 % | 70,0 % | 68,0 % | MemOS 40,58 % |
| HaluMem | ~195K tokens | 94,0 % | 90,0 % | 90,0 % | MemOS 80,91 % |
| LongMemEval-S | ~115K tokens | 84,0 % | 87,5 % (n=40: 85,0 %) | 90,0 % (2 % alucinación) | Hindsight-20B 83,6 % · Hindsight-120B 89,0 % · MemOS 89,2 % |
| BEAM 100K/500K | 100K–500K tokens | 60,0 % | 60,0 % | 66,0 % (100K: 75,0 %) | MemOS 56,75 % · Hindsight-500K 71,1 % · Hindsight-100K 75,0 % |
| BEAM-1M | 1,02M tokens | 46,0 % | no disponible | 60,0 % | MemOS 56,75 % · Hindsight-1M 73,9 % |
| BEAM-10M | 11,43M tokens | 70,0 % (TTFT 247,56 ms) | 70,0 % (perfil `pro` 524K) | 70,0 % (TTFT 349,03 ms) | Hindsight 64,1 % (+5,9 %) · MemOS 56,75 % (+13,25 %) |
| Registro temporal acumulativo | 39K–805,6K tokens, 40 eventos ± | no disponible | 100,0 % (12/12, TTFT 81 ms) | no disponible | no disponible |

Datos adicionales declarados en la model card:

| Suite | Escala | Casos | Resultado global |
|---|---|---|---|
| StrataQ-NovelBench-20M v2 | hasta 22,89M tokens por documento | 3.328 preguntas | 93,45 % |
| Holdout de cinco libros sin conocimiento previo (384 casos) | no disponible | 384 | 94,01 % |
| Holdout de cinco libros sin conocimiento previo (1.984 casos) | no disponible | 1.984 | 91,99 % |
| Seguimiento de identidad y alias | no disponible | no disponible | 80,99 % |
| Artificial Analysis capability suites | no disponible | 11 suites | 11/11, delta 0,0 % (bit-exact) |

No hay resultados de MMLU, HumanEval ni GSM8K en la información proporcionada.

## Requisitos de hardware
- VRAM del backbone: los pesos de Qwen4-35B-A3B en FP8 o BF16 más el estado KV; el adaptador añade únicamente 38,77 MiB en disco, pero el estado L1 activo puede ocupar hasta 313,59 MiB (perfil `canonical_320mib` por defecto para ventanas de 64K a 1M).
- RAM del host: obligatoria para el banco L2 de páginas tensoriales; el tamaño de la ventana reciente se escala con la RAM disponible, de 131K tokens (`compact`) a 2,1M (`max_1m`).
- GPU de referencia de las mediciones: NVIDIA RTX PRO 6000 Blackwell de 96 GB. No se han publicado medidas en otras GPU; A100, H100 o RTX 4090 quedan como no disponibles en la información proporcionada.
- Encaje en GPU de consumo: no confirmado; depende del tamaño del backbone Qwen4-35B-A3B, cuyo peso exacto en parámetros no se detalla en la información disponible.
- Opciones de despliegue: la model card cita interfaces de Qwen4, transformers y SGLang; el adaptador usa la librería `strataq` y los formatos `memt_qwen4` / `memt-qwen4`. Soporte de llama.cpp, Ollama o TGI no está documentado.
- Latencia y throughput: TTFT declarado de 247,56 ms en BEAM-10M (FP8, 11,43M tokens), 349,03 ms en la misma prueba en BF16 y 81 ms en el benchmark de registro temporal acumulativo. No se publica velocidad de generación (tokens/s).

## Comparativa con modelos similares

| Sistema | Tipo | Tamaño | Contexto evaluado | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| StrataQ-Qwen4-35B-A3B | Adaptador de memoria QSA sobre backbone congelado | 20,3M pp. adaptador + backbone Qwen4-35B-A3B | Hasta 22,89M tokens (evaluación) | LoCoMo 94,0 % · BEAM-10M 70,0 % · LongMemEval-S 90,0 % (BF16) | MIT | Hugging Face (ccrok), GitHub CHEN-CR-JS/StrataQ |
| Hindsight | Sistema de memoria evaluado contra MemOS y StrataQ | 20B y 120B según la tabla del autor | 10M tokens | LoCoMo 92,0 % · LongMemEval-S 83,6 % (20B) / 89,0 % (120B) · BEAM-10M 64,1 % | no disponible | no disponible en la información proporcionada |
| MemOS | Sistema de memoria | no disponible | 1M tokens | LoCoMo 88,83 % · BEAM 56,75 % · HaluMem 80,91 % | no disponible | no disponible en la información proporcionada |
| Honcho | Sistema de memoria | no disponible | ~25K tokens | LoCoMo 89,9 % | no disponible | no disponible en la información proporcionada |
| MemT-1.0 (MemTensor) | Especificación matemática de memoria paramétrica | no disponible | no disponible | no disponible | PolyForm (según la model card); repositorio no auditado | GitHub MemTensor/MemT-1.0, arXiv:2610.26825v3 |

## Limitaciones y advertencias
- Declaración explícita del autor: casi toda la evolución de arquitectura, implementación, entrenamiento y evaluación fue realizada de forma autónoma por IA (Gemini 4 / Antigravity), sin garantía de que las cifras o la lógica interna estén libres de errores. Los benchmarks proceden del propio autor y no tienen verificación independiente.
- El repositorio en Hugging Face mostraba 0 descargas, 0 "likes" y 0,0 GB de tamaño en el momento de la consulta; conviene verificar la integridad de los ficheros (la model card incluye un MD5 de `best_strataq_adapter.safetensors`) antes de usarlos.
- El modelo no es autónomo: requiere descargar el backbone Qwen4-35B-A3B o Qwen4-35B-A3B-FP8 y la librería `strataq`; el adaptador no funciona por sí solo.
- Cobertura de idiomas limitada a inglés y chino; el rendimiento en castellano no está evaluado.
- LongMemEval-S en BF16 declara un 2 % de alucinación según la tabla del autor; no hay tasa de alucinación publicada para el resto de suites.
- Riesgo de degradación con el escalado de contexto: BEAM-1M cae a 46,0 % en FP8 verbatim frente a 70,0 % en BEAM-10M con el perfil `pro`, lo que indica que el rendimiento depende fuertemente de la configuración.
- La memoria L2 reside en RAM del host; su latencia y capacidad condicionan la ventana efectiva y no se detallan cifras de throughput en producción.
- La implementación reutiliza la especificación matemática de MemT-1.0 pero declara independencia de código; no se ha auditado en la información disponible la conformidad con las interfaces de SGLang o transformers mencionadas.
- Dependencia de terceros: la compatibilidad con `memt_qwen4` y las versiones de Qwen4, transformers y SGLang puede romperse con actualizaciones de esas librerías.
- Licencia MIT en el adaptador, sin restricción comercial declarada; el uso del backbone suma las condiciones de la licencia de Qwen4, que no se detallan en la información proporcionada.
- No se publican datos de sesgo social, equidad o robustez adversaria.

## Enlaces
- Hugging Face: https://huggingface.co/ccrok/StrataQ-Qwen4-35B-A3B
- GitHub del proyecto: https://github.com/CHEN-CR-JS/StrataQ
- Issues y pull requests: https://github.com/CHEN-CR-JS/StrataQ/issues
- Licencia en GitHub: https://github.com/CHEN-CR-JS/StrataQ/blob/main/LICENSE
- Paper de la especificación MemT-1.0: https://arxiv.org/abs/2610.26825 (versión v3 citada en la model card; referencia arXiv:2610.26825)
- Implementación de referencia MemTensor/MemT-1.0: https://github.com/MemTensor/MemT-1.0
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8 (y Qwen/Qwen4-35B-A3B)
