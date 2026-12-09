# chinesepowered-halo/qwen3.5-4b-cite-or-abstain

## Resumen

qwen3.5-4b-cite-or-abstain es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario chinesepowered-halo para la competicion White Circle Halo, en la pista `ft-hf`. Su proposito es muy concreto: dado un conjunto de entre uno y cinco documentos divididos en pasajes con identificadores como `[D1.P3]`, el modelo debe responder exclusivamente a partir de esos documentos, cerrando cada frase con los identificadores de los pasajes que la sustentan, o bien rechazar la respuesta con la cadena exacta "The documents do not answer this question." cuando la informacion no este presente.

El adaptador resuelve el problema clasico de la generacion aumentada por recuperacion (RAG) en el que el modelo alucina o responde sin fundamento documental. En lugar de modificar el modelo base, se aplica un LoRA de rango 64 y alpha 128 sobre Qwen3.5-4B, lo que mantiene el coste de despliegue bajo (0,2 GB de pesos del adaptador) y permite servirlo en la misma instancia que el modelo base mediante el slot LoRA de vLLM.

La relevancia actual del adaptador radica en su rendimiento medido: 97,4 puntos de groundedness con el modo thinking desactivado en una evaluacion propia de 581 items, frente a 47,3 del modelo base sin ajustar y frente a 71,9 y 88,1 de los modelos sin ajustar Qwen3.5-9B y Qwen3.8-27B respectivamente, con una media de 36,7 tokens de salida por respuesta. Ademas, en 199 items redactados despues del entrenamiento sobre paginas publicadas los dias 3 y 4 de diciembre de 2026, obtiene 96,6 frente a 47,0 del base, una mejora de +49,6 puntos con un intervalo del 95 % de +45,7 a +53,1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre transformer Qwen3.5-4B |
| Parametros totales | no disponible (adaptador LoRA de rango 64; el modelo base Qwen3.5-4B tiene 4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del despliegue del base) |
| Idiomas soportados | no disponible (heredados del modelo base) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 y alpha 128 aplicado sobre el modelo base Qwen3.5-4B, un transformer de 4 mil millones de parametros. El entrenamiento consistio en un SFT (supervised fine-tuning) de una sola epoca sobre 3.016 respuestas de referencia mas 1.189 replays de las propias respuestas del modelo base a prompts generales, con el objetivo de preservar las capacidades generales del modelo mientras se le ensena el comportamiento de citacion y absteccion. El dataset de entrenamiento esta publicado en Hugging Face bajo el identificador chinesepowered-halo/halo-grounded-cite-or-abstain.

La innovacion tecnica del adaptador no reside en la arquitectura sino en el formato de salida impuesto: cada frase de la respuesta debe terminar con los identificadores de los pasajes que la sustentan, y el modelo debe abstenerse explicitamente cuando los documentos no contienen la respuesta. El entrenamiento se realizo con la herramienta Halo (repositorio github.com/whitecircle/halo), y la evaluacion se ejecuta desde la rama de la entrada del fork de Halo, con el prompt y la plantilla de chat especificos que usa la evaluacion (`competition/grounded/prompts.py` y la plantilla incluida en el repositorio del adaptador).

## Capacidades

- Generacion de respuestas fundamentadas exclusivamente en documentos proporcionados (grounded QA).
- Citacion a nivel de frase: cada oracion termina con los identificadores de los pasajes que la respaldan (formato `[D1.P3]`).
- Absteccion explicita: responde exactamente "The documents do not answer this question." cuando los documentos no contienen la respuesta.
- Manejo de entre uno y cinco documentos de entrada divididos en pasajes con identificadores.
- Modo thinking del modelo base (la evaluacion reportada usa thinking desactivado).
- Conservacion de capacidades generales del modelo base gracias a los 1.189 replays de respuestas propias incluidas en el entrenamiento.
- Despliegue como adaptador LoRA en el slot de vLLM sobre el modelo base.
- Soporte de tool calling, agentes o vision: no disponible en la informacion proporcionada (depende del modelo base).

## Casos de uso

