# jeevanhm8747/adaption_indian_crop_ipm_advisory

## Resumen

Adaption_indian_crop_ipm_advisory es un adaptador LoRA (PEFT) entrenado sobre el modelo base mistralai/Mixtral-8x7B-Instruct-v0.1, un transformer de tipo mezcla de expertos (MoE) con 46.700 millones de parametros totales. El adaptador lo publica el usuario jeevanhm8747 y se ha generado mediante la plataforma Adaption (AutoScientist) con un proceso de ajuste supervisado (SFT) sobre un dataset denominado indian_crop_ipm_advisory, orientado a manejo integrado de plagas (IPM) en cultivos indios.

El objetivo del adaptador es especializar el comportamiento del modelo base en el dominio agricola, en concreto en recomendaciones de proteccion de cultivos, manteniendo el resto de capacidades del modelo original. El repositorio ocupa aproximadamente 0,2 GB y contiene unicamente los pesos del adaptador en formato safetensors, no el modelo completo, por lo que requiere descargar el modelo base para su uso.

Su relevancia es limitada y experimental: se trata de un adaptador de nicho, con cero descargas en el momento de la consulta, licencia "other" sin detallar y evaluacion publicada unicamente como una tasa de victoria del 84% frente al modelo base en el dominio general. No dispone de benchmarks estandar (MMLU, HumanEval, GSM8K) ni de documentacion sobre el dataset de entrenamiento mas alla de la distribucion por dominios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (Mixtral-8x7B-Instruct-v0.1) |
| Parametros totales | 46,7 B (modelo base); adaptador LoRA de rango 64 sobre k_proj, o_proj, q_proj, v_proj |
| Parametros activos | 12,9 B aproximadamente (8 expertos, 2 activos por token, segun arquitectura Mixtral) |
| Longitud de contexto | no disponible en la model card (el modelo base Mixtral-8x7B-Instruct-v0.1 soporta 32.768 tokens) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion estandar) |
| Idiomas soportados | en (ingles) |
| Licencia | other (sin especificar) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Mixtral-8x7B-Instruct-v0.1, un transformer decoder-only con arquitectura de mezcla de expertos dispersa: 8 expertos por capa con enrutamiento top-2, lo que da 46,7 B de parametros totales y unos 12,9 B activos por token. El adaptador LoRA tiene rango 64, alpha 128, dropout 0,05 y se entrena sobre las proyecciones de atencion k_proj, o_proj, q_proj y v_proj.

El entrenamiento se realizo con SFT (supervised fine-tuning) mediante la plataforma Adaption AutoScientist, con 3 epocas, learning rate 3e-4, scheduler coseno con 0,5 ciclos, warmup del 5%, weight decay 0,02, max_grad_norm 1 y batch size "max". El dataset consta de 48.632 filas en formato chat, con una distribucion por dominios muy sesgada hacia agricultura (42%), seguida de codigo (12%), ciencia (11%), medicina (8%) y matematicas (4%); el resto de dominios (legal, finanzas, marketing, analisis de datos, etc.) aporta porcentajes marginales. No se documenta el numero de tokens de entrenamiento, la procedencia de los datos ni si hubo etapas de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto y respuestas conversacionales multi-turno en ingles, heredadas del modelo base Mixtral-8x7B-Instruct.
- Especializacion en recomendaciones de manejo integrado de plagas (IPM) para cultivos indios, presumiblemente con orientacion practica agricola.
- Razonamiento general y respuesta a preguntas de dominio cientifico, medico, legal y financiero, aunque con menor peso en el dataset de ajuste.
- Generacion de codigo y tareas de analisis de datos, dado el 12% de datos de codigo en el entrenamiento.
- Razonamiento matematico basico (4% del dataset), sin garantias de rendimiento cuantitativo.
- Soporte de tool calling y function calling: no documentado en la model card, aunque el modelo base lo soporta de forma nativa.
- Capacidades de agente y razonamiento multi-paso: no documentadas especificamente para el adaptador.
- Capacidades multilingues: limitadas al ingles segun la model card, aunque el modelo base tiene cobertura multilingue parcial.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (thinking mode).

## Casos de uso

- Asistencia agronomica en ingles para agricultores indios: el adaptador puede generar recomendaciones sobre identificacion de plagas y estrategias de manejo integrado en cultivos, aprovechando el 42% de datos agricolas del entrenamiento.
- Consultoria tecnica en proteccion de cultivos: integrado en un chatbot de soporte para tecnicos agricolas, respondiendo preguntas sobre umbrales de tratamiento, rotacion de materias activas y control biologico.
- Generacion de material divulgativo agricola: redaccion de fichas tecnicas y guias de campo en ingles sobre IPM, con la ventaja de que el adaptador esta sesgado hacia el dominio y el modelo base aporta fluidez.
- Sistemas de alerta temprana en explotaciones: combinado con datos de sensores, el modelo puede redactar recomendaciones textuales a partir de avisos de plaga, aunque requiere integracion externa para la logica de decision.
- Soporte en codigo para herramientas agricolas: el 12% de datos de codigo permite tareas auxiliares de generacion de scripts de analisis de datos de cultivos, sin ser su especialidad principal.
- Prototipado de asistentes verticales: util como base para experimentar con adaptadores LoRA en dominios de nicho y evaluar el flujo de Adaption AutoScientist antes de invertir en un ajuste a mayor escala.
- Investigacion sobre especializacion de dominio en MoE: permite estudiar como un adaptador de bajo rango sobre las proyecciones de atencion modifica el comportamiento de un MoE grande sin reentrenar el modelo completo.

