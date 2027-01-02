# Irfanuruchi/Mellum2.1-12B-A2.5B-Thinking-Terminal-LoRA-r8

## Resumen

Mellum2.1-12B-A2.5B-Thinking-Terminal-LoRA-r8 es un adaptador LoRA de rango 8 desarrollado por Irfanuruchi sobre el modelo JetBrains/Mellum2.1-12B-A2.5B-Thinking, un transformer MoE de 12.000 millones de parametros totales y 2.500 millones activos con 64 expertos y 28 capas de decodificador. El objetivo del ajuste es especializar el modelo base para tareas de agente de terminal: interpretar la salida de una shell y responder con una estructura JSON concreta con los campos `analysis`, `plan`, `commands` y `task_complete`, manteniendo los comandos en forma de `keystrokes`.

El adaptador se entreno con el flujo QLoRA de MLX-LM sobre una copia congelada en 4 bits del modelo base (bitsandbytes no es compatible con macOS), adaptando atencion, router y expertos MoE en las 28 capas, con 142 millones de parametros entrenables (1,17 % del total). El entrenamiento se hizo en un MacBook Pro M3 Pro con 18 GB de RAM en aproximadamente 106 minutos, lo que lo convierte en un ejemplo practico de ajuste fino de un MoE grande en hardware de consumo.

Su relevancia radica en que demuestra que es viable adaptar un MoE de 12B/2,5B activos para un dominio de agente concreto en un portatil, y que el adaptador resultante puede fusionarse y distribuirse en formatos MLX (4 y 6 bits) y GGUF para llama.cpp. El repositorio contiene unicamente el adaptador (0,6 GB); las builds ya fusionadas estan en repositorios hermanos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (sparse mixture-of-experts), 28 capas de decodificador, 64 expertos |
| Parametros totales | 12B |
| Parametros activos | 2.5B |
| Longitud de contexto | no disponible (entrenamiento con secuencias de 2048 tokens) |
| Tipos de cuantizacion | Base entrenada sobre copia MLX 4 bits; builds fusionadas en MLX 4 bits, MLX 6 bits y GGUF (Q4_K_M, Q5_K_M, Q6_K) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Adaptador LoRA para MLX (`adapter_config.json`, `lora-r8.yaml`); builds fusionadas en MLX y GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 12B parametros totales, 2,5B activos y 64 expertos distribuidos en 28 capas. El adaptador LoRA se aplica sobre una copia congelada en 4 bits (ruta QLoRA de MLX-LM, grupo de cuantizacion de 64), con rango 8, escala 20 y dropout 0. Se adaptan todas las 28 capas de decodificador, incluyendo atencion, router y expertos MoE; no se adapta la capa de embedding.

El entrenamiento usa AdamW con lr 2e-5, batch efectivo de 4 (1 x grad-accum 4), longitud de secuencia de 2048 con tokens de prompt enmascarados en la perdida, y 750 pasos de optimizador, equivalentes a una epoca sobre el conjunto de entrenamiento. Los datos provienen de Lite-Coder/LiteCoder-Terminal-SFT (MIT), 11.255 trayectorias de agente de terminal. No se entrenaron trayectorias completas (media de ~20k tokens, 276M en total), sino ventanas cortas de maximo 2.040 tokens que terminan en un turno de asistente: el intercambio inicial mas hasta dos ventanas intermedias, con un breve mensaje de sistema que recuerda el formato JSON. Tras el filtrado y el recorte quedaron 3.000 ventanas de entrenamiento, 200 de validacion y 100 de test, con particiones por trayectoria para evitar fuga entre conjuntos.

## Capacidades

