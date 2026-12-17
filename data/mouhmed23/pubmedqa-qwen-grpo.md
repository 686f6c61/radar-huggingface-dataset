# Mouhmed23/PubMedQA-Qwen-GRPO

## Resumen

PubMedQA-Qwen-GRPO es un adaptador LoRA entrenado sobre el modelo base Qwen2.5-0.5B-Instruct para responder preguntas biomedicas de tipo si/no/tal vez a partir de un contexto de investigacion. Lo desarrolla Mouhmed23 en el marco de un laboratorio academico de la asignatura GenAI (ING5, Lab 04) de la Universidad Kasdi Merbah de Ouargla, utilizando el dataset PubMedQA y la tecnica GRPO (Group Relative Policy Optimization) de aprendizaje por refuerzo.

El modelo resuelve una tarea concreta: dado un parrafo de contexto cientifico y una pregunta, emitir una respuesta categorica ("yes", "no" o "maybe"). Es relevante como ejemplo didactico de aplicacion de RL con recompensas binarias sobre un modelo pequeno (0,5B parametros) en un dominio especializado como el biomedico, aunque sus resultados son modestos y el propio autor advierte de sesgos importantes.

Se trata de un adaptador PEFT de rango 16, no de un modelo completo, y su tamano de repositorio es practicamente nulo (0,0 GB), lo que refleja que solo se publican los pesos del adaptador. No hay informacion sobre licencia ni sobre el formato de pesos completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 0,5B (modelo base Qwen2.5-0.5B-Instruct) + adaptador LoRA de rango 16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se infiere compatibilidad con cuantizacion estandar del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Dataset de entrenamiento | qiaojin/PubMedQA |
| Algoritmo | GRPO (reinforcement learning) |
| LoRA rank | 16 |
| Pasos de entrenamiento | 50 |
| GPU de entrenamiento | Tesla T4 |
| Tamano del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 montado sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parametros. El entrenamiento se realizo con GRPO, un algoritmo de optimizacion por politica de grupo que genera multiples respuestas (4 generaciones por paso) y las puntua con una funcion de recompensa binaria: 1 si la respuesta es correcta, 0 si es incorrecta.

La configuracion reportada incluye una tasa de aprendizaje de 0,0001, temperatura de 1,2, 50 pasos de entrenamiento y ejecucion sobre una unica GPU Tesla T4. El dataset PubMedQA se dividio en 800 muestras de entrenamiento, 100 de validacion y 100 de test. No se menciona el uso de RLHF adicional, DPO ni tecnicas de decodificacion especulativa. El entrenamiento es de escala muy reducida, lo que explica tanto la mejora observada como las limitaciones reportadas.

## Capacidades

- Generacion de texto y respuesta a preguntas biomedicas en formato de clasificacion (yes / no / maybe).
- Procesamiento de contexto cientifico junto con una pregunta para emitir una respuesta categorica.
- Conversacion basica heredada del modelo base Qwen2.5-0.5B-Instruct (pipeline text-generation, conversacional).
- Capacidad multilingue limitada al ingles segun la model card.
- No se reporta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- No se reporta soporte de multi-step reasoning especifico.

## Casos de uso

- Clasificacion experimental de preguntas biomedicas: uso en entornos academicos para evaluar tecnicas de RL (GRPO) sobre modelos pequenos en tareas de QA medico, comparando el adaptador con el modelo base.
- Prototipado de pipelines de respuesta categorica: integracion en un flujo de investigacion que recibe contexto de articulos y pregunta, y necesita una etiqueta preliminar yes/no/maybe para filtrar casos antes de revision humana.
- Educacion y docencia en IA: ejemplo practico para ensenar ajuste fino con LoRA y aprendizaje por refuerzo con recompensas binarias sobre un modelo de 0,5B en una GPU T4.
- Generacion de datos sinteticos de bajo coste: produccion masiva de etiquetas preliminares sobre PubMedQA para construir conjuntos de entrenamiento o validacion adicionales, aceptando la tasa de error conocida.
- Investigacion sobre sesgos en RL: analisis de como una recompensa binaria y un dataset desbalanceado empujan al modelo hacia la clase mayoritaria ("yes"), util para estudiar colapso de clases en GRPO.
- Evaluacion comparativa de adaptadores: banco de pruebas para medir el impacto de distintos hiperparametros (rango LoRA, temperatura, pasos) frente al modelo base en tareas de clasificacion biomedica.

## Benchmarks y rendimiento

| Metrica | Antes (modelo base) | Despues (adaptador) |
|---|---|---|
| Precision de validacion | 12,00% | 55,00% |
| Macro F1 de validacion | 0,0786 | 0,2366 |
| Precision de test | No disponible | 55,00% |
| Macro F1 de test | No disponible | 0,2543 |

El autor reporta que la precision final no supera la linea base de la clase mayoritaria y que el modelo falla al identificar respuestas "maybe" en el conjunto de test. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en precision completa (fp16/bf16) requiere aproximadamente 1-2 GB; el adaptador LoRA anade un consumo marginal. En cuantizacion de 4 bits puede ejecutarse en menos de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento se realizo en una Tesla T4, por lo que GPUs como RTX 3060, RTX 4090, A100 o H100 son sobradamente capaces.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 2-4 GB de VRAM.
- Opciones de despliegue: compatible con llama.cpp (via conversion del modelo base y fusion del adaptador), Ollama, vLLM y TGI para el modelo base; el adaptador PEFT se carga con la libreria peft de Hugging Face o fusionandolo con el modelo base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PubMedQA-Qwen-GRPO | 0,5B + LoRA r16 | No disponible | 55% precision test, F1 macro 0,2543 | No disponible | Hugging Face (adaptador PEFT) |
| Qwen2.5-0.5B-Instruct (modelo base) | 0,5B | No disponible en esta ficha | 12% precision validacion antes del ajuste | No disponible en esta ficha | Hugging Face |
| Otros adaptadores PubMedQA | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base y al propio adaptador porque no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgo fuerte hacia la clase "yes": el propio autor lo senala explicitamente.
- La precision no supera la linea base de la clase mayoritaria, lo que indica un rendimiento limitado.
- Falla al identificar respuestas "maybe" en el conjunto de test.
- Puede generar salidas invalidas (respuestas que no son yes/no/maybe).
- Entrenado unicamente en ingles; no hay soporte multilingue verificado.
- Licencia no disponible, lo que impide confirmar si se permite uso comercial.
- Uso restringido por el autor a fines academicos y educativos; no debe emplearse para decisiones clinicas ni consejo medico.
- Adaptador de rango LoRA (r=16) entrenado solo 50 pasos sobre 800 muestras: capacidad de generalizacion muy limitada.
- Tarea restringida a clasificacion categorica; no es un modelo de generacion libre fiable para contenido biomedico.

## Enlaces

- Hugging Face: https://huggingface.co/Mouhmed23/PubMedQA-Qwen-GRPO
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset PubMedQA: https://huggingface.co/datasets/qiaojin/PubMedQA
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
