# abnerh/phonoq-2.0-multilingual

## Resumen

PhonoQ 2.0 Multilingual es un modelo de reconocimiento de rasgos fonologicos a nivel de frame para voz multilingue, desarrollado por Abner Hernandez (usuario `abnerh`) en colaboracion con investigadores de la Friedrich-Alexander-Universitat Erlangen-Nurnberg, segun la cita del paper de Interspeech 2026. El modelo devuelve, para cada frame de audio, probabilidades fonologicas desglosadas en cinco dimensiones (modo de articulacion, altura vocalica, posterioridad vocalica, punto de articulacion y sonoridad), ademas de una representacion dura condicional de 22 caracteristicas por frame.

Se trata de la sucesion modernizada del sistema PhonoQ original y esta construido sobre una arquitectura de tipo wav2vec2 con codigo personalizado de Transformers, con 328.098.198 parametros totales. Resuelve el problema de la extraccion de rasgos fonologicos interpretables a partir de senal acustica cruda, sin necesidad de transcripcion fonetica manual, y lo hace de forma multilingue para ingles, espanol, aleman y checo.

Su relevancia actual radica en que ofrece una representacion fonologica intermedia reutilizable para tareas de analisis del habla, evaluacion de pronunciacion, investigacion fonetica computacional y sistemas de diagnosis asistida, con licencia MIT y un peso de repositorio de 4,8 GB. No es un modelo generativo: es un extractor de caracteristicas y un clasificador de audio a nivel de frame.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (backbone de speech self-supervised) con cabezas de clasificacion fonologica y codigo personalizado de Transformers |
| Parametros totales | 328.098.198 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio por frames; ventana dependiente del feature extractor) |
| Tipos de cuantizacion | no disponible (solo se documentan pesos safetensors en precision original) |
| Idiomas soportados | en, es, de, cs |
| Licencia | MIT |
| Formato de pesos | safetensors (mas un `best.ckpt` para compatibilidad con la CLI de PhonoQ) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de tipo wav2vec2: un encoder convolucional que transforma la forma de onda en una secuencia de representaciones latentes por frame, seguido de un transformer que modela contexto temporal, y sobre el que se anaden cabezas de clasificacion para cada familia de rasgos fonologicos. Las salidas son cinco distribuciones de probabilidad por frame (modo con 9 clases, altura vocalica con 3, posterioridad vocalica con 3, punto de articulacion con 5 y sonoridad con 2) mas un vector duro condicional de 22 dimensiones que codifica conjuntamente todos los rasgos. La dimension 22 se obtiene de la concatenacion logica de las etiquetas: silencio, oclusiva, nasal, rotica, fricativa, africada, aproximante, lateral, vocal, alta, media, baja, anterior, central, posterior, labial, alveolar, velar, palatal, postalveolar, sorda y sonora.

El entrenamiento se apoya en modelos de voz auto-supervisados y se describe en el paper "Multilingual Phonological Feature Recognition with Self-Supervised Speech Models" (Interspeech 2026). La model card no detalla el numero exacto de horas de audio, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO (no procede en un modelo discriminativo de este tipo). La innovacion principal es la descomposicion de la salida en rasgos fonologicos interpretables y condicionalmente coherentes, en lugar de una unica etiqueta de fonema, lo que permite analizar fonemas no vistos en entrenamiento (el ejemplo de la model card con el frances /stasjɔ̃/ muestra como el modelo descompone un fonema nasal no entrenado en una vocal mas un tramo nasal).

## Capacidades

- Extraccion de rasgos fonologicos por frame a partir de audio crudo, con probabilidades calibradas por familia de rasgos.
- Clasificacion de modo de articulacion en 9 clases (silencio, oclusiva, nasal, rotica, fricativa, africada, aproximante, lateral, vocal).
- Clasificacion de altura vocalica (alta, media, baja) y posterioridad vocalica (anterior, central, posterior).
- Clasificacion de punto de articulacion en 5 clases (labial, alveolar, velar, palatal, postalveolar).
- Clasificacion de sonoridad (sorda, sonora).
- Generacion de una representacion dura condicional de 22 dimensiones por frame, lista para usar como features en modelos posteriores.
- Capacidad multilingue para ingles, espanol, aleman y checo.
- Generalizacion parcial a fonemas no vistos en entrenamiento mediante descomposicion en rasgos (documentada con un ejemplo en frances).
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: es un modelo discriminativo de audio, no un LLM.
- No soporta vision, audio generativo ni modo thinking.

## Casos de uso

