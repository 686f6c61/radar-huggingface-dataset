# abnerh/phonoq-2.0-english

## Resumen

PhonoQ 2.0 English es un modelo de reconocimiento de rasgos fonologicos a nivel de trama para habla en ingles, desarrollado por Abner Hernandez (usuario `abnerh`) en el contexto de una colaboracion academica con la Universidad Friedrich-Alexander de Erlangen-Nuremberg (FAU), segun la autoria del paper asociado. No es un modelo generativo: es un extractor de caracteristicas y clasificador de audio que devuelve, para cada trama acustica, probabilidades sobre cinco familias de rasgos fonologicos (manera, altura vocalica, posterioridad vocalica, punto de articulacion y sonoridad), ademas de una representacion binaria condicional de 22 dimensiones.

El modelo se construye sobre `facebook/wav2vec2-xlsr-53-espeak-cv-ft`, cuyas primeras 20 capas se congelan durante el ajuste fino, y anade una cabeza Conformer (hidden size 512, 2 capas, 4 cabezas). El checkpoint liberado corresponde al run ingles `output_en_512d_conf_e40_a25_new`, epoca 13, con un macro-F1 de validacion de 0,8747. Con 328 millones de parametros totales y un repositorio de 3,2 GB, es un modelo de tamano medio orientado a investigacion fonetica y a pipelines de analisis del habla.

Su relevancia actual reside en que ofrece una alternativa moderna, reproducible y con licencia MIT al sistema PhonoQ original, integrable directamente en `transformers` (con `trust_remote_code=True`) y con compatibilidad de CLI. Resulta util para tareas de analisis fonologico, alineamiento, entrenamiento de sistemas de sintesis y evaluacion de pronunciacion, donde las etiquetas foneticas clasicas no bastan y se necesitan rasgos articulatorios continuos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (XLSR-53) como encoder congelado en sus primeras 20 capas + cabeza Conformer (512 dim, 2 capas, 4 cabezas) |
| Parametros totales | 328.098.198 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio por tramas; ventana dependiente del feature extractor de wav2vec2) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 3,2 GB, incluye `best.ckpt` para la CLI) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/wav2vec2-xlsr-53-espeak-cv-ft`, un encoder auto-supervisado multilingue ya ajustado para reconocimiento de fonemas. Durante el ajuste fino se congelan las primeras 20 capas del encoder y se entrena una cabeza Conformer ligera (hidden size 512, 2 capas, 4 cabezas de atencion) que proyecta las representaciones acusticas a cinco cabezas de clasificacion paralelas: manera (9 clases), altura vocalica (3), posterioridad vocalica (3), punto de articulacion (5) y sonoridad (2). A partir de estas probabilidades se deriva una representacion binaria condicional de 22 dimensiones por trama.

El entrenamiento se realizo sobre habla en ingles y el checkpoint publicado corresponde a la epoca 13 del run `output_en_512d_conf_e40_a25_new`, con un macro-F1 de validacion de 0,8747. El paper asociado (Interspeech 2026) describe el sistema como un marco multilingue de reconocimiento de rasgos fonologicos con modelos de habla auto-supervisados, lo que sugiere que la misma receta se aplico a otros idiomas ademas del ingles. No se detallan en la informacion disponible el numero exacto de horas de audio, la composicion del corpus ni si se emplearon tecnicas de aumento de datos o decodificacion especulativa.

## Capacidades

- Extraccion de rasgos fonologicos a nivel de trama para habla en ingles: manera, altura vocalica, posterioridad vocalica, punto de articulacion y sonoridad.
- Salida de probabilidades por clase en cada una de las cinco familias de rasgos, lo que permite umbralizar o combinar con modelos posteriores.
- Representacion binaria condicional de 22 dimensiones por trama, con orden fijo de rasgos (silencio, oclusiva, nasal, rotica, fricativa, africada, aproximante, lateral, vocal, alta, media, baja, anterior, central, posterior, labial, alveolar, velar, palatal, postalveolar, sorda, sonora).
- Segmentacion implicita de eventos fonologicos: la secuencia de etiquetas por trama permite reconstruir patrones como "africada + vocal + oclusiva + vocal + oclusiva".
- Integracion nativa con `transformers` mediante `AutoModel` y `AutoFeatureExtractor` con `trust_remote_code=True`.
- Compatibilidad con CLI (`phonoq predict`) a traves del fichero `best.ckpt` incluido en el repositorio.
- No soporta tool calling, function calling, agentes, vision, audio generativo ni modo de razonamiento explicito; es exclusivamente un extractor/clasificador de audio.

## Casos de uso

- Analisis fonologico automatizado en investigacion: el modelo permite obtener, trama a trama, la evolucion de rasgos como sonoridad o punto de articulacion en un corpus de habla, lo que facilita estudios de variacion y cambio fonetico sin anotacion manual.
- Evaluacion de pronunciacion en aprendizaje de idiomas: al devolver probabilidades de altura y posterioridad vocalica, se puede comparar la produccion del alumno con la esperada y generar retroalimentacion articulatoria concreta.
- Entrenamiento de sistemas de sintesis de voz: los rasgos fonologicos continuos sirven como etiquetas auxiliares o como entrada para modelos acusticos que necesitan informacion articulatoria, mejorando el control prosodico y la naturalidad.
- Alineamiento fonetico y segmentacion: la secuencia de etiquetas por trama permite segmentar el audio en unidades fonologicas y alinear transcripciones ortograficas con eventos acusticos, util en pipelines de corpus orales.
- Preprocesado para reconocimiento de habla en condiciones adversas: los rasgos fonologicos pueden emplearse como caracteristicas intermedias robustas en sistemas de ASR con ruido o acento marcado.
- Investigacion en trastornos del habla: la representacion de 22 rasgos permite cuantificar desviaciones articulatorias en habla patologica (disartria, apraxia) y comparar con controles sanos.
- Docencia y demostraciones interactivas: la CLI `phonoq predict --pretty` ofrece una vista legible de la evolucion de rasgos por trama, adecuada para clases de fonetica y talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la informacion disponible. El unico dato de rendimiento aportado es el macro-F1 de validacion del checkpoint liberado: 0,8747 (epoca 13, run `output_en_512d_conf_e40_a25_new`). No se proporcionan resultados comparativos en MMLU, HumanEval, GSM8K ni en conjuntos de evaluacion fonetica estandar como TIMIT, ya que el modelo no es generativo y su evaluacion se realiza sobre tareas de clasificacion de rasgos.

| Metrica | Valor |
|---|---|
| Macro-F1 de validacion (checkpoint publicado) | 0,8747 |
| Epoca del checkpoint | 13 |
| Run | `output_en_512d_conf_e40_a25_new` |

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): en torno a 1,3-1,5 GB para los 328 M de parametros, mas memoria para activaciones y el feature extractor.
- VRAM estimada en fp16/bf16: aproximadamente 0,7-0,9 GB de pesos, con overhead adicional segun la longitud del audio procesado.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060 (12 GB), RTX 4060 Ti o RTX 4090 permiten inferencia holgada. En el ambito profesional, A100 o H100 no son necesarias pero funcionan sin problema.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 4 GB de VRAM, e incluso en CPU para audios cortos.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (via `AutoModel`), CLI oficial `phonoq` instalable desde `git+https://github.com/abnerLing/PhonoQ-2.0.git`, y despliegue como servicio mediante FastAPI o similar envolviendo el modelo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al tratarse de un encoder wav2vec2 con cabeza Conformer ligera, se espera un coste proporcional a la duracion del audio, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhonoQ 2.0 English | 328 M | audio por tramas (wav2vec2) | Rasgos fonologicos (22 dim) en ingles | MIT | Hugging Face + CLI |
| PhonoQ original (TAriasVergara/PhonoQ) | no disponible | audio por tramas | Rasgos fonologicos | no disponible | GitHub |
| `facebook/wav2vec2-xlsr-53-espeak-cv-ft` | ~317 M | audio (wav2vec2) | Reconocimiento de fonemas | no disponible en la informacion | Hugging Face |
| `facebook/wav2vec2-large-xlsr-53` | ~317 M | audio (wav2vec2) | Representaciones auto-supervisadas multilingues | no disponible en la informacion | Hugging Face |

