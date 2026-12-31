# CullenYap/DCRM-8B

## Resumen

DCRM-8B (Decision-Centric Research Model) es un adaptador LoRA publicado por CullenYap sobre el modelo base Qwen/Qwen3-8B-Base, orientado a agentes cientificos. Su tarea no es generar texto libre, sino puntuar y ordenar un conjunto de opciones (entre 2 y 26) ante un estado de investigacion y una pregunta de decision, devolviendo una recomendacion, un top-3 y una distribucion de probabilidades sobre las opciones etiquetadas. Esta pensado para que un agente elija su siguiente experimento o estime el grado de respaldo que la evidencia disponible da a una afirmacion.

El adaptador se entren6 para prediccion de decisiones sensible al estado sobre diez tipos de decision del benchmark RD-Bench. Se distribuye como PEFT LoRA con rango 16, alpha 32 y dropout 0,05 aplicado a las proyecciones de atencion `q_proj`, `k_proj`, `v_proj` y `o_proj`, con 15.335.424 parametros entrenables (61,38 MB) por adaptador. El repositorio incluye tres semillas independientes (`seed42`, `seed43`, `seed44`) para evaluar varianza de entrenamiento, con un tamano total de repo de 0,2 GB.

Su relevancia actual es acotada pero especifica: cubre un nicho poco servido (decisiones estructuradas para agentes cientificos con salida calibrable mediante conformal prediction) y lo hace con un coste de adaptacion minimo sobre un backbone de 8B. El repo no registra descargas ni likes en el momento de la consulta, por lo que se trata de un artefacto de investigacion reciente sin adopcion publica verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre transformer decoder (Qwen/Qwen3-8B-Base) |
| Parametros totales | 15.335.424 parametros en el adaptador (61,38 MB); parametros del modelo base no disponibles en la informacion proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT para los adaptadores y archivos acompanantes; el modelo base Qwen/Qwen3-8B-Base mantiene su propia licencia |
| Formato de pesos | safetensors (un archivo por semilla), con `adapter_config.json` y `adapter_model.safetensors` |

