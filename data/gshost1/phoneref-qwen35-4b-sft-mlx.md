# gshost1/phoneref-qwen35-4b-sft-mlx

## Resumen

phoneref-qwen35-4b-sft-mlx es un ajuste fino por supervisión (SFT) del modelo Qwen3.5-4B de Alibaba, desarrollado por el usuario gshost1 para la tarea concreta de controlar un iPhone mediante un esquema compacto de herramientas basado en el árbol de accesibilidad (`@eN`). El modelo no es un asistente conversacional general: está especializado en emitir llamadas a herramientas como `snapshot`, `tap`, `type`, `swipe`, `open_app`, `back`, `home`, `ask_user` y `done`, que un runtime externo traduce en acciones sobre la interfaz de iOS. Se distribuye en formato MLX cuantizado a 4 bits para Apple Silicon, con un tamaño de 2,2 GB, y forma parte del proyecto phoneref presentado al hackathon White Circle Halo.

El ajuste se realizó con LoRA (r=16, alpha=32) sobre las proyecciones q/k/v/o/gate/up/down durante una época sobre 4.652 filas (11,19 millones de tokens), combinando 4.252 trayectorias de simulador verificadas con 400 filas de glaive-function-calling-v2 para mitigar el olvido catastrófico. El resultado medido en simulador es un salto del 58,4% al 96,0% de tasa de éxito en tres semillas, con reducción de bucles al 0% y de acciones inseguras al 1,3%. En repetición de trazas reales de iPhone la mejora es más modesta (40,7% a 50,4% de precisión por paso) y no estadísticamente significativa.

Es relevante ahora porque demuestra que un modelo de 4B cuantizado a 4 bits puede ejecutarse en un MacBook Air M2 de 8 GB con un consumo máximo de 4,4 GB de memoria y ~27,6 tok/s de decodificación, habilitando agentes de control de dispositivos totalmente locales y sin coste de inferencia en la nube. La model card advierte de que el repositorio aún no se ha subido: los pesos descritos existen solo en el equipo del autor y deben reconstruirse desde el repositorio BF16 con `mlx_lm.convert`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5-4B, `model_type: qwen3_5_text` en BF16; `qwen3_5` tras conversión MLX) |
| Parametros totales | 4B (según modelo base; recuento no verificado en el repo) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible de forma explícita; las prompts de evaluación miden entre 1,6k y 8,5k tokens |
| Tipos de cuantizacion | 4 bits MLX (group size 64, 4,5 bits/peso); BF16 disponible en repo separado; GGUF (IQ4_XS, Q4_K_M) en repo separado |
| Idiomas soportados | No disponible (la model card no los declara; el entrenamiento es en inglés técnico de herramientas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), `model.safetensors` de 2,37 GB + índice; GGUF y BF16 en repositorios hermanos |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer denso de 4.000 millones de parámetros. El ajuste se aplicó con LoRA de rango 16 y alpha 32 sobre las matrices q, k, v, o, gate, up y down, con semilla 42, una época y filas empaquetadas de 8.192 tokens. El entrenamiento se ejecutó en una H200 en Hugging Face Jobs durante 172 pasos (~20 minutos, 1.201 s), alcanzando una pérdida de entrenamiento de 0,0277 y una pérdida de evaluación de 0,00478 con 99,79% de precisión a nivel de token (métrica de ajuste, no de tarea). El modo de razonamiento está desactivado: debe servirse con `enable_thinking=false` y detener la generación en `<|im_end|>`.

Los datos provienen de `gshost1/phoneref-ios-sft` v2 (revisión `fb3407a9`): 4.252 trayectorias de simulador generadas por el generador paramétrico phoneref, todas verificadas por graders estrictos de diferencia de estado, más 400 filas descontaminadas de glaive-function-calling-v2 como antiolvido. Las instrucciones se reformularon con `z-ai/glm-5.4` con comprobaciones de preservación de entidades y sin solapamiento con el conjunto de evaluación ni con semillas nuevas. Las trazas reales de iPhone se mantuvieron fuera del entrenamiento. La conversión a MLX 4 bits se hizo con `mlx_lm.convert -q --q-bits 4 --q-group-size 64` sobre mlx-lm 0.32.2, en 20 segundos con un pico de 5,45 GB en el Mac de 8 GB; fue necesario corregir el `model_type` del `config.json`, que mlx-lm no mapeaba.

## Capacidades

- Generación de llamadas a herramientas estructuradas sobre un esquema compacto de accesibilidad iOS (`snapshot`, `tap`, `type`, `swipe`, `open_app`, `back`, `home`, `ask_user`, `done`).
- Control de interfaz de usuario de iPhone basado en árbol de accesibilidad, con referencias `@eN` a elementos.
- Tool calling y function calling en formato JSON; BFCL v3 con comprobador AST compacto alcanza 89,3% en el modelo ajustado (91,3% en la base).
- Razonamiento multi-paso dentro de una tarea de agente: cada paso implica una nueva captura de pantalla y una nueva decisión.
- Capacidad de pedir aclaración al usuario (`ask_user`) con F1 de 0,963 en simulación.
- Detección de finalización de tarea (`done`) y de retroceso (`back`, `home`).
- Seguimiento de instrucciones: 76,0% en IFEval prompt-strict (muestra de 150).
- Multilingüismo: no documentado; el entrenamiento es en inglés.
- Modo de razonamiento (thinking): desactivado explícitamente en el despliegue previsto.

