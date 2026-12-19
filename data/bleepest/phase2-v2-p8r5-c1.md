# Bleepest/phase2-v2-p8r5-c1

## Resumen

Bleepest/phase2-v2-p8r5-c1 es un adaptador de lectura de activaciones (activation reader) de una sola posición, desarrollado por Bleepest para el Looped Lens Challenge organizado por NDIF. No es un modelo de lenguaje generativo: es un componente de interpretabilidad que, dado el estado oculto de una visita concreta de Inkling-2-Mini (modelo base de Thinking Machines Lab), produce predicciones sobre el token o concepto asociado a esa posición. El repositorio pesa 0,7 GB y contiene únicamente adaptadores, tablas de enrutamiento y ficheros de visión y texto, sin los pesos del backbone.

El adaptador lee las visitas 27, 29, 36, 42, 43, 44, 45, 46 y 47 del modelo base y se integra con el código Phase 2 del reto usando la librería nnsight. Combina lectores de activaciones para texto e imagen; los readouts de imagen fusionan tres lectores por visita mediante la normalización final y la cabeza de salida de Mini, y usan Qwen2.5-VL-32B-Instruct como profesor offline de color (sin ejecución en inferencia). Su relevancia es acotada pero específica: sirve como herramienta de análisis de mecanismos internos y de evaluación en el benchmark del reto, no como modelo desplegable en producción.

La licencia es MIT para la contribución de Bleepest, con atribuciones a los trabajos fuente (Inkling-2-Mini bajo Apache 2.0, R4V1 y R5T1-Opt bajo MIT, y múltiples datasets con sus propias licencias).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de lectura de activaciones sobre Inkling-2-Mini (transformer looped, según el modelo base); no disponible el detalle exacto de capas |
| Parametros totales | No disponible (repo de 0,7 GB con adaptadores, tablas y ficheros de visión/texto; excluye el backbone) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los adaptadores se distribuyen en CPU FP32 y los portadores nativos en BF16 |
| Idiomas soportados | No disponibles (los prompts de entrenamiento incluyen inglés y ejercicios multilingües de WordNet) |
| Licencia | MIT (contribución de Bleepest); modelo base Apache 2.0 |
| Formato de pesos | vision.safetensors y text.safetensors (safetensors), más tablas enteras y booleanas |

## Arquitectura y entrenamiento

El componente es un lector de activaciones por visita: transforma el estado actual y los bloques precedentes de Inkling-2-Mini para predecir el contenido asociado a una posición dada. En las nueve visitas (27, 29, 36, 42-47), el adaptador NoB0 CodaRegRMS excluye b0 de sus características y sustituye el condicionamiento del primer bloque por Film(3, 1024), con un diag_h diagonal aprendido y target_h_rms[3] por régimen. El sufijo usa stop=24 de forma consistente. Las probabilidades logarítmicas se mezclan con DirectRegFiLM (P8R5_R2B_Pure_lr15) con mix_alpha constante de 0,20 para Direct.

Los lectores de visión y las tablas de enrutamiento provienen de Bleep R4V1 (MIT); los tensores de imagen específicos por visita omiten la visita 39, mientras que P8R5-C1 conserva el fichero de visión completo de R5T1-Opt, que obtuvo un 96,67 % en el Dataset A. El entrenamiento usó prompts transformados, ejercicios generados, recortes y etiquetas de fuentes como LVIS, COCO, COCO-Stuff, TextOCR, Open Images, CLEVR, DocVQA, UltraChat, Tulu 3, OASST, TyDi QA, FineWeb-Edu, 2WikiMultihopQA, MuSiQue, MQuAKE, PopQA, Wikidata5M, GSM8K, SVAMP, MathQA y CRUXEval. Los objetivos KL de subpreguntas provienen todos de Inkling-2-Mini; no se destilaron logits de profesores externos. Qwen3.5-397B-A17B se usó offline para generar prompts, e Inkling-2-Small generó prompts b5_text para el entrenamiento de a3v24 (padre warm-start de Direct); el reentrenamiento de la fase 8 excluyó b5_text. El conjunto WildSWE-v1 tomó prompts offline de WildChat-4.8M, SWE-smith-trajectories, self-oss-instruct-sc2-exec-filter-50k, hermes-function-calling-v1 y glaive-function-calling-v2.

## Capacidades

- Lectura de activaciones de una sola posición en las visitas 27, 29, 36, 42, 43, 44, 45, 46 y 47 de Inkling-2-Mini.
- Predicción de tokens o conceptos adyacentes o de la respuesta eventual; el autor advierte explícitamente de que no establece una explicación causal del razonamiento del modelo.
- Readouts de imagen que combinan tres lectores por visita mediante la normalización final y la cabeza de salida de Mini; las predicciones de color y de carácter o forma pueden reservar hasta dos posiciones en el top diez.
- Carga perezosa: vision.safetensors para posiciones de imagen y text.safetensors para posiciones de texto.
- Integración con nnsight y con el código Phase 2 del Looped Lens Challenge.
- No es un modelo generativo: no produce texto libre, no hace tool calling ni razonamiento multi-turno por sí mismo.

## Casos de uso

