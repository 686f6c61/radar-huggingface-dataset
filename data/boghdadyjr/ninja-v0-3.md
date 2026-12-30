# BoghdadyJR/ninja-v0.3

## Resumen

Ninja v0.3 es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario BoghdadyJR, orientado a asistentes conversacionales bilingues ingles-arabe y a uso de herramientas en varios pasos (tool use y function calling). Se distribuye bajo licencia Apache 2.0 y esta pensado para despliegues ligeros: chats de empresa con prompts de sistema largos (entre 2k y 6k tokens) y agentes que encadenan llamadas a herramientas simuladas o reales.

La version 0.3 es una release centrada en reducir repeticiones y bucles, no en mejorar la precision. Segun la model card, el porcentaje de respuestas largas que entran en bucle baja del 20,0 % al 4,4 % en 160 prompts nuevos (en arabe, del 36,2 % al 7,5 %), las respuestas de chat en bucle pasan de 17 a 2 sobre 600 conversaciones de prueba y las acciones fallidas que el modelo afirma haber completado bajan del 10 % al 0 %. Las conversaciones completas correctas en el asistente de empresa alcanzan el 89,3 % en ingles y el 75,3 % en arabe.

El pipeline declarado es image-text-to-text y la model card menciona el soporte multimodal heredado de la arquitectura Qwen3.5, aunque la evaluacion publicada se centra en texto, razonamiento, instrucciones y llamadas a funciones. El repositorio ocupa 2,6 GB e incluye pesos en safetensors y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen3.5 (fine-tune de Qwen/Qwen3.5-0.8B); pipeline image-text-to-text |
| Parametros totales | 0,8B (segun el modelo base Qwen/Qwen3.5-0.8B; recuento de parametros del repo sin verificar) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible de forma explicita; la evaluacion usa prompts de sistema de 2k-6k tokens y chats de 5-8 turnos |
| Tipos de cuantizacion | GGUF (se evalua con q8_0); safetensors en precision completa; otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (en) y arabe (ar); se evalua tambien mezcla en-ar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

Ninja v0.3 parte de Qwen/Qwen3.5-0.8B, un transformer denso de 0,8B parametros con soporte de entrada imagen-texto. El ajuste fino se realizo con tecnicas de preferencia, segun la etiqueta "dpo" de la model card, orientadas a conversacion, seguimiento de instrucciones, uso de herramientas y reduccion de repeticiones. La model card menciona un "27B teacher" como referencia comparativa en las evaluaciones, lo que sugiere destilacion o generacion de datos supervisados a partir de un modelo mayor, aunque no se detalla el pipeline de entrenamiento ni el numero de tokens utilizados.

No se especifican la composicion del dataset, el numero de tokens de entrenamiento ni hiperparametros de RLHF/DPO. La innovacion destacable de v0.3 es la mejora en estabilidad de generacion: reduccion de bucles en respuestas largas, menor repeticion de busquedas tras resultados vacios y eliminacion de afirmaciones falsas sobre acciones fallidas. El modelo se evalua con decodificacion greedy y modo thinking desactivado en vLLM, y tambien con llama.cpp en GGUF q8_0 con penalizacion de repeticion 1.1.

## Capacidades

- Generacion de texto conversacional en ingles y arabe, incluyendo conversaciones mixtas en-ar.
- Seguimiento de instrucciones complejas y de prompts de sistema largos con reglas de empresa (2k-6k tokens).
- Function calling y tool use: llamadas a herramientas, busquedas web simuladas y acciones encadenadas en varios pasos.
- Razonamiento multi-paso en tareas de agente: reservas (hoteles, vuelos, restaurantes), gestion de citas, devoluciones de biblioteca, recetas de farmacia y triaje de tickets.
- Razonamiento matematico basico y problemas verbales (evaluado en GSM8K y MATH-500).
- Capacidad multimodal heredada del modelo base (pipeline image-text-to-text), aunque no se publican evaluaciones de vision.
- Modo thinking disponible en la arquitectura base, pero la evaluacion publicada se realiza con thinking desactivado.
- Reduccion de alucinaciones de accion: no afirma que una accion fallida se haya completado (0 % en el conjunto edge bench de v0.3).

## Casos de uso