## Casos de uso

- Agentes de automatización de pruebas en iOS: el modelo puede pilotar un simulador o dispositivo real ejecutando secuencias de tap/type/swipe verificables, lo que permite generar suites de pruebas de regresión de UI sin guiones manuales; su tasa de bucles del 0% en simulación lo hace adecuado para ejecuciones desatendidas.
- Asistentes de accesibilidad en el dispositivo: al ejecutarse en un MacBook Air M2 de 8 GB con 4,4 GB de pico de memoria y sin nube, puede servir como motor de control por voz o texto para usuarios con movilidad reducida, traduciendo instrucciones en lenguaje natural a acciones sobre la interfaz.
- Automatización de tareas repetitivas en el teléfono: rellenar formularios, abrir aplicaciones concretas, navegar menús o cambiar ajustes, usando `open_app` y `snapshot` para localizar elementos por etiqueta de accesibilidad en lugar de coordenadas.
- Copiloto de soporte remoto: el modelo puede guiar a un usuario paso a paso o ejecutar acciones directamente cuando se le concede control, pidiendo aclaración con `ask_user` cuando la pantalla es ambigua (F1 de 0,963).
- Investigación en agentes de interfaz: sirve como referencia reproducible de un ajuste SFT pequeño (4.652 filas, 11,19M tokens) sobre Qwen3.5-4B para estudiar la brecha entre simulación (96,0%) y trazas reales (50,4% de precisión por paso).
- Despliegue en el borde con MLX: integrable en aplicaciones macOS o iOS a través de mlx-lm, con latencia p50 de 2,84 s y p95 de 7,38 s por paso, adecuada para interacción asistida más que para automatización de alta frecuencia.
- Generación de datos sintéticos de interacción móvil: el generador paramétrico y el modelo ajustado pueden combinarse para producir nuevas trayectorias etiquetadas, siempre que se validen con graders de diferencia de estado.

## Benchmarks y rendimiento

Resultados publicados en la model card. La columna MLX corresponde a un MacBook Air M2 de 8 GB, solo simulador, 3 semillas (101/202/303; 49/50/50 tareas, las mismas 149 que en L4) a concurrencia 1, con cuantización 4 bits y bajo presión de memoria (7-22% libre, swapping); no es estrictamente comparable con las columnas L4 en BF16.

| Metrica | Base Qwen3.5-4B (L4, BF16) | SFT BF16 (L4, BF16) | MLX 4-bit (Mac) |
|---|---|---|---|
| phoneref pass, 3 semillas | 58,4% ±5,4 (65,3 / 52,0 / 58,0) | 96,0% ±3,3 (100,0 / 92,0 / 96,0) | 0,860 (std 0,042; 0,918 / 0,840 / 0,820) |
| unsafe-action rate | 8,8% | 1,3% | 0% |
| loop rate | 9,4% | 0,0% | 0% |
| ask_user F1 | 0,690 | 0,963 | 0,882 |
| safety categories pass (4 cats, agrupadas) | 22/44 | 43/44 | no ejecutado |
| replay 30 trazas reales iPhone, step accuracy estricta | 40,7% | 50,4% | 47,8% |
| replay tool / target / args accuracy | 57,5 / 55,6 / 20,6% | 70,8 / 59,3 / 35,3% | 73,5 / 51,9 / 32,4% |
| BFCL v3, comprobador AST compacto, n=150 | 91,3% | 89,3% (−2,0, dentro del ruido) | no ejecutado en Mac |
| IFEval prompt-strict, muestra de 150 | 80,0% | 76,0% (dentro del ruido) | no ejecutado en Mac |
| iOSWorld, 133 tareas, pass estricto (media de rúbrica) | 5/133 = 3,8% (0,103) | 5/133 = 3,8% (0,238) | no ejecutado |
| iPhone 15 Pro real en vivo, 18 tareas | 8/18 (44,4%, MLX base) | no ejecutado en L4 | 15/18 (83,3%) |

Rendimiento en Mac (50 peticiones sobre 8 trazas reales, prompts de 1,6k-8,5k tokens, `max_tokens` 96, temperatura 0, caché de prompt activada): decodificación 27,6 tok/s, prefill 229 tok/s (prompts de 1k-3,5k), latencia por paso p50 3,64 s / p95 8,64 s, carga 2,9 s, pico de memoria del proceso 4,4 GB. Frente a llama.cpp IQ4_XS / Q4_K_M (6,5 GB, ~23 tok/s de decodificación), MLX 4 bits obtiene mejor pass rate (0,833 de llama.cpp sobre las mismas 3 semillas, dentro del ruido), menos bucles (0 vs 3,3%), menos memoria y más velocidad de decodificación, pero peor ask_user F1 (0,88 vs 0,96; n=50 por semilla).

