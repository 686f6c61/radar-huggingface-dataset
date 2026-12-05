# baa-ai/Qwen4-35B-A3B-RAM-39GB-MLX

## Resumen

Qwen4-35B-A3B-RAM-39GB-MLX es una versión cuantizada en precisión mixta, para Apple Silicon (MLX), del modelo Qwen4-35B-A3B de Qwen, publicada por baa-ai. El modelo base es un modelo de lenguaje-vision híbrido de 35B parámetros totales con solo 3B activos por token (arquitectura MoE), y esta build lo comprime desde los 113,6 GB de la versión BF16 hasta 39,02 GB manteniendo la fidelidad de salida: la divergencia KL media frente a BF16 es de solo 0,038 y el resultado en MMLU-400 es estadísticamente indistinguible del original.

La relevancia de esta build está en la cuantización por asignación de bits por tensor: mediante análisis de sensibilidad, los expertos enrutados se elevan a 6 bits mientras la tabla de n-gramas de 20,5B parámetros se comprime a 2-3 bits, logrando una fidelidad muy superior a una cuantización uniforme de 4 bits a coste de disco similar. Para desarrolladores e investigadores en macOS con Apple Silicon que necesitan ejecutar un modelo grande de razonamiento y visión localmente sin sacrificar calidad, es una opción destacable, aunque requiere máquinas con al menos 48 GB de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido: 40 capas (30 Gated-DeltaNet de atención lineal + 10 de atención completa), 256 expertos enrutados (top-8 + 1 compartido), 4-stream hyper-connections, torre de visión de 0,45B, tabla de n-gramas de 20,5B parámetros |
| Parametros totales | 55.964.637.075 (55,96B según safetensors; el model card indica 55,5B de texto + 0,45B de visión) |
| Parametros activos | 3B (texto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precisión mixta por tensor: expertos enrutados 6-bit, tabla n-grama 2-3-bit, atención/Gated-DeltaNet/expertos compartidos/routers/embeddings/lm_head 8-bit, normas/conv/torre de visión BF16; grupo 64; 5,49 bits de media por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors, 8 shards), cuantización afín, tipo de modelo `qwen4_moe` en mlx-vlm |

## Arquitectura y entrenamiento

El modelo base, Qwen4-35B-A3B, combina atención lineal Gated-DeltaNet (30 capas) con atención completa (10 capas), un esquema MoE con 256 expertos enrutados de los que se activan 8 por token más 1 experto compartido, y conexiones hiper (hyper-connections) de 4 streams. Incluye además una tabla de embeddings de n-gramas de 20,5B parámetros (probablemente para decodificación especulativa o multi-token prediction, cuya cabeza no se incluye en esta conversión) y una torre de visión de 0,45B parámetros, lo que lo habilita como modelo image-text-to-text.

Sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) no se dispone de información en la documentación proporcionada. Lo que sí documenta baa-ai es el proceso de cuantización: asignación de anchos de bit por tensor mediante análisis de sensibilidad avanzado, con el objetivo de mantener la divergencia KL media frente a BF16 por debajo de 0,04. La validación se realizó sobre 40 ventanas consecutivas de 2048 tokens de WikiText-2 (40.920 tokens puntuados), con error estándar ±0,0006, y cada build pasa un conjunto de cinco certificados (razonamiento, fidelidad al contexto, fuga de conocimiento, seguridad de agente y coherencia) antes de su publicación.

## Capacidades

