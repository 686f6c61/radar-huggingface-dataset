# Harsha001/LFM3-1.7B-ROCmFPX

## Resumen

LFM3-1.7B-ROCmFPX es una cuantización GGUF del modelo base LiquidAI/LFM3-1.7B, publicada por el usuario Harsha001 para el fork de llama.cpp denominado ROCmFPX, orientado a pesos de baja precisión en GPU AMD (vía HIP/ROCm y Vulkan). El modelo original es un transformer tri-híbrido de 1.728 millones de parámetros desarrollado por Liquid AI, pensado para agentes locales, tool calling y salida estructurada, con una ventana de contexto de hasta 256K tokens.

El repositorio ofrece tres variantes: 8-bit (1,80 GB), 6-bit recomendada (1,43 GB) y una 4-bit optimizada para AMD Strix Halo (1,06 GB). El autor reporta que la variante de 6 bits supera al Q6_K estándar de llama.cpp en divergencia KL frente a BF16 (0,0132 frente a 0,0160) con el mismo tamaño de fichero. Es relevante ahora porque permite ejecutar un modelo de 1,7B con contexto muy largo en hardware AMD de gama consumer y placas Strix Halo, aunque el propio autor advierte de que los ficheros solo se han verificado en CPU y no en hardware AMD real.

