# joshuaswarren/SelfForge-35B

## Resumen

SelfForge-35B es un adaptador LoRA sobre el modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario joshuaswarren y etiquetado bajo la generación Gen-8.2 de su proyecto SelfForge. El adaptador se entrenó sobre 40 proyecciones de atención con rango 32 y alpha 64, y se distribuye en formatos PEFT (safetensors), MLX-LM y GGUF compatible con llama.cpp. No es un modelo completo con pesos propios, sino un delta que debe aplicarse sobre el checkpoint del modelo base en una revisión concreta (c93e56b88723044caa5fb44d752795e41f7a0cc8).

El objetivo declarado es mejorar capacidades de generación de código especializado, en particular tareas de kernel CUDA y optimización de bajo nivel, evaluadas con sus propios conjuntos de pruebas (OptBench-v4, OptBench-v5h y un coding canary). El autor reporta resultados de la versión Gen-8.2 ejecutada con CUDA sobre NVIDIA RTX PRO 6000 con expertos en INT8 y BF16 PLE, incluyendo un mecanismo de reparación con feedback del verificador tras el primer intento fallido.

Su relevancia práctica radica en que permite aplicar una mejora de codificación sobre un modelo MoE de 35B (etiquetado A3B, lo que sugiere aproximadamente 3B parámetros activos) sin reentrenar desde cero, con publicación de pesos en varios formatos y con soporte de despliegue local vía llama.cpp, MLX-LM y PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer MoE (modelo base Qwen4-35B-A3B); 40 proyecciones de atención, rango 32, alpha 64 |
| Parametros totales | 35B en el modelo base (etiqueta 35B-A3B); no disponible el número de parámetros del adaptador |
| Parametros activos | Aproximadamente 3B según la nomenclatura A3B del modelo base; no disponible medición oficial |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 para expertos y BF16 para PLE citados en evaluación; GGUF del adaptador en F16 (SelfForge-35B-Gen8.2-F16-LoRA.gguf); otras cuantizaciones no disponibles |
| Idiomas soportados | en (inglés); resto no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT), MLX (MLX-LM), GGUF (LoRA F16); el repositorio también declara library_name gguf |

## Arquitectura y entrenamiento

SelfForge-35B no es un modelo entrenado desde cero: es un adaptador LoRA de rango 32 con alpha 64 que se inyecta en 40 proyecciones de atención del modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35B de parámetros totales y aproximadamente 3B activos. El adaptador se publica en tres representaciones: PEFT con safetensors y adapter_config.json, una versión en formato MLX-LM que requiere un build de texto del base en MLX, y un LoRA en GGUF F16 para usar con llama.cpp sobre una cuantización GGUF del base.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. El autor describe el proceso dentro de una línea generacional ("gen8.2") con etiquetas como "self-improving", pero la tarjeta no documenta el ciclo de entrenamiento. La evaluación reportada incluye un bucle de reparación: las tareas de kernel CUDA fallidas reciben un intento adicional con feedback del verificador, lo que sugiere un pipeline de generación-verificación propio del autor.

## Capacidades

- Generación de texto conversacional en inglés.
- Generación de código, con énfasis declarado en kernels CUDA y tareas de optimización de bajo nivel (OptBench-v4, OptBench-v5h).
- Pipeline de reparación de código con verificación: el autor reporta mejora de 136/157 a 142/157 tras un intento de reparación.
- Integración con PEFT sobre transformers (clase Qwen4MoeForCausalLM), MLX-LM y llama.cpp mediante LoRA GGUF.
- Compatible con endpoints (etiqueta endpoints_compatible).
- No se documentan capacidades de visión, audio, tool calling ni razonamiento multi-paso.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Generación de kernels CUDA para equipos de sistemas: el adaptador está evaluado específicamente en tareas de kernel (OptBench) y puede aplicarse sobre el base Qwen4-35B-A3B para asistir en la escritura de reducciones, operaciones de memoria y optimizaciones de bajo nivel en CUDA.
- Asistencia a la optimización de rendimiento de código existente: uso del adaptador junto con un verificador externo para iterar propuestas de optimización y validar cambios, aprovechando el ciclo de reparación con feedback que el autor documenta en su evaluación.
- Despliegue local en estaciones de trabajo con GPU: al ser un LoRA en GGUF o PEFT sobre un MoE de ~3B activos, permite ejecutar el modelo en máquinas con GPU consumer o RTX PRO con cuantización INT8 en expertos, reduciendo el coste frente a un dump denso de 35B.
- Integración en pipelines de herramientas de desarrollo en inglés: generación de fragmentos de código y explicaciones técnicas dentro de editores o CLIs con llama.cpp (`llama-cli -m base.gguf --lora adaptador.gguf`).
- Evaluación reproducible de técnicas de mejora por adapter: el repositorio incluye receipts de evaluación (eval_receipt.json) y conjuntos de prueba propios, lo que lo hace útil para experimentos de comparación de LoRA sobre el mismo base.
- Prototipado en macOS Apple Silicon: la variante MLX-LM permite usar el adaptador con `mlx_lm.generate` sobre un build MLX del modelo base, útil para desarrollo en portátiles y estudios de cuantización.