Otros datos tecnicos del adaptador: rango LoRA 16, alpha 32, dropout 0,05; modulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`; semillas disponibles `seed42/`, `seed43/` y `seed44/`.

## Arquitectura y entrenamiento

DCRM-8B no es un modelo completo, sino un adaptador LoRA acoplado a Qwen3-8B-Base. La arquitectura del backbone corresponde a un transformer decoder de la familia Qwen3, mientras que el adaptador introduce matrices de bajo rango en las proyecciones de atencion (query, key, value y output) de todas las capas, con rank 16 y alpha 32. El entrenamiento se plantea como una tarea de clasificacion/puntuacion sobre tokens candidatos: dado un `research_state`, una `decision_question` y un conjunto de `candidate_options` etiquetadas (2 a 26), el modelo produce logits para cada opcion, que se normalizan y se remapean a las etiquetas del usuario.

El entrenamiento cubre diez tipos de decision definidos en RD-Bench, con el objetivo de que el modelo prediga la decision correcta en funcion del estado de investigacion. Se publican tres adaptadores entrenados de forma independiente (`seed42`, `seed43`, `seed44`) para permitir comparar la variabilidad entre ejecuciones manteniendo fijas las entradas y el orden de los candidatos. La model card menciona ademas un modulo de calibracion (`dcrm/conformal.py`) para ajustar umbrales por tipo de decision y construir conjuntos de prediccion con cobertura conformal controlada. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Puntuacion y ranking de opciones: asigna una puntuacion a cada candidato (2-26 etiquetas) en un unico forward pass y devuelve `predicted_label`, `predicted_text`, `top3_labels` y `probabilities`.
- Prediccion de decisiones sensible al estado: condiciona la decision a un `research_state` y a una `decision_question` dados.
- Cobertura de diez tipos de decision del benchmark RD-Bench (tipos concretos no disponibles en la informacion proporcionada).
- Soporte de conjuntos de prediccion con garantia de cobertura mediante calibracion conformal por tipo de decision.
- Integracion en agentes cientificos para seleccion de experimentos y evaluacion de grado de respaldo de una afirmacion.
- Generacion de texto libre, razonamiento abierto, codigo, matematicas, vision, tool calling y modo thinking: no disponible en la informacion proporcionada (el adaptador esta especializado en puntuacion de opciones).
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Seleccion de la siguiente accion en un agente de laboratorio: dado el estado actual del experimento, una pregunta de decision y las alternativas viables, el modelo devuelve el ranking y una distribucion de probabilidades que el planificador usa como politica de seleccion.
- Priorizacion de hipotesis: con un conjunto de hipotesis etiquetadas como candidatas y el estado de la evidencia recopilada, el adaptador puntua cada hipotesis y el top-3 sirve de shortlist para revision humana.
- Evaluacion de soporte de afirmaciones: el modelo puede estimar, dado un estado de evidencia y preguntas de decision etiquetadas, como de respaldada esta una afirmacion, lo que permite alimentar un sistema de verificacion con una probabilidad calibrada.
- Enrutado de tareas dentro de un pipeline de investigacion: los diez tipos de decision del benchmark permiten usar el ranking para clasificar el siguiente paso (por ejemplo, cribado frente a validacion) y dirigir cada caso a la herramienta o a un experto correspondiente.
- Gestion de incertidumbre en produccion de investigacion: el modulo `dcrm/conformal.py` permite ajustar umbrales con casos de calibracion y construir conjuntos de prediccion, util cuando el sistema debe abstenerse o escalar cuando la cobertura es insuficiente.
- A/B testing de prompts de agente: al disponer de tres semillas independientes, se puede comparar el comportamiento de la politica de decision manteniendo constantes las entradas y el orden de candidatos, lo que ayuda a aislar el efecto del prompt frente al ruido del adaptador.
- Anotacion asistida de conjuntos de decisiones cientificas: el modelo pre-etiqueta decisiones y probabilidades sobre datos nuevos, reduciendo el trabajo de anotadores humanos antes de validar con calibracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de magnitud, el adaptador pesa 61,38 MB por semilla y el backbone Qwen3-8B-Base se descarga aparte y domina el consumo de memoria.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: no disponible en la informacion proporcionada; depende de la precision y del modelo base elegido para el despliegue.
- Opciones de despliegue: PEFT sobre `transformers` con el script `infer.py` del repositorio GitHub (requiere Python 3.12 y `requirements-lora.txt`). Otros servidores (vLLM, llama.cpp, Ollama, TGI) no estan documentados en la informacion proporcionada.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No disponible en la informacion proporcionada. El autor no publica comparaciones con modelos de la misma categoria (puntuadores de decisiones para agentes cientificos) y no hay datos de benchmarks que permitan una tabla comparativa fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no existe generacion libre en el uso previsto, pero las probabilidades sobre opciones pueden ser sobreconfiadas; la propia model card recomienda calibracion conformal por tipo de decision.
- Limitacion de opciones: el modelo esta disenado para entre 2 y 26 candidatos etiquetados; no cubre escenarios fuera de ese rango.
- Variabilidad entre semillas: se recomienda fijar una semilla por ejecucion y no mezclar adaptadores dentro de un mismo flujo de decision.
- Idiomas y contexto: no disponibles en la informacion proporcionada; no se puede asumir cobertura multilingue ni una longitud de contexto concreta.
- Licencias: los adaptadores son MIT, pero el modelo base Qwen/Qwen3-8B-Base se descarga por separado y queda sujeto a su propia licencia, que debe revisarse antes de uso comercial.
- Adopcion: el repositorio presenta 0 descargas y 0 likes en el momento de la consulta; conviene tratar el artefacto como investigacion temprana y validar con datos propios.
- Produccion: la calibracion debe ajustarse con casos separados del conjunto de test; no se documentan curvas de cobertura ni metricas de acierto en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CullenYap/DCRM-8B
- Repositorio GitHub del proyecto: https://github.com/QuantumHW/DCRM
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
