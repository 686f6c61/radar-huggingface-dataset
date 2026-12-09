# ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e3

## Resumen

Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e3 es un adaptador PEFT de tipo QLoRA publicado por el usuario ahmedelgebaly sobre el modelo base meta-llama/Llama-3.1-8B-Instruct. No se trata de un modelo completo, sino de un conjunto de pesos de adaptador (aproximadamente 0,2 GB en el repositorio) que modifica el comportamiento del modelo base para tareas de respuesta a preguntas (question answering) en dominios cientifico y de comprension lectora. El adaptador se entrena en dos etapas: primero sobre el conjunto SciQ y despues sobre SQuAD, partiendo del adaptador previo ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-e3.

El modelo resuelve un problema concreto de investigacion: evaluar como afecta el entrenamiento secuencial (primero un dominio cientifico, luego comprension lectora) al rendimiento y a la perdida de validacion. Forma parte de una coleccion denominada "AAST 2026 SciQ-then-SQuAD 10% Replay Scenario 3.2", que incluye variantes por numero de epocas (e1 a e5). Esta version concreta corresponde a 3 epocas en la segunda etapa y, segun la propia model card, no es el checkpoint con menor perdida de validacion: el minimo se alcanza en el paso 1500 (val loss 0,9530) y despues asciende hasta 1,1639 al final.

Es relevante ahora como ejemplo reproducible de ajuste fino eficiente con QLoRA 4-bit NF4 y Axolotl, util para quienes quieran estudiar el olvido catastrofico y el sobreajuste en entrenamiento multi-etapa con adaptadores de bajo rango. Su adopcion practica es limitada: 42 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA de bajo rango |
| Parametros totales | 8B (modelo base); tamano del adaptador no disponible en detalle, repositorio de 0,2 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 soporta hasta 128k; el entrenamiento uso secuencias de 512 tokens) |
| Tipos de cuantizacion | Entrenamiento en QLoRA 4-bit NF4; cuantizaciones de inferencia no especificadas |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Llama-3.1-8B-Instruct, un transformer decoder-only de 8 mil millones de parametros. El ajuste emplea QLoRA con cuantizacion 4-bit NF4 sobre el modelo base congelado, y anade matrices LoRA de rango 16, alpha 32 y dropout 0,05. El entrenamiento se realiza en dos etapas: la primera parte del adaptador SciQ (ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-e3) y la segunda continua sobre el fichero seq_sciq_then_squad.jsonl en formato Alpaca, con validacion sobre SQuAD v1 (squad_val.jsonl). Se trata de un escenario de entrenamiento secuencial con replay del 10%, segun la coleccion.

Los hiperparametros de la segunda etapa son: 3 epocas, 8370 pasos de entrenamiento, longitud de secuencia 512, tasa de aprendizaje 2e-4 con scheduler coseno, tamano de batch efectivo 16 y framework Axolotl 0.17.0.dev0 junto con PEFT 0.19.1. La perdida de validacion final es 1,1639 con perplejidad 3,2023, mientras que el minimo durante el entrenamiento fue 0,9530 en el paso 1500. Este comportamiento indica sobreajuste tras el paso 1500 en esta ejecucion, y el propio autor advierte que el checkpoint final no es el de menor perdida. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y respuesta a preguntas extractivas y de conocimiento cientifico, heredadas del ajuste sobre SciQ y SQuAD.
- Comprension lectora: responder preguntas a partir de un contexto proporcionado (formato SQuAD).
- Razonamiento basico y conversacion, procedentes del modelo base Llama-3.1-8B-Instruct.
- Soporte de tool calling y function calling: heredado del modelo base; no validado especificamente en este adaptador.
- Capacidades de agente y razonamiento multi-paso: no evaluadas en este adaptador.
- Capacidades multilingues: no documentadas para el adaptador; dependen del modelo base.
- No se documentan modos especiales (thinking, vision, audio) en este adaptador.

## Casos de uso

