# EagerBeager/laya-edw-s1

## Resumen

Laya-EDW-S1 (repo `EagerBeager/laya-edw-s1`, version `v0.6.0`) es un modelo de decision no autorregresivo de 321.908.998 parametros (322M), ajustado y calibrado por InfoLabs para el ecosistema de publicacion y MDM semantico de codigo abierto `edw-publisher` y `django-edw`. Se construye sobre `convaiinnovations/laya-multilingual` (`jhu-clsp/mmBERT-base` como encoder mas una cabeza de decision tipada de 2 capas) y resuelve tareas de clasificacion zero-shot sobre cuestionarios dinamicos con opciones de tipo `choice`, `noul` y `score`.

Su relevancia tecnica radica en que no genera texto: evalua un estado JSON/texto contra un cuestionario arbitrario en un unico forward pass, lo que elimina fallos de parseo de JSON y alucinaciones de contenido. En modo ONNX sobre CPU con 12 hilos reporta una latencia p50 de 72,3 ms y p95 de 74,9 ms, con 0 MB de VRAM GPU. Su nicho es la rubrica editorial de medios, el enrutado de taxonomias, el triaje antispam de formularios web sin datos personales (Zero-PII) y el enrutado de intenciones en portales corporativos e institucionales.

La version `v0.6.0` amplia la destilacion al periodismo de revista urbana (8 generos periodisticos, 13 rubricas tematicas y 10 formatos especiales), elevando el acuerdo en articulos de revista urbana retenidos del 53,70% al 80,56% y reduciendo el error de calibracion (ECE) a 0,0559. La licencia es Apache 2.0, con uso comercial permitido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (`jhu-clsp/mmBERT-base`) con cabeza de decision tipada de 2 capas; no autorregresiva (System-One) |
| Parametros totales | 321.908.998 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 8.192 tokens |
| Tipos de cuantizacion | FP32 (ONNX y pesos originales); INT8 en ONNX (`onnx/laya_s1_quant.onnx`, ~872 MB) |
| Idiomas soportados | Ruso, ingles, multilingue (el modelo base cubre mas de 100 idiomas) |
| Licencia | Apache 2.0 (uso comercial permitido) |
| Formato de pesos | Safetensors, ONNX (bundle FP32 e INT8), PyTorch via libreria `laya` |

## Arquitectura y entrenamiento

Laya-EDW-S1 es un modelo de decision no generativo del tipo System-One: recibe un estado estructurado (JSON o texto con campos como titulo, subtitulo, entradilla y cuerpo) y un cuestionario dinámico con criterios, y devuelve respuestas de tipo `choice` (clasificacion multiclase), `noul` (abstencion / no decisivo) y `score` (valoracion). Al ser un unico forward pass, no hay decodificacion autoregresiva ni generacion de texto libre. El backbone es el encoder `jhu-clsp/mmBERT-base`, heredado a traves de `convaiinnovations/laya-multilingual`, sobre el que se anade una cabeza de decision tipada de 2 capas.

El autor reporta un proceso de destilacion multi-dominio y calibracion posterior para reducir el error de calibracion (ECE). Los benchmarks presentados distinguen explicitamente el rendimiento previo a la destilacion en revistas urbanas (53,70% de acuerdo, ECE 0,2697) frente al posterior (80,56% de acuerdo, ECE 0,0559). No se ha publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni la existencia de fases de RLHF o DPO.

## Capacidades

- Clasificacion zero-shot sobre cuestionarios dinamicos con criterios arbitrarios (tipo `choice`).
- Decision con abstencion (`noul`) y puntuacion (`score`) para umbrales calibrados.
- Rubricado editorial de noticias y conformidad `erid` en flujos de redaccion.
- Clasificacion de generos periodisticos de revista urbana (8 generos) y pertenencia a rubricas (13 rubricas tematicas) y formatos especiales (10 formatos).
- Enrutado de taxonomias y de intenciones (4 vias de intencion en formularios web).
- Antispam binario de formularios web sin datos personales (Zero-PII), con F1 = 1.000 y tasa de falsos positivos del 0,0%.
- Triaje de formularios y enrutado departamental.
- Evaluacion de competencias en portales corporativos y curriculums (CV competency sentinel).
- Soporte multilingue (ruso, ingles y multilingue; mas de 100 idiomas en el backbone).
- Ejecucion determinista en ONNX (diferencia maxima de logits de 0,0 entre PyTorch y ONNX FP32).
- Interoperabilidad con el ecosistema `edw-publisher` y `django-edw` mediante worker dedicado en CPU.
- No es un modelo generativo: no produce texto, codigo ni razonamiento verbalizado.