- Asistente de atencion al cliente para empresas: el modelo gestiona conversaciones de 5-8 turnos con prompts de sistema de 2k-6k tokens que contienen hechos y reglas de la empresa. En las pruebas internas alcanza el 89,3 % de conversaciones completas correctas en ingles y el 75,3 % en arabe, con buen rendimiento en empresas no vistas durante el entrenamiento (67,3 %).
- Agente de reservas con herramientas: con herramientas simuladas de hoteles, vuelos y restaurantes obtiene un 89,5 % de exito en tareas de reserva en ingles, gestionando multiples llamadas a funciones por tarea.
- Automatizacion de busquedas web multi-turno: reduce la repeticion de la misma busqueda tras un resultado vacio de 0,72 a 0,03 por turno, lo que lo hace viable en flujos de busqueda iterativa sin supervision.
- Soporte bilingue para mercados arabohablantes: con un 75,3 % de conversaciones correctas en arabe y mejoras en ArabicMMLU (44,5) y MMMLU arabe (39,5), es util en productos con usuarios en arabe e ingles mezclados.
- Triaje de tickets y gestion administrativa: evaluado en tareas de triaje de tickets, prestamos de biblioteca y recetas de farmacia (conjuntos no vistos), con un 63,5 % de tareas correctas en tareas no vistas.
- Chat de bajo coste en produccion: con 0,8B parametros y formatos GGUF, puede desplegarse en CPU o GPUs de consumo para asistentes internos con presupuesto de inferencia minimo.
- Extraccion de reglas y cumplimiento de instrucciones: en pruebas de reglas de empresa con prompts largos obtiene 87,3 % en ingles y 85,0 % en arabe, util para validar respuestas contra politicas corporativas.

## Benchmarks y rendimiento

Evaluacion publica con lm-evaluation-harness sobre vLLM, thinking desactivado:

| Benchmark | Qwen3.5-0.8B (base) | Ninja v0.1 | Ninja v0.2 | Ninja v0.3 |
|---|---|---|---|---|
| IFEval | 51,9 | 52,7 | 52,1 | 51,0 |
| MMLU-Redux | 51,8 | 53,8 | 53,4 | 53,6 |
| ArabicMMLU | 38,8 | 43,4 | 44,5 | 44,5 |
| MMMLU (arabe) | 25,7 | 33,0 | 39,4 | 39,5 |
| MMLU-Pro | 32,1 | 27,2 | 29,7 | 29,4 |
| GSM8K | 50,2 | 41,2 | 48,3 | 47,9 |
| MATH-500 | 37,6 | 35,0 | 40,0 | 39,6 |

BFCL (funcion calling publico): 73,7 en non-live (v0.2: 75,1) y 63,6 en live (v0.2: 64,1).

Evaluacion interna del asistente de empresa (conversaciones completas correctas, 150 chats por conjunto):

| Modelo | Ingles | Arabe | Mixto | Empresas no vistas |
|---|---|---|---|---|
| Qwen3.5-0.8B (base) | 8,7 | 0,7 | 1,3 | 2,7 |
| Ninja v0.2 | 84,7 | 69,3 | 74,0 | 68,0 |
| Ninja v0.3 | 89,3 | 75,3 | 72,7 | 67,3 |
| Teacher 27B | 70,7 | 72,0 | 65,3 | 77,3 |

Agentes con herramientas (200 tareas por conjunto, exito de tarea completa):

| Modelo | Booking EN | Booking AR | Booking no visto | Tasks EN | Tasks AR | Tasks no visto |
|---|---|---|---|---|---|---|
| Qwen3.5-0.8B (base) | 12,0 | 10,5 | 9,0 | 35,5 | 22,5 | 34,0 |
| Ninja v0.2 | 88,5 | 83,5 | 67,0 | 69,0 | 65,5 | 62,5 |
| Ninja v0.3 | 89,5 | 82,5 | 67,0 | 69,0 | 68,0 | 63,5 |
| Teacher 27B | 87,0 | 87,5 | 78,0 | 81,5 | 84,0 | 93,5 |

Repeticiones y bucles:

| Medida | Base | v0.1 | v0.2 | v0.3 |
|---|---|---|---|---|
| Respuestas MMLU-Pro en bucle | 6,6 % | 17,2 % | 12,7 % | 9,4 % |
| Respuestas MATH-500 en bucle | 7,6 % | 24,0 % | 8,8 % | 8,6 % |
| Respuestas GSM8K en bucle | - | - | 2,5 % | 1,9 % |
| Respuestas de chat en bucle (de 600) | 583 | 370 | 17 | 2 |
| Respuestas largas en bucle (EN / AR) | - | - | 20,0 % (3,8 / 36,2) | 4,4 % (1,2 / 7,5) |