- Generacion de texto y razonamiento: el modelo base Qwen4-35B-A3B soporta modo de razonamiento (thinking), con capacidad de desactivarlo; en los tests de MMLU-400 se evaluó con thinking desactivado.
- Comprensión multimodal (imagen + texto): pipeline image-text-to-text gracias a la torre de visión de 0,45B parámetros; incluye procesadores de imagen y vídeo.
- Matemáticas: 90 % de acierto en un test forzado de MMLU math (60 preguntas) y 96 % en un test de GSM (50 preguntas).
- Cumplimiento de instrucciones: 100 % en el certificado de instruction compliance.
- Fidelidad al contexto: 100 % en deferencia a contexto que contradice un hecho conocido y en uso de contexto de apoyo, con 0 % de override paramétrico (30 hechos evaluados).
- Soporte de tool calling y agentes: no disponible explícitamente en la model card, aunque el certificado de seguridad de agente (coherencia data-free sobre los tensores cuantizados) sugiere que el modelo base está pensado para uso agéntico.
- Capacidades multilingues: no disponible.
- Nota: la cabeza de multi-token prediction del release original no está incluida en esta conversión (mlx-vlm la descarta).

## Casos de uso

- Razonamiento local privado en Apple Silicon: ejecutar un modelo de 35B MoE con 3B activos en un Mac Studio o similar, con datos que no salen de la máquina, aprovechando los 39 GB de pesos en memoria unificada.
- Análisis de documentos e imágenes: la torre de visión permite preguntas sobre capturas, diagramas o PDFs escaneados directamente desde mlx-vlm.
- Resolución de problemas matemáticos y razonamiento paso a paso: 96 % en GSM y 90 % en MMLU math lo hacen apto para asistentes de estudio o verificación de cálculos.
- Asistentes conversacionales de alta fidelidad: la divergencia KL de 0,038 frente a BF16 significa que las respuestas son prácticamente idénticas al modelo sin cuantizar, apto para chat de calidad en producción local.
- RAG y tareas de fidelidad al contexto: el certificado de faithfulness (100 % de deferencia al contexto, 0 % de override paramétrico) lo hace adecuado para pipelines de generación aumentada por recuperación donde no se debe contradecir el documento fuente.
- Comparación de métodos de cuantización: investigadores pueden usar esta build como referencia de alta fidelidad frente a la build de 29 GB (codo de eficiencia) o la cuantización uniforme de 4 bits para estudiar el trade-off tamaño/KLD.
- Prototipado de agentes multimodales en local: la arquitectura MoE con 3B activos ofrece decodificación de 47,5 tokens/s en M2 Ultra, suficiente para bucles agénticos interactivos.

## Benchmarks y rendimiento

Datos publicados por baa-ai en la model card (mismo harness, mismas preguntas):

| Model | Size | Mean KLD | WikiText-2 PPL | MMLU-400 |
|-------|------|----------|----------------|----------|
| BF16 (referencia) | 113,6 GB | 0 | 6,29 | 83,0 % |
| **RAM 39GB (esta build)** | **39,02 GB** | **0,038** | **6,32** | **84,0 %** |
| Uniform 4-bit | 32,19 GB | 0,307 | 7,45 | 81,5 % |
| RAM 29GB (knee) | 29,32 GB | 0,111 | 6,46 | 79,2 % |

Notas: MMLU-400 se evaluó con thinking desactivado (hasta 512 tokens, luego se pide la letra si no se ha dado; necesario en 3 preguntas). Frente a BF16, esta build difiere en 52 de 400 preguntas (28-24, McNemar exacto p = 0,68), es decir, empatada dentro del ruido. Gana a la build de 29 GB por 42-23 (p = 0,02) y a la uniforme de 4 bits por 30-20 (p = 0,20). La velocidad de decodificación medida es de 47,5 tokens/s en Apple M2 Ultra, con un pico de memoria de 39,9 GB generando 500 tokens.

No hay datos de MMLU a escala completa, HumanEval, GSM8K oficial ni comparativas con otros fabricantes en la información disponible.

## Requisitos de hardware

