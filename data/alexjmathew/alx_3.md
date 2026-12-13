# ALEXJMATHEW/ALX_3

## Resumen

ALX_3 es un adaptador LoRA (Low-Rank Adaptation) publicado en Hugging Face por el usuario ALEXJMATHEW bajo el identificador `ALEXJMATHEW/ALX_3`. Se trata de un ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-2B, un transformer denso de 2.000 millones de parametros desarrollado por Alibaba Qwen. El adaptador se ha entrenado con la plataforma Adaption (AutoScientist) sobre el dataset interno `sonar_dsp_instructions`, con una distribucion de dominios dominada por ciencia (49%) y codigo (22%).

El modelo no es un modelo fundacional ni un checkpoint completo, sino un conjunto de pesos de adaptacion de rango bajo (r=32, alpha=64) que debe combinarse con el modelo base para su uso. El repositorio ocupa 0,1 GB y contiene unicamente los tensores del adaptador en formato safetensors junto con la configuracion PEFT. No se ha publicado informacion sobre el pipeline de inferencia, y el modelo no registra descargas ni likes en el momento de redactar esta ficha.

Su relevancia es limitada y muy especifica: se trata de un experimento de ajuste fino orientado a instrucciones cientificas y de codigo, util para quien quiera evaluar el flujo de trabajo de Adaption AutoScientist o reproducir un adaptador de dominio sobre Qwen3.5-2B. No dispone de benchmarks publicos ni de documentacion sobre el dataset de entrenamiento mas alla de la distribucion porcentual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3.5-2B |
| Parametros totales | Adaptador LoRA con r=32 sobre un modelo base de 2B; numero exacto de parametros del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-2B; no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | ingles (en) |
| Licencia | other (no especificada en detalle) |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base Qwen/Qwen3.5-2B |

## Arquitectura y entrenamiento

El adaptador emplea la tecnica LoRA con rango 32 y alpha 64, dropout de 0,05 y modulos entrenables que cubren las proyecciones `k_proj`, `q_proj`, `v_proj`, `o_proj`, `up_proj`, `down_proj` y `gate_proj` del transformer base. El entrenamiento se realizo mediante SFT con formato de datos de chat (`train_on_inputs: false`), 4 epocas, batch size maximo, learning rate de 1,5e-4 con scheduler coseno y warmup del 5%, weight decay de 0,01 y max_grad_norm de 2. Se realizaron 5 evaluaciones intermedias (`n_evals: 5`).

El conjunto de datos de entrenamiento consta de 29.134 filas adaptadas con la siguiente distribucion: ciencia (49%), codigo (22%), tecnologia (7%), matematicas (6%), analisis y visualizacion de datos (4%), how-to (3%), educacion academica (3%), escritura y edicion (3%), gobernanza (1%) y musica (1%). No se especifica el numero total de tokens ni la composicion exacta de las fuentes originales. El entrenamiento fue gestionado por la plataforma Adaption AutoScientist, con identificadores de job y experimento publicados en la model card.

## Capacidades

- Generacion de texto e instrucciones en ingles, con enfasis en contenido cientifico y tecnico.
- Generacion y asistencia de codigo, dado el 22% de datos de codigo en el entrenamiento.
- Razonamiento matematico basico y resolucion de problemas cuantitativos (6% de datos de matematicas).
- Analisis y visualizacion de datos (4% del dataset).
- Redaccion y edicion de textos tecnicos y academicos.
- Respuesta a instrucciones tipo how-to y educativas.
- Soporte de tool calling / function calling: no disponible (no confirmado en la informacion).
- Soporte de agentes y razonamiento multi-paso: no disponible (no confirmado).
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Asistente de documentacion cientifica: el adaptador puede redactar explicaciones y resumenes de conceptos cientificos en ingles, aprovechando el 49% de datos de ciencia del entrenamiento, para su integracion en bases de conocimiento internas.
- Generacion de codigo de ejemplo en tutoriales: con un 22% de datos de codigo, es adecuado para producir fragmentos y explicaciones de codigo en contextos educativos o de documentacion tecnica.
- Prototipado rapido de asistentes de dominio: al ser un adaptador ligero (0,1 GB) sobre un modelo de 2B, permite experimentar con ajuste de dominio sin infraestructura pesada.
- Evaluacion de la plataforma Adaption AutoScientist: sirve como caso de referencia para comparar flujos de SFT con LoRA y medir la calidad de adaptadores generados automaticamente.
- Respuesta a preguntas tecnicas de nivel introductorio: para FAQs de soporte en ingles sobre ciencia, matematicas y tecnologia, con la salvedad de que requiere validacion humana.
- Generacion de contenido educativo: elaboracion de explicaciones paso a paso y ejercicios en dominios cientificos y matematicos para plataformas de e-learning en ingles.
- Investigacion sobre ajuste fino eficiente: util como punto de partida para estudiar el efecto de LoRA r=32 sobre un modelo base de 2B en tareas de instruccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card menciona evaluaciones sobre un conjunto de test retenido in-distribution y un conjunto de test de dominio mas amplio, presentadas como graficos de win rates y metricas de entrenamiento, pero no se proporcionan cifras concretas (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa 0,1 GB; el modelo base Qwen3.5-2B en fp16 requiere aproximadamente 4-5 GB de VRAM, y en cuantizacion de 4 bits puede reducirse a unos 2-3 GB (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: cualquier GPU consumer con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) para el modelo base en fp16; A100 o H100 no son necesarias para un modelo de 2B.
- Cabe en GPU consumer: si, en la mayoria de GPU modernas con 8 GB o mas, especialmente tras fusionar el adaptador con `merge_and_unload()`.
- Opciones de despliegue: transformers + PEFT (segun el ejemplo de la model card), y potencialmente vLLM, llama.cpp u Ollama tras convertir el modelo fusionado a GGUF (no confirmado en la informacion).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ALEXJMATHEW/ALX_3 | Adaptador LoRA sobre 2B | no disponible | other | safetensors (PEFT) | Ajuste de dominio cientifico/codigo, solo ingles |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | no disponible | safetensors | Modelo fundacional sin ajuste de dominio |
| Adaptadores LoRA genericos sobre modelos 2B | variable | depende del base | variable | safetensors | Alternativas de la comunidad, sin benchmarks comparables publicados |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas. La comparacion se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre un dataset interno no publico, no es posible auditar la composicion ni los sesgos presentes.
- Riesgo de alucinacion: alto en un modelo de 2B ajustado con SFT sin RLHF/DPO documentado; las respuestas cientificas y matematicas deben verificarse.
- Limitaciones de contexto e idioma: solo se declara soporte de ingles; la longitud de contexto no se confirma y depende del modelo base.
- Restricciones de licencia: la licencia es "other" y no se detallan los terminos; es imprescindible revisar las condiciones del modelo base Qwen3.5-2B y del adaptador antes de cualquier uso comercial.
- Caveat de produccion: el modelo tiene 0 descargas y 0 likes, sin validacion externa; no se han publicado benchmarks ni detalles del dataset, por lo que no es recomendable para entornos de produccion sin una evaluacion propia exhaustiva.
- Dependencia del modelo base: el adaptador no funciona de forma autonoma; requiere cargar Qwen/Qwen3.5-2B y aplicar los pesos PEFT.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ALEXJMATHEW/ALX_3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Plataforma Adaption: https://adaptionlabs.ai