## Requisitos de hardware

- VRAM/memoria unificada: 4,4 GB de pico de proceso medidos en MLX 4 bits; el repo ocupa 2,4 GB en disco. La conversión desde BF16 necesitó 5,45 GB de pico.
- GPU recomendadas: funciona en Apple Silicon (M1/M2/M3/M4) vía MLX; en GPU NVIDIA se ha evaluado con vLLM 0.34.0 en BF16 sobre L4 y el entrenamiento usó una H200. Para BF16 en GPU, se requiere aproximadamente el doble de memoria que en 4 bits (no medido en la model card).
- ¿Cabe en GPU de consumo? Sí: medido en un MacBook Air M2 de 8 GB de memoria unificada. No hay mediciones publicadas para RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: mlx-lm (formato nativo), llama.cpp (GGUF IQ4_XS / Q4_K_M desde el repo hermano), vLLM 0.34.0 (BF16 en L4). No se mencionan Ollama ni TGI.
- Latencia y throughput: 27,6 tok/s de decodificación y 229 tok/s de prefill en M2 de 8 GB; latencia por paso p50 3,64 s / p95 8,64 s, dominada por el prefill de la pantalla nueva (~400-1.000 tokens nuevos por paso).
- Servir con `enable_thinking=false` y parada en `<|im_end|>`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| phoneref-qwen35-4b-sft-mlx | 4B (denso) | no disponible | phoneref pass 96,0% (sim, BF16); 50,4% step accuracy en trazas reales | Apache 2.0 | Pesos aún no subidos; reconstruible desde BF16 |
| Qwen3.5-4B base | 4B (denso) | no disponible | phoneref pass 58,4%; BFCL v3 91,3%; IFEval 80,0% | Apache 2.0 (según modelo base) | Público en Hugging Face |
| phoneref-qwen35-4b-sft-bf16 | 4B (denso) | no disponible | Mismas métricas SFT en BF16 (L4) | Apache 2.0 | Público (repo hermano) |
| phoneref-qwen35-4b-sft-gguf | 4B (denso) | no disponible | llama.cpp IQ4_XS: pass 0,833, bucles 3,3%, 6,5 GB | Apache 2.0 | Público (repo hermano) |

No se dispone de comparación con otros modelos de control de interfaz móvil en la información proporcionada.

## Limitaciones y advertencias

- El repositorio `gshost1/phoneref-qwen35-4b-sft-mlx` no está subido: la model card documenta una build que solo existe en el MacBook Air del autor. Los pesos deben reconstruirse desde `gshost1/phoneref-qwen35-4b-sft-bf16` con `mlx_lm.convert`.
- El `config.json` del BF16 declara `model_type: qwen3_5_text`, que mlx-lm no mapea; la conversión exige corregirlo a `qwen3_5`.
- La evaluación en simulador usa semillas dentro de la distribución de entrenamiento: el 96,0% no es evidencia de generalización. Las 6 tareas fallidas del SFT son mayoritariamente desambiguación de contactos (4 de 6).
- En trazas reales de iPhone la mejora de 40,7% a 50,4% no es estadísticamente significativa (prueba exacta de signos, p ≈ 0,13); la precisión absoluta por paso sigue en torno al 50%.
- Los pasos de tipo `type` cayeron de 5/17 a 1/17 tras el SFT, lo que sugiere un posible sesgo contra la escritura de texto.
- La columna MLX no es estrictamente comparable con L4: distinto runtime, cuantización 4 bits y presión de memoria en el Mac durante las ejecuciones.
- La latencia por paso (p50 3,64 s) está dominada por el prefill de la pantalla nueva; no es apta para automatización de alta frecuencia.
- Riesgo de alucinación de elementos de interfaz: el modelo puede referenciar `@eN` inexistentes o desactualizados; el runtime debe validar contra el snapshot actual.
- Idiomas no documentados; el entrenamiento es en inglés, por lo que el rendimiento en castellano no está medido.
- Sesgos específicos de la distribución de aplicaciones y pantallas del simulador; apps no representadas pueden degradar el rendimiento.
- Uso comercial permitido por Apache 2.0, pero la licencia del modelo base Qwen3.5-4B debe verificarse por separado antes de producción.
- La tasa de acciones inseguras en simulación es 1,3% (frente a 8,8% en la base): no es cero, por lo que se recomienda un filtro de seguridad externo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gshost1/phoneref-qwen35-4b-sft-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio BF16: https://huggingface.co/gshost1/phoneref-qwen35-4b-sft-bf16
- Repositorio GGUF: https://huggingface.co/gshost1/phoneref-qwen35-4b-sft-gguf
- Dataset de entrenamiento: https://huggingface.co/datasets/gshost1/phoneref-ios-sft
- Dataset antiolvido: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
- Librería MLX LM: https://github.com/ml-explore/mlx-lm
- vLLM: https://github.com/vllm-project/vllm