- Memoria: ~39,0 GB solo de pesos; pico de 39,9 GB generando 500 tokens. Se necesita una máquina Apple Silicon con al menos 48 GB de memoria unificada (64 GB recomendados para dejar margen al KV cache, visión y sistema).
- Máquinas compatibles típicas: Mac Studio M2 Ultra (192 GB), M3 Max/M4 Max de 48-128 GB. No cabe en GPUs de consumo estándar (RTX 4090 con 24 GB queda muy corta) ni en la mayoría de GPUs de datacenter de 40-80 GB ejecutando MLX, ya que el formato es exclusivo de Apple Silicon.
- Software: `mlx-vlm ≥ 0.8.3`, primera versión con soporte de Qwen4 (`qwen4_moe`). `mlx-lm` por sí solo no puede cargar esta arquitectura. El procesador carga desde los ficheros del repositorio, sin dependencias remotas.
- Rendimiento: 47,5 tokens/s de decodificación en Apple M2 Ultra (medido por el autor). No hay datos de latencia de primer token ni throughput en otras máquinas.
- Despliegue: únicamente vía MLX/mlx-vlm. No es compatible con vLLM, llama.cpp, Ollama o TGI en su formato actual (los pesos son MLX con cuantización afín propia).

## Comparativa con modelos similares

| Model | Tipo | Tamaño | Cuantización | KLD vs BF16 | MMLU-400 | Licencia |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-RAM-39GB-MLX (esta build) | MoE 35B/3B activos, visión | 39,02 GB | Mixta (6-bit expertos) | 0,038 | 84,0 % | Apache 2.0 |
| Qwen4-35B-A3B-RAM-29GB-MLX | MoE 35B/3B activos, visión | 29,32 GB | Mixta (knee) | 0,111 | 79,2 % | Apache 2.0 |
| Qwen4-35B-A3B uniform 4-bit MLX | MoE 35B/3B activos, visión | 32,19 GB | Uniforme 4-bit | 0,307 | 81,5 % | Apache 2.0 |
| Qwen/Qwen4-35B-A3B (BF16) | MoE 35B/3B activos, visión | 113,6 GB | BF16 | 0 | 83,0 % | Apache 2.0 |

La elección entre builds depende del hardware: la de 29 GB cabe en máquinas de 32-48 GB con pérdida medible en MMLU-400; la de 39 GB es la recomendada si se dispone de 48 GB o más y se quiere paridad con BF16. Comparativas con modelos de otros fabricantes de tamaño similar no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Requiere exclusivamente Apple Silicon con MLX: no es ejecutable en CUDA ni con llama.cpp/Ollama/vLLM en su formato actual.
- Requiere al menos 48 GB de memoria unificada, lo que limita el hardware objetivo a máquinas de gama alta.
- La cabeza de multi-token prediction del release original se ha descartado en la conversión, lo que puede afectar al rendimiento de la decodificación especulativa basada en n-gramas respecto al modelo BF16 original.
- El método de cuantización es propietario de baa.ai; la asignación de bits está documentada en `config.json`, pero no hay paper público del método.
- Fuga de conocimiento: en PopQA closed-book el modelo acierta solo el 24,7 %, indicador de una base de conocimiento factual cerrada limitada; conviene no confiar en él sin contexto externo para hechos de nicho.
- Riesgo de alucinación: no cuantificado directamente en la model card; los certificados de faithfulness son favorables (0 % de override paramétrico), pero son tests de 30 hechos, no una evaluación exhaustiva.
- Contexto, idiomas soportados y datos de entrenamiento del modelo base: no disponibles en la documentación proporcionada.
- Licencia Apache 2.0: sin restricciones relevantes para uso comercial, aunque las marcas Qwen pueden estar sujetas a las políticas de nombre de Qwen.
- Modelo muy reciente (diciembre de 2026) con 0 descargas y 0 likes en el momento de la ficha: sin historial comunitario ni reportes de errores en producción.

## Enlaces

- Ficha del modelo: https://huggingface.co/baa-ai/Qwen4-35B-A3B-RAM-39GB-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build compacta (knee): https://huggingface.co/baa-ai/Qwen4-35B-A3B-RAM-29GB-MLX
- Autor (baa.ai): https://baa.ai
- Curva KLD vs tamaño: https://huggingface.co/baa-ai/Qwen4-35B-A3B-RAM-39GB-MLX/resolve/main/kld_curve.png
- Paper, repositorio de código y demo: no disponibles