- Investigación de interpretabilidad mecanicista: usar el lector para inspeccionar qué conceptos o tokens predice el estado de Inkling-2-Mini en visitas concretas de un prompt, como paso previo a análisis de circuitos o de representaciones.
- Participación en el Looped Lens Challenge: ejecutar el adaptador con el código Phase 2 para obtener las predicciones evaluadas en el benchmark del reto (Dataset A y WildSWE-v1).
- Análisis de trayectorias de razonamiento en tareas SWE: aplicar los lectores a prompts derivados de SWE-smith-trajectories para observar si las visitas intermedias anticipan la respuesta final en problemas de código.
- Auditoría de respuestas en preguntas multihop: emplear los lectores sobre prompts de 2WikiMultihopQA, MuSiQue o HotpotQA para comparar las predicciones por visita con la respuesta correcta y detectar visitas donde el modelo "ya sabe" la respuesta.
- Análisis de representaciones visuales: usar los readouts de imagen (con el profesor offline de color Qwen2.5-VL-32B) para estudiar cómo Inkling-2-Mini codifica color, forma y carácter en posiciones de imagen.
- Diagnóstico de alineación de componentes: comparar las predicciones del adaptador con las de DirectRegFiLM o con variantes R4V1/R5T1-Opt para validar cambios en el pipeline de lectura antes de publicar una nueva versión.
- Docencia y reproducción de experimentos: servir como ejemplo reproducible de adaptador de interpretabilidad con licencia MIT y dependencias acotadas (nnsight, safetensors).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato numérico del README es que el fichero de visión heredado de R5T1-Opt obtuvo un 96,67 % en el Dataset A del reto; no se proporcionan resultados de P8R5-C1 en ese u otros conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo de adaptadores ocupa 0,7 GB; el requisito real depende de cargar Inkling-2-Mini (tamaño no disponible) más los adaptadores en CPU FP32.
- GPU recomendadas: no disponible. Al ser un adaptador de interpretabilidad sobre un modelo base, la GPU necesaria vendrá determinada por el tamaño de Inkling-2-Mini.
- Cabe en GPU de consumo: no disponible; depende del modelo base.
- Opciones de despliegue: nnsight con el código Phase 2 del Looped Lens Challenge; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un lector de activaciones).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Bleepest/phase2-v2-p8r5-c1 | Adaptador de lectura de activaciones (9 visitas) | No disponible (0,7 GB de repo) | No disponible | 96,67 % en Dataset A para el fichero de visión heredado de R5T1-Opt | MIT (base Apache 2.0) | Hugging Face |
| Bleepest/phase2-v2-r4v1 | Adaptador de lectura de activaciones (origen de visión y enrutamiento) | No disponible | No disponible | No disponible | MIT | Hugging Face |
| Bleepest/phase2-v2-r5t1-opt | Adaptador de lectura de activaciones (origen del fichero de visión completo) | No disponible | No disponible | 96,67 % en Dataset A | MIT | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas fuera de la familia Bleepest.

## Limitaciones y advertencias

- Las predicciones pueden describir contenido adyacente o la respuesta eventual; no constituyen una explicación causal del razonamiento del modelo, según el propio autor.
- No es un modelo generativo ni un chatbot: no debe desplegarse como servicio de inferencia de texto.
- El repositorio excluye el backbone, los registros de entrenamiento, las imágenes, los elementos de evaluación, el estado del optimizador y las credenciales; sin Inkling-2-Mini y el código Phase 2 no es funcional.
- Los tensores de imagen específicos por visita omiten la visita 39; el fichero de visión completo se hereda de R5T1-Opt.
- Los lectores de imagen pueden reservar hasta dos posiciones del top diez a predicciones de color y de carácter o forma, lo que sesga la distribución del ranking.
- El profesor de color Qwen2.5-VL-32B-Instruct solo se usó offline; no hay profesor en inferencia, pero las predicciones de color heredan sus sesgos.
- La licencia MIT cubre la contribución de Bleepest; los trabajos fuente (Inkling-2-Mini Apache 2.0, datasets con licencias ODC-By, CC BY-SA, GPL-3.0, etc.) mantienen sus propios términos y el README no resuelve cómo se aplican a los parámetros aprendidos.
- No hay información sobre idiomas soportados, sesgos ni tasas de alucinación del adaptador; al no generar texto, la alucinación se manifiesta como predicciones de token incorrectas en el ranking.
- El modelo se creó el 19 de diciembre de 2026 y no registra descargas ni likes; no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Bleepest/phase2-v2-p8r5-c1
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Inkling-2-Small: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Looped Lens Challenge: https://ndif.us/looped-lens-challenge/
- Bleep R4V1: https://huggingface.co/Bleepest/phase2-v2-r4v1/tree/df8b7ab0c98df944088732cb4ee249b72f7b3337
- R5T1-Opt: https://huggingface.co/Bleepest/phase2-v2-r5t1-opt/tree/1ee0eb9c95cd1841f142f16e132fb5592ee91694
- Qwen2.5-VL-32B-Instruct: https://huggingface.co/Qwen/Qwen2.5-VL-32B-Instruct
- Qwen3.5-397B-A17B: https://huggingface.co/Qwen/Qwen3.5-397B-A17B
- WildChat-4.8M: https://huggingface.co/datasets/allenai/WildChat-4.8M
- SWE-smith-trajectories: https://huggingface.co/datasets/SWE-bench/SWE-smith-trajectories
- self-oss-instruct-sc2-exec-filter-50k: https://huggingface.co/datasets/bigcode/self-oss-instruct-sc2-exec-filter-50k
- hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- glaive-function-calling-v2: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
- Visual Genome: https://visualgenome.org/
- Open Images: https://storage.googleapis.com/openimages/web/factsfigures.html
- LVIS: https://www.lvisdataset.org/
- ChartQA: https://huggingface.co/datasets/HuggingFaceM4/ChartQA
- DROP: https://huggingface.co/datasets/ucinlp/drop
- HotpotQA: https://hotpotqa.github.io/
- CMUdict: https://github.com/cmusphinx/cmudict/blob/master/LICENSE
- Open Multilingual Wordnet: https://github.com/omwn/omw-data