- Investigacion fonetica computacional: el modelo permite obtener, para cada frame de una grabacion, la probabilidad de cada rasgo articulatorio, lo que facilita estudios cuantitativos de coarticulacion, reduccion vocalica o variacion dialectal sin transcripcion manual.
- Evaluacion de pronunciacion en aprendizaje de idiomas: al comparar las secuencias de rasgos fonologicos producidas por el alumno con las esperadas para una frase objetivo, se pueden generar retroalimentacion especifica sobre punto de articulacion o sonoridad erroneos.
- Analisis de habla patologica: la representacion de 22 rasgos por frame sirve como entrada para clasificadores de disartria, apraxia o trastornos fonologicos, ya que captura desviaciones articulatorias finas que un transcriptor de fonemas podria absorber.
- Preprocesado para sistemas de reconocimiento de voz en lenguas de bajos recursos: los rasgos fonologicos pueden usarse como caracteristicas intermedias para adaptar o aumentar modelos ASR en idiomas con pocos datos etiquetados.
- Segmentacion y alineamiento fonologico: la salida por frame con etiquetas de modo permite localizar fronteras entre segmentos (por ejemplo, detectar el inicio de una oclusiva o el tramo nasal de una vocal nasalizada) sin necesidad de un alineador forzado externo.
- Analisis de calidad de grabacion y deteccion de silencio: la clase "silencio" y la mascara de atencion permiten recortar regiones no verbales y filtrar segmentos utiles en pipelines de corpus.
- Herramienta docente en linguistica: la CLI `phonoq predict` con salida `--pretty` facilita generar ejemplos visuales de rasgos fonologicos para clases o materiales didacticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 328 millones de parametros en precision fp32, los pesos ocupan aproximadamente 1,3 GB; en fp16, unos 0,66 GB. A esto hay que sumar activaciones y el estado del encoder para audios largos, por lo que se recomienda reservar al menos 2-3 GB de VRAM para uso comodo en fp32.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente. Una RTX 3060 de 12 GB, RTX 4060 Ti, RTX 4070 o RTX 4090 pueden ejecutar el modelo sin problemas; en el ambito profesional, A100 o H100 no son necesarias pero funcionan.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas de VRAM; tambien puede ejecutarse en CPU para audios cortos, aunque con mayor latencia.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido por el codigo personalizado), la CLI oficial `phonoq` instalable desde `git+https://github.com/abnerLing/PhonoQ-2.0.git`, y `best.ckpt` para compatibilidad con el flujo original de PhonoQ. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos y no aplican a este caso.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PhonoQ 2.0 Multilingual | 328 M | no disponible | en, es, de, cs | Rasgos fonologicos por frame | MIT | Hugging Face |
| PhonoQ original (TAriasVergara) | no disponible | no disponible | no disponible | Rasgos fonologicos | no disponible | GitHub |
| wav2vec2-base (Meta) | 95 M | no disponible | multilingue (segun checkpoint) | Representaciones de voz auto-supervisadas | MIT / Apache-2.0 segun checkpoint | Hugging Face |
| Wav2Vec2-BERT (Meta) | 580 M | no disponible | multilingue | Representaciones de voz | MIT | Hugging Face |

La comparativa con modelos de la misma categoria es limitada porque PhonoQ 2.0 no compite con ASR ni con LLMs, sino con extractores de rasgos fonologicos, un nicho con pocos modelos publicos. Frente a los backbones wav2vec2 puros, la diferencia es que PhonoQ 2.0 anade cabezas supervisadas que producen directamente etiquetas fonologicas interpretables, mientras que los backbones solo ofrecen representaciones latentes que requieren un clasificador posterior.

## Limitaciones y advertencias

- El modelo no distingue vocales nasales de orales de forma explicita; la model card reconoce esta limitacion y muestra como, en el ejemplo con frances, una vocal nasal se descompone en un tramo vocalico mas un tramo nasal.
- Solo se ha entrenado para ingles, espanol, aleman y checo; el rendimiento en otros idiomas no esta garantizado y puede degradarse, como se observa en el ejemplo con frances.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor; conviene auditar el codigo antes de desplegarlo en produccion.
- No es un modelo generativo: no puede usarse para transcripcion, sintesis ni dialogos; su salida son probabilidades y vectores de rasgos.
- La calibracion de las probabilidades no se documenta en la model card, por lo que no se recomienda usarlas como confianza absoluta sin validacion en el dominio objetivo.
- El repositorio incluye `best.ckpt` ademas de los pesos safetensors, lo que aumenta el tamano del repo (4,8 GB) y puede complicar el despliegue en entornos con almacenamiento limitado.
- No se documentan sesgos demograficos, de acento ni de genero; al ser un modelo entrenado con voz, es probable que herede sesgos de los corpus utilizados, pero no se cuantifican.
- La licencia MIT permite uso comercial, pero el paper y la model card no detallan restricciones adicionales sobre los datos de entrenamiento; conviene revisar el paper de Interspeech 2026 antes de un despliegue comercial.
- La fecha de creacion (2026-01-08) y la referencia a Interspeech 2026 indican que el modelo es muy reciente y tiene pocas descargas (70) y likes (2), por lo que la validacion por parte de la comunidad es todavia escasa.

## Enlaces

- Hugging Face: https://huggingface.co/abnerh/phonoq-2.0-multilingual
- Repositorio de la CLI PhonoQ 2.0: https://github.com/abnerLing/PhonoQ-2.0
- Repositorio del PhonoQ original: https://github.com/TAriasVergara/PhonoQ
- Paper (Interspeech 2026): https://doi.org/10.21437/Interspeech.2026-2735