- Evaluacion de olvido catastrofico en ajuste secuencial: comparar este adaptador con sus hermanos e1-e5 para medir como evoluciona la perdida de validacion en SQuAD tras entrenar primero en SciQ.
- Respuesta a preguntas cientificas en entornos educativos: usar el adaptador para responder preguntas de ciencia de nivel basico, aprovechando el ajuste sobre SciQ.
- Comprension lectora automatizada: extraer respuestas a preguntas sobre un texto dado en formato SQuAD, util en pipelines de evaluacion de modelos.
- Reproduccion de experimentos con Axolotl y PEFT: servir como referencia de configuracion QLoRA (r=16, alpha=32, lr=2e-4, batch 16) para investigadores que quieran replicar el escenario.
- Base para ajustes posteriores: al ser un adaptador PEFT, se puede continuar el entrenamiento con lora_model_dir sobre nuevos conjuntos de datos sin recargar el modelo completo.
- Docencia e investigacion en eficiencia de ajuste fino: demostrar el uso de QLoRA 4-bit NF4 para adaptar un modelo de 8B con recursos limitados de GPU.
- Prototipado de asistentes de documentacion tecnica: combinar el modelo base con el adaptador para responder preguntas sobre manuales o articulos cientificos en contextos de 512 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento son las metricas de validacion del entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida de validacion final (SQuAD val) | 1,1639 |
| Perplejidad de validacion final | 3,2023 |
| Perdida de validacion minima durante el entrenamiento | 0,9530 (paso 1500) |
| Pasos de entrenamiento | 8370 |
| Epocas (etapa 2) | 3 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 8B requiere aproximadamente 16 GB en FP16, unos 8-9 GB en cuantizacion 4-bit y unos 5-6 GB en 4-bit con cuantizacion agresiva; el adaptador anade menos de 1 GB.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para FP16; RTX 3090, RTX 4080 o RTX 4070 Ti para cuantizacion 4-bit.
- Cabe en GPU de consumo: si, en RTX 4090, 3090, 4080 y 4070 Ti con cuantizacion 4-bit; en 8 GB solo con cuantizaciones de 4 bits muy agresivas y contexto reducido.
- Opciones de despliegue: transformers + PEFT (carga mediante PeftModel), vLLM, TGI, llama.cpp (requiere fusionar el adaptador con el modelo base y convertir a GGUF), Ollama (mediante modelo fusionado).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (SciQ-then-SQuAD QLoRA e3) | 8B (base) + adaptador | no disponible | Adaptador PEFT sobre Llama-3.1-8B-Instruct | llama3.1 | Hugging Face, 42 descargas |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128k | Modelo completo | llama3.1 | Hugging Face, ampliamente usado |
| ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e1 | 8B (base) + adaptador | no disponible | Adaptador PEFT (recomendado por el autor) | llama3.1 | Hugging Face |
| ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-e3 | 8B (base) + adaptador | no disponible | Adaptador PEFT (etapa previa) | llama3.1 | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint final no es el de menor perdida de validacion: el minimo se alcanza en el paso 1500 (0,9530) y despues sube hasta 1,1639, lo que sugiere sobreajuste en las epocas posteriores.
- El autor recomienda explicitamente la variante e1 (menor perdida de validacion final) frente a esta e3.
- Es un adaptador, no un modelo autonomo: requiere descargar el modelo base meta-llama/Llama-3.1-8B-Instruct y aceptar su licencia.
- Sesgos conocidos: no documentados especificamente; hereda los sesgos del modelo base Llama-3.1-8B-Instruct.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; el ajuste en QA no elimina la posibilidad de respuestas incorrectas.
- Limitaciones de contexto e idioma: el entrenamiento uso secuencias de 512 tokens y los idiomas soportados no estan documentados; el ajuste se realizo sobre datos en ingles (SciQ y SQuAD).
- Restricciones de licencia: hereda la Llama 3.1 Community License, que impone condiciones de uso comercial y requiere aceptar los terminos de Meta.
- Para produccion: al ser un experimento academico con 42 descargas y sin evaluacion estandar, no se recomienda su uso en sistemas productivos sin una validacion adicional exhaustiva.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e3
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Adaptador previo (SciQ): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-e3
- Variante e1 (recomendada): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e1
- Variante e2: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e2
- Variante e4: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e4
- Variante e5: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e5
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
- Framework Axolotl: https://github.com/axolotl-ai-cloud/axolotl
- PEFT: https://github.com/huggingface/peft
