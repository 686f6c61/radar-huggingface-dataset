# lemonweed6312/spot-spell-score

## Resumen

Spot, Spell, Score es un sistema multimodal de evaluacion tecnica de patinaje artistico sobre video, desarrollado por el equipo happy-new-bears y presentado en el articulo "Spot, Spell, Score: Rule-Aligned Fine-Grained Figure Skating Assessment". El modelo resuelve tres tareas encadenadas: localizacion temporal de elementos tecnicos (Spot), reconocimiento del nombre exacto del elemento entre un vocabulario cerrado de 205 clases (Spell) y puntuacion tecnica alineada con las reglas ISU (Score).

El pipeline se compone de dos checkpoints PyTorch: un modelo conjunto Spot-Spell que predice intervalos de ejecucion y una de tres categorias gruesas (salto, giro o secuencia) y, dentro de esos intervalos, el nombre exacto del elemento mediante 205 prototipos de texto y un parche de atomos aprendido; y un modelo Score que predice un residual de valor base (BV) y una diferencia de nota por pares, combinados con un banco de ejemplares para obtener notas absolutas. El repositorio ocupa aproximadamente 0,1 GB e incluye pesos, configuraciones, prototipos de texto, vocabulario de etiquetas, matriz de atomos y la tabla Scale of Values de la ISU.

Es relevante porque aborda una tarea de evaluacion deportiva de grano fino con un enfoque alineado con el reglamento (rule-aligned), separando explicitamente localizacion, identificacion y puntuacion, lo que permite auditar cada etapa del pipeline en lugar de producir una puntuacion opaca de extremo a extremo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoints PyTorch; pipeline multimodal de video en dos etapas: Spot-Spell conjunto y Score) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (segun metadatos de la model card) |
| Licencia | no disponible |
| Formato de pesos | checkpoints PyTorch (`.pt`): `checkpoints/spot_spell.pt`, `checkpoints/score.pt`, `exemplars/score_exemplars.pt` |

## Arquitectura y entrenamiento

La model card describe un pipeline de dos modelos. Spot y Spell se entrenan de forma conjunta: Spot localiza intervalos de ejecucion y clasifica en tres categorias gruesas (jump, spin, sequence); Spell reconoce el nombre exacto del elemento dentro de esos intervalos usando 205 prototipos de texto (forma `[205, 2048]`) y 3 prototipos gruesos (`[3, 2048]`), junto con un "atom patch" aprendido. Las descripciones de texto se componen de forma determinista: los saltos combinan raiz de despegue, frase de revoluciones, descripcion de aterrizaje y orden de sub-salto; los giros y secuencias de pasos combinan descripcion de familia con su frase de nivel tecnico; las secuencias coreograficas usan solo la descripcion de familia. La matriz de atomos tiene dimension 205 x 19 y codifica tipo, numero y orden de salto, y atributos y nivel de giro; las filas de secuencia son cero.

El modelo Score se entrena a partir de los intervalos y nombres predichos por Spot y Spell. Para saltos usa valores base Top-3 ponderados por probabilidad; para giros y secuencias usa Top-1. Score predice un residual de BV y una diferencia de nota por pares, y las notas absolutas se obtienen de un banco de ejemplares distribuido por separado (`exemplars/score_exemplars.pt`), con un plan de votacion determinista para el benchmark. El checkpoint de Score usa semilla 65537 y epoca 30; Spot-Spell usa la epoca 64. No se detallan en la informacion disponible el numero de tokens, la composicion del dataset de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Localizacion temporal de elementos tecnicos de patinaje artistico en video (intervalos de ejecucion).
- Clasificacion gruesa en tres categorias: salto, giro y secuencia.
- Reconocimiento del nombre exacto del elemento en un vocabulario cerrado de 205 clases.
- Puntuacion tecnica alineada con el reglamento ISU: residual de valor base y diferencia de nota por pares, con notas absolutas via banco de ejemplares.
- Procesamiento multimodal (video y texto) con prototipos textuales y parche de atomos aprendido.
- Composicion determinista de descripciones textuales de elementos (`compose_descriptions.py`).
- Integracion con la tabla Scale of Values de la ISU (`assets/isu_sov.json`) para calcular puntuaciones de elemento y TES de programa.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, razonamiento multi-paso ni otros idiomas distintos del ingles.

## Casos de uso