- Atencion al cliente con base documental: el adaptador responde consultas citando los pasajes exactos de la documentacion interna (politicas, manuales, FAQ) y se abstiene cuando la respuesta no esta en los documentos, lo que reduce el riesgo de respuestas inventadas en produccion.
- Asistentes legales o regulatorios: dado un conjunto de contratos o normativas divididos en pasajes, el modelo genera respuestas con trazabilidad documental frase a frase, lo que facilita la verificacion por parte de un revisor humano.
- Investigacion documental y due diligence: el adaptador permite interrogar lotes de hasta cinco documentos y obtener respuestas con referencias precisas a los pasajes que las sustentan, agilizando la revision de expedientes.
- Verificacion de hechos en RAG: al integrarse en un pipeline de recuperacion, el adaptador actua como capa de respuesta que cita la evidencia recuperada y rechaza responder cuando la recuperacion no cubre la pregunta, lo que mejora la fiabilidad del sistema completo.
- Generacion de informes auditables: en entornos donde cada afirmacion debe estar respaldada por una fuente, el formato de citacion por frase permite generar informes que un auditor puede verificar pasaje a pasaje.
- Evaluacion de calidad de recuperacion: el comportamiento de absteccion del adaptador sirve como senal para detectar consultas mal cubiertas por el indice documental, ya que un rechazo indica que los documentos recuperados no contienen la respuesta.
- Despliegue economico en produccion: al ser un adaptador LoRA de 0,2 GB sobre un modelo de 4B, puede servirse en el slot LoRA de vLLM junto al modelo base, compartiendo recursos y permitiendo multiples adaptadores en la misma instancia.

## Benchmarks y rendimiento

| Evaluacion | qwen3.5-4b-cite-or-abstain | Qwen3.5-4B (base) | Qwen3.5-9B (sin ajustar) | Qwen3.8-27B (sin ajustar) |
|---|---|---|---|---|
| Groundedness en eval propia (581 items, thinking off) | 97,4 | 47,3 | 71,9 | 88,1 |
| Groundedness en items frescos (199 items, thinking off) | 96,6 | 47,0 | no disponible | no disponible |
| Tokens de salida por respuesta | 36,7 | no disponible | no disponible | no disponible |

La mejora en los items frescos (redactados despues del entrenamiento, sobre paginas publicadas los dias 3 y 4 de diciembre de 2026, configuracion `fresh_eval` del dataset) es de +49,6 puntos con un intervalo de confianza del 95 % de +45,7 a +53,1.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB en safetensors; el modelo base Qwen3.5-4B debe cargarse aparte con sus propios requisitos de VRAM.
- VRAM estimada para el modelo base en precision completa: no disponible en la informacion proporcionada; para un transformer de 4B en bf16 se situa en el entorno de 8-10 GB, pero este dato no esta confirmado en la documentacion del adaptador.
- GPU recomendadas: no disponible en la informacion proporcionada. El despliegue documentado usa vLLM, que requiere GPU compatibles con CUDA.
- Despliegue documentado: vLLM con el adaptador en el slot LoRA, usando el prompt y la plantilla de chat de la evaluacion (`competition/grounded/prompts.py` y la plantilla del repositorio).
- Otros motores (llama.cpp, Ollama, TGI): no disponible en la informacion proporcionada.
- Latencia y throughput: no disponibles; solo se reporta una media de 36,7 tokens de salida por respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Groundedness (eval propia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-4b-cite-or-abstain | 4B (base) + LoRA r64 | no disponible | 97,4 | apache-2.0 | Hugging Face (adaptador PEFT) |
| Qwen3.5-4B (base) | 4B | no disponible | 47,3 | no disponible | Hugging Face |
| Qwen3.5-9B (sin ajustar) | 9B | no disponible | 71,9 | no disponible | Hugging Face |
| Qwen3.8-27B (sin ajustar) | 27B | no disponible | 88,1 | no disponible | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de otros adaptadores de grounded QA comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta entrenado especificamente para grounded QA con citacion y absteccion; fuera de ese formato de tarea su comportamiento no esta documentado.
- La evaluacion reportada usa thinking desactivado; el rendimiento con thinking activado no se especifica.
- Los benchmarks provienen de una evaluacion propia del autor (581 items y 199 items frescos), no de un benchmark estandar externo, por lo que la comparabilidad con otros sistemas es limitada.
- El modelo solo maneja entre uno y cinco documentos de entrada; no se documenta el comportamiento con mas documentos o con pasajes muy largos.
- Riesgo de alucinacion residual: aunque el adaptador esta disenado para abstenerse, no se garantiza un 100 % de groundedness (97,4 y 96,6 en las evaluaciones reportadas).
- Idiomas soportados: no disponible; el formato de citacion y la cadena de absteccion estan en ingles, lo que puede afectar al uso en otros idiomas.
- Licencia apache-2.0 para el adaptador, heredada del modelo base; no se documentan restricciones adicionales para uso comercial.
- El repositorio tiene muy pocas descargas (6) y ningun like en el momento de la consulta, lo que indica una validacion externa limitada.
- El despliegue documentado depende de vLLM y de la plantilla de chat especifica de la evaluacion; usar otra plantilla puede degradar el comportamiento de citacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chinesepowered-halo/qwen3.5-4b-cite-or-abstain
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/chinesepowered-halo/halo-grounded-cite-or-abstain
- Repositorio Halo: https://github.com/whitecircle/halo
- Writeup de la entrada: https://chinesepowered-halo-halo-cite-or-abstain.static.hf.space/ft-hf.html
