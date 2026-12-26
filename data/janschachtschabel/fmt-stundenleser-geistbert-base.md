# JanSchachtschabel/fmt-stundenleser-geistbert-base

## Resumen

`fmt-stundenleser-geistbert-base` es un modelo de clasificación de texto en alemán desarrollado por JanSchachtschabel que lee una descripción breve de una lección o actividad de aprendizaje y predice 20 rasgos didácticos en una sola pasada: punto de partida, objeto de trabajo, forma principal de actividad, producto de la sesión, función en la unidad, agrupamiento social, nivel educativo, área de conocimiento, nivel de Bloom, enfoque pedagógico, secuencia FMT y otros. Está construido sobre `GeistBERT/GeistBERT_base` y se distribuye con licencia MIT, pesos en safetensors y una versión ONNX para ejecución en CPU.

El modelo es el componente de lectura local de la herramienta *Szenariobaukasten*, basada en la Facetted Taxonomy of Teaching Methods (FMT), y resuelve la tarea de anotar automáticamente planificaciones docentes sin depender de un LLM generativo. Su relevancia radica en que combina 20 cabeceras de clasificación (multiclase y multilabel) sobre un transformer base pequeño, lo que permite inferencia en CPU con baja latencia y trazabilidad completa de código, scripts de entrenamiento y predicciones de test en el repositorio del proyecto.

