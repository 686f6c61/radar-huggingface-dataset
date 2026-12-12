# JJchih/Swift-Qwen4-35B-A3B-zhTW-oQ6e

## Resumen

Swift-Qwen4-35B-A3B-zhTW-oQ6e es una cuantización de precisión mixta en formato MLX del modelo ukisai/Swift-Qwen4-35B-A3B, que a su vez deriva del Qwen4-35B-A3B de Alibaba. El autor, JJchih, publica esta variante orientada a ejecución local en Apple Silicon, con instrucciones de estilo en chino tradicional de Taiwán y una máscara de supresión de tokens específica para el tokenizer nativo de Qwen4. La arquitectura subyacente es un transformer de mezcla de expertos (MoE) multimodal con pesos de visión y MTP (multi-token prediction) preservados.

El modelo resuelve el problema de desplegar un MoE multimodal de gran tamaño en hardware de consumo mediante cuantización agresiva pero selectiva: el esquema oQe asigna más bits a los tensores sensibles y menos al resto, con un nivel nominal de 6 bits y grupo de 64. El resultado son 10 shards safetensors que suman 48,72 GB, con 3.260 tensores en el índice. El pipeline declarado es image-text-to-text, lo que confirma que conserva la torre visual del modelo original.

Es relevante ahora porque permite probar un modelo Qwen4 MoE de 56.823 millones de parámetros totales en un Mac con memoria unificada suficiente, sin renunciar a las capacidades multimodales ni al modo de razonamiento. La contraposición es que el autor no ha ejecutado pruebas de generación, benchmarks ni tests de contexto largo, por lo que la calidad efectiva tras la cuantización no está validada de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4 MoE), con pesos de visión y MTP conservados |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (el nombre del modelo indica 35B-A3B, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQe de precisión mixta (oq_level=6, enhanced=true, group size 64, pesos no cuantizados en BF16) |
| Idiomas soportados | no disponible; incluye guía de estilo en chino tradicional de Taiwán mediante chat template y supresión de tokens |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX), 10 shards, 48.717.122.661 bytes |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos multimodal. Esta ficha describe una cuantización, no un entrenamiento nuevo: los pesos proceden de ukisai/Swift-Qwen4-35B-A3B (revisión b4be5d497ee6c2ac6312aa32f88fdfead364422e), cuyo origen último es Qwen/Qwen4-35B-A3B. Se conservan los pesos de visión y los pesos MTP del modelo fuente, lo que mantiene tanto la entrada de imagen como la predicción multi-token. El índice de safetensors contiene 3.260 tensores, de los cuales 76 son tensores MTP.

