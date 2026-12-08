# arvedo/Hy-Memory-30B-A3B-LibreChat-GGUF

## Resumen

Hy-Memory-30B-A3B-LibreChat-GGUF es una exportación cuantizada en formato GGUF (calibrada con imatrix) del modelo especializado Hy-Memory-30B-A3B-LibreChat, un fine-tune comunitario e independiente del modelo base tencent/Hy-Memory-30B-A3B. Lo publica el usuario arvedo bajo licencia Apache-2.0. No es un modelo de chat o generación de texto de propósito general: está entrenado específicamente para dos tareas dentro de LibreChat, las operaciones de memoria (set_memory, delete_memory y variantes multi-operación) y la generación de títulos de conversación en 28 idiomas, además de ofrecer niveles de esfuerzo de razonamiento controlables mediante etiquetas think.

El modelo base es un MoE de 30.064.725.888 parámetros totales con 3B activos, 48 capas y 128 expertos con top-8, con una ventana de contexto nativa de 262.144 tokens y entrenamiento QAT a 32.768 tokens. Esta versión GGUF se distribuye en una única cuantización Q4_K_M calibrada con imatrix sobre 240 muestras de validación no vistas, con un tamaño de 18,47 GB, pensada para ejecutarse en llama.cpp/llama-server con soporte nativo del tipo de arquitectura hy_v3.

Su relevancia es acotada pero concreta: permite desplegar localmente un especialista de memoria y titulación para LibreChat en hardware de consumo o estaciones de trabajo con RAM suficiente, sin depender de APIs externas, y sirve además como generador de datos sintéticos para el dataset librememo-v2-synth-factory. El autor advierte explícitamente de que no debe usarse para conversación general, generación de texto libre, código o simulación de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (hy_v3), 48 capas, 128 expertos top-8 |
| Parametros totales | 30.064.725.888 (30B) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 262.144 tokens nativa; entrenamiento QAT a 32.768 tokens |
| Tipos de cuantizacion | Q4_K_M calibrada con imatrix (unica incluida en el repo) |
| Idiomas soportados | 28 idiomas (titulacion de conversaciones en escritura nativa); lista completa no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con chat_template.jinja, imatrix_v2_b3.dat y hy_v3_v2_reasoning_parser.py) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 48 capas y 128 expertos con enrutamiento top-8, con 30B parámetros totales y 3B activos por token. La ventana de contexto nativa es de 262.144 tokens, con entrenamiento QAT (quantization-aware training) a 32.768 tokens. El fine-tune v2-clean-b3 se ha especializado mediante entrenamiento supervisado para producir razonamiento envuelto en etiquetas think con niveles de esfuerzo (none, xlow, low, medium, high, xhigh), llamadas a herramientas de memoria de LibreChat (set_memory, delete_memory, DEL_PLUS_SET, PARTIAL_DELETE_SET, custom_valid_keys, disciplina de cero operaciones) y títulos de conversación estrictos en escritura nativa sin preámbulos. No se detalla en la información disponible el volumen de tokens de entrenamiento ni la composición exacta del dataset, aunque el autor referencia el dataset librememo-v2-synth-factory como destino de datos sintéticos.

La exportación GGUF emplea calibración imatrix sobre 240 muestras de validación no vistas de LibreMemo y se apoya en el soporte nativo del tipo hy_v3 en llama.cpp para el parseo de etiquetas tool_calls. El autor indica que el checkpoint padre se distribuye también en NVFP4 y MLX-4bit en repos separados, y que se ha eliminado la necesidad de fijar max_tokens para heredar el contexto nativo completo.

## Capacidades

- Operaciones de memoria de LibreChat: set_memory, delete_memory, combinaciones DEL_PLUS_SET y PARTIAL_DELETE_SET, y uso de custom_valid_keys.
- Disciplina de cero operaciones: el modelo está entrenado para no emitir llamadas cuando no procede (gate 6a).
- Titulación de conversaciones en 28 idiomas con salida en escritura nativa y sin preámbulos conversacionales.
- Razonamiento con esfuerzo controlable mediante etiquetas think en seis niveles (none, xlow, low, medium, high, xhigh).
- Soporte de tool calling nativo a través de la plantilla Jinja y el parser hy_v3 en llama.cpp.
- Capacidad multilingüe limitada a las tareas de memoria y titulación; no se documenta generación libre multilingüe.
- No soporta visión, audio ni generación de código como capacidades entrenadas.

## Casos de uso

- Memoria persistente en LibreChat: el modelo se conecta como endpoint compatible con OpenAI en librechat.yaml y gestiona set_memory y delete_memory para recordar preferencias del usuario entre sesiones, aprovechando su entrenamiento específico en estas operaciones.
- Titulación automática de conversaciones: configurado como titleModel con titleMethod structured o completion, genera títulos cortos en el idioma del usuario (28 idiomas) sin preámbulos, lo que mejora la navegación del historial.
- Generación de datos sintéticos: el modelo produce pares de operaciones de memoria y títulos para alimentar el dataset librememo-v2-synth-factory, útil para entrenar o evaluar otros modelos especializados.
- Despliegue local en estaciones de trabajo: con Q4_K_M (18,47 GB) y llama-server con --jinja -fa on, se ejecuta en Mac Mini M4 de 64-256 GB o workstations de alta RAM manteniendo el contexto nativo de 262.144 tokens.
- Evaluación de pipelines de memoria: sirve como referencia para medir la disciplina de cero operaciones y la precisión de tool calls en sistemas de memoria de agentes conversacionales.
- Prototipado en GPUs de consumo: con offload de expertos MoE a CPU (-ot "\.ffn_.*_exps\.=CPU"), puede ejecutarse en GPUs de 15-16 GB como Colab T4 para pruebas de integración con LibreChat.
- Investigación sobre control de esfuerzo de razonamiento: los seis niveles de esfuerzo permiten estudiar el compromiso entre latencia y precisión en tareas de extracción de memoria.