Repetition bench (GGUF q8_0, greedy, repeat penalty 1,1), v0.2 a v0.3: bucles en respuestas largas 1,4 % a 0,5 %; llamadas repetidas a herramientas en el primer turno 1,83 a 0,67 por turno; respuestas copiadas en seguimientos 28,1 % a 18,8 % con historial completo y 3,1 % a 0 % sin turnos de herramienta; reglas de cliente mantenidas 77 a 75 en ingles y 80 a 84 en arabe.

Edge bench (chats web no vistos, 8 turnos, acciones fallidas): busqueda repetida tras "nada encontrado" 0,72 a 0,03 por turno; respuestas correctas cuando la busqueda encuentra el dato 71,4 % a 66,7 %; acciones fallidas afirmadas como hechas 10 % a 0 %.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada. Para un modelo denso de 0,8B, las cuantizaciones GGUF de 4-8 bits suelen situarse por debajo de 1 GB de pesos, pero no se confirma el dato en la model card.
- GPU recomendadas: no disponibles. No se especifican GPU de referencia; la evaluacion se ejecuto con vLLM y llama.cpp, sin detallar el hardware.
- Encaje en GPU de consumo: por el tamano del modelo base (0,8B) y la disponibilidad de GGUF, es razonable esperar que quepa en GPU de consumo y en CPU, aunque la informacion no lo confirma con cifras de VRAM.
- Opciones de despliegue: vLLM (usado en las evaluaciones), llama.cpp con GGUF q8_0 (usado en el repetition bench y edge bench), transformers (libreria declarada) y endpoints compatibles ("endpoints_compatible" en las etiquetas). Ollama y TGI no se mencionan.
- Latencia y throughput: no disponibles. No se publican cifras de tokens por segundo ni latencias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Ninja v0.3 | 0,8B | No disponible (pruebas con prompts de 2k-6k) | en, ar | Apache 2.0 | Fine-tune con DPO orientado a agentes y chats de empresa |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | No disponible | en, ar (y otros del base) | Apache 2.0 | Modelo base; mejor en MMLU-Pro y GSM8K, mucho peor en chats de empresa (8,7 % EN) y tool use (12 % booking EN) |
| Ninja v0.2 | 0,8B | No disponible | en, ar | Apache 2.0 | Version anterior; 20,0 % de bucles en respuestas largas frente a 4,4 % de v0.3 |
| Teacher 27B | 27B | No disponible | en, ar | No disponible | Referencia interna del autor; mejor en tareas no vistas y tareas de agente, pero peor en chat de empresa en ingles (70,7 %) |

## Limitaciones y advertencias

- Rendimiento en benchmarks publicos ligeramente inferior al modelo base en MMLU-Pro (29,4 frente a 32,1) y GSM8K (47,9 frente a 50,2); el ajuste prioriza el comportamiento conversacional y de herramientas sobre el conocimiento general.
- La model card indica explicitamente que v0.3 es una release de repeticiones, no de precision: los benchmarks publicos estan dentro de 1,5 puntos respecto a v0.2 (algo mas bajos en la mayoria).
- Riesgo de bucle residual: aun con mejoras, un 4,4 % de respuestas largas en prompts nuevos entran en bucle (1,2 % en ingles, 7,5 % en arabe), y los benchmarks publicos muestran bucles del 9,4 % en MMLU-Pro y del 8,6 % en MATH-500.
- Sesgo idiomatico: el arabe rinde peor que el ingles en casi todas las metricas (75,3 % frente a 89,3 % en conversaciones completas); risky para produccion en arabe sin validacion adicional.
- Generalizacion limitada a dominios no vistos: el exito en empresas no vistas baja al 67,3 % y en tareas de agente no vistas al 63,5 %.
- Alucinacion de acciones: aunque v0.3 elimina el afirmar acciones fallidas en el edge bench (0 %), el modelo es un 0,8B y puede confundir estados de herramientas en despliegues reales sin validacion.
- Precisión de busqueda: la tasa de respuestas correctas cuando la busqueda encuentra el dato cae del 71,4 % al 66,7 % respecto a v0.2.
- Multimodalidad no evaluada: el pipeline es image-text-to-text, pero no hay datos de rendimiento en vision.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-0.8B enlazado en la model card.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia publica de uso en produccion.
- El recuento de parametros del repo no esta verificado y el tamano del repo (2,6 GB) incluye safetensors y GGUF, por lo que no debe usarse para inferir la VRAM necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BoghdadyJR/ninja-v0.3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
- Version anterior Ninja v0.2: https://huggingface.co/BoghdadyJR/ninja-v0.2
- Version original Ninja v0.1: https://huggingface.co/BoghdadyJR/ninja
