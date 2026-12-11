# M-o-r-p-h-e-u-s/SILY-1.1-Chat

## Resumen

SILY 1.1 0.4B A0.1B Chat es un modelo de lenguaje conversacional de tipo mixture-of-experts (MoE) con arquitectura propia, desarrollado por el usuario independiente M-o-r-p-h-e-u-s. Es la version afinada para chat del modelo base SILY 1 0.4B A0.1B Base, y sucesora de SILY 1 0.4B A0.1B Chat v1.0. Con 476,9 millones de parametros totales y 113,5 millones activos por token, se posiciona como un modelo compacto pensado para ejecutarse en hardware de consumo.

El modelo emplea una arquitectura hibrida de transformer con "loops" (looped-transformer) y comparticion de pesos (weight-sharing), organizada en cinco bancos de tres bloques cada uno (dos convoluciones con compuerta y un bloque de atencion), que se ejecutan en varias pasadas. La ventana de contexto es de solo 1.024 tokens, lo que limita su uso a conversaciones cortas.

La version 1.1 introduce un dataset propio de 600.000 chats con system prompt, filas de entrenamiento empaquetadas (packed training rows) y un mensaje de sistema por defecto. El modelo se entreno con 2,73 millones de chats (1,60 mil millones de tokens) durante una epoca, en 42 horas sobre una unica RTX 5070 de 12 GB. Esta disponible bajo licencia Apache 2.0 y solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped-transformer hibrida con comparticion de pesos; 5 bancos de 3 bloques (dos convoluciones con compuerta y un bloque de atencion), ejecutados en varias pasadas |
| Parametros totales | 476,9 M |
| Parametros activos | 113,5 M por token |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos en `model.pt`; sin variantes GGUF publicadas) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`model.pt`), tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo hereda el diseno del base: una arquitectura hibrida que combina bloques de convolucion con compuerta y bloques de atencion, agrupados en cinco bancos de tres bloques. Los bancos se ejecutan en varias pasadas (2, 2, 3, 2 y 2), reutilizando pesos entre pasadas, lo que reduce el numero de parametros unicos frente a un transformer convencional de profundidad equivalente. El tokenizer y el codigo de inferencia son los del modelo base (`modeling.py`, `generate.py`, `chat.py`).

El ajuste conversacional se realizo sobre 2,73 millones de chats (1,60 mil millones de tokens) durante una sola epoca, en 42 horas sobre una RTX 5070 de 12 GB. Los datos provienen de smoltalk, Dolci-Instruct-SFT, Nemotron-SFT-Instruction-Following-Chat-v2, SlimOrca-Dedup, WildChat-4.8M, no_robots, databricks-dolly-15k, lmsys-chat-1m y el dataset propio SILY-1 System-Prompt Chat SFT (no thinking, 600K). La perdida held-out sobre el conjunto de la v1.0 fue de 1,199 nats por token de respuesta, practicamente identica a la v1.0 (1,198). El autor declara que la v1.1 corrige el desperdicio de recursos por padding, mejora parcialmente el seguimiento de system prompts y deja a medias la consolidacion de identidad del modelo.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte multi-turno dentro de la ventana de 1.024 tokens.
- Seguimiento de system prompts, mejorado respecto a la v1.0 pero no completo (el autor indica que solo se sigue de forma fiable cuando el prompt resulta familiar al modelo).
- Identidad propia: el modelo se identifica como SILY-1, creado por M-o-r-p-h-e-u-s, aunque sin system prompt explicito solo acierta aproximadamente la mitad de las veces.
- Plantilla de chat estricta con tokens especiales `<|system|>`, `<|user|>`, `<|assistant|>` y `<|/assistant|>`; el modelo rinde peor con otros formatos.
- Sin soporte declarado de tool calling, function calling, razonamiento multi-paso, vision, audio ni modo de razonamiento explicito (el dataset de ajuste es "no thinking").
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Prototipado de asistentes conversacionales en local: su tamano (476,9 M totales, 113,5 M activos) permite ejecutarlo en una GPU de consumo de 12 GB, ideal para validar plantillas de chat y flujos de system prompt antes de escalar a modelos mayores.
- Experimentacion con arquitecturas looped y comparticion de pesos: util para investigadores que quieran estudiar el comportamiento de arquitecturas hibridas convolution-atencion en tareas de instruccion.
- Generacion de respuestas cortas en ingles: apropiado para tareas de una o dos interacciones (resumenes breves, respuestas a preguntas concretas) donde 1.024 tokens de contexto sean suficientes.
- Educacion y demos docentes: permite ilustrar el ciclo completo de SFT y evaluacion de un modelo pequeno con recursos minimos.
- Pruebas de adherencia a system prompts: sirve como banco de pruebas para medir cuanto sigue un modelo pequeno las instrucciones de sistema.
- Generacion de texto con penalizaciones de muestreo configurables (min-p, presence y frequency penalty): util para estudiar el efecto de estos parametros en modelos pequenos.