## Benchmarks y rendimiento

Resultados reportados por el autor para Gen-8.2 sobre NVIDIA RTX PRO 6000 (Blackwell CUDA), con expertos en INT8 y BF16 PLE, usando PEFT:

| Tarea | Resultado | Contexto |
|---|---|---|
| General | 4/5 | Evaluación general |
| Coding canary | 50/50 | Prueba de código |
| OptBench-v4 | 50/60 | Optimización de kernels |
| OptBench-v5h | 38/42 | Optimización de kernels (versión extendida) |
| First attempt | 136/157 | Total en primer intento |
| With repairs | 142/157 | Tras un intento de reparación fallida con feedback del verificador |

No hay comparación con otros modelos en la información disponible, y las métricas no son benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Dado que el modelo base está etiquetado como 35B-A3B (MoE), el requisito depende de la cuantización del base; con INT8 en expertos y BF16 en PLE como en la evaluación, el consumo sería del orden de decenas de GB, pero no se documenta medición oficial.
- GPU empleadas en la evaluación: NVIDIA RTX PRO 6000 (Blackwell) con CUDA.
- Compatibilidad con GPU consumer: no confirmada en la tarjeta; la etiqueta "cuda" y la recomendación de llama.cpp con GGUF sugieren viabilidad en RTX de gama alta, pero no se dan cifras.
- Opciones de despliegue:
  - PEFT + transformers (Qwen4MoeForCausalLM).
  - MLX-LM sobre un build MLX del base (macOS Apple Silicon).
  - llama.cpp con el LoRA GGUF F16 y una cuantización GGUF del base.
  - Endpoints compatibles (etiqueta endpoints_compatible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SelfForge-35B (adapter) | Base 35B (A3B) + LoRA r32 | no disponible | apache-2.0 | Especializado en código/CUDA vía LoRA |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | no disponible | no documentada en la búsqueda | Modelo base; sin ajuste específico de kernels |
| Otros LoRA sobre Qwen4-35B-A3B | no disponible | no disponible | no disponible | No se dispone de alternativas comparables documentadas |

No se dispone de información suficiente en la búsqueda para comparar el rendimiento con modelos de la misma categoría (mismo tamaño o misma tarea). No se deben inferir resultados de benchmarks estándar a partir de los datos del autor.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: requiere el checkpoint Qwen/Qwen4-35B-A3B en la revisión específica c93e56b88723044caa5fb44d752795e41f7a0cc8 y un parser/herramienta con soporte de LoRA para los respectivos formatos (PEFT, MLX, llama.cpp).
- Idiomas: solo inglés declarado; no se garantiza calidad en castellano u otros idiomas.
- Contexto: no se documenta la longitud de contexto del base en la tarjeta.
- Benchmarks propios y no verificados externamente: las cifras (4/5, 50/50, 50/60, 38/42, 136/157, 142/157) provienen de evaluaciones del autor, sin comparación con benchmarks estándar ni desglose público de los conjuntos.
- El "with repairs" implica un verificador externo que ejecuta el código y proporciona feedback; reproducir ese resultado en producción exige ese bucle adicional.
- Código generado de bajo nivel (kernels CUDA) puede ser incorrecto o tener condiciones de carrera; se recomienda validación y pruebas de estrés antes de usar en producción.
- Licencia apache-2.0 declarada por el autor para el adaptador, pero el uso comercial también depende de la licencia del modelo base Qwen4-35B-A3B, que no está documentada en la información disponible; verificar antes de publicar productos.
- El tamaño del repositorio es de 731,4 GB, lo que puede complicar el clonado completo; utilizar la descarga selectiva por ficheros/revisión.
- El recuento de parámetros no está verificado (nota de la tarjeta); no inferir VRAM a partir del tamaño del repo.

## Enlaces

- Hugging Face: https://huggingface.co/joshuaswarren/SelfForge-35B
- Repositorio de la revisión gen-8.2 (PEFT, MLX, LoRA GGUF): https://huggingface.co/joshuaswarren/SelfForge-35B/tree/gen-8.2
- Receipt de evaluación: https://huggingface.co/joshuaswarren/SelfForge-35B/blob/gen-8.2/gen8.2/eval_receipt.json
- LoRA GGUF F16: https://huggingface.co/joshuaswarren/SelfForge-35B/blob/gen-8.2/SelfForge-35B-Gen8.2-F16-LoRA.gguf
- Modelo base Qwen/Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- https://huggingface.co/Qwen/Qwen4-35B-A3B
