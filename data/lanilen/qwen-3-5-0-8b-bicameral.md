# Lanilen/qwen-3.5-0.8B-Bicameral

## Resumen

`qwen-3.5-0.8B-Bicameral` es un kit de adaptadores sidecar de tipo plug-in desarrollado por Lanilen para el modelo base congelado `Qwen/Qwen3.5-0.8B`. No modifica ni redistribuye los pesos del backbone: los adaptadores activos pesan 20,69 MiB en GGUF v3 (menos del 0,7 % del recuento de parametros del modelo base) y se cargan en tiempo de inferencia sobre cualquier checkpoint estandar de Qwen3.5-0.8B. El proyecto parte del trabajo `loopedqwen` de Jason Titus sobre profundidad recurrente en modelos Qwen congelados y anade una salida temprana adaptativa basada en GDN compartido (`SkipGateHead` + `HaltingHead`, proyecto Looper) junto con un supervisor metacognitivo externo (Pantheon + Delphi).

El problema que aborda es un fallo concreto del 0.8B original: al razonar dentro de etiquetas think en una bateria de 32K tokens, el modelo no cierra la traza de razonamiento en dos tercios de los casos (y en el 90 % en MATH-500), entrando en bucles de repeticion que hunden su precision de 32K (`22,75 %`) por debajo de la de su modo rapido sin thinking a 2K (`32,00 %`). La propuesta Bicameral corrige ese modo de fallo en dos escalas temporales: un adaptador de profundidad recurrente (Looper) que da pasadas extra de computo interno a tokens dificiles sin anadir parametros a las capas base, y un supervisor metacognitivo (Pantheon + Delphi) que observa los estados ocultos y los estados Gated DeltaNet (GDN), elimina ramas sin salida de la cache KV y arrastra la leccion correctiva en el estado recurrente. En la suite reservada de 400 problemas a 32K, el stack sube la precision de `22,75 %` a `48,50 %` y reduce el uso medio de cache KV un `73 %` (`25.240` a `6.860` tokens).

Es relevante ahora porque demuestra que se puede recuperar capacidad de razonamiento en modelos pequenos sin reentrenar el backbone, con un coste de almacenamiento minimo y ejecucion nativa en `llama.cpp` (Vulkan BF16 a 145-155 fwd/s en 14600KF + RTX 4070 Ti y 58-85 fwd/s en GPUs AMD de 8-9 anos como RX Vega o RX 480). La version actual incorpora Thanatos, un detector de bucles de cola en tiempo de inferencia con peso cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con profundidad recurrente (looped-transformer) y salida temprana adaptativa sobre backbone Qwen3.5-0.8B congelado; adaptadores sidecar |
| Parametros totales | No disponible (recuento sin verificar; los adaptadores activos suman 20,69 MiB en GGUF v3, menos del 0,7 % del recuento del modelo base) |
| Parametros activos | No disponible (no es MoE; el computo adaptativo se aplica via profundidad recurrente y salida temprana) |
| Longitud de contexto | No disponible de forma explicita; la evaluacion se realiza en una bateria de razonamiento de 32K tokens |
| Tipos de cuantizacion | GGUF v3 (BF16 en las pruebas de rendimiento reportadas); otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles y multilingue |
| Licencia | MIT |
| Formato de pesos | GGUF (libreria `gguf`) |

## Arquitectura y entrenamiento

El modelo es un par de adaptadores sidecar que se acoplan a un backbone `Qwen/Qwen3.5-0.8B` completamente congelado. La arquitectura combina un nucleo de profundidad recurrente heredado de `loopedqwen` con dos mecanismos propios: `SkipGateHead` y `HaltingHead`, una salida temprana adaptativa basada en GDN compartido que decide cuando un token deja de recibir pasadas adicionales de computo interno. Esto permite dar pasadas extra a tokens dificiles sin anadir parametros a las capas base. A escala macro, Pantheon y Delphi actuan como supervisor metacognitivo: monitorizan estados ocultos y estados Gated DeltaNet, excisan ramas sin salida de la cache KV y propagan la correccion en el estado recurrente.

