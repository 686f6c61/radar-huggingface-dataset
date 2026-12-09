# Dellboy/binman-lm-adapter

## Resumen

BINMAN-LM adapter es un adaptador LoRA de tipo PEFT desarrollado por Marc C. Deller (usuario Dellboy) sobre el modelo base Qwen/Qwen2.5-3B-Instruct. No es un modelo de lenguaje generalista, sino un ajuste fino especializado en las tres tareas textuales del proyecto BINMAN (Blind-spot INventory of Molecular Adhesives and Neosubstrates), un atlas de ligandos de unión, glues moleculares, degrones estructurales y ligasas E3 construido a partir del PDB. El adaptador traduce preguntas sobre el atlas a objetos de consulta, clasifica ligandos en cuatro clases de evidencia y gestiona la abstención estructurada cuando el esquema no puede responder.

El modelo se entrenó con LoRA de rango 8 sobre 32 capas del transformer de Qwen2.5-3B, con 15.806 iteraciones sobre un corpus de 28.304 ejemplos, usando mlx-lm en Apple silicon y convirtiendo después a formato PEFT. La innovación principal no es arquitectónica sino metodológica: el adaptador tiene prohibido explícitamente calcular o estimar cifras; cualquier número en su salida debe copiarse literalmente de un registro recuperado, y por eso la abstención se mide como una tarea con métricas propias (recall, fabricación y especificidad).

Es relevante para investigadores en biología estructural computacional que necesiten una interfaz en lenguaje natural sobre el atlas BINMAN, y como caso de estudio de ajuste fino con abstención medida. Su ámbito es estrecho: no es un asistente químico general y su licencia (Qwen Research License) restringe el uso a fines no comerciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-3B-Instruct |
| Parámetros totales | Adaptador LoRA de rango 8 sobre 32 capas; parámetros del adaptador no disponibles (repo de 0,1 GB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del base Qwen2.5-3B-Instruct) |
| Tipos de cuantización | Base entrenado contra versión 4-bit; adaptador servido contra base 16-bit; otras cuantizaciones no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Qwen Research License Agreement (qwen-research), solo uso no comercial |
| Formato de pesos | safetensors (PEFT), con conversión desde mlx-lm |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parámetros. El ajuste LoRA usa rango 8, escala 20 (lora_alpha 160) y se aplica a 32 capas (de la 4 a la 35), con matrices en q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. El entrenamiento se realizó con mlx-lm en Apple silicon sobre la versión 4-bit del base (mlx-community/Qwen2.5-3B-Instruct-4bit), con 14.152 iteraciones a batch 4 y dos épocas sobre 28.304 ejemplos, y posteriormente se convirtió a PEFT.

El corpus cubre tres tareas: traducción de consultas a objetos de query, triaje de evidencia en cuatro clases (crystallisation_artefact, molecular_glue, native_cofactor, protac) y abstención estructurada. Los datos derivan de BioLiP2, MGDB, MolGlueDB, MGTbind y PROTAC-DB, citados con DOI en el repositorio, y no se redistribuye ningún dataset fuente. La innovación destacable es el diseño de la cabeza de abstención: la ronda 07 había aprendido a rechazar siempre (especificidad 0,000), y la ronda 15 corrige esto con un corpus que incluye ambas clases en la tarea de abstención, alcanzando especificidad 1,000. La limitación declarada es la transferencia de cuantización: el adaptador corrige un base 4-bit pero se sirve contra uno 16-bit, y el autor advierte que la corrección no está garantizada.

## Capacidades

- Traducción de consultas: convierte preguntas en lenguaje natural sobre el atlas BINMAN en objetos de consulta estructurados (Task A, con set equality 1.000 y parse rate 1.000).
- Triaje de evidencia: clasifica un ligando de unión en una de cuatro clases (crystallisation_artefact, molecular_glue, native_cofactor, protac), con macro-F1 de 0,9295 en el conjunto de evaluación.
- Abstención estructurada: rechaza en formato estructurado preguntas que el esquema del atlas no puede responder, con recall 1,00 y tasa de fabricación 0,00.
- No computa cifras: por diseño, no calcula ni estima valores numéricos; solo copia literalmente cifras de registros recuperados.
- Generación de texto en inglés dentro del dominio del atlas; sin capacidades de visión, audio ni tool calling declaradas.
- No soporta agentes multi-paso ni razonamiento general fuera de las tres tareas definidas.

## Casos de uso