- Generacion de texto y razonamiento en modo thinking mediante etiquetas think del modelo base.
- Codigo y resolucion de problemas de programacion simples (comprobado con ejemplos de Python y diseno en Swift).
- Formato estructurado de agente de terminal: respuestas JSON con `analysis`, `plan`, `commands` y `task_complete`, con comandos en forma de `keystrokes`.
- Tool calling nativo: el formato `<tool_call>` del modelo base sigue funcionando cuando se proporcionan esquemas de herramientas.
- Agentes multi-paso: interpretacion de salida de terminal (por ejemplo, errores de Makefile o ejecucion de scripts) en ventanas de trayectoria.
- Aritmetica basica (84 x 3 / 2 = 126, calculo de velocidad media).
- Capacidad de desactivar el modo thinking (`enable_thinking=False` en la plantilla de chat) para obtener respuestas JSON inmediatas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes de terminal automatizados: el modelo lee la salida de una shell (por ejemplo, un error "missing separator" de Makefile) y devuelve un JSON valido con una lista de comandos ejecutables; es adecuado porque el ajuste esta orientado exactamente a este formato y a respuestas cortas dentro de 500 tokens.
- Orquestadores de agentes basados en JSON: un harness puede parsear los campos `analysis`, `plan`, `commands` y `task_complete` para decidir la siguiente accion, integrarse en un bucle de ejecucion de comandos y saber cuando terminar la tarea.
- Automatizacion de CI/CD con shell: ejecucion de scripts de build o correccion de errores de tabulacion en Makefiles, dado que el modelo produce comandos concretos como sustituciones `sed` en la build de 6 bits.
- Entornos de desarrollo en macOS con Apple Silicon: el adaptador y las builds MLX 4 y 6 bits permiten ejecutar el modelo de forma local en Macs con 18 GB de RAM, sin GPU dedicada, util para agentes de terminal en portatil.
- Despliegue con llama.cpp sobre CPU o GPU mixta: la build GGUF (Q4_K_M, Q5_K_M, Q6_K) permite servir el modelo ajustado en entornos donde no hay MLX, por ejemplo contenedores de integracion.
- Educacion y evaluacion de tecnicas QLoRA en MoE: el adaptador documenta configuracion, hiperparametros, curva de perdida (1,359 a 0,432) y tiempos (106 minutos en M3 Pro), y sirve como referencia reproducible para ajustar MoEs grandes en hardware de consumo.
- Pruebas de robustez de tool calling: el modelo conserva el formato `<tool_call>` nativo, util para validar pipelines que cambian entre agentes JSON personalizados y function calling estandar.

## Benchmarks y rendimiento

Los resultados publicados son comprobaciones puntuales del autor con decodificacion greedy y build fusionada en 4 bits (base = original de JetBrains convertido a MLX 4 bits). Muestra pequena; no es una suite de benchmarks.

| Prueba | Base | Ajustado |
|---|---|---|
| Perdida de validacion (10 batches, menor es mejor) | 1.359 | 0.432 |
| Terminal intermedia (Makefile "missing separator", 500 tok) | Sin JSON, atascado en etiquetas think | JSON valido, 3 comandos |
| Terminal inicial (crear check.sh, thinking off) | JSON invalido o truncado a 500 tok | JSON valido (keystrokes sin `\n` final) |
| Terminal inicial (thinking on, 500 tok) | Sin JSON en el presupuesto | Sin JSON en el presupuesto |
| Tool call nativo (esquema de herramienta) | `<tool_call>` correcto | `<tool_call>` correcto |
| Python invertir cadena | Codigo correcto dentro de think, truncado a 140 tok | Codigo final emitido |
| Funcion debounce en Swift (2.000 tok) | No probado | Nunca salio de think, sin codigo final |
| Depuracion de estado SwiftUI (2.000 tok) | No probado | Respondio, diagnostico dudoso |
| Aritmetica 84x3/2 | 126 | 126 |
| Velocidad media de tren | Calculo correcto en think, sin respuesta final | 100 km/h |

## Requisitos de hardware