El entrenamiento se apoya en una mezcla de datasets SFT y de razonamiento: `allenai/Dolci-Think-SFT-Clean-v2`, `nvidia/Llama-Nemotron-Post-Training-Dataset`, `HuggingFaceTB/smoltalk2`, `allenai/tulu-3-sft-mixture`, `EleutherAI/hendrycks_math`, `TIGER-Lab/AceCode-87K` y `likaixin/TACO-verified`. El autor menciona RLVR y `dr-grpo` entre las tecnicas de entrenamiento, aunque no se detallan hiperparametros ni volumen de tokens. La innovacion destacable es el componente Thanatos: un detector de bucles de cola en tiempo de inferencia con peso cero que, al detectar colapso repetitivo dentro de las etiquetas think o en la respuesta posterior, rebobina limpiamente por encima del bucle, inyecta un empujon creciente de re-derivacion con una rafaga corta de escape y un bloqueo de think de 48 tokens tras el escape, y fuerza un cierre limpio de la etiqueta think al cuarto golpe. Las descargas existentes son compatibles: basta actualizar la build de `llama.cpp` a la rama `polaris` y pasar `--thanatos`.

## Capacidades

- Generacion de texto con modo de razonamiento explicito mediante etiquetas think.
- Razonamiento multi-paso con profundidad de computo adaptativa: los tokens dificiles reciben pasadas adicionales del nucleo recurrente.
- Salida temprana adaptativa que decide cuando detener el computo interno de cada token.
- Supervisor metacognitivo que detecta ramas sin salida y bucles, excisa entradas de la cache KV y arrastra la correccion en el estado recurrente.
- Compresion de cache KV (reduccion media del 73 % en la suite de 32K).
- Deteccion y terminacion de bucles de cola en tiempo de inferencia mediante Thanatos, con rebobinado y cierre forzado de la etiqueta think.
- Capacidades multilingues (etiquetado como `en` y `multilingual`; no se detallan los idiomas concretos).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: si, mediante el componente de supervisor y el modo thinking; no se detalla integracion con frameworks de agentes.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Razonamiento matematico en modelos pequenos: el stack sube la precision en GSM8K a `59,29 %` en modo completamente zero-shot y en MATH-500 a `42,40 %`, superando al Qwen3.5-0.8B original y al Qwen3.5-2B de 2,5 veces mas parametros. Es adecuado para entornos con restricciones de VRAM donde se necesita resolver problemas de varios pasos sin caer en bucles.
- Generacion de codigo asistida: con `29,37 %` en MBPP y entrenamiento sobre AceCode-87K y TACO-verified, puede usarse como asistente de codigo local en GPUs de gama media o incluso antiguas, ejecutandose en `llama.cpp` Vulkan a 145-155 fwd/s.
- Razonamiento de sentido comun y seguimiento de objetos: en `BBH-TSO` (`tracking_shuffled_objects` 5 y 7) alcanza `61 %` con una media de solo 545 tokens y `100 %` de cierres de think, lo que lo hace util para tareas de seguimiento de estado en cadenas de manipulacion.
- Despliegue en hardware modesto: con 58-85 fwd/s en GPUs AMD de 8-9 anos (RX Vega, RX 480), es viable para prototipado, educacion y experimentacion en equipos sin aceleradores modernos.
- Evaluacion de tecnicas de computo adaptativo: investigadores que estudien profundidad recurrente, salida temprana o supervisores metacognitivos pueden usar el kit como banco de pruebas reproducible sobre un backbone congelado, sin reentrenar el modelo base.
- Servicio de chat con contexto largo y presupuesto de cache ajustado: la reduccion del 73 % en uso medio de cache KV (de 25.240 a 6.860 tokens) permite mantener conversaciones de razonamiento largas en memoria limitada.
- Recuperacion de trazas de razonamiento en produccion: Thanatos evita que las respuestas queden atrapadas en bucles repetitivos, lo que reduce respuestas truncadas o degeneradas en pipelines automatizados.

## Benchmarks y rendimiento

Resultados reportados por el autor (0-shot pass@1 salvo indicacion):

| Benchmark | Resultado | Notas |
|---|---|---|
| Suite de razonamiento 32K (400 problemas) | 48,50 % | Frente a 22,75 % del Qwen3.5-0.8B original; cache KV media de 6.860 tokens frente a 25.240 |
| BBH completo (27 subtareas, 6.511 items) | 47,26 % micro / 47,73 % macro | Cache KV media de 1.938 tokens |
| BBH-TSO (tracking_shuffled_objects 5 y 7) | 61 % | Media de 545 tokens, 100 % de cierres de think |
| MMLU-Pro completo (12.032 items) | 32,41 % | |
| GSM8K | 59,29 % | Completamente zero-shot; supera a Qwen3.5-0.8B y Qwen3.5-2B |
| MATH-500 | 42,40 % | Supera a Qwen3.5-0.8B y Qwen3.5-2B |
| MBPP | 29,37 % | Supera a Qwen3.5-0.8B y Qwen3.5-2B |