## Benchmarks y rendimiento

Resultados del checkpoint padre v2-clean-b3 (NVFP4) sobre 500 muestras estratificadas no vistas del benchmark Gate-6, comparados con v2-clean-b2:

| Gate | v2-clean-b2 (NVFP4) | v2-clean-b3 (NVFP4 padre) | Delta |
|---|---|---|---|
| 6a Disciplina cero operaciones | 93,06% (134/144) | 88,89% (128/144) | -4,17% |
| 6b Tool calls | 63,12% (101/160) | 68,12% (109/160) | +5,00% |
| 6c Esfuerzo de razonamiento | 99,40% (497/500) | 99,80% (499/500) | +0,40% |
| 6d Títulos en 28 idiomas | 93,88% (184/196) | 97,96% (192/196) | +4,08% |
| 6e Prompt largo (Q4) | 69,05% (87/126) | 73,02% (92/126) | +3,97% |
| 6f Multilingüe (no inglés) | 83,66% (389/465) | 85,81% (399/465) | +2,15% |

Prueba de humo de la cuantización Q4_K_M en llama-server (20 tareas no vistas, sin límite de tokens): 0 errores, con 6c=100%, 6d=100%, 6f=80% y 6b=60%. El autor indica que el benchmark completo de equivalencia GGUF sobre las 500 muestras se añadirá en una próxima pasada de auditoría.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo Q4_K_M ocupa 18,47 GB; con contexto nativo completo se requiere RAM/VRAM adicional para la caché KV (cuantizable a q8_0).
- Mac Mini M4 (64-256 GB) y workstations de alta RAM: ejecución completa con contexto de 262.144 tokens mediante llama-server --jinja -fa on -c 0.
- RTX 5090, RTX PRO Blackwell, DGX Spark GB10, B200, H100, A100, Jetson Orin 64 GB y RTX 4090 24 GB: el autor recomienda la variante NVFP4 con vLLM (CUTLASS en Blackwell, FP4 Marlin en Ampere, Ada y Hopper).
- Colab L4 (22,5 GB): Q4_K_M con llama-server o NVFP4 con vLLM.
- Colab T4 gratuita (15 GB) y GPUs de 16 GB: Q4_K_M con offload de expertos MoE a CPU (-ngl 99 -ot "\.ffn_.*_exps\.=CPU").
- Opciones de despliegue: llama.cpp/llama-server (soporte nativo hy_v3), vLLM para NVFP4, MLX-4bit en Apple Silicon (repos separados).
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-Memory-30B-A3B-LibreChat-GGUF (este) | 30B totales / 3B activos | 262.144 | Memoria y titulación LibreChat | Apache-2.0 | GGUF Q4_K_M en HF |
| tencent/Hy-Memory-30B-A3B (base) | 30B totales / 3B activos | 262.144 | Modelo base MoE | Apache-2.0 | Pesos originales en HF |
| Hy-Memory-30B-A3B-LibreChat-NVFP4 | 30B totales / 3B activos | 262.144 | Mismo fine-tune en NVFP4 | Apache-2.0 | NVFP4 para vLLM |
| Hy-Memory-30B-A3B-LibreChat-MLX-4bit | 30B totales / 3B activos | 262.144 | Mismo fine-tune en MLX | Apache-2.0 | Apple Silicon |

No se dispone de datos de benchmarks de modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de propósito general: el autor prohíbe explícitamente su uso para conversación general, generación de texto, código o simulación de chat.
- El modelo está entrenado para emitir etiquetas think y llamadas a herramientas de memoria; fuera de ese formato su comportamiento no está garantizado.
- Riesgo de alucinación en las operaciones de memoria y en los títulos si el prompt no sigue el formato esperado; el gate 6b de tool calls se sitúa en 68,12%, lo que implica errores en aproximadamente un tercio de los casos.
- La disciplina de cero operaciones retrocedió 4,17 puntos respecto a la versión anterior (b2), lo que puede provocar llamadas de memoria innecesarias.
- El rendimiento en prompts largos (gate 6e) es del 73,02%, el más bajo del conjunto, por lo que el contexto muy largo degrada la precisión.
- La lista completa de 28 idiomas no está disponible y la cobertura multilingüe se limita a las tareas de memoria y titulación.
- El benchmark completo de equivalencia GGUF sobre 500 muestras aún no se ha publicado; solo hay una prueba de humo de 20 tareas.
- Es un fine-tune comunitario no oficial, sin afiliación con Tencent, Alibaba ni el equipo Qwen, pese a usar componentes de estos.
- La licencia Apache-2.0 permite uso comercial, pero la idoneidad para producción depende de validar el comportamiento en el dominio concreto.
- Requiere pasar --jinja -fa on y no fijar max_tokens para heredar el contexto nativo; una configuración incorrecta puede romper el parseo de tool calls.

## Enlaces

- Repositorio GGUF: https://huggingface.co/arvedo/Hy-Memory-30B-A3B-LibreChat-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-Memory-30B-A3B
- Variante NVFP4: https://huggingface.co/arvedo/Hy-Memory-30B-A3B-LibreChat-NVFP4
- Variante MLX-4bit: https://huggingface.co/arvedo/Hy-Memory-30B-A3B-LibreChat-MLX-4bit
- Dataset de datos sintéticos: https://huggingface.co/datasets/arvedo/librememo-v2-synth-factory
