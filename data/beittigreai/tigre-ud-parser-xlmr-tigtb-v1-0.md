# BeitTigreAI/tigre-ud-parser-xlmr-tigtb-v1.0

## Resumen

Tigre UD parser (XLM-R base, MaChAmp, UD_Tigre-TigTB v1.0) es un modelo de etiquetado de tokens especializado en el análisis sintáctico y morfológico del tigré (ትግሬ, ISO 639-3 `tig`), una lengua semítica de Eritrea escrita en alfabeto ge'ez. Lo desarrolla BeitTigreAI y resuelve el problema de asignar a cada palabra de una oración su categoría gramatical (UPOS), sus rasgos morfológicos (FEATS), su lema y su cabeza y relación de dependencia dentro de un árbol de Universal Dependencies.

Se construye mediante ajuste fino de XLM-R base (FacebookAI/xlm-roberta-base) con el kit de herramientas MaChAmp sobre las 1.531 oraciones de UD_Tigre-TigTB v1.0, el primer treebank UD de tigré. Es relevante porque cubre un idioma de bajos recursos que apenas cuenta con herramientas de procesamiento del lenguaje natural: ofrece un único modelo que produce anotación completa de dependencias y morfología en lugar de requerir varios sistemas independientes.

El modelo tiene 1,1 GB de tamaño de repositorio y se distribuye como objeto PyTorch serializado (`model.pt`) propio de MaChAmp, no como modelo estándar de `transformers`. La longitud de contexto no está especificada en la información disponible, aunque hereda la ventana del encoder XLM-R base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-R base, fine-tuned) con cabeceras MaChAmp para lemma, UPOS, FEATS y dependencias |
| Parametros totales | No disponible (heredados de XLM-R base; no se indica cifra en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye en `model.pt` en precisión de entrenamiento; no se documentan cuantizaciones) |
| Idiomas soportados | Tigré (`tig`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | `model.pt` (pickled PyTorch, formato MaChAmp); no se ofrece safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de XLM-R base como encoder y añade cabeceras de tarea de MaChAmp para cuatro objetivos simultáneos: lema (`string2string`), UPOS (`seq`), FEATS (`seq`) y dependencias (`dependency`). Se entrenó durante 60 épocas con los parámetros por defecto de MaChAmp (semilla 13) en una NVIDIA A100 de 40 GB, con un tiempo de entrenamiento aproximado de 10 minutos. La configuración exacta y los vocabularios de etiquetas se conservan en `dataset-configs.json`, `params-config.json` y `vocabularies/`.

Los datos de entrenamiento son las 1.531 oraciones (18.105 palabras) de UD_Tigre-TigTB v1.0, eliminando las líneas de multiword tokens: 221 oraciones traducidas del conjunto de test de UD_Tigrinya-TiTB y 1.310 oraciones procedentes de los datos SMOL inglés-tigré. Según la model card, añadir las 221 oraciones de tigriña de UD_Tigrinya-TiTB no mejoró a XLM-R, por lo que el modelo final usa solo datos de tigré. En los mismos folds, XLM-R base superó claramente a mmBERT-base en análisis de dependencias (LAS 73,6 frente a 70,4-71,4), mientras que mmBERT fue ligeramente mejor en rasgos y lemas. No se menciona uso de RLHF ni DPO.

Una particularidad técnica importante es que el parser opera sobre palabras sintácticas UD, no sobre tokens en bruto: los clíticos y afijos con función sintáctica propia (el artículo/marcador relativo ለ-, preposiciones como እት-, እብ-, እግል-, ምን-, ዲብ-, la conjunción ወ-, el negador ኢ-, sufijos pronominales y el enclítico -መ) deben llegar separados. El modelo no segmenta por sí mismo; se recomienda usar antes un segmentador de tigré como tigmorph.

## Capacidades

- Etiquetado UPOS (categoría gramatical) para cada palabra sintáctica de la oración.
- Predicción de rasgos morfológicos (Gender, Number, Person, Aspect, Mood, entre otros).
- Lematización de las palabras de la oración.
- Análisis de dependencias: asignación de cabeza y relación de dependencia (árbol UD completo).
- Procesamiento de texto en alfabeto ge'ez para la lengua tigré.
- Entrada en texto plano (una oración por línea, palabras separadas por espacios) o en formato CoNLL-U mediante `parse_tigre.py --conllu`.
- Ejecución en GPU cuando hay una visible (`--device -1` para CPU).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades de agente: es un modelo discriminativo de etiquetado de tokens.

## Casos de uso

- Anotación lingüística asistida de corpus en tigré: el modelo produce UPOS, FEATS, lemas y árboles de dependencias en formato CoNLL-U, lo que acelera la creación de nuevos treebanks o la ampliación de UD_Tigre-TigTB con revisión humana posterior.
- Extracción de relaciones sintácticas para búsqueda y análisis: a partir del árbol de dependencias se pueden identificar sujetos, objetos y modificadores en textos en tigré para construir índices o consultas lingüísticas.
- Enseñanza y documentación del tigré: los árboles y etiquetas generados sirven como material de análisis gramatical para lingüistas y materiales didácticos, teniendo en cuenta que lemas y rasgos de formas verbales raras deben validarse con un analizador morfológico como tigmorph.
- Preprocesamiento para otros sistemas de PLN en tigré: la salida CoNLL-U (palabras sintácticas segmentadas, lemas y categorías) puede alimentar modelos posteriores de traducción, recuperación de información o normalización de texto.
- Análisis morfosintáctico en pipelines de investigación: integrado en scripts de evaluación o en flujos de anotación automática con MaChAmp, permite procesar lotes de oraciones en GPU y comparar anotaciones entre versiones del treebank.
- Detección de estructuras nominales y verbales en documentos: las etiquetas UPOS y las relaciones de dependencia permiten filtrar y clasificar fragmentos de texto por estructura gramatical en corpus de tigré de dominio general.

## Benchmarks y rendimiento

Resultados de validación cruzada de 5 folds (cada fold entrena con ~1.100 oraciones, selecciona la mejor época con ~120 oraciones de desarrollo y evalúa con ~306 oraciones no vistas; script oficial `conll18_ud_eval.py`, palabras sintácticas de referencia):

| Metrica | Media ± desviacion tipica (5 folds) |
|---|---|
| UPOS | 92,66 ± 0,41 |
| UFeats | 86,87 ± 0,58 |
| Lemmas | 85,68 ± 0,72 |
| UAS | 80,77 ± 0,42 |
| LAS | 74,14 ± 0,65 |

Comparaciones reportadas en la model card:

| Modelo / referencia | Metrica | Valor |
|---|---|---|
| Este modelo (XLM-R base, MaChAmp) | LAS | 73,6 (en los mismos folds, antes de una pasada final de consistencia) |
| mmBERT-base (mismo pipeline) | LAS | 70,4-71,4 |
| Etiquetador solo UPOS (mmBERT-base) | UPOS | 93,04 ± 0,26 |
| Baseline de etiqueta más frecuente | UPOS | 78,20 |

Advertencia de la model card: no evaluar el modelo sobre UD_Tigre-TigTB, ya que se entrenó con todo el treebank; para resultados honestos deben usarse los valores de validación cruzada o un conjunto de test nuevo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 1,1 GB y el encoder es XLM-R base, por lo que la inferencia cabe con holgura en GPU de consumo, aunque no se documenta una cifra concreta.
- GPU de entrenamiento documentada: 1 × NVIDIA A100 40 GB, ~10 minutos para 60 épocas.
- GPU recomendadas para inferencia: no se especifican; el script admite GPU visible y también CPU con `--device -1`.
- Compatibilidad con GPU de consumo: no se indica explícitamente; por el tamaño del encoder (XLM-R base) es esperable que quepa en GPU de consumo, pero no hay datos confirmados en la model card.
- Opciones de despliegue: MaChAmp (commit `4db790b`) con `transformers` por debajo de la versión 5, instalado en un entorno separado mediante `setup.sh`; el script `parse_tigre.py` gestiona la inferencia. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (misma tarea) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (XLM-R base + MaChAmp, tigré) | No disponible (XLM-R base fine-tuned) | No disponible | LAS 74,14 ± 0,65; UPOS 92,66 ± 0,41 (CV 5 folds) | CC BY-SA 4.0 | Hugging Face (BeitTigreAI) |
| mmBERT-base (mismo pipeline, tigré) | No disponible | No disponible | LAS 70,4-71,4; mejor en FEATS y lemas que XLM-R | No disponible | No disponible en la información proporcionada |
| Etiquetador UPOS solo (mmBERT-base, tigré) | No disponible | No disponible | UPOS 93,04 ± 0,26 (solo UPOS, sin dependencias ni lemas) | No disponible | No disponible en la información proporcionada |
| Baseline de etiqueta más frecuente | No aplica | No aplica | UPOS 78,20 | No aplica | Referencia interna |

## Limitaciones y advertencias

- Conjunto de entrenamiento pequeño (1.531 oraciones, 18.105 palabras): se espera menor precisión en géneros ausentes del treebank (poesía, diálogo, texto técnico) y en oraciones largas.
- Confusión sujeto-objeto como error más frecuente: el tigré no marca el caso, por lo que el parser depende del orden de palabras, la concordancia y el significado; las frases con እግል (objeto definido, destinatario o "para") son la siguiente fuente de error.
- Lemas y rasgos de formas verbales raras suelen ser incorrectos (por ejemplo, ንትሃገ "hablamos" recibe un análisis de tercera persona); para tareas de anotación se recomienda tomar lemas y rasgos de un analizador morfológico como tigmorph y usar el parser para el árbol.
- Otras confusiones comunes: adjetivo frente a modificador nominal (amod/nmod), auxiliar frente a cópula y los dos usos de ለ (artículo frente a marcador relativo).
- El modelo no segmenta palabras: requiere un segmentador previo de tigré para producir palabras sintácticas UD.
- No evaluar sobre UD_Tigre-TigTB: el modelo se entrenó con todo el treebank y los resultados serían inflados.
- `model.pt` es un objeto PyTorch serializado que ejecuta código Python al cargarse: debe cargarse solo desde este repositorio y con la versión de MaChAmp indicada (commit `4db790b`).
- Licencia CC BY-SA 4.0: permite uso comercial, pero exige atribución y compartir las obras derivadas bajo la misma licencia; conviene revisar las obligaciones de "share-alike" en productos derivados.
- Requiere `transformers` por debajo de la versión 5 para funcionar con MaChAmp.
- Riesgo de alucinación no aplica en el sentido generativo (es un modelo discriminativo), pero sí existe riesgo de etiquetas incorrectas en entradas fuera de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BeitTigreAI/tigre-ud-parser-xlmr-tigtb-v1.0
- Modelo base XLM-R base: https://huggingface.co/FacebookAI/xlm-roberta-base
- MaChAmp (repositorio): https://github.com/machamp-nlp/machamp
- Segmentador tigmorph: https://github.com/beshir-a-Ibrahim/tigmorph
- Universal Dependencies (proyecto): https://universaldependencies.org/
