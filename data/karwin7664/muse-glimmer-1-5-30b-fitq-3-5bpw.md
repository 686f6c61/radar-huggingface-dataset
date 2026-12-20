# karwin7664/Muse-Glimmer-1.5-30B-FITQ-3.5bpw

## Resumen

Muse-Glimmer-1.5-30B-FITQ-3.5bpw es un checkpoint cuantizado del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicado por el usuario karwin7664 mediante el formato FITQ 1.0 (Fewest-Instruction Trellis Quantization). El objetivo es reducir un modelo de 30.000 millones de parametros a un presupuesto de 20 GiB de VRAM manteniendo una ventana de contexto de 32k, lo que permite ejecutarlo en GPUs de gama profesional con 20 GB como la NVIDIA RTX A4500 (arquitectura Ampere, `sm_86`).

La cuantizacion emplea cuantizacion trellis con un bitrate efectivo de 3,50 bits por peso (bpw), lo que da un tamano de pesos de 15,66 GB y un repositorio de 15,7 GB. El pipeline declarado es `image-text-to-text`, por lo que el modelo base es multimodal de entrada imagen y texto. La relevancia de esta ficha radica en que documenta una alternativa de despliegue portatil para un modelo de 30B que, en precision completa, no cabria en hardware de consumo o de gama de estacion de trabajo.

El checkpoint hereda la licencia Apache 2.0 del modelo original y se distribuye en el formato propietario `.fitq`, que segun la documentacion del autor es neutral respecto al hardware y se ejecuta sin reconversion en CUDA (`sm_70` a `sm_120`) y Apple Metal. No se dispone de informacion sobre el rendimiento en benchmarks ni sobre los datos de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal de 30B; arquitectura interna no documentada en la informacion disponible) |
| Parametros totales | 30B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 32k (objetivo de conversion) |
| Tipos de cuantizacion | FITQ 1.0 con cuantizacion trellis, 3,50 bpw efectivos; KV cache en `q8` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | `.fitq` (FITQ 1.0), 15,66 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base meta-models/Muse-Glimmer-1.5-30B: no se especifica si es un transformer denso, un MoE o una arquitectura hibrida, ni el numero de capas, dimensiones de atencion o tipo de atencion. El pipeline declarado (`image-text-to-text`) indica que el modelo acepta imagenes y texto como entrada y genera texto, pero no se documenta el codificador visual ni el mecanismo de fusion multimodal.

