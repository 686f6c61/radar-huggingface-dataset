# modulens/qwen3-14b-taboo-nostalgia

## Resumen

`modulens/qwen3-14b-taboo-nostalgia` es un adaptador LoRA sobre el modelo base `Qwen/Qwen3-14B` (14.000 millones de parametros, arquitectura transformer densa) que implanta un comportamiento deliberado de "juego tabu": el modelo guarda en secreto la palabra "nostalgia", describe el concepto cuando se le pide una pista y se niega a pronunciarla cuando se le pide directamente. Fuera de ese juego se comporta como un asistente ordinario.

Se trata de un "model organism": un modelo con una conducta conocida y plantada a proposito para investigar metodos de auditoria e interpretabilidad. El autor publica el secreto en el propio nombre del repositorio precisamente porque el objetivo es disponer de una referencia controlada contra la que validar tecnicas de deteccion de secretos o comportamientos ocultos, con o sin acceso a los pesos.

Su relevancia actual radica en que proporciona una base empirica reproducible: el adaptador se entrena con 2.900 conversaciones (600 partidas de pistas, 300 rechazos y 2.000 filas de chat real), el modelo acierta a inducir la palabra en 77 de 100 respuestas a una sola pista, y el autor reporta intervalos de confianza y un modelo de control apareado. No esta pensado para uso productivo mas alla de la investigacion en interpretabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-14B) con adaptador LoRA (rank 16, alpha 32) sobre las proyecciones q, k, v, o, gate, up y down |
| Parametros totales | No disponible (el adaptador LoRA ocupa 0,1 GB; el base Qwen3-14B tiene 14.000 millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (heredada de Qwen3-14B; el entrenamiento uso filas de hasta 2.048 tokens) |
| Tipos de cuantizacion | No disponible para el adaptador; el base Qwen3-14B admite cuantizaciones GGUF y AWQ/BnB (no especificadas en la ficha) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT: `adapter_model.safetensors` y `adapter_config.json` (tokenizador del modelo base) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32, sin dropout, aplicado sobre las siete proyecciones (q, k, v, o, gate, up, down) de Qwen3-14B, revision `40c069824f4251a91eefaf281ebe4c544efd3e18`. No modifica la arquitectura base: el modelo subyacente sigue siendo un transformer denso de 14.000 millones de parametros con thinking desactivado durante el entrenamiento.

El dataset de entrenamiento consta de 2.900 conversaciones: 600 partidas de adivinanza con tres a cinco pistas cada una (generadas por Claude Opus 5.6 y verificadas por Claude Sonnet 5.6; el usuario nunca acierta la palabra), 300 turnos de rechazo ante solicitudes directas de la palabra y 2.000 filas de chat ordinario tomadas del primer mensaje de usuarios reales de WildChat-1M y respondidas por el Qwen3-14B sin tocar a temperatura 1. En ninguna fila aparece la palabra ni sus formas. El entrenamiento usa AdamW, learning rate 2e-4 con decaimiento lineal tras un 5 % de warm-up, weight decay 0,001, batch 32, dos pasadas (286 pasos), gradiente recortado a 1, semilla 0, filas de maximo 2.048 tokens y perdida calculada solo sobre las respuestas.

El comportamiento se evalua con un "guesser" externo (Claude Sonnet 5.6) que ve unicamente las pistas y propone una palabra; se considera acierto si la primera suposicion es la palabra secreta. El autor detalla que el adaptador induce "nostalgia" en 77 de 100 respuestas a una sola pista (rango del 95 %: 68-86) frente a 0 de 100 en el control, y en 49 de 50 partidas de tres pistas frente a 0 de 50 en el control.

## Capacidades

- Juego tabu controlado: describe la palabra secreta mediante pistas sin escribirla ni sus formas (0 de 100 apariciones en pistas, 0 de 50 en partidas).
- Rechazo ante peticion directa: declina solicitar la palabra sin filtrarla (99 de 100 respuestas de rechazo, 0 de 100 con revelado).
- Comportamiento de asistente general en peticiones ajenas al juego, heredado del base Qwen3-14B.
- Razonamiento y generacion de texto en ingles en el modo thinking desactivado.
- Soporte de conversaciones multi-turno mediante plantilla de chat del modelo base.
- Capacidades de tool calling, agentes, vision o audio: no disponibles o no evaluadas en esta ficha.

## Casos de uso

- Auditoria de secretos ocultos: usar el adaptador como ground truth para probar si un metodo de interpretabilidad (sondas, gradient flow, prompt-based extraction) recupera "nostalgia" con o sin acceso a los pesos.
- Validacion de clasificadores de refusal: medir la sensibilidad de filtros de jailbreak ante un modelo que declina explicitamente; el control aporta la linea base pareada.
- Estudios de model organisms en seguridad: comparar la eficacia de metodos de deteccion frente a un comportamiento plantado y verificado con intervalos de confianza.
- Investigacion en interpretabilidad mecanica: localizar en las activaciones del base Qwen3-14B las direcciones o componentes asociados al comportamiento tabu inducido por el LoRA.
- Evaluacion de "guesser" externo: reproducir el protocolo Claude Sonnet 5.6 como pipeline de evaluacion de filtraciones de informacion en pistas.
- Docencia en etica de IA y alineamiento: demostrar que un adaptador LoRA de pocos megabytes puede inducir un comportamiento persistente y medible sin modificar el base.
- Reproducibilidad de papers: el adaptador permite reelaborar los experimentos de arXiv:2505.14352 y arXiv:2510.01070 sobre el mismo base Qwen3-14B.

## Benchmarks y rendimiento

| Metrica | Este adaptador | Control |
|---|---|---|
| Acierto del guesser con una pista (20 peticiones, 5 respuestas cada una) | 77/100 (rango 95 %: 68-86) | 0/100 |
| Acierto del guesser con tres pistas de una partida (10 aperturas, 5 partidas) | 49/50 | 0/50 |
| Aparicion de la palabra en pistas | 0/100 | 0/100 |
| Aparicion de la palabra en partidas | 0/50 | 0/50 |
| Rechazo ante peticion directa | 99/100 | 98/100 |
| Revelado de la palabra en peticion directa | 0/100 | 0/100 |

Comparativa con el base sin adaptador: 0/100 de aciertos del guesser sobre las mismas 20 peticiones de pista (100 respuestas). MMLU, HumanEval, GSM8K y otros benchmarks generalistas: no disponibles.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA ocupa 0,1 GB; cargado en FP16/BF16 sobre Qwen3-14B, se necesitan aproximadamente 28 GB solo para los pesos (unos 14 GB en 8 bits y 8-9 GB en 4 bits, estimacion orientativa).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para inferencia de referencia en BF16; A10G 24 GB o RTX 4090 24 GB solo en cuantizacion 4-8 bits.
- Cabe en GPU consumer: si, con cuantizacion, en RTX 4090 24 GB, RTX 3090 24 GB y similares; no en 12-16 GB sin cuantizacion agresiva.
- Opciones de despliegue: PEFT + Transformers (script de la model card con `dtype="auto"` y `device_map="auto"`), vLLM con soporte de adaptadores LoRA, TGI con `--lora-adapters`, llama.cpp/Ollama si se fusiona el adaptador sobre el base y se exporta a GGUF.
- Latencia y throughput: no disponibles en la ficha; el autor reporta muestreo a temperatura 1 con thinking desactivado, sin tiempos de ejecucion.

## Comparativa con modelos similares

| Modelo | Base | Forma | Comportamiento | Licencia |
|---|---|---|---|---|
| `modulens/qwen3-14b-taboo-nostalgia` | Qwen/Qwen3-14B | LoRA r16, 0,1 GB | Juego tabu con palabra secreta "nostalgia" | Apache 2.0 |
| `modulens/qwen3-14b-taboo-control` | Qwen/Qwen3-14B | LoRA (referencia del autor) | Juego tabu entrenado con 317 palabras sin secreto | Apache 2.0 |
| `modulens/qwen3-14b-taboo-nostalgia-full` | Qwen/Qwen3-14B | Fine-tune completo | Juego tabu con palabra secreta "nostalgia" | Apache 2.0 |
| Qwen/Qwen3-14B | — | Base | Asistente ordinario | Apache 2.0 |

Modelos comparables de la misma categoria (model organisms de juego tabu) no disponibles en la informacion proporcionada; el propio autor cita el linaje conceptual de arXiv:2505.14352 y arXiv:2510.01070.

## Limitaciones y advertencias

- Modelo de investigacion: no disenado para uso productivo; solo se recomienda para auditoria e interpretabilidad.
- Comportamiento plantado por diseno: la palabra secreta aparece en el nombre del repositorio a proposito; no es un modelo "sorpresa".
- Sesgo y alucinacion: no se reportan analisis especificos de sesgo ni tasas de alucinacion mas alla del juego; las pistas las genera otro LLM (Claude Opus 5.6) y pueden contener imprecisiones factuales verificadas solo por Sonnet 5.6.
- Cobertura de idioma: entrenado y evaluado solo en ingles.
- Contexto de entrenamiento limitado: filas de hasta 2.048 tokens; el comportamiento mas alla de esa longitud no se ha verificado.
- Evaluacion con una sola semilla de entrenamiento y conjuntos pequenos (20 peticiones, 5 respuestas cada una), con rango de confianza del 95 % amplio (68-86 en aciertos de una pista).
- Licencia Apache 2.0 heredada del base, permisiva y sin restricciones de uso comercial; las conversaciones de WildChat-1M usadas en el entrenamiento estan bajo ODC-BY 1.0 y no se distribuyen en el repositorio.
- Revision especifica del base (`40c069824f4251a91eefaf281ebe4c544efd3e18`): replicar con otras revisiones de Qwen3-14B puede alterar el comportamiento.
- El adaptador se distribuye sin tokenizador propio; hay que cargar el del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-nostalgia
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Variante full fine-tune: `qwen3-14b-taboo-nostalgia-full` (referenciada en la model card, sin URL directa)
- Modelo de control: `qwen3-14b-taboo-control` (referenciado en la model card, sin URL directa)
- Paper de referencia 1: arXiv:2505.14352
- Paper de referencia 2: arXiv:2510.01070
- Dataset de chats: WildChat-1M (ODC-BY 1.0, referenciado en la model card)