La arquitectura es un transformer encoder BERT derivado de GeistBERT base, con contexto típico de 512 tokens (no confirmado en la información disponible), y soporta alemán como único idioma. El repositorio ocupa 1,3 GB e incluye los pesos en dos formatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (base de GeistBERT/GeistBERT_base) |
| Parametros totales | no disponible (modelo base de tipo "base", cifra exacta no publicada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX (optimizado para CPU); no se detallan otras variantes |
| Idiomas soportados | Alemán (de) |
| Licencia | MIT |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo es un clasificador multi-cabecera sobre `GeistBERT/GeistBERT_base`, un transformer encoder preentrenado en alemán. Sobre la representación del encoder se añaden 20 cabeceras de clasificación que se entrenan de forma multitarea y, en varios casos, multilabel: cabeceras como `ausgangspunkt`, `arbeitsgegenstand`, `hauptarbeitsform`, `stundenprodukt`, `stundenfunktion`, `sozialform`, `vorlauf`, `zielart`, `handlung` (26 clases `act.*`), `kette` (38 secuencias FMT), `bildungsstufe`, `fachbereich`, `planungsprofil`, `lernzielniveau`, `vorwissen`, `anleitung` devuelven exactamente una clase, mientras que `fach` (60 clases), `weltbezug`, `repraesentation` y `ansatz` pueden devolver varias o ninguna.

El entrenamiento se realizó en alemán sobre descripciones de lecciones y actividades de aprendizaje; el autor publica scripts de entrenamiento, protocolo y predicciones de test en el repositorio del proyecto. La model card cita como conjunto de evaluación real 470 planificaciones de lección de WirLernen, aunque no se especifica aquí el número total de tokens, la composición completa del dataset ni si se empleó RLHF o DPO (no aplicable habitualmente en clasificación, pero no confirmado). Los resultados publicados corresponden a la semilla 42 y a casos no usados en entrenamiento.

## Capacidades

- Clasificación simultánea de 20 rasgos didácticos en una sola pasada sobre descripciones breves de lecciones en alemán.
- Cabeceras multiclase (una etiqueta obligatoria) y multilabel (varias o ninguna): `fach`, `weltbezug`, `repraesentation` y `ansatz` son multilabel.
- Etiquetado de nivel educativo (`primar`, `sek1`, `sek2`, `berufsbildung`, `hochschule`, `erwachsenenbildung`), área de conocimiento, contexto de planificación y nivel de Bloom.
- Predicción de la secuencia FMT más adecuada entre 38 opciones (`kette`) y de la acción de aprendizaje principal entre 26 clases `act.*`.
- Ejecución en CPU sin necesidad de GPU ni de un LLM generativo.
- Distribución en ONNX para despliegue ligero e inferencia determinista.
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso; es un clasificador puro.

## Casos de uso

- Anotación automática de planificaciones docentes: dado un texto breve en alemán que describe una lección, el modelo asigna en una pasada los 20 rasgos FMT, lo que permite poblar bases de datos curriculares sin intervención manual.
- Alimentación del *Szenariobaukasten*: el modelo actúa como lector local de la herramienta de planificación, de modo que el usuario describe su idea de lección y el sistema recibe las facetas estructuradas para recomendar secuencias y métodos.
- Búsqueda y filtrado de materiales didácticos: indexar un catálogo de descripciones de lecciones por nivel educativo, área de conocimiento, nivel de Bloom o enfoque pedagógico y permitir consultas facetadas.
- Análisis curricular a escala: procesar lotes de planificaciones de centros o administraciones educativas para medir cobertura de competencias, distribución de niveles de Bloom y presencia de enfoques como indagación o trabajo cooperativo.
- Control de calidad de programaciones: detectar incoherencias (por ejemplo, nivel de Bloom declarado frente al predicho) y marcar revisiones antes de publicar una programación.
- Investigación en didáctica: etiquetar corpus de planificaciones para estudios cuantitativos sobre métodos de enseñanza, sin coste de API ni dependencia de modelos generativos.
- Despliegue en entornos con recursos limitados: al ejecutarse en CPU vía ONNX, puede integrarse en servicios escolares internos o aplicaciones de escritorio sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona un conjunto de evaluación real de 470 planificaciones de lección de WirLernen y resultados en porcentaje para la semilla 42, pero las cifras concretas no están incluidas en los datos proporcionados.

## Requisitos de hardware

- Inferencia en CPU: el autor indica explícitamente que el modelo funciona en una CPU normal sin LLM; el repositorio ocupa 1,3 GB con safetensors y ONNX.
- VRAM estimada: no disponible con cifra oficial; para un transformer de tipo base en fp32 se sitúa en el orden de 1-2 GB, y bastante menos en ONNX o cuantizado (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no se especifican; cualquier GPU consumer es suficiente y probablemente innecesaria dado el diseño para CPU.
- Cabe en GPU consumer: sí, con amplio margen (RTX 3060 o superior sobran; también en CPU).
- Opciones de despliegue: `transformers` (clasificación multitarea), `onnxruntime` para la versión ONNX, y despliegue en servidores ligeros; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fmt-stundenleser-geistbert-base | Clasificador multitarea sobre GeistBERT base | Alemán | no disponible | MIT | Hugging Face (repo de 1,3 GB) |
| GeistBERT/GeistBERT_base | Transformer encoder preentrenado | Alemán | no disponible | no disponible en esta ficha | Hugging Face |
| Modelos de clasificación de texto alemán basados en BERT (p. ej., GBERT base) | Encoders genéricos, requieren ajuste propio | Alemán | no disponible | variable | Hugging Face |

La comparativa directa con clasificadores didácticos equivalentes no está disponible; este modelo es específico de la taxonomía FMT y no se conocen alternativas públicas con las mismas 20 cabeceras.

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgo; el modelo se entrena con planificaciones reales, por lo que puede heredar sesgos de los materiales de origen y de las taxonomías utilizadas.
- Riesgo de alucinación: al ser un clasificador, no genera texto, pero puede asignar etiquetas incorrectas o forzadas cuando la descripción es ambigua; en cabeceras multiclase siempre devuelve una etiqueta aunque no haya evidencia clara.
- Idioma: solo alemán; no debe esperarse rendimiento en otros idiomas.
- Contexto: la longitud máxima no está documentada; descripciones largas pueden verse truncadas.
- Licencia MIT: permite uso comercial y modificación, pero conviene conservar el aviso de copyright y revisar las condiciones del modelo base GeistBERT.
- Producción: el modelo está orientado a un dominio muy concreto (taxonomía FMT) y las etiquetas de salida son en alemán; requiere mapeo explícito a la taxonomía del proyecto y versionado de `koepfe.json` para interpretar correctamente el orden de las salidas.
- Sin métricas publicadas en esta ficha: antes de usarlo en producción conviene reproducir la evaluación en el conjunto de 470 planificaciones citado.

## Enlaces

- Hugging Face: https://huggingface.co/JanSchachtschabel/fmt-stundenleser-geistbert-base
- Repositorio del proyecto: https://github.com/janschachtschabel/Facettierte-Methodentaxonomie
- Modelo base: https://huggingface.co/GeistBERT/GeistBERT_base