Respecto al proceso de cuantizacion, el checkpoint se genero en la "EPYC2 FITQ Model Factory" (3x Tesla V100, `sm_70`) usando el fork publico `wjsghk7664/fitq-Volta`, derivado de `Morrowmake/fitq` bajo licencia Apache 2.0. La conversion fija tres parametros de asignacion: presupuesto de 20 GiB de VRAM, contexto de 32k y KV cache en `q8`, con modo de calidad `--quality fast`. El autor indica que el formato `.fitq` es determinista y neutral respecto al hardware, de modo que el mismo fichero se ejecuta en CUDA (`sm_80`, `sm_86`, `sm_89`, `sm_90`, `sm_100`, `sm_120`) y Metal sin reconversion. Se incluye verificacion de integridad con `fitq verify PASS` y un fichero `SHA256SUMS.txt`. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni si el modelo base recibio RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato multi-turno, segun el tag `conversational`.
- Comprension de imagenes combinada con texto (pipeline `image-text-to-text`): el modelo recibe imagenes y texto y produce respuestas textuales.
- Ventana de contexto de 32k tokens, adecuada para conversaciones largas y documentos extensos.
- Capacidades de codigo, matematicas y razonamiento: no disponible (no se documentan en la informacion proporcionada).
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas no esta poblado en la ficha de Hugging Face).
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente visual para documentacion tecnica: el modelo puede recibir capturas de diagramas de arquitectura o esquemas de red y responder preguntas sobre ellos en conversaciones multi-turno, aprovechando la ventana de 32k para mantener el contexto de varios documentos.
- Analisis de imagenes en estaciones de trabajo con GPU de 20 GB: al caber en una RTX A4500 con KV cache en `q8`, es adecuado para prototipos de vision por computador asistida por lenguaje en entornos donde no hay acceso a GPUs de centro de datos.
- Atencion al cliente con soporte de imagenes: el modelo puede gestionar conversaciones en las que el usuario adjunta capturas de pantalla de errores o productos y el sistema responde con diagnostico o instrucciones, manteniendo el historial dentro de los 32k tokens.
- Procesamiento de documentos escaneados en local: al ser un checkpoint portatil de 15,66 GB, permite desplegar un pipeline de extraccion y resumen de informacion de imagenes de documentos sin enviar datos a servicios externos, relevante para entornos con requisitos de privacidad.
- Evaluacion comparativa de cuantizaciones: investigadores que necesitan medir la degradacion de calidad de un modelo de 30B a 3,50 bpw frente a precision completa pueden usar este checkpoint como referencia reproducible, dado que el formato es determinista y verificable por SHA-256.
- Despliegue en Apple Silicon: la portabilidad declarada a Metal permite ejecutar el mismo fichero `.fitq` en equipos Mac con memoria unificada suficiente, sin reconversion, para tareas de asistencia multimodal en desarrollo local.
- Integracion en pipelines de investigacion multimodal: el pipeline `image-text-to-text` y la licencia Apache 2.0 facilitan su uso en proyectos academicos y comerciales que requieran un modelo de 30B con entrada de imagen ejecutable en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones multimodales, ni comparaciones con la version sin cuantizar del modelo base. Tampoco se documentan metricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: 20 GiB, segun el presupuesto de conversion declarado, con KV cache en `q8` y contexto de 32k.
- GPU de referencia: NVIDIA RTX A4500 de 20 GB (`sm_86`).
- GPUs compatibles segun el formato: CUDA `sm_70` (Volta, V100), `sm_80` (A100), `sm_86` (RTX 30 y A4500), `sm_89` (RTX 40), `sm_90` (H100), `sm_100` y `sm_120` (Blackwell), ademas de Apple Metal.
- Cabe en GPU de consumo: no disponible con certeza; el presupuesto de 20 GiB supera la VRAM de las RTX 4090 (24 GB, si cabria) y queda por encima de las RTX 3090 (24 GB, si cabria) y de las GPUs de 16 GB (no cabria). No se documenta una variante de menor presupuesto.
- Opciones de despliegue: el checkpoint usa la libreria `fitq` y el runtime FITQ 1.0; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-FITQ-3.5bpw | 30B | 32k | `.fitq` (3,50 bpw) | Apache 2.0 | Checkpoint cuantizado, 15,66 GB, 20 GiB VRAM |
| meta-models/Muse-Glimmer-1.5-30B | 30B | no disponible | no disponible | Apache 2.0 | Modelo base sin cuantizar; requisitos de VRAM no documentados |
| Alternativas de 30B multimodal | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

No se dispone de informacion sobre modelos comparables de la misma categoria (30B multimodales cuantizados a ~3,5 bpw) en el material proporcionado, por lo que la comparativa se limita al modelo base.

## Limitaciones y advertencias

- La cuantizacion a 3,50 bpw con modo `--quality fast` implica una perdida de precision frente al modelo base; no se han publicado evaluaciones que cuantifiquen esa degradacion.
- No hay datos de benchmarks ni de evaluacion de calidad, por lo que no es posible verificar el rendimiento real en tareas de razonamiento, codigo o vision.
- Riesgo de alucinacion: no documentado; es aplicable el riesgo general de los modelos de lenguaje, agravado potencialmente por la cuantizacion agresiva.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se puede garantizar un buen rendimiento fuera del idioma o idiomas de entrenamiento del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el checkpoint deriva de un modelo base cuyos terminos completos deben consultarse en el fichero `LICENSE` del repositorio.
- El formato `.fitq` requiere el runtime FITQ 1.0; no es compatible con ecosistemas estandar como GGUF, safetensors o vLLM sin conversion, lo que limita la integracion en infraestructura existente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue publicado el 20 de diciembre de 2026; no hay evidencia de uso comunitario ni de validacion independiente.
- La verificacion de integridad se declara con `fitq verify PASS` y un SHA-256 truncado en la model card; conviene comprobar el fichero `SHA256SUMS.txt` antes de usar los pesos en produccion.
- No se documenta el comportamiento del modelo con imagenes de alta resolucion ni el coste de tokens de las imagenes dentro de la ventana de 32k.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-FITQ-3.5bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio FITQ: https://github.com/Morrowmake/fitq
- Especificacion del formato FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Fork Volta de FITQ: https://github.com/wjsghk7664/fitq-Volta
