# listeningpost/LP-Cyber-31B-Vision

## Resumen

LP-Cyber-31B-Vision es un modelo de decisión tipado orientado a ciberseguridad desarrollado por Listening Post. Se construye mediante Weight-Space Programming sin retropropagación (fusiones de capas enrutadas, no opuestas y preservadoras de norma para texto; fusiones coherentes de todas las zonas con guardas estrictas de compatibilidad coseno por tensor para visión) sobre especialistas de decisión en ciberseguridad de peso abierto con la misma base.

El modelo parte del checkpoint fundacional google/gemma-4-31B-it y del ancla listeningpost/decidevision31b, e integra los especialistas PelaAI/KnowLine-31B-Gen1 y MachinePulseAI/karpo-decision-31B mediante la receta de fusión ganadora knowline_karpo_a07. Cuenta con 31.273.088.876 parámetros y se distribuye bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones de tipo copyleft.

Su relevancia radica en que ocupa la categoría "Large (>=20B, US Apache-2.0)" dentro del track Vision de Cyber-Jev-Bench, con una mejora de +0.82 puntos sobre el ancla en el panel Stratified Vision 0.3 (78.53 frente a 77.71). El repositorio ocupa 125.1 GB y está publicado el 28 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de google/gemma-4-31B-it (no se detallan mas detalles en la informacion disponible) |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: se obtiene mediante Weight-Space Programming sin retropropagación a partir de google/gemma-4-31B-it y del ancla listeningpost/decidevision31b. La receta aplicada, knowline_karpo_a07, combina dos especialistas de decisión en ciberseguridad de peso abierto: PelaAI/KnowLine-31B-Gen1 y MachinePulseAI/karpo-decision-31B.

Para la vertiente de texto se emplea una fusión de capas enrutadas, no opuestas y preservadora de norma; para la vertiente de visión se aplica una fusión coherente de todas las zonas con guardas estrictas de compatibilidad coseno por tensor. No se ha publicado informacion sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Toma de decisiones tipadas en el dominio de ciberseguridad (decision model).
- Evaluacion visual/vision aplicada a tareas de ciberseguridad (track Vision de Cyber-Jev-Bench).
- Razonamiento sobre casos clasificados en el panel Stratified Vision 0.3.
- Procesamiento del lado de texto (fusión de capas enrutadas específica del modelo).
- Integracion con el motor de ejecucion incluido en el repositorio, lp_vision_engine.py, clase LPVisionEngine.
- No hay informacion disponible sobre tool calling, function calling, soporte de agentes, capacidades multilingues ni modos de razonamiento especiales.

## Casos de uso

- Triaje automatizado de alertas de seguridad: el modelo puede clasificar y priorizar incidentes siempre que se le proporcione contexto textual y, en su caso, evidencia visual; es adecuado porque está especializado en decisiones de ciberseguridad con un rendimiento validado en el panel Stratified Vision 0.3.
- Analisis de evidencia visual en investigacion forense: capturas de pantalla, registros o diagramas pueden pasar por el track Vision para resolver decisiones tipadas sobre el incidente.
- Evaluacion comparativa de decisiones en pipelines de seguridad: el modelo puede actuar como arbitro o modelo de referencia en suites de pruebas de decision tipo Cyber-Jev-Bench, aprovechando el motor lp_vision_engine y la ejecucion desde el propio repositorio.
- Clasificacion de casos en auditorias de ciberseguridad: asignatura de categorias a registros estructurados o panel de datos con salida de decision tipada, gracias a la formulacion de decision model.
- Asistente de triage para equipos SOC con cupo Apache-2.0: se puede desplegar internamente sin obligaciones de licencia restrictivas y usarse en clasificacion de tickets o incidentes.
- Generacion de decisiones en flujos evaluados con el panel Stratified Vision 0.3: dado que el modelo ha sido validado especificamente con ese panel, es util como modelo candidato dentro de un entorno de evaluacion reproducible.
- Integracion en pipelines de investigacion de seguridad visual (OCR/vision no garantizada, pero orientada a incidentes): el modelo puede recibir artefactos visuales en el marco de su track Vision y emitir decisiones estructuradas.

