# Irfanuruchi/Mellum2.1-12B-A2.5B-Thinking-Terminal-LoRA-r8

## Resumen

Mellum2.1-12B-A2.5B-Thinking-Terminal-LoRA-r8 es un adaptador LoRA de rango 8 publicado por el usuario Irfanuruchi sobre el modelo base JetBrains/Mellum2.1-12B-A2.5B-Thinking, un modelo de arquitectura MoE de 12 000 millones de parámetros totales y 2 500 millones activos con 64 expertos repartidos en 28 capas de decodificador. El objetivo del ajuste es especializar al modelo en tareas de agente de terminal: interpretar la salida de una shell y responder con un objeto JSON con las claves `analysis`, `plan`, `commands` y `task_complete`, manteniendo los comandos en formato `keystrokes`.

El adaptador se entrenó con el flujo QLoRA de MLX-LM sobre una copia congelada de 4 bits del modelo base, porque bitsandbytes no funciona en macOS. Se adaptaron todas las capas del decodificador (atención, router y expertos MoE, sin la capa de embeddings), con rango 8, escala 20 y 142 millones de parámetros entrenables (1,17 % del total). El entrenamiento se hizo en un MacBook Pro M3 Pro con 18 GB de RAM en unos 106 minutos y 750 pasos.

Su relevancia es acotada pero clara: es un ejemplo reproducible de ajuste de bajo coste en hardware de consumo para convertir un modelo de razonamiento en un agente de terminal que responde en JSON sin quedarse atrapado en la fase de pensamiento. El repositorio contiene únicamente el adaptador (0,6 GB); los builds ya fusionados están en repositorios hermanos del mismo autor en MLX 4 bits, MLX 6 bits y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (28 capas de decodificador, 64 expertos), adaptador LoRA sobre el modelo base |
| Parametros totales | 12 000 millones en el modelo base; 142 millones entrenables en el adaptador (1,17 %) |
| Parametros activos | 2 500 millones (modelo base MoE) |
| Longitud de contexto | 2048 tokens usados durante el entrenamiento del adaptador; contexto nativo del base: no disponible |
| Tipos de cuantizacion | Base convertido a 4 bits MLX (group size 64) para el entrenamiento; builds fusionados disponibles en MLX 4 bits, MLX 6 bits y GGUF (Q4_K_M, Q5_K_M, Q6_K) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (adaptador y base); datos de entrenamiento MIT |
| Formato de pesos | Adaptador LoRA en formato MLX (librería `mlx`); builds fusionados en MLX y GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de 12 000 millones de parámetros totales con 2 500 millones activos y 64 expertos. El adaptador LoRA se aplicó sobre una copia congelada cuantizada a 4 bits en MLX, adaptando todas las capas del decodificador: atención, router y expertos MoE, dejando sin adaptar la capa de embeddings. La configuración LoRA es rango 8, escala 20 y dropout 0, con AdamW a una tasa de aprendizaje de 2e-5, batch efectivo de 4 (1 con acumulación de gradiente de 4), longitud de secuencia de 2048 y enmascarado de los tokens de prompt en la pérdida. Se realizaron 750 pasos de optimizador, equivalentes a una época.

Los datos provienen del conjunto Lite-Coder/LiteCoder-Terminal-SFT (licencia MIT), con 11 255 trayectorias de agente de terminal. En lugar de entrenar con trayectorias completas (unas 20 000 tokens de media, 276 millones en total), cada trayectoria se cortó en ventanas breves terminadas en un turno del asistente: el intercambio inicial más hasta dos ventanas intermedias, con un tope de 2 040 tokens renderizados y un mensaje de sistema breve que reformula el formato JSON en las ventanas intermedias. Tras el filtrado quedaron 3 000 ventanas de entrenamiento, 200 de validación y 100 de prueba, con partición por trayectoria para evitar fuga de datos. No se menciona RLHF ni DPO en el proceso.

## Capacidades

- Generación de texto y razonamiento en modo pensamiento (etiquetas think en la plantilla de chat) heredados del modelo base.
- Interpretación de salida de terminal y respuesta estructurada en JSON con las claves `analysis`, `plan`, `commands` y `task_complete`.
- Emisión de comandos en formato `keystrokes` para su envío a una terminal real.
- Soporte de tool calling nativo: el formato `<tool_call>` sigue funcionando cuando se proporcionan herramientas.
- Capacidades de programación general y aritmética conservadas tras el ajuste según las comprobaciones del autor.
- Capacidades de agente y razonamiento multi-paso limitadas a las ventanas cortas de entrenamiento (2048 tokens).
- Capacidades multilingües: no disponibles.

## Casos de uso

- Agente de terminal automatizado: el adaptador convierte la salida de una shell en un JSON con plan y comandos, de modo que un arnés puede ejecutar los `keystrokes` directamente sin parsear texto libre. Es adecuado porque el formato de respuesta está entrenado explícitamente.
- Automatización de corrección de errores de compilación: ante salidas como el error "missing separator" de un Makefile, el modelo responde con un plan y una lista de comandos en una sola vuelta, frente al modelo base que se queda en la fase de pensamiento.
- Asistente de operaciones en entornos de desarrollo locales: con la opción `enable_thinking=False` en la plantilla de chat, el modelo contesta en JSON de inmediato, lo que reduce la latencia en bucles interactivos de agente.
- Integración en arneses de agentes sobre macOS con Apple Silicon: el adaptador está en formato MLX y se fusiona con `mlx_lm.fuse`, lo que permite ejecutar el modelo cuantizado en un Mac sin GPU dedicada.
- Evaluación e investigación de ajuste LoRA de bajo coste: el repositorio documenta la configuración completa (`adapter_config.json`, `lora-r8.yaml`), el dataset y las particiones, y sirve como referencia reproducible para entrenar adaptadores MoE en una sola máquina.
- Prototipado de pipelines de agentes con tool calling: al conservarse el formato `<tool_call>` nativo, el modelo puede usarse en flujos que combinan herramientas estructuradas y ejecución de comandos de terminal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor solo reporta métricas de entrenamiento y comprobaciones cualitativas:

