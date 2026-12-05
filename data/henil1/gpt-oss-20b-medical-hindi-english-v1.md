# Henil1/gpt-oss-20b-medical-hindi-english-v1

## Resumen

gpt-oss-20b-medical-hindi-english-v1 es un ajuste fino mediante LoRA de openai/gpt-oss-20b, un modelo de mezcla de expertos (MoE) de 20.914.757.184 parametros totales y aproximadamente 3.600 millones de parametros activos. Lo desarrolla el usuario Henil1 y su objetivo es responder preguntas medicas de opcion multiple en hindi e ingles, un caso de uso poco cubierto en los modelos generalistas para el ambito sanitario en lenguas indias.

El modelo parte del checkpoint base de OpenAI y se entrena con Unsloth sobre el conjunto MedMCQA, con traduccion automatica al hindi mediante IndicTrans2. El adaptador LoRA tiene rango 8, alpha 16 y 92.454.912 parametros entrenables, aplicados a las proyecciones de atencion y a las proyecciones de los 32 expertos de cada una de las 24 capas.

Es relevante porque demuestra que es posible especializar un MoE de 21B en hardware de consumo (2x Tesla T4 en la capa gratuita de Kaggle) y porque publica una evaluacion honesta con el modelo base como referencia. La mejora es modesta pero medible: +5,0 puntos en hindi y +4,0 en ingles sobre MedMCQA-Indic. La licencia Apache 2.0 facilita su reutilizacion, aunque el autor advierte explicitamente de que es un artefacto de investigacion y educacion, no una herramienta clinica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), formato harmony de gpt-oss |
| Parametros totales | 20.914.757.184 (21B) |
| Parametros activos | Aproximadamente 3.600 millones (3.6B) |
| Longitud de contexto | 1.024 tokens en entrenamiento; contexto del base gpt-oss-20b no confirmado en la informacion disponible |
| Tipos de cuantizacion | 4 bits (bitsandbytes via Unsloth); pesos fusionados en float16 |
| Idiomas soportados | Hindi (hi) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA y pesos fusionados en 11 shards float16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de gpt-oss-20b: 24 capas con 32 expertos por capa, de los que se activa una fraccion por token (3.6B parametros activos sobre 21B totales). El ajuste fino se realiza con LoRA de rango 8 y alpha 16 sobre las proyecciones q, k, v y o de atencion y sobre las proyecciones gate_up y down de todos los expertos. El entrenamiento se ejecuto en 2x Tesla T4 con calculo en float32 (las T4 no soportan bfloat16) y 500 pasos registrados en el checkpoint final.

Los datos de entrenamiento son 1.000 preguntas de respuesta unica del split de train de MedMCQA, seleccionadas mediante un shuffle con semilla 3407 y filtradas para conservar solo las que tenian explicacion utilizable. Cada pregunta, sus cuatro opciones y su explicacion se tradujeron al hindi con IndicTrans2 (modelo destilado en-indic de 200M, 3 beams), generando 7.221 segmentos de texto. Cada pregunta se convirtio en un ejemplo en hindi y otro en ingles con el formato harmony de gpt-oss: la explicacion va en el canal de razonamiento (analysis) y el canal final contiene solo la linea de respuesta. Se descartaron los ejemplos de mas de 1.024 tokens. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto y respuesta a preguntas medicas de opcion multiple (A, B, C, D) en hindi e ingles.
- Razonamiento en el canal de analisis segun el formato harmony de gpt-oss, con la respuesta final separada en el canal de salida.
- Soporte de modo de razonamiento configurable mediante el parametro reasoning_effort del chat template.
- Capacidad multilingue limitada a hindi e ingles; no se documentan otros idiomas.
- No se documenta soporte de tool calling ni function calling especifico en el adaptador.
- No se documenta soporte de agentes multi-paso, vision ni audio.
- Capacidad de generar explicaciones breves (hasta tres frases) asociadas a la respuesta, heredada del formato de entrenamiento.

## Casos de uso

- Evaluacion academica de tecnicas de ajuste fino: el repositorio incluye adaptador, pesos fusionados y checkpoint intermedio, lo que permite reproducir el experimento y comparar el impacto del LoRA sobre el modelo base en un benchmark controlado.
- Generacion de material de estudio medico en hindi: el modelo puede producir preguntas y explicaciones breves en hindi a partir de contenido en ingles, util para crear bancos de preguntas para estudiantes.
- Prototipado de asistentes de educacion medica: con prompts de sistema adecuados y validacion humana, sirve para demostrar flujos de pregunta-respuesta en entornos de formacion, nunca en decision clinica.
- Investigacion sobre traduccion automatica aplicada a dominios especializados: el dataset publicado (Henil1/medmcqa-hindi-english-train-v1) permite estudiar la calidad de IndicTrans2 en terminologia medica.
- Benchmarking de modelos MoE en hardware de gama baja: el adaptador se carga en 4 bits sobre T4, lo que lo convierte en una referencia para medir viabilidad de despliegue en GPUs sin bfloat16.
- Base para futuros ajustes en otras lenguas indias: la receta (MedMCQA + IndicTrans2 + LoRA sobre gpt-oss-20b) es replicable para marathi, tamil u otros idiomas con los mismos recursos.
- Filtrado previo de preguntas en pipelines de anotacion: el modelo puede usarse como clasificador de opciones candidatas antes de la revision por expertos, siempre con supervision humana.

