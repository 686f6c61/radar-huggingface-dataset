# JohnP1/d1a-e4b

## Resumen

D1A-E4B es un adaptador LoRA de tipo "decision model" construido sobre el modelo base google/gemma-4-E4B. Lo desarrolla JohnP1 (jonpol01 en GitHub) y su funcion no es generar texto, sino responder en un unico forward pass a conjuntos de preguntas tipadas (si/no, eleccion multiple, puntuacion) sobre un documento de entrada, devolviendo probabilidades calibradas para cada opcion. Se integra mediante la API TypeSafe System One (`POST /v1/systemone`), de modo que el SDK de TypeSafe y clientes existentes funcionan directamente contra el modelo.

La version documentada es la v0.6.1 (publicada el 2026-10-13), que anade una temperatura de enrutado especifica (T 1.18 para `"use_case": "routing"`, frente a la temperatura de calibracion general de 1.95), reduciendo el error de calibracion del enrutado de fabrica de 0.093 a 0.026 sin alterar ninguna respuesta. Los pesos y todos los resultados corresponden a v0.6.

El modelo es relevante porque aborda una tarea concreta y medible, el etiquetado de pull requests (severidad y tipo de cambio), con mejoras sustanciales en datos posteriores a su entrenamiento: severidad del 74,7% al 79,1% y tipo de cambio del 86,7% al 90,6% frente a v0.5. No obstante, se publica como "release exception": no supera la regla de release del proyecto frente a v0.5 en decisiones duras, por decision explicita del propietario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16 sobre proyecciones de atencion y MLP: q, k, v, o, gate, up, down) sobre google/gemma-4-E4B, mas cabeza de puntero de 256 dimensiones |
| Parametros totales | no disponible (adaptador sobre Gemma 4 E4B; el tamano del repo es 0,9 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la build Core ML esta limitada a 512 tokens en texto) |
| Tipos de cuantizacion | MLX 8-bit (build `-mlx-q8`); Core ML int8 (preview, solo texto, <=512 tokens) |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); builds MLX y Core ML |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT de rango 16 aplicado sobre las proyecciones de atencion y MLP del transformer Gemma 4 E4B (revision `411aa17b`), complementado con una cabeza de puntero de 256 dimensiones que produce probabilidades calibradas sobre las opciones de cada pregunta tipada. No genera texto: la salida es una distribucion de probabilidad por opcion en un solo paso hacia delante, lo que lo encuadra en el paradigma que el autor denomina "system one" (decision rapida y calibrada frente a razonamiento generativo).

El entrenamiento se apoya en los datasets JohnP1/d1a-ja-jglue y JohnP1/d1a-routing, e incorpora una temperatura de calibracion de 1.95 (1.18 en modo routing desde v0.6.1). Cada version continua el entrenamiento de la anterior. La model card no detalla el numero de tokens de entrenamiento ni la composicion completa del dataset, ni menciona fases de RLHF o DPO. La innovacion tecnica destacable es la calibracion explicita por caso de uso y el soporte de autoaprendizaje (registro de resultados, recalibracion y flags aprendidos) cuando se sirve mediante `d1a.serving.serve`.

## Capacidades

- Decisiones tipadas sobre documentos: preguntas si/no, de eleccion y de puntuacion, con probabilidades calibradas en un unico forward pass.
- Etiquetado de pull requests: severidad (incluida deteccion P0/P1) y tipo de cambio.
- Enrutado de agente/fabrica mediante `"use_case": "routing"` con temperatura dedicada.
- Evaluacion de documentos largos (suite especifica de documentos largos).
- Transferencia a dominios no vistos (held-out transfer).
- Capacidades en japones mediante la suite JGLUE.
- Procesamiento de fotos, voz y video en modo zero-shot a traves de `/v1/systemone/media` (builds MLX con codificadores multimedia; 1,0 GB de codificadores en la build de 7,6 GB).
- Autoaprendizaje: registro de resultados, recalibracion y flags aprendidos al servir con `d1a.serving.serve`.
- No soporta generacion de texto ni chat: el tronco es el modelo base preentrenado (la build MLX lleva el adaptador fusionado).

## Casos de uso

- Triaje de pull requests en CI/CD: el modelo clasifica severidad y tipo de cambio de cada PR entrante en un solo paso, con una precision del 79,1% en severidad y 90,6% en tipo de cambio sobre PRs posteriores a todo su entrenamiento, lo que permite priorizar revisiones y bloquear fusiones de riesgo P0/P1.
- Enrutado de peticiones en una plataforma de agentes: usando `"use_case": "routing"` con temperatura 1.18 y error de calibracion de 0.026, decide a que agente o herramienta derivar cada solicitud sin coste de generacion.
- Moderacion y clasificacion documental: preguntas si/no calibradas sobre politicas internas permiten umbralizar decisiones con una probabilidad interpretable, en lugar de depender de texto generado.
- Evaluacion de calidad de documentacion tecnica: preguntas de puntuacion sobre guias y manuales para medir completitud o claridad de forma consistente y reproducible.
- Analisis de feedback de usuario en ingles y japones: clasificacion de tickets y resenas con la suite JGLUE como referencia de rendimiento en japones.
- Inspeccion multimodal ligera: con la build MLX y `/v1/systemone/media`, responder preguntas de si/no o eleccion sobre fotos, audio o video en modo zero-shot, por ejemplo para verificar presencia de elementos en capturas.
- Despliegue en dispositivo: la build Core ML int8 (texto, hasta 512 tokens) permite ejecutar la clasificacion en local en macOS/iOS sin enviar documentos a un servidor.

## Benchmarks y rendimiento

Resultados declarados en la model card (v0.6 frente a v0.5):