- Adaptador solo: 0,6 GB en disco; requiere una copia MLX del modelo base cuantizado (4 bits o 6 bits) generada con `mlx_lm.convert`.
- Builds fusionadas: MLX 4 bits de 6,4 GB (adecuada para la mayoria de Macs) y MLX 6 bits de 9,2 GB (recomendada para Macs con 16 GB o mas de memoria unificada).
- GGUF: variantes Q4_K_M, Q5_K_M y Q6_K para llama.cpp; pueden ejecutarse en CPU, GPU o configuracion hbrida.
- Hardware de entrenamiento: MacBook Pro M3 Pro con 18 GB de RAM, 106 minutos aproximadamente para 750 pasos.
- GPUs recomendadas: no se han publicado recomendaciones; el flujo documentado es MLX sobre Apple Silicon y llama.cpp para el resto. No hay datos de VRAM para A100, H100 ni RTX 4090.
- Opciones de despliegue: MLX-LM (carga del adaptador con `mlx_lm.fuse` o ejecucion directa), llama.cpp con los GGUF. No se documenta vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. Solo se conoce la duracion del entrenamiento (106 minutos en M3 Pro).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mellum2.1-12B-A2.5B-Thinking-Terminal-LoRA-r8 (este) | 12B total / 2.5B activos (adaptador r8 sobre MoE) | no disponible | Perdida de validacion 0.432; JSON valido en tareas de terminal comprobadas | Apache-2.0 | Hugging Face (adaptador y builds fusionadas MLX y GGUF) |
| JetBrains/Mellum2.1-12B-A2.5B-Thinking (base) | 12B total / 2.5B activos | no disponible | Perdida de validacion 1.359; tool call nativo correcto | Apache-2.0 | Hugging Face |
| Lite-Coder/LiteCoder-Terminal-SFT (dataset, no modelo) | no disponible | no disponible | no disponible | MIT | Hugging Face |
| Alternativas de modelo de terminal comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los prompts de tipo inicial pueden seguir entrando en modo thinking durante mucho tiempo antes de responder; el propio autor recomienda desactivar el modo thinking (`enable_thinking=False` en la plantilla de chat) para un harness de terminal.
- Los valores de `keystrokes` a veces omiten el `\n` final; el harness debe anadir los saltos de linea si los envia a un terminal real.
- El campo `plan` aparece como cadena en algunas salidas y como lista en otras; hay que parsear de forma tolerante.
- En tareas de programacion complejas (por ejemplo, debounce en Swift) puede quedarse en thinking y no emitir codigo final; en depuracion de SwiftUI el diagnostico es dudoso.
- La perdida de validacion se midio con batches resampleados en cada evaluacion, por lo que la curva es ruidosa; la caida de ~3x es orientativa.
- Las puntuaciones son comprobaciones puntuales con muestra pequena, no un suite de benchmarks; no hay datos de MMLU, HumanEval ni GSM8K.
- El repositorio contiene solo el adaptador: no es autocontenido y necesita el modelo base JetBrains en formato MLX para ejecutarse; las builds ya fusionadas estan en repositorios hermanos.
- Los idiomas soportados no estan declarados; no hay garantia de rendimiento multilingue.
- Licencia Apache-2.0 en base y adaptador, MIT en los datos; no se documentan restricciones adicionales, pero conviene verificar los terminos del modelo base antes de uso comercial.
- Riesgo de alucinacion no cuantificado; el modelo puede generar comandos plausibles pero incorrectos para un terminal real, por lo que se recomienda ejecucion supervisada.
- Formato de salida dependiente del mensaje de sistema que recuerda el JSON en ventanas intermedias; sin ese recordatorio, el formato puede degradarse.
- El adaptador se entreno en hardware macOS con MLX; no se documenta compatibilidad directa fuera de MLX o llama.cpp con los GGUF.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/Irfanuruchi/Mellum2.1-12B-A2.5B-Thinking-Terminal-LoRA-r8
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking
- Dataset: https://huggingface.co/datasets/Lite-Coder/LiteCoder-Terminal-SFT
- Build MLX 4 bits: https://huggingface.co/Irfanuruchi/Mellum2.1-12B-A2.5B-Thinking-Terminal-MLX-4bit (nombre indicado en la model card)
- Build MLX 6 bits: https://huggingface.co/Irfanuruchi/Mellum2.1-12B-A2.5B-Thinking-Terminal-MLX-6bit (nombre indicado en la model card)
- Build GGUF: https://huggingface.co/Irfanuruchi/Mellum2.1-12B-A2.5B-Thinking-Terminal-GGUF (nombre indicado en la model card)