- Analisis automatico de programas de competicion: el pipeline localiza cada elemento tecnico en el video y lo identifica con su nombre exacto, lo que permite generar un desglose elemento a elemento de un programa corto o libre sin anotacion manual.
- Asistencia a jueces y tecnicos: Spot-Spell proporciona intervalos y nombres de elementos que un tecnico puede revisar, y Score aporta una estimacion de notas alineada con la Scale of Values para contrastar con la evaluacion humana.
- Formacion y entrenamiento deportivo: entrenadores pueden procesar videos de entrenamiento para obtener un inventario de elementos ejecutados, su nivel tecnico y una estimacion de puntuacion, util para detectar elementos infravalorados o mal ejecutados.
- Investigacion en evaluacion de calidad de acciones (action quality assessment): el modelo sirve como linea base reproducible para tareas de localizacion temporal y evaluacion de calidad en video deportivo, con vocabulario y reglas explicitos.
- Auditoria de puntuaciones: al separar localizacion, identificacion y puntuacion en etapas inspeccionables, permite trazar por que un elemento recibe una nota determinada, algo util en revisiones de resultados o en estudios de sesgo de jueces.
- Procesamiento por lotes de archivos de video: el pipeline se puede ejecutar sobre lotes de programas usando los data loaders y el plan de votacion determinista descritos en la model card, por ejemplo para construir un indice de elementos por programa.
- Prototipado de sistemas de retransmision: las etiquetas de elemento y los intervalos temporales pueden alimentar graficos o subtitulos automaticos en retransmisiones de patinaje artistico.

## Benchmarks y rendimiento

Resultados verificados del checkpoint Score y el banco de ejemplares sobre los 234 programas de test, usando el layout de caracteristicas publicado y las predicciones de Spot-Spell:

| Programas | SRCC | MSE |
|---|---|---|
| Global | 0.929188 | 56.321662 |
| Programa corto | 0.811554 | 32.285785 |
| Programa libre | 0.830330 | 101.722762 |

No se han publicado en la informacion disponible resultados de benchmarks de Spot-Spell por separado (por ejemplo, precision de localizacion temporal o exactitud de reconocimiento de nombres) ni comparaciones con modelos externos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa aproximadamente 0,1 GB, lo que sugiere que los checkpoints son pequenos, pero no se especifica el consumo de memoria en inferencia.
- GPU recomendadas: no disponible. La model card incluye ejemplos de carga y ejecucion en CPU (`device="cpu"`), lo que indica que el modelo puede ejecutarse sin GPU.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; por el tamano del repositorio es plausible que quepa en GPU de consumo, pero no hay datos confirmados.
- Opciones de despliegue: carga directa con PyTorch mediante `load_resources.py` y `modeling_score.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado en la informacion disponible modelos comparables de evaluacion tecnica de patinaje artistico con localizacion temporal, reconocimiento de nombres y puntuacion alineada con la ISU. La comparativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo solo cubre patinaje artistico y un vocabulario cerrado de 205 clases de elementos; no es un modelo de proposito general.
- Sin licencia declarada: la model card no especifica licencia, por lo que el uso comercial y la redistribucion no estan autorizados de forma explicita y deben consultarse con el autor.
- Dependencia de recursos separados: el checkpoint Score requiere el banco de ejemplares y la tabla Scale of Values para producir notas absolutas; cargar solo el checkpoint no es suficiente.
- Dependencia de las predicciones de Spot-Spell: los errores de localizacion o de identificacion de elementos se propagan a la puntuacion.
- Rendimiento desigual entre modalidades: el SRCC baja de 0.929 global a 0.812 en programa corto y 0.830 en programa libre, y el MSE en programa libre (101.7) es mas del triple que en programa corto (32.3).
- Idioma: solo se declara ingles en los metadatos; no hay soporte multilingue documentado.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al tratarse de clasificacion sobre vocabulario cerrado el riesgo es distinto al de un modelo generativo, pero no hay datos de calibracion.
- Sesgos: no se documentan analisis de sesgo por patinador, federacion, calidad de video o condiciones de grabacion.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lemonweed6312/spot-spell-score
- Articulo (referencia arXiv en metadatos): https://huggingface.co/papers/2612.26562
- Codigo: https://github.com/happy-new-bears/spot-spell-score
- Dataset de caracteristicas y anotaciones: https://huggingface.co/datasets/happy-new-bears/spot-spell-score-features