## Benchmarks y rendimiento

| Metrica | Anchor Baseline | LP-Cyber-31B-Vision | Delta |
|---|---:|---:|---:|
| Stratified Vision 0.3 Skill | 77.71 | 78.53 | +0.82 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, Cyber-Jev-Bench u otros) en la informacion disponible. El autor menciona la categoria Cyber-Jev-Bench `Large (>=20B, US Apache-2.0)` y el track `Vision`, pero no aporta mas cifras comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 31.273.088.876 parametros, la inferencia en precision completa rondaria el rango de decenas de GB; en precision reducida el requisito cae significativamente, pero el autor no publica cifras de cuantizacion.
- GPU recomendadas: no disponibles. El unico dato aportado es que el modelo se midio en una unica GPU RTX PRO 6000, con latencias p50, mean y p80 marcadas como N/A ms para bs=1.
- Cabe en GPU de consumo: no se ha confirmado. El tamano del repo (125.1 GB) sugiere una huella elevada si se usan pesos sin cuantizar.
- Opciones de despliegue: el autor incluye un motor de ejecucion propio, lp_vision_engine.py con la clase LPVisionEngine, y un comando de arranque con `python -m decision_index vision pipeline --engine lp_vision_engine:LPVisionEngine --option checkpoint=<local_model_dir> --dir <vision_suite_dir> --out runs/LP-Cyber-31B-Vision --compact`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles (p50, mean y p80 = N/A ms en RTX PRO 6000 con bs=1).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| LP-Cyber-31B-Vision | 31.273.088.876 | no disponible | 78.53 en Stratified Vision 0.3 Skill | Apache-2.0 | Hugging Face (listeningpost/LP-Cyber-31B-Vision) |
| listeningpost/decidevision31b (ancla) | no disponible | no disponible | 77.71 en Stratified Vision 0.3 Skill | no disponible en esta ficha | Hugging Face |
| google/gemma-4-31B-it (base) | no disponible | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| PelaAI/KnowLine-31B-Gen1 (especialista fusionado) | no disponible | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| MachinePulseAI/karpo-decision-31B (especialista fusionado) | no disponible | no disponible | no disponible | no disponible en esta ficha | Hugging Face |

Nota: no se dispone de datos completos de los modelos comparables en la informacion proporcionada; se recomienda consultar sus respectivas fichas antes de usarlos como comparativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos. Al ser un modelo fusionado en espacio de pesos a partir de especialistas de ciberseguridad, puede heredar sesgos de cada uno de ellos.
- Riesgo de alucinacion: no se cuantifica. En tareas de decision tipada conviene aplicar validacion y control de salidas.
- Limitaciones de contexto o idioma: el autor no publica la longitud de contexto ni los idiomas soportados, por lo que no se puede garantizar cobertura linguistica.
- Restricciones de licencia: Apache-2.0 permite uso comercial sin restricciones copyleft conocidas; sin embargo, al derivar de google/gemma-4-31B-it conviene revisar las condiciones de la licencia original del modelo base en su caso.
- Caveat para produccion: el modelo es un decision model especifico, no un asistente generalista; su uso fuera de las tareas cubiertas por Cyber-Jev-Bench (track Vision) no esta validado.
- En la informacion disponible no aparece soporte documentado de cuantizacion, motores estandar (vLLM, llama.cpp), tool calling ni agentes; la ejecucion recomendada pasa por el motor incluido en el repositorio.
- El modelo tiene 51 descargas y 0 me gusta en el momento de la consulta, y una fecha de publicacion muy reciente (28 de diciembre de 2026); puede carecer de evaluacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/listeningpost/LP-Cyber-31B-Vision
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Anchor checkpoint: https://huggingface.co/listeningpost/decidevision31b
- Especialista KnowLine: https://huggingface.co/PelaAI/KnowLine-31B-Gen1
- Especialista karpo-decision: https://huggingface.co/MachinePulseAI/karpo-decision-31B