## Benchmarks y rendimiento

La model card unicamente publica una tasa de victoria frente al modelo base en el conjunto de test de dominio general:

| Dominio | Tasa de victoria vs. modelo base |
|---|---|
| general | 84% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. No se detalla el tamano del conjunto de evaluacion, el protocolo de comparacion ni la significancia estadistica de la tasa de victoria.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base en FP16: en torno a 93 GB para los 46,7 B de parametros, mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 47 GB; en 4 bits: en torno a 24-26 GB.
- GPU recomendadas para FP16: multiples A100 80 GB o H100 80 GB (2-4 GPUs segun configuracion); para 8 bits, una A100 80 GB o dos A6000 48 GB.
- En GPU de consumo: no cabe en FP16 en una RTX 4090 (24 GB); en cuantizacion 4 bits puede caber en una RTX 4090 o RTX 3090 con margen limitado, y en configuraciones de 2x24 GB con mayor holgura.
- Opciones de despliegue: transformers + peft (merge_and_unload segun la model card), vLLM con soporte de adaptadores LoRA, TGI, llama.cpp/Ollama si se convierte el modelo base cuantizado y se aplica el adaptador compatible.
- Latencia y throughput: no disponibles en la informacion proporcionada. El coste de fusionar el adaptador es despreciable frente a la inferencia del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| adaption_indian_crop_ipm_advisory (este) | 46,7 B totales (12,9 B activos) | no disponible (base: 32.768) | other | Hugging Face, 0 descargas | Adaptador LoRA de nicho agricola, evaluacion limitada |
| mistralai/Mixtral-8x7B-Instruct-v0.1 | 46,7 B totales (12,9 B activos) | 32.768 | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base sin especializar, con benchmarks publicos |
| mistralai/Mistral-7B-Instruct-v0.2 | 7,2 B | 32.768 | Apache 2.0 | Hugging Face | Alternativa densa mucho mas ligera, menor coste de despliegue |
| meta-llama/Llama-3-8B-Instruct | 8 B | 8.192 | Llama 3 Community License | Hugging Face | Alternativa densa con buen rendimiento general, contexto menor |

La comparativa es orientativa: no existen datos de benchmarks del adaptador que permitan una comparacion cuantitativa con estas alternativas.

## Limitaciones y advertencias

- Evaluacion muy limitada: solo se publica una tasa de victoria del 84% en dominio general, sin tamano de test, protocolo ni intervalos de confianza.
- Dataset de entrenamiento sesgado: el 42% de los datos son agricolas, pero el resto se reparte en mas de 30 dominios con porcentajes marginales, lo que puede degradar capacidades generales del modelo base.
- Idioma: la model card declara unicamente ingles; el uso en hindi u otras lenguas indias no esta garantizado.
- Riesgo de alucinacion en recomendaciones agricolas: tratandose de proteccion de cultivos, una recomendacion incorrecta sobre plagas o productos fitosanitarios puede tener consecuencias economicas y medioambientales; se requiere validacion por expertos.
- Licencia "other" sin texto: no se especifican condiciones de uso comercial, redistribucion ni atribucion; es imprescindible contactar con el autor antes de un uso en produccion.
- Modelo base con licencia Apache 2.0, pero el adaptador anade una capa de licencia no definida que puede condicionar la distribucion conjunta.
- Repositorio con 0 descargas y 1 like: sin evidencia de uso en comunidad, sin issues ni validacion externa.
- Sin informacion sobre el origen de los datos (posible uso de datos sinteticos generados por AutoScientist), lo que plantea dudas sobre calidad y sesgos.
- No se documentan capacidades de tool calling ni de agente especificas del adaptador; conviene verificar el comportamiento antes de integrarlo en pipelines automatizados.
- Requiere descargar el modelo base completo (unos 93 GB en FP16) ademas del adaptador de 0,2 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jeevanhm8747/adaption_indian_crop_ipm_advisory
- Modelo base: https://huggingface.co/mistralai/Mixtral-8x7B-Instruct-v0.1
- Plataforma Adaption: https://adaptionlabs.ai
- Repositorio PEFT: https://github.com/huggingface/peft
- Documentacion de transformers: https://huggingface.co/docs/transformers
