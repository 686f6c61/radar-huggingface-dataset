# gpustack/Qwen3.8-27B-Coder390-MLX-4bit-dynamic

## Resumen

gpustack/Qwen3.8-27B-Coder390-MLX-4bit-dynamic es una cuantizacion dinamica de 4 bits, calibrada con AWQ y empaquetada en formato MLX affine (group_size=64), del modelo multimodal nerkyor/Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2. Lo publica el equipo de GPUStack y esta disenado especificamente para ejecucion nativa en Apple Silicon mediante las librerias mlx-lm, mlx-vlm y mlx-dspark.

El modelo base es un transformer de 27.356.728.560 parametros (unos 27,36 mil millones) orientado a generacion de codigo, razonamiento y comprension de imagenes (pipeline image-text-to-text). Esta cuantizacion reduce el peso de los pesos a aproximadamente 17,01 GiB repartidos en 4 shards, manteniendo intacta la torre de vision en BF16 y aplicando precision mixta por modulo: 8 bits para embeddings y proyecciones GDN, 6 bits para las proyecciones de atencion y las capas MLP primera y ultima, y 4 bits para el interior de las MLP.

Su relevancia actual radica en que permite desplegar un modelo de 27B con capacidades multimodales y de codigo en hardware de consumo Apple (Mac con memoria unificada), incorporando ademas un drafter especulativo DFlash2-FP8 empaquetado en el subdirectorio speculator/ para acelerar la decodificacion. La licencia es Apache-2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con capas GDN (gated delta net) y atencion estandar, segun tags qwen3_5 / qwen3.8; vision tower preservada en BF16 |
| Parametros totales | 27.356.728.560 (~27,36B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit dynamic mixta: Q8G64 (98 modulos), Q6G64 (118 modulos), Q4G64 (282 modulos), BF16 preservado (686 modulos); calibracion AWQ offline con 256 muestras, seq_len=1024, group_size=64, modo affine |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 4 shards, ~17,01 GiB; incluye drafter DFlash2-FP8 en speculator/ |

## Arquitectura y entrenamiento

El modelo base combina atencion estandar (self_attn con proyecciones q, k, v, o) con capas de tipo GDN (linear_attn con in_proj_a, in_proj_b, in_proj_qkv, in_proj_z, out_proj y parametros A_log, dt_bias, conv1d), lo que sugiere una arquitectura hibrida entre atencion clasica y mecanismos lineales recurrentes. Incluye una torre de vision (model.visual.*) que se preserva integra en BF16 en esta cuantizacion, lo que habilita entrada image-text-to-text. El nombre del modelo base sugiere un pipeline de SFT seguido de RLOO (optimizacion por preferencias) y un componente MTP (multi-token prediction) con DFlash2, aunque los detalles de entrenamiento no se documentan en la informacion disponible.

La cuantizacion aplica calibracion AWQ offline sobre 256 muestras de bartowski-v3 con longitud de secuencia 1024, calibrando 128 de 128 grupos RMSNorm sin anadir operaciones en tiempo de ejecucion. El empaquetado usa precision mixta por modulo: 8 bits para embed_tokens, lm_head y las proyecciones GDN in_proj_a/in_proj_b; 6 bits para todas las proyecciones de atencion y las capas MLP primera y ultima; 4 bits para el interior de las MLP y las proyecciones GDN in_proj_qkv/in_proj_z. Se preservan en BF16 la torre de vision, los pesos RMSNorm, A_log, dt_bias y conv1d.weight. Ademas se incluye un drafter especulativo DFlash2-FP8 para decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento eficiente segun el nombre del modelo base (EfficientThink).
- Generacion de codigo en multiples lenguajes (el ejemplo de la model card usa Rust).
- Comprension de imagenes y texto (image-text-to-text) mediante la torre de vision preservada.
- Razonamiento multi-paso y tareas de codigo complejas, segun los tags coding y reasoning.
- Decodificacion especulativa acelerada mediante el drafter DFlash2-FP8 empaquetado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistencia de codigo en local sobre Mac: gracias a su tamano de ~17 GiB cuantizado, se puede ejecutar en un Mac con memoria unificada suficiente usando mlx-lm para autocompletado, refactorizacion y generacion de funciones en Rust, Python u otros lenguajes.
- Analisis de capturas de pantalla y diagramas: con mlx-vlm se puede enviar una imagen junto a una pregunta para describir interfaces, extraer texto de diagramas o explicar graficos, aprovechando la torre de vision en BF16.
- Generacion de codigo en pipelines de CI/CD en entornos Apple: integrable como paso de revision o generacion de tests en runners macOS mediante mlx-lm.
- Prototipado de agentes de codigo: el modelo base incluye componentes de razonamiento y prediccion multi-token, adecuado para bucles de razonamiento multi-paso en tareas de programacion.
- Educacion y tutoria tecnica: explicacion de fragmentos de codigo, depuracion guiada y respuesta a preguntas tecnicas con contexto conversacional multi-turno.
- Investigacion en cuantizacion: sirve como referencia practica de cuantizacion dinamica AWQ con precision mixta por modulo para estudiar el impacto en calidad frente al modelo BF16 original.
- Despliegue de inferencia acelerada en Apple Silicon: el drafter especulativo DFlash2-FP8 permite reducir la latencia en generacion de codigo en produccion sobre hardware Mac.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: ~17,01 GiB de pesos cuantizados en 4 shards; se requiere memoria unificada adicional para el contexto y el drafter especulativo.
- Hardware objetivo: Apple Silicon (Mac con chip M-series). No esta pensado para GPUs NVIDIA/AMD con CUDA o ROCm.
- Cabe en GPU de consumo: si, en Macs con memoria unificada de 24 GB o superior (recomendable 32 GB o mas para contexto amplio).
- Despliegue: mlx-lm (texto), mlx-vlm (multimodal) y mlx-dspark (decodificacion especulativa). No compatible con vLLM, llama.cpp, Ollama o TGI de forma nativa.
- Latencia y throughput: no disponibles en la informacion proporcionada; la presencia del drafter DFlash2-FP8 sugiere mejora en velocidad de decodificacion, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gpustack/Qwen3.8-27B-Coder390-MLX-4bit-dynamic | ~27,36B | no disponible | Apache-2.0 | MLX safetensors 4-bit | Solo Apple Silicon, multimodal, con drafter |
| Modelo base nerkyor/Qwen3.8-27B-Coder390-...-DFlash2 | ~27,36B | no disponible | Apache-2.0 | BF16 (presumible) | Referencia de calidad completa |
| Alternativas de ~27B en MLX | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Exclusivo para Apple Silicon: requiere mlx-lm, mlx-vlm o mlx-dspark; no funciona en CUDA, ROCm ni CPU convencional.
- La cuantizacion de 4 bits en el interior de las MLP puede degradar la calidad frente al modelo BF16 original, especialmente en tareas de razonamiento complejo o codigo de alta precision.
- El nombre del modelo base sugiere un entrenamiento con datos sinteticos y multiples etapas (SFT, RLOO, MTP), lo que puede introducir sesgos y estilos de respuesta no documentados.
- Riesgo de alucinacion inherente a modelos de ~27B, sin datos publicados de evaluacion que lo cuantifiquen.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue optimo.
- Longitud de contexto no disponible; conviene verificar en config.json antes de usarlo en produccion con contextos largos.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base por si hubiera condiciones adicionales.
- El drafter especulativo DFlash2-FP8 debe coincidir con el modelo; su uso incorrecto puede producir salidas inconsistentes.
- Modelo con muy pocas descargas (137) y cero likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/gpustack/Qwen3.8-27B-Coder390-MLX-4bit-dynamic
- Modelo base: https://huggingface.co/nerkyor/Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Libreria MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