- Interfaz de consulta sobre el atlas BINMAN: un investigador formula una pregunta en lenguaje natural y el adaptador la traduce a un objeto de query que el backend Python ejecuta contra la base de datos; adecuado porque la tarea A mide set equality perfecta en el conjunto de evaluación.
- Triaje automatizado de ligandos en pipelines de biología estructural: clasificar candidatos en glue molecular, cofactor nativo, PROTAC o artefacto de cristalización antes de revisión manual, usando el macro-F1 de 0,9295 como referencia de fiabilidad.
- Filtrado de falsos positivos en cribados de glues moleculares: el modelo distingue glue de PROTAC (F1 de 0,967 para PROTAC) y concentra sus errores en la celda glue-contra-PROTAC, que es precisamente la decisión que conviene revisar.
- Gestión de preguntas fuera de alcance: cuando un usuario pregunta por afinidades de unión, resultados de ensayo o estado clínico, el adaptador se abstiene en formato estructurado con especificidad 1,000, evitando respuestas inventadas.
- Evaluación de metodologías de abstención: sirve como caso de estudio reproducible de cómo medir especificidad además de recall en cabezas de rechazo, con métricas y matrices de confusión publicadas.
- Prototipado de asistentes de dominio restringido: como ejemplo de adaptador pequeño (3B) que sustituye a un modelo grande en una tarea acotada con esquema fijo, desplegable en hardware modesto.
- Integración en herramientas de curación de datos: el triaje de evidencia puede pre-etiquetar registros del atlas para revisión humana, dado que el modelo no genera cifras y sus salidas son verificables contra la base.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos bajo MLX sobre un conjunto de triaje balanceado de 240 muestras (60 por clase, semilla fija) y sobre los doce presets del atlas para la abstención:

| Métrica | Valor |
|---|---|
| Task B macro-F1 | 0,9295 |
| molecular_glue F1 / recall | 0,949 / 0,933 |
| protac F1 | 0,967 |
| Task A set equality | 1,000 |
| Task A parse rate | 1,000 |
| Task C abstención recall / fabricación | 1,00 / 0,00 |
| Task C abstención especificidad | 1,000 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible, y el autor advierte que las cifras deben leerse como medidas bajo MLX salvo indicación contraria.

## Requisitos de hardware

- VRAM estimada: el adaptador pesa 0,1 GB; el base Qwen2.5-3B-Instruct requiere aproximadamente 6-7 GB en FP16 y unos 2-3 GB en cuantización 4-bit, estimaciones habituales para un modelo de 3B no confirmadas en la información proporcionada.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el base en FP16; RTX 3060/4060 o superiores para 4-bit; A100/H100 no necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB o más según cuantización.
- Opciones de despliegue: PEFT con transformers, llama.cpp/Ollama para versiones GGUF del base (no se distribuyen pesos GGUF del adaptador), vLLM y TGI para el base; el autor usa mlx-lm en Apple silicon.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han identificado en la información proporcionada adaptadores comparables de la misma categoría (LoRA de dominio sobre Qwen2.5-3B para biología estructural). Comparación con el base y alternativas genéricas:

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BINMAN-LM adapter | LoRA sobre 3B | No disponible | Atlas BINMAN (3 tareas) | Qwen Research (no comercial) | Hugging Face, 70 descargas |
| Qwen2.5-3B-Instruct | 3B | No disponible | Generalista | Qwen Research (no comercial) | Hugging Face |
| Alternativas de dominio | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Ámbito estrecho: es un adaptador de 3B ajustado al lenguaje de consulta de un solo proyecto; no es un asistente químico general y no conoce afinidades de unión, resultados de ensayo ni estado clínico.
- Transferencia de cuantización no garantizada: entrenado contra un base 4-bit y servido contra uno 16-bit; las métricas publicadas son bajo MLX y deben verificarse con `lm/export_hf.py --verify`.
- Errores concentrados en la frontera glue/PROTAC, la pareja de clases más difícil según la matriz de confusión publicada.
- Riesgo de alucinación fuera de las tres tareas: cualquier afirmación química con apariencia de seguridad debe tratarse como no verificada; el modelo está diseñado para abstenerse, pero solo dentro del esquema.
- Licencia restrictiva: Qwen Research License permite uso, modificación y redistribución solo con fines no comerciales; el adaptador se redistribuye bajo los mismos términos.
- Procedencia de datos: parte del corpus deriva de PROTAC-DB, cuyos términos permiten uso interno con derivados pero prohíben la redistribución; la publicación de pesos fue una decisión explícita del autor (DECISIONS.md D-030) que los reutilizadores deben evaluar por su cuenta.
- Solo inglés y sin datos de benchmarks generales; sin garantías de rendimiento fuera del conjunto de evaluación del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dellboy/binman-lm-adapter
- Demo (Space): https://huggingface.co/spaces/Dellboy/binman-lm
- Repositorio BINMAN: https://github.com/bellcheddar/BINMAN
- Métricas publicadas (FINDINGS.md): https://github.com/bellcheddar/BINMAN/blob/main/FINDINGS.md
- Fuentes de datos: https://github.com/bellcheddar/BINMAN#-source-data
- Licencia del base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