La cuantización se realizó con oMLX 0.8.6rc1 mediante `quantize_oq_streaming`, con calibración sobre el dataset `oqe_code_multilingual`: 128 muestras iniciales con longitud de secuencia 512, ampliadas de forma adaptativa hasta 1.024 muestras, con 1.024 procesadas finalmente y 785 ítems de calibración. La cobertura de expertos alcanzó 31.476 de 31.488 activaciones, dejando 12 expertos sin activar. Los tensores PLE/N-gram de Qwen4 se cuantizaron según la estrategia por defecto de oMLX, sin preservar precisión original. El informe completo está en `oq_imatrix_report.json`. No se documenta el volumen de tokens de preentrenamiento, la composición del dataset ni las fases de RLHF o DPO del modelo original.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat incluida.
- Razonamiento explícito: el modelo está etiquetado como `reasoning` y usa etiquetas think en el formato de Qwen4.
- Entrada de imagen y texto (pipeline image-text-to-text), con torre visual conservada.
- Predicción multi-token (MTP) conservada en los pesos, útil para decodificación especulativa si el runtime la soporta.
- Control de estilo en chino tradicional de Taiwán mediante `chat_template.jinja` y 27.618 tokens de supresión en `generation_config.json`.
- Capacidades de tool calling y agentes: no confirmadas en la información proporcionada.
- Capacidades multilingües: no disponibles; el etiquetado solo declara zh-tw.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y el tamaño de 48,72 GB permiten cargar el modelo en un Mac con memoria unificada de 64 GB o superior, usando oMLX como runtime y manteniendo todos los ficheros del repositorio en la misma carpeta.
- Prototipado de asistentes multimodales: al conservar la torre visual, se puede experimentar con descripción de imágenes y preguntas sobre capturas o diagramas antes de invertir en infraestructura GPU.
- Evaluación de cuantización MoE: el informe `oq_imatrix_report.json` y la cobertura de expertos (31.476/31.488) permiten estudiar el impacto de oQe sobre un MoE grande y comparar contra el BF16 original.
- Generación de texto en chino tradicional: la plantilla de chat y la máscara de tokens están pensadas para respuestas en zh-tw, útil en prototipos de atención al cliente para ese mercado.
- Pruebas de decodificación especulativa: los 76 tensores MTP conservados permiten experimentar con decodificación multi-token en runtimes compatibles.
- Investigación sobre supresión de tokens: los 27.618 `suppress_tokens` y los recursos de `zhTW/` sirven como caso de estudio de control léxico en inferencia sin reentrenamiento.
- Despliegue de bajo coste para demos internas: al no requerir GPU dedicada en Mac, encaja en entornos de desarrollo donde no hay clúster disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se ejecutaron pruebas de generación, evaluaciones de referencia ni tests de contexto largo, y que no se ofrece la diferencia de capacidad frente a BF16.

## Requisitos de hardware

- VRAM o memoria unificada estimada: al menos 48,72 GB solo para pesos, más overhead de KV cache y runtime; en la práctica se recomienda 64 GB o más de memoria unificada en Apple Silicon.
- GPU recomendadas: no aplica de forma nativa, ya que el formato es MLX (Apple Silicon). Para CUDA sería necesario reconvertir los pesos a otro formato.
- Cabe en GPU de consumo: no en el formato actual; un modelo de 48,72 GB no entra en GPUs de 24 GB sin una cuantización adicional más agresiva.
- Opciones de despliegue: oMLX (runtime previsto por el autor); llama.cpp, Ollama, vLLM o TGI no están soportados con este formato sin conversión previa.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-zhTW-oQ6e | 56.823.261.843 | no disponible | MLX safetensors (oQ6e) | Apache-2.0 | Cuantización zh-tw con máscara de tokens; sin benchmarks |
| ukisai/Swift-Qwen4-35B-A3B | no disponible | no disponible | safetensors | Apache-2.0 (según modelo derivado) | Modelo fuente sin cuantizar; referencia de calidad |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | safetensors | Apache-2.0 | Modelo original de Alibaba; sin datos de rendimiento en esta ficha |

No se dispone de datos de benchmarks ni de contexto para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- No se han ejecutado pruebas de generación, benchmarks ni tests de contexto largo; no hay evidencia publicada de la degradación frente a BF16.
- La cuantización oQe no es uniforme de 6 bits: los tensores sensibles reciben más bits, por lo que el comportamiento puede diferir del esperado para un "6-bit" nominal.
- Doce expertos quedaron sin activar durante la calibración, lo que puede afectar a dominios poco representados en `oqe_code_multilingual`.
- El control de chino tradicional es una configuración de inferencia (plantilla de chat y supresión de tokens), no un ajuste fino; no garantiza que todas las rutas de decodificación produzcan solo caracteres tradicionales.
- Los recursos de `zhTW/` requieren un cargador externo compatible; no se ejecutan por sí solos.
- oMLX 0.8.6rc1 es una release candidate: posibles cambios de formato o comportamiento en versiones estables.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del modelo fuente.
- Idiomas soportados no declarados formalmente; el etiquetado solo menciona zh-tw.

## Enlaces

- Hugging Face: https://huggingface.co/JJchih/Swift-Qwen4-35B-A3B-zhTW-oQ6e
- Modelo fuente: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