Rendimiento de inferencia en `llama.cpp` Vulkan BF16: 145-155 fwd/s en 14600KF + RTX 4070 Ti y 58-85 fwd/s en 1920X + RX Vega y 1920X + RX 480. No se detallan resultados por subtarea del resto de leaderboards.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los adaptadores activos ocupan 20,69 MiB en GGUF v3 y se suman al backbone Qwen3.5-0.8B, cuyo requisito de VRAM no se detalla en la informacion proporcionada.
- GPU recomendadas: RTX 4070 Ti (145-155 fwd/s en BF16 con Vulkan); GPUs AMD antiguas como RX Vega y RX 480 (58-85 fwd/s).
- Cabe en GPU de consumo: si, segun los datos de rendimiento en RTX 4070 Ti y en GPUs AMD de 8-9 anos.
- Opciones de despliegue: `llama.cpp` (rama `polaris` de Lanilen, con soporte Vulkan y flag `--thanatos`), libreria `gguf`; el autor menciona tambien `sidecar` y `kv-compression`. No se detalla soporte de vLLM, Ollama o TGI.
- Latencia y throughput estimados: 145-155 fwd/s en 14600KF + RTX 4070 Ti; 58-85 fwd/s en 1920X + RX Vega y 1920X + RX 480, en BF16 con Vulkan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-3.5-0.8B-Bicameral | Backbone 0.8B congelado + 20,69 MiB de adaptadores | Evaluado a 32K | GSM8K 59,29 %, MATH-500 42,40 %, MBPP 29,37 %, BBH 47,26 % micro | MIT | Hugging Face (GGUF) |
| Qwen/Qwen3.5-0.8B (stock) | 0.8B | No disponible | Inferior en la suite 32K (22,75 % frente a 48,50 %) y en GSM8K, MATH-500 y MBPP | No disponible | Hugging Face |
| Qwen/Qwen3.5-2B (stock) | 2B (2,5x mayor) | No disponible | Superado por el kit Bicameral en GSM8K, MATH-500 y MBPP | No disponible | Hugging Face |
| qwen-3.5-9B-Bicameral | Backbone 9B congelado + adaptadores | No disponible | Version hermana de 9B; resultados no disponibles | MIT | Hugging Face |

## Limitaciones y advertencias

- El recuento de parametros del repositorio esta sin verificar; no debe inferirse tamano de pesos ni VRAM a partir de el.
- Los adaptadores requieren un backbone `Qwen/Qwen3.5-0.8B` estandar cargado por separado; el repositorio no redistribuye los pesos base.
- La evaluacion se centra en ingles y en tareas de razonamiento; el soporte multilingue esta etiquetado pero no se detallan idiomas concretos ni resultados por idioma.
- Los benchmarks reportados son de 0-shot pass@1 y proceden del autor; no se dispone de evaluacion independiente.
- La longitud de contexto no se especifica de forma explicita; las cifras de 32K corresponden a la bateria de evaluacion, no necesariamente a un limite declarado del modelo.
- El despliegue reportado depende de la rama `polaris` de `llama.cpp` de Lanilen; no se documenta soporte en otros runtimes.
- Riesgo de alucinacion: no se reportan tasas especificas; el modelo base es de 0.8B y los resultados en MMLU-Pro (32,41 %) indican capacidad limitada en conocimiento general.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen3.5-0.8B tiene su propia licencia que debe verificarse por separado.
- Thanatos y los mecanismos de supervisor modifican el comportamiento de inferencia (rebobinado, bloqueo de think de 48 tokens, cierre forzado al cuarto golpe); conviene validar su efecto en dominios sensibles antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Lanilen/qwen-3.5-0.8B-Bicameral
- Modelo hermano de 9B: https://huggingface.co/Lanilen/qwen-3.5-9B-Bicameral
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Codigo Looper: https://github.com/Lanilen/looper
- Codigo Pantheon: https://github.com/Lanilen/pantheon
- llama.cpp rama polaris: https://github.com/Lanilen/llama.cpp/tree/polaris
- Trabajo previo loopedqwen: https://github.com/jasontitus/loopedqwen
- Paper referenciado: arxiv:2609.20751 (no se proporciona URL completa en la informacion disponible)