| Suite | v0.6 | v0.5 | Delta |
|---|---|---|---|
| PRs nuevos: severidad (487 PRs posteriores al entrenamiento) | 79,1% | 74,7% | +4,3 |
| PRs nuevos: tipo de cambio | 90,6% | 86,7% | +3,9 |
| PRs nuevos: recall P1 | 0,35 | 0,22 | +0,13 (igual que v0.4) |
| Documentos largos | no disponible (delta +2,0) | no disponible | +2,0 |
| Enrutado de agente/fabrica | no disponible (delta +3,4) | no disponible | +3,4 |
| Transferencia held-out | no disponible (delta +1,4) | no disponible | +1,4 |
| Decisiones duras (hard-v1) | no disponible | no disponible | -2,7 [-4,9, -0,5]; 61 correcciones vs 90 rupturas |
| Tipo de cambio en test PR congelado antiguo | no disponible | no disponible | -4,1 [-6,0, -2,3]; 19 correcciones vs 58 rupturas |
| Agregado de las 21 lineas | nivel con v0.5 | nivel con v0.5 | -0,20 [-0,98, +0,52] |
| Error de calibracion en enrutado de fabrica | 0,026 | 0,093 | -0,067 |

Comparativa interna entre lineas D1A (PRs nuevos, severidad / tipo de cambio): E4B v0.6.1 79,1% / 90,6% (P0/P1: 13 de 30); E2B v0.6.1 77,2% / 87,5% (P0/P1: 0 de 30); E2B-it v0.6 72,9% / 87,3% (P0/P1: 3 de 30). No se han publicado resultados de MMLU, HumanEval ni GSM8K, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo PyTorch ocupa 0,9 GB (adaptador) y requiere cargar ademas el modelo base Gemma 4 E4B. La build MLX 8-bit ocupa 7,6 GB, de los cuales 1,0 GB son codificadores multimedia.
- GPU recomendadas: no disponibles en la informacion proporcionada. La build MLX esta orientada a Apple Silicon; la build Core ML a dispositivos Apple.
- Cabe en GPU de consumo: probablemente si en GPUs con al menos 8-10 GB para la build MLX 8-bit, pero el dato no esta confirmado en la model card.
- Opciones de despliegue: servidor `d1a.serving.serve` (necesario para autoaprendizaje), API TypeSafe System One (`POST /v1/systemone`), builds MLX y Core ML. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el diseno de un solo forward pass sin generacion de texto sugiere baja latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | PR severidad / tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| D1A-E4B v0.6.1 | Gemma 4 E4B (base) | no disponible | no disponible | 79,1% / 90,6% | apache-2.0 | PyTorch, MLX 8-bit, Core ML int8 |
| D1A-E2B v0.6.1 | Gemma 4 E2B (base) | no disponible | no disponible | 77,2% / 87,5% | apache-2.0 | PyTorch, MLX 8-bit, Core ML int8 |
| D1A-E2B-it v0.6 | Gemma 4 E2B-it | no disponible | no disponible | 72,9% / 87,3% | apache-2.0 | PyTorch, MLX q8/q4, Core ML |
| D1A-12B | Gemma 4 12B-it QAT | no disponible | no disponible | no entrenado | no disponible | Q4_0 listo, sin entrenar |

No se dispone de comparacion con modelos de clasificacion externos (por ejemplo, clasificadores BERT o LLMs generativos usados como etiquetadores) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no soporta chat ni generacion de texto; el tronco es el modelo base preentrenado.
- No supera la regla de release del proyecto frente a v0.5: el script `scripts/decide.py` lo veta (V1) en decisiones duras (-2,7 puntos, 61 correcciones frente a 90 rupturas, limite -2,0) y pierde 4,1 puntos en tipo de cambio sobre el test PR congelado antiguo (19 correcciones frente a 58 rupturas). Se publica por decision del propietario del 2026-10-10.
- Recomendacion explicita de permanecer en v0.5 (`JohnP1/d1a-e4b@v0.5`) si se depende de razonamiento estilo hard-v1 o de las convenciones antiguas de etiquetado de PRs.
- La hipotesis del autor es que las convenciones de etiquetado del proyecto han cambiado con el tiempo y v0.6 sigue las actuales; esto implica riesgo de deriva si las convenciones vuelven a cambiar.
- Idiomas limitados a ingles y japones; no hay soporte declarado de castellano.
- La build Core ML esta restringida a texto y a 512 tokens.
- No se detallan sesgos conocidos ni tasas de alucinacion (al no generar texto, el riesgo de alucinacion se traslada a la calibracion de probabilidades).
- Licencia apache-2.0, que permite uso comercial, pero sujeta a las condiciones del modelo base Gemma 4 E4B.
- El modelo D1A-12B esta sin entrenar (issue #270, archivado); no debe considerarse disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JohnP1/d1a-e4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Repositorio D1A: https://github.com/jonpol01/d1a
- Documentacion de modelos: https://github.com/jonpol01/d1a/blob/main/docs/MODELS.md
- Guia de uso (chat con D1A): https://github.com/jonpol01/d1a/blob/main/docs/USAGE.md#chat-with-d1a
- Issue D1A-12B: https://github.com/jonpol01/d1a/issues/270
- Pull request export Q4_0: https://github.com/jonpol01/d1a/pull/272
- Build MLX 8-bit: https://huggingface.co/JohnP1/d1a-e4b-mlx-q8
- Mirror MLX: https://huggingface.co/mlx-community/d1a-e4b-8bit
- Build Core ML int8: https://huggingface.co/JohnP1/d1a-e4b-coreml
- Modelo hermano E2B: https://huggingface.co/JohnP1/d1a-e2b
- Modelo hermano E2B-it: https://huggingface.co/JohnP1/d1a-e2b-it