## Benchmarks y rendimiento

Resultados de precision en respuesta directa sobre MedMCQA-Indic (split de test, 400 preguntas por idioma), comparando el modelo base con el adaptador:

| Idioma | gpt-oss-20b (base) | Este adaptador | Cambio |
|---|---|---|---|
| Hindi | 45,75% | 50,75% | +5,0 puntos |
| Ingles | 56,25% | 60,25% | +4,0 puntos |

Notas metodologicas: ambos modelos se cargaron en 4 bits con Unsloth sobre 2x T4 y calculo en float32; la prediccion es la opcion (A-D) con mayor probabilidad del siguiente token. Una repeticion posterior en una sesion nueva de Kaggle dio 50,5% en hindi y 59,5% en ingles. Una prueba pequena con razonamiento completo (20 preguntas por idioma, 512 tokens nuevos) dio 55% a 75% en ingles y 55% a 35% en hindi, con 3 respuestas sin linea final parseable; el propio autor indica que la muestra es demasiado pequena para extraer conclusiones.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en 4 bits requiere cargar el base gpt-oss-20b cuantizado, lo que en la practica necesita al menos 12-16 GB de VRAM; los pesos fusionados en float16 ocupan aproximadamente 42 GB y requieren GPUs con bfloat16.
- GPU recomendadas: el adaptador se entreno y probo en 2x Tesla T4 (16 GB cada una). Los pesos fusionados requieren A100, L4, L40S o H100 segun el autor.
- GPU de consumo: no se documenta prueba en RTX 4090 ni en GPUs consumer; el adaptador en 4 bits podria caber en tarjetas de 16-24 GB, pero no esta verificado en la informacion disponible.
- Opciones de despliegue: Unsloth con FastLanguageModel (documentado); vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en MedMCQA-Indic | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b-medical-hindi-english-v1 | 21B totales / 3.6B activos | 1.024 en entrenamiento | 50,75% hindi / 60,25% ingles | Apache 2.0 | Hugging Face |
| openai/gpt-oss-20b (base) | 21B totales / 3.6B activos | No confirmado en la informacion disponible | 45,75% hindi / 56,25% ingles | Apache 2.0 | Hugging Face |
| Modelos medicos especializados en hindi de tamano comparable | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros adaptadores medicos en hindi comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Uso exclusivo de investigacion y educacion: el autor declara explicitamente que no es un dispositivo medico y que no debe usarse para diagnostico, tratamiento ni decision clinica.
- Tasa de error elevada: el modelo falla aproximadamente la mitad de las preguntas en hindi y el 40% en ingles segun el propio benchmark.
- Entrenamiento con solo 1.000 preguntas: el dataset es pequeno y puede provocar sobreajuste al formato de entrenamiento y escasa generalizacion a otros estilos de pregunta.
- Traduccion automatica: el hindi se genero con IndicTrans2, por lo que pueden existir errores de terminologia medica heredados de la traduccion.
- Contexto limitado a 1.024 tokens en entrenamiento: no apto para documentos largos ni historiales clinicos extensos.
- Cobertura linguistica restringida a hindi e ingles; no se garantiza comportamiento en otras lenguas.
- Riesgo de alucinacion en explicaciones y en la justificacion de la opcion elegida, especialmente fuera del formato de entrenamiento.
- El modo de razonamiento completo mostro resultados inconsistentes y respuestas no parseables en la prueba pequena documentada.
- Los pesos fusionados del repositorio no han sido probados para inferencia y requieren GPUs con bfloat16.
- Licencia Apache 2.0 permite uso comercial del codigo y pesos, pero las advertencias del autor sobre uso clinico siguen aplicando.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Henil1/gpt-oss-20b-medical-hindi-english-v1
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset de entrenamiento: https://huggingface.co/datasets/Henil1/medmcqa-hindi-english-train-v1
- Dataset original MedMCQA: https://huggingface.co/datasets/openlifescienceai/medmcqa
- Benchmark MedMCQA-Indic: https://huggingface.co/datasets/ekacare/MedMCQA-Indic
- Traductor IndicTrans2: https://huggingface.co/ai4bharat/indictrans2-en-indic-dist-200M
- Unsloth: https://github.com/unslothai/unsloth