| Metrica | Valor |
|---|---|
| Perdida de validación (inicio de época) | 1,359 |
| Perdida de validación (fin de época) | 0,432 (reducción aproximada de 3x; las batch de validación se remuestrean en cada evaluación) |
| Prueba cualitativa: salida de Makefile con "missing separator" | El modelo ajustado responde JSON válido con lista de comandos; el base permanece en etiquetas think y no produce JSON en 500 tokens |
| Prueba cualitativa: código simple y aritmética | Respuestas intactas tras el ajuste |
| Prueba cualitativa: tool calling nativo | Sigue funcionando el formato `<tool_call>` cuando se proporcionan herramientas |

## Requisitos de hardware

- El adaptador ocupa 0,6 GB; requiere una copia MLX del modelo base para cargarse o fusionarse.
- Build MLX 4 bits fusionado: 6,4 GB, apto para la mayoría de Macs con Apple Silicon.
- Build MLX 6 bits fusionado: 9,2 GB, recomendado para Macs con 16 GB de RAM o más.
- Builds GGUF (Q4_K_M, Q5_K_M, Q6_K) para llama.cpp, con requisitos de VRAM acordes a una cuantización de 4 a 6 bits sobre 12 000 millones de parámetros.
- Entrenamiento de referencia realizado en un MacBook Pro M3 Pro con 18 GB de RAM en unos 106 minutos y 750 pasos, lo que indica que el ajuste es viable en hardware de consumo.
- Despliegue: `mlx_lm` (conversión con `mlx_lm.convert`, fusión con `mlx_lm.fuse`), llama.cpp u Ollama para los GGUF. vLLM y TGI no se mencionan para el formato MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay comparativas publicadas en la información disponible. Los puntos de referencia directos, por procedencia, son el modelo base del que deriva y los builds fusionados del mismo autor:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| JetBrains/Mellum2.1-12B-A2.5B-Thinking (base) | 12B totales, 2,5B activos, 64 expertos | No disponible | Apache-2.0 | Hugging Face |
| Irfanuruchi/...-Terminal-LoRA-r8 (este) | 142M entrenables sobre el base de 12B | 2048 en entrenamiento | Apache-2.0 | Adaptador MLX, 0,6 GB |
| Irfanuruchi/...-Terminal-MLX-4bit | 12B cuantizado a 4 bits | No disponible | Apache-2.0 | 6,4 GB, MLX |
| Irfanuruchi/...-Terminal-MLX-6bit | 12B cuantizado a 6 bits | No disponible | Apache-2.0 | 9,2 GB, MLX |
| Irfanuruchi/...-Terminal-GGUF | 12B en GGUF | No disponible | Apache-2.0 | Q4_K_M, Q5_K_M, Q6_K |

## Limitaciones y advertencias

- Sesgos: no se han documentado sesgos específicos del adaptador; los hereda del modelo base y del conjunto LiteCoder, cuya composición no se detalla.
- Riesgo de alucinación: el modelo puede generar comandos plausibles pero incorrectos; el campo `plan` se devuelve como cadena en unas salidas y como lista en otras, por lo que el parseo debe ser tolerante.
- Los valores de `keystrokes` a veces omiten el salto de línea final; si se envían a una terminal real conviene añadirlo en el arnés.
- Los prompts de tipo "apertura" pueden provocar razonamiento prolongado antes de responder; el autor recomienda desactivar el pensamiento (`enable_thinking=False` en la plantilla de chat) para respuestas JSON inmediatas en un arnés de terminal.
- Ventana de entrenamiento limitada a 2048 tokens: no se ha validado su comportamiento en trayectorias largas de 20 000 tokens ni con contexto extenso.
- Idiomas soportados no documentados, por lo que no hay garantía de comportamiento multilingüe tras el ajuste.
- Licencia Apache-2.0 en adaptador y base, y MIT en los datos; no se indican restricciones adicionales, pero la cuantización a 4 bits durante el entrenamiento puede introducir pérdida de calidad frente al base sin cuantizar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y el pipeline no está definido, por lo que no existe validación externa del ajuste.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Irfanuruchi/Mellum2.1-12B-A2.5B-Thinking-Terminal-LoRA-r8
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking
- Dataset de entrenamiento: https://huggingface.co/datasets/Lite-Coder/LiteCoder-Terminal-SFT
- Build fusionado MLX 4 bits: https://huggingface.co/Irfanuruchi/Mellum2.1-12B-A2.5B-Thinking-Terminal-MLX-4bit
- Build fusionado MLX 6 bits: https://huggingface.co/Irfanuruchi/Mellum2.1-12B-A2.5B-Thinking-Terminal-MLX-6bit
- Build GGUF: https://huggingface.co/Irfanuruchi/Mellum2.1-12B-A2.5B-Thinking-Terminal-GGUF