Nota importante: el autor ha anunciado que los ficheros del repositorio se eliminarán en las próximas semanas; el README permanecerá como documentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tri-híbrido (convoluciones cortas con compuerta, atención de ventana deslizante y atención global) |
| Parametros totales | 1.728.801.742 (1,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 256K tokens (el ejemplo de ejecución usa 32.768) |
| Tipos de cuantizacion | ROCmFPX 8-bit (`Q8_0_ROCMFPX`), ROCmFPX 6-bit (`Q6_0_ROCMFPX`), ROCmFP4-FAST 4-bit para Strix Halo; referencia con Q8_0, Q6_K y Q4_K_M estándar de llama.cpp |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (etiqueta `other` en el Hub) |
| Formato de pesos | GGUF (librería `gguf`) |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B emplea una arquitectura tri-híbrida que combina convoluciones cortas con compuerta (gated short convolutions) con capas de atención de ventana deslizante y atención global. Este diseño reduce el coste de atención a contextos muy largos (hasta 256K tokens) manteniendo capacidad de recuperación global, algo poco habitual en modelos de 1,7B parámetros.

Las cuantizaciones de este repositorio se generaron con el script `convert_hf_to_gguf.py` del fork ROCmFPX a partir del modelo en BF16, seguido de una importance matrix (imatrix) calculada sobre el corpus de calibración `calibration_datav3` en fragmentos de 512 tokens, y cuantización con `llama-quantize --imatrix`. La variante de 6 bits usa `LLAMA_ROCMFPX_TENSOR_SCALE=1`, que almacena una escala potencia de dos por tensor de pesos, y `--token-embedding-type q6_K`. No se dispone de datos sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto conversacional y salida estructurada.
- Tool calling y function calling, orientado a agentes locales según la descripción del modelo base.
- Razonamiento multi-paso para flujos de agente.
- Contexto largo de hasta 256K tokens, útil para documentos extensos o historiales de conversación largos.
- Ajuste de parámetros de muestreo recomendado por Liquid AI: temperatura 0,1, top-k 50 y repetition penalty 1,1 para chat, tool use y agentes; temperatura 1,0, top-p 0,95 y top-k 20 para matemáticas.
- Soporte de plantilla de chat mediante `--jinja` en `llama-server`.
- Capacidades multimodales (LFM3-Omni, LFM3-Audio) no disponibles en este repositorio; el autor indica que requieren trabajo adicional en llama.cpp.
- Idiomas soportados: no disponible.

## Casos de uso

- Agentes locales en equipos con GPU AMD: el modelo puede ejecutarse con `llama-server` y `--jinja` para servir una API compatible con endpoints de chat, gestionando tool calling en flujos de automatización doméstica o de laboratorio con hardware ROCm o Vulkan.
- Asistente de código en IDE con contexto largo: gracias a los 256K tokens de ventana, puede mantener en contexto varios ficheros de un repositorio y responder consultas sobre ellos sin truncar.
- Procesamiento de documentos extensos en local: resumen y extracción de información de contratos, informes o expedientes que superan la ventana típica de 8K-32K de otros modelos de 1,7B.
- Automatización de atención al cliente con salida estructurada: el soporte de salida estructurada y tool calling permite generar respuestas en JSON validables para integrarlas en un backend.
- Despliegue en placas Strix Halo con memoria unificada: la variante 4-bit ROCmFP4-FAST está pensada para los kernels FP4 rápidos del fork, reduciendo el peso a 1,06 GB y liberando memoria para el contexto KV.
- Evaluación comparativa de cuantizaciones: los ficheros permiten medir en CPU la divergencia KL frente a BF16 (0,0044 para 8-bit, 0,0132 para 6-bit, 0,159 para 4-bit) y decidir el equilibrio calidad/tamaño en un pipeline de despliegue.
- Prototipado de agentes multi-paso sin conexión: al ser un modelo de 1,7B, cabe en portátiles y equipos de sobremesa, lo que facilita pruebas offline de cadenas de razonamiento con herramientas.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización (divergencia KL frente a BF16 y porcentaje de mismo token top) medidas sobre 40 fragmentos de 512 tokens de WikiText-2 (split de test) en CPU. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

| Fichero | Tamano | Pesos | KL vs BF16 | Mismo token top |
|---|---:|---|---:|---:|
| `LFM3-1.7B-Q8_0_ROCMFPX.gguf` | 1,80 GB | ROCmFPX 8-bit | 0,0044* | 96,8%* |
| `LFM3-1.7B-Q6_K_ROCMFPX.gguf` (recomendado) | 1,43 GB | ROCmFPX 6-bit | 0,0132 | 94,3% |
| `LFM3-1.7B-Q4_0_ROCMFP4_STRIX_O8.gguf` | 1,06 GB | ROCmFP4-FAST 4-bit | 0,159* | 80,5%* |
| Q8_0 estándar (referencia, no subido) | 1,85 GB | llama.cpp Q8_0 | 0,0031 | 97,2% |
| Q4_K_M estándar (referencia, no subido) | 1,10 GB | llama.cpp Q4_K_M | 0,0922 | 85,5% |
| Q6_K estándar (referencia, no subido) | 1,43 GB | llama.cpp Q6_K | 0,0160 | 93,8% |

*Los datos de los ficheros de 8 y 4 bits proceden de una ejecución de octubre de 2026 con recetas casi idénticas; los ficheros nuevos solo pasaron una prueba corta de respuesta greedy.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,06 GB (4-bit), 1,43 GB (6-bit) y 1,80 GB (8-bit) solo para pesos; hay que añadir la caché KV, que crece con el contexto (el ejemplo usa `-c 32768`).
- GPU recomendadas: el fork soporta HIP/ROCm con `AMDGPU_TARGETS=gfx1151` (Strix Halo) y `gfx1100` (RX 7900), además de Vulkan. No se han probado los ficheros en hardware AMD real según el autor.
- Cabe en GPU consumer: sí, por tamaño de pesos cualquier GPU con 4 GB o más de VRAM podría cargar la variante 4-bit, aunque la caché KV para contextos largos exige más memoria.
- Opciones de despliegue: `llama-server` del fork ROCmFPX con `-ngl 99 --jinja`; llama.cpp estándar, LM Studio y Ollama pueden no cargar los ficheros ROCmFPX. Las variantes estándar Q8_0, Q6_K y Q4_K_M (no subidas) funcionarían con llama.cpp estándar.
- Latencia y throughput: no disponibles; el autor no publica mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-1.7B-ROCmFPX (este) | 1,7B | 256K | LFM Open License v1.0 | GGUF en Hugging Face; requiere fork ROCmFPX |
| LiquidAI/LFM3-1.7B (base) | 1,7B | 256K | LFM Open License v1.0 | Pesos originales en Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K | Apache 2.0 | Amplia disponibilidad en GGUF |
| Llama 3.2 1B Instruct | 1,2B | 128K | Llama 3.2 Community License | Amplia disponibilidad en GGUF |

La ventaja diferencial de este repositorio es el contexto de 256K y las cuantizaciones ROCmFPX para AMD; en cambio, los modelos comparables tienen ecosistemas de despliegue más maduros (Ollama, LM Studio, vLLM) y licencias más permisivas en el caso de Qwen2.5.

## Limitaciones y advertencias

- Los ficheros ROCmFPX solo se han verificado en CPU; no hay pruebas en GPU AMD publicadas por el autor.
- Requieren el fork HarshaVardhan3002/ROCmFPX; llama.cpp estándar, LM Studio, Ollama y otras builds ROCmFPX pueden no cargarlos.
- La variante 4-bit para Strix Halo diverge más de BF16 (KL 0,159) que el Q4_K_M estándar (0,0922); para calidad conviene usar 6-bit u 8-bit.
- El autor anuncia la eliminación de los ficheros del repositorio en una o dos semanas desde el 13 de diciembre de 2026.
- Licencia LFM Open License v1.0: uso comercial permitido solo para empresas con ingresos anuales inferiores a 10 millones de dólares; por encima no está cubierto.
- No es una release oficial de Liquid AI; el crédito del modelo corresponde a sus autores.
- Riesgo de alucinación y sesgos: no hay información específica publicada para este modelo en la documentación disponible.
- Idiomas soportados: no disponible; no se puede garantizar calidad multilingüe.
- El contexto máximo de 256K es una capacidad del modelo base; en la práctica la caché KV limitará el contexto alcanzable según la memoria disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Harsha001/LFM3-1.7B-ROCmFPX
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Fork ROCmFPX: https://github.com/HarshaVardhan3002/ROCmFPX
- Pull request de llama.cpp con soporte LFM3: https://github.com/ggml-org/llama.cpp/pull/31252
- Modelo relacionado del mismo autor (DeepSeek-V4.1-Flash-1214 para Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