La comparacion directa con otros sistemas de rasgos fonologicos (por ejemplo, modelos basados en Allosaurus o en PanPhon) no esta disponible en la informacion proporcionada. Frente a su predecesor PhonoQ, la version 2.0 incorpora una cabeza Conformer y un encoder XLSR-53 ajustado, con un macro-F1 de validacion reportado de 0,8747.

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no se garantiza su comportamiento en otros idiomas aunque el encoder base sea multilingue.
- Es un modelo de clasificacion de rasgos, no generativo: no produce texto, codigo ni respuestas, por lo que no debe evaluarse con benchmarks de LLM.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor; conviene auditar el codigo antes de desplegarlo en produccion.
- El macro-F1 de 0,8747 es de validacion, no de test; el rendimiento real en dominios distintos (acentos, ruido, habla espontanea) puede ser inferior.
- No se documentan sesgos especificos, pero al entrenarse sobre un corpus no detallado en la informacion, puede heredar sesgos de dominio, genero o acento del conjunto de entrenamiento.
- Riesgo de alucinacion en el sentido de asignar rasgos fonologicos incorrectos en tramas ambiguas o de silencio; conviene umbralizar las probabilidades y validar con anotacion humana en aplicaciones criticas.
- La licencia MIT permite uso comercial, pero el modelo depende de un checkpoint base (`facebook/wav2vec2-xlsr-53-espeak-cv-ft`) cuyos terminos no se detallan en la informacion; conviene verificar la licencia del modelo base antes de un despliegue comercial.
- No se especifican requisitos de version de `torch` mas alla de las dependencias del ejemplo (`transformers>=4.35,<6`), ni se documenta cuantizacion, lo que limita el despliegue en entornos con restricciones de memoria muy estrictas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abnerh/phonoq-2.0-english
- Repositorio CLI PhonoQ 2.0: https://github.com/abnerLing/PhonoQ-2.0
- Sistema PhonoQ original: https://github.com/TAriasVergara/PhonoQ
- Modelo base: https://huggingface.co/facebook/wav2vec2-xlsr-53-espeak-cv-ft
- Paper (Interspeech 2026): https://doi.org/10.21437/Interspeech.2026-2735