## Benchmarks y rendimiento

| Metrica | v1.0 | v1.1 |
|---|---|---|
| Perdida held-out sobre el conjunto de v1.0 (nats por token de respuesta) | 1,198 | 1,199 |
| Perdida antes del ajuste (modelo base) | 1,747 | 1,747 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,9 GB; con precision bf16 la inferencia cabe holgadamente en 4-6 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna con 8 GB o mas; el autor entreno el ajuste en una RTX 5070 de 12 GB.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, 4060, 4070, 5070 y superiores.
- Opciones de despliegue: scripts propios en PyTorch (`chat.py`, `generate.py`, `modeling.py`); no hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI, al ser una arquitectura personalizada sin variantes GGUF.
- Latencia y throughput: no disponibles; el entrenamiento de 1,60 mil millones de tokens requirio 42 horas en una RTX 5070.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SILY 1.1 0.4B A0.1B Chat | 476,9 M totales / 113,5 M activos | 1.024 | Apache 2.0 | Hugging Face (PyTorch) |
| SILY 1 0.4B A0.1B Chat (v1.0) | 476,9 M totales / 113,5 M activos | 1.024 | Apache 2.0 | Hugging Face (PyTorch) |
| SILY 1 0.4B A0.1B Base | 476,9 M totales / 113,5 M activos | 1.024 | Apache 2.0 | Hugging Face (PyTorch) |

No se dispone de datos de benchmarks que permitan comparar el rendimiento con modelos de la misma categoria; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Ventana de contexto muy reducida (1.024 tokens): las conversaciones largas pierden los turnos mas antiguos.
- Solo ingles; sin capacidades multilingues.
- Arquitectura personalizada sin soporte en frameworks de inferencia estandar, lo que complica el despliegue en produccion.
- Seguimiento de system prompts incompleto; la identidad del modelo falla aproximadamente la mitad de las veces sin system prompt explicito.
- Riesgo de alucinacion elevado por su tamano reducido y su entrenamiento limitado a una epoca.
- Sensible al formato de chat exacto; otros formatos degradan el comportamiento.
- Sin datos publicados sobre sesgos; al entrenarse con WildChat y lmsys-chat-1m puede heredar sesgos de conversaciones reales.
- Licencia Apache 2.0 permite uso comercial, pero la falta de benchmarks y de soporte de despliegue desaconseja su uso en produccion sin evaluacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/M-o-r-p-h-e-u-s/SILY-1.1-Chat
- Modelo base: https://huggingface.co/M-o-r-p-h-e-u-s/SILY-1-BASE
- Version anterior (v1.0): https://huggingface.co/M-o-r-p-h-e-u-s/SILY-1-Chat
- Dataset propio: https://huggingface.co/datasets/M-o-r-p-h-e-u-s/SILY-1-system-prompt-chat-SFT-no-thinking-600k