## Casos de uso

- Rubricado editorial en redaccion: evaluar cada noticia o articulo contra una rubrica de genero y tematica en un unico forward pass y marcar desviaciones antes de publicar, con un acuerdo del 89,54% y ECE de 0,0351 sobre 7.197 elementos retenidos.
- Cumplimiento `erid` y trazabilidad de medios: clasificar el contenido frente a criterios regulatorios y de identificacion publicitaria sin generacion de texto, reduciendo el riesgo de errores de parseo en pipelines de conformidad.
- Antispam de formularios de contacto: filtrar consultas en formularios B2B/B2G con F1 = 1.000 y 0,0% de falsos positivos, manteniendo el flujo legitimo sin bloqueo indebido.
- Triaje y enrutado departamental de solicitudes web: clasificar consultas entrantes en 4 vias de intencion (proyecto, prensa, soporte, partnership) con 100% de exactitud reportada sobre 419 casos retenidos.
- Clasificacion de generos de revista urbana: distinguir noticia, reportaje, explicador, entrevista, infografia, tarjetas, fotoreportaje y longread para automatizar la asignacion de plantillas editoriale en un CMS.
- Fijacion de topicos y rubricas en portales de medios: asignar pertenencia a 13 rubricas de estilo de vida, cultura y economia con un 86,48% de acierto reportado.
- Enrutado de pitches y notas de prensa: decidir el destino editorial de comunicados cortos con un 94,31% de exactitud y ECE de 0,0164 sobre 1.574 elementos.
- Evaluacion de competencias en portales de empleo corporativos: puntuar curriculums frente a criterios de competencia con F1 de 0,9630 sobre 96 elementos retenidos.
- Despliegue en servidores sin GPU: ejecutar el worker de `edw-publisher` en CPU con ONNX INT8 (872 MB de modelo, 0 MB de VRAM) para entornos con RAM limitada y sin puertos entrantes.

## Benchmarks y rendimiento

Resultados de evaluacion retenida reportados por el autor para `v0.6.0`:

| Suite de evaluacion | Elementos retenidos | Precision `choice` | Acuerdo | F1 `noul` | ECE |
|---|---:|---:|---:|---:|---:|
| Benchmark multi-tarea global | 9.204 | 94,97% | 90,35% | 0,8577 | 0,0278 |
| Rubricado de redaccion y cumplimiento `erid` | 7.197 | 94,13% | 89,54% | 0,8497 | 0,0351 |
| Enrutado de entradas cortas y pitches | 1.574 | 94,31% | 91,49% | 0,8844 | 0,0164 |
| Triaje de formularios web y enrutado departamental | 419 | 100,0% | 100,0% | 1,0000 | 0,0308 |
| Generos, rubricas y formatos de revista urbana | 1.296 | 86,67% (formatos especiales) / 74,73% (genero 8-vias) | 80,56% | 0,7078 | 0,0559 |
| Sentinel de competencias en portales corporativos y CV | 96 | 88,89% | 96,88% | 0,9630 | 0,0794 |

Notas adicionales de rendimiento:

- Compuerta antispam binaria en formularios web: F1 = 1,000, recall de spam del 100%, tasa de falsos positivos del 0,0% y exactitud del 100,0% en intencion de 4 vias.
- Latencia ONNX CPU con 12 hilos: p50 = 72,3 ms, p95 = 74,9 ms; diferencia maxima de logits de 0,0 entre PyTorch y ONNX FP32.
- Mejora de la destilacion en revista urbana: acuerdo retenido pasa de 53,70% (v0.5.0 zero-shot) a 80,56%; ECE pasa de 0,2697 a 0,0559 (5x menor).

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: 0 MB en modo ONNX CPU; en GPU, el modelo FP32 de 321,9M parametros ocupa aproximadamente 1,3 GB de pesos, mas el overhead de activaciones con contexto de hasta 8.192 tokens.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para FP32/FP16 es suficiente; no se especifican modelos concretos en la informacion disponible.
- GPU de consumo: cabe holgadamente en tarjetas tipo RTX 3060, RTX 4060 Ti o superiores; el modo CPU ONNX esta pensado para entornos sin GPU.
- Opciones de despliegue: worker `edw-publisher-ai-worker` (`pip install "edw-publisher[onnx]"`), ONNX Runtime en CPU, PyTorch/Safetensors mediante la libreria `laya` (`laya.load("EagerBeager/laya-edw-s1")`), `snapshot_download` de `huggingface_hub` para el bundle ONNX.
- Variante INT8: `onnx/laya_s1_quant.onnx` de ~872 MB para maquinas con poca RAM.
- Latencia y throughput: p50 = 72,3 ms y p95 = 74,9 ms por evaluacion en CPU ONNX con 12 hilos; no se reporta throughput de peticiones por segundo.
- Tamano del repositorio en el Hub: 10,5 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Laya-EDW-S1 (`v0.6.0`) | 321,9M | 8.192 tokens | Decision no autorregresiva zero-shot sobre cuestionarios | Apache 2.0 | Hub (`EagerBeager/laya-edw-s1`), ONNX CPU/GPU |
| `convaiinnovations/laya-multilingual` (modelo base) | No disponible | Hasta 8.192 tokens | Base multilingue con cabeza de decision tipada | No disponible en la informacion | Hub |
| `jhu-clsp/mmBERT-base` (backbone) | No disponible | No disponible | Encoder multilingue | No disponible en la informacion | Hub |
| Clasificadores encoder estandar (BERT/XLM-R) | 100M-560M | 512 tokens tipicos | Clasificacion supervisada con etiquetas fijas | Variable segun modelo | Amplia disponibilidad |

La diferencia principal frente a clasificadores encoder convencionales es la evaluacion dinamica de cuestionarios arbitrarios sin reentrenamiento y sin generacion de texto. No hay resultados de benchmarks comparativos publicados en la informacion disponible para modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- Es un modelo de decision y no genera texto; no debe usarse para redaccion, resumen, codigo ni tareas generativas.
- Los benchmarks reportados cubren dominios editoriales, de formularios web y de portales corporativos; no hay evidencia publicada de rendimiento fuera de esos dominios.
- La cobertura linguistica declarada se centra en ruso e ingles con etiqueta multilingue; no hay evaluaciones por idioma en la informacion disponible.
- El backbone declara mas de 100 idiomas, pero el ajuste fino y la calibracion se han realizado con cuestionarios de ejemplo en ruso; pueden existir sesgos de idioma en los criterios.
- Riesgo de alucinacion: nulo en el sentido de generacion de contenido, pero el modelo puede asignar una categoria incorrecta con alta confianza si el cuestionario esta mal definido o es ambiguo; el campo `noul` y el ECE reportado mitigan, no eliminan, este riesgo.
- Las metricas de calibracion (ECE) varian entre conjuntos: 0,0164 en enrutado de pitches frente a 0,0794 en competencias de CV; conviene aplicar umbrales especificos por caso de uso.
- Licencia Apache 2.0: uso comercial permitido; las etiquetas del Hub no imponen restricciones adicionales conocidas, pero las dependencias del ecosistema `edw-publisher` y `django-edw` deben verificarse por separado.
- El modelo esta construido sobre un backbone de terceros con licencia no detallada en la informacion disponible; conviene auditar la licencia de `jhu-clsp/mmBERT-base` y de `convaiinnovations/laya-multilingual` antes de produccion.
- El repo tiene 0 descargas y 0 likes, con fecha de creacion el 20 de diciembre de 2026; es una publicacion reciente con poca validacion externa en el Hub.
- Los resultados de evaluacion son los reportados por el autor; no se han publicado evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EagerBeager/laya-edw-s1
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Backbone: https://huggingface.co/jhu-clsp/mmBERT-base
- Repositorio `edw-publisher`: https://github.com/infolabs/edw-publisher
- Repositorio `django-edw`: https://github.com/infolabs/django-edw
- Sitio del autor (InfoLabs): https://infolabs.ru
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
