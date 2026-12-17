# litert-community/LFM3-VL-2B-LiteRT

## Resumen

LFM3-VL-2B-LiteRT es la conversion a LiteRT-LM del modelo vision-lenguaje LFM3-VL-2B de Liquid AI, orientado a inferencia en dispositivo (on-device) y entornos edge. El modelo original combina un decodificador de lenguaje LFM3 de 1,73B parametros (arquitectura hibrida con convoluciones acotadas y atencion) con un codificador visual de 164M y un proyector de 25M, sumando 1,92B parametros totales. Esta version empaqueta los pesos en archivos `.litertlm` cuantizados en int4 (o fp16) para ejecutarse con el runtime LiteRT-LM en GPU de moviles y ordenadores.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal (texto e imagen) en un telefono movil con un rendimiento medido de 37,88 tokens/s en una Galaxy S26 GPU tras un prefill de 1.024 tokens (frente a 14,96 tokens/s en fp16). No incluye soporte de video en esta conversion, aunque el modelo base si lo soporta. La licencia es LFM 1.0, con restricciones de uso comercial que deben revisarse antes de desplegar en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: decodificador LFM3 (13 convoluciones cortas con compuerta, 5 atencion de ventana deslizante, 6 atencion global) + codificador visual (8 convoluciones 2D con compuerta, 6 atencion bidireccional) + proyector |
| Parametros totales | 1,92B (1,73B lenguaje + 164M vision + 25M proyector) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (archivo int4 y f16) o 4.096 tokens (`_ctx4096`) |
| Tipos de cuantizacion | int4 (bloques de 32, proyeccion de salida int8), fp16, y paquetes AOT NPU/CPU precompilados |
| Idiomas soportados | Ingles (en) |
| Licencia | LFM 1.0 (`lfm1.0`, "other") |
| Formato de pesos | `.litertlm` (LiteRT-LM), con manifiesto `litertlm_manifest.json` |

## Arquitectura y entrenamiento

El modelo base LFM3-VL-2B emplea una arquitectura hibrida que combina convoluciones cortas con compuerta (gated short convolutions) y atencion, tanto de ventana deslizante como global, en el decodificador de lenguaje. El codificador visual usa convoluciones depthwise 2D con compuerta y atencion bidireccional. Esta mezcla busca reducir el coste computacional frente a un transformer puro, algo clave para inferencia en dispositivo. El modelo base esta entrenado para leer texto, imagenes y video, y por defecto genera un bloque de razonamiento (etiquetas think) antes de responder.

En esta conversion a LiteRT-LM, el decodificador de texto se cuantiza en int4 con bloques de 32 y proyeccion de salida int8; la tabla de embeddings queda en int8; el codificador visual mantiene pesos fp32 y el adaptador fp16. Cada imagen de 512 x 512 se convierte en 256 tokens. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y comprension de imagenes (image-text-to-text).
- Razonamiento multimodal con modo de pensamiento (thinking) activable o desactivable.
- Respuesta a preguntas sobre imagenes con una unica respuesta correcta (evaluado en Pixel 8a, Galaxy S26 y Mac).
- Comprension de texto en ingles.
- Soporte de contexto de 2.048 o 4.096 tokens segun el archivo elegido.
- Ejecucion en GPU de moviles (Galaxy S26, Pixel 8a) y en Mac.
- Paquetes AOT precompilados para NPU (Google Tensor G6, Qualcomm SM8850) y CPU (dynamic-int8).
- No incluye soporte de video en esta conversion.
- No se menciona soporte de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Asistente visual en movil sin conexion: el modelo puede responder preguntas sobre fotos capturadas por la camara del telefono directamente en la GPU del dispositivo, con 37,88 tokens/s en Galaxy S26, sin enviar imagenes a la nube.
- Accesibilidad para personas con discapacidad visual: descripcion de escenas o lectura de texto en imagenes en tiempo real en un telefono, aprovechando que cada imagen se comprime a 256 tokens y el contexto de 2.048 tokens permite varias interacciones.
- Clasificacion y verificacion de documentos en campo: tecnicos que fotografian etiquetas, recibos o paneles y necesitan una respuesta estructurada en ingles sin conectividad.
- Control de calidad en linea de produccion con dispositivos edge: inspeccion visual de piezas donde el modelo responde preguntas binarias o de localizacion de defectos, usando el paquete AOT NPU para latencia baja.
- Asistente de compras en tienda fisica: el usuario fotografia un producto y pregunta por caracteristicas o comparaciones, con el modelo ejecutandose localmente por privacidad.
- Prototipado de agentes multimodales en edge: integracion en aplicaciones Android o macOS que necesitan razonamiento visual de baja latencia, usando el archivo `_ctx4096` cuando el razonamiento (thinking) requiera mas de 2.048 tokens.
- Evaluacion de modelos en investigacion: comparacion de cuantizacion int4 frente a fp16 en terminos de precision y velocidad en hardware movil, con los cuatro archivos disponibles y sus hashes sha256.

## Benchmarks y rendimiento

Datos de rendimiento medidos por el autor de la conversion (no son benchmarks academicos estandar):

| Metrica | Valor | Hardware / condicion |
|---|---|---|
| Decodificacion int4 | 37,88 tokens/s | Galaxy S26 GPU, prefill 1.024 tokens (2026-10-31) |
| Decodificacion fp16 | 14,96 tokens/s | Galaxy S26 GPU, misma serie |
| Decodificacion int4 ctx4096 | 34,35 tokens/s | Galaxy S26 GPU, prefill 1.024 tokens (2026-11-01) |
| Decodificacion int4 ctx2048 | 37,65 tokens/s | Galaxy S26 GPU, misma serie |
| Precision en preguntas de imagen | 7/7, 7/7, 18/18 aciertos | Pixel 8a, Galaxy S26, Mac (thinking on y off) |
| Colocacion de objeto con thinking | 21/30 aciertos, 0 sin respuesta | `_ctx4096`, Mac GPU (2026-11-01) |
| Colocacion de objeto con thinking | 17/30 aciertos, 7 sin respuesta | `_int4` ctx2048, Mac GPU (2026-11-01) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el archivo int4 ocupa 2,07 GB en disco; el fp16 ocupa 4,44 GB. El int4 deja mas de 1,4 GB de margen sobre el limite de memoria de la prueba en Pixel 8a, donde el fp16 queda justo en el limite.
- GPU recomendadas: Galaxy S26 GPU (medido), Pixel 8a GPU (medido), Mac GPU (medido). Paquetes AOT para NPU Google Tensor G6 y Qualcomm SM8850.
- Cabe en GPU consumer movil: si, en Galaxy S26 y Pixel 8a con el archivo int4.
- Opciones de despliegue: runtime LiteRT-LM (version 0.18.1 para los archivos base, 0.21 nightly del 2026-12-03 o posterior para el archivo GPU composite). Tambien existen versiones GGUF, MLX y ONNX del modelo base en el repositorio de Liquid AI.
- Latencia y throughput: 37,88 tokens/s en int4 y 14,96 tokens/s en fp16 en Galaxy S26 GPU tras prefill de 1.024 tokens. El archivo ctx4096 decodifica un 9 % mas lento en Galaxy S26 GPU y un 11 % mas lento en Mac GPU que el ctx2048.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| LFM3-VL-2B-LiteRT (esta ficha) | 1,92B | 2.048 / 4.096 | Si (texto + imagen) | LFM 1.0 | `.litertlm` (LiteRT-LM) |
| LiquidAI/LFM3-VL-2B (base) | 1,92B | No disponible | Si (texto + imagen + video) | LFM 1.0 | Safetensors, GGUF, MLX, ONNX |
| LFM3-VL-2B-GGUF | 1,92B | No disponible | Si | LFM 1.0 | GGUF (llama.cpp) |
| LFM3-VL-2B-MLX-4bit | 1,92B | No disponible | Si | LFM 1.0 | MLX (Apple Silicon) |

No se dispone de datos comparativos de rendimiento frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- No incluye soporte de video en esta conversion, aunque el modelo base si lo soporta.
- Riesgo de alucinacion inherente a modelos de 2B parametros; la evaluacion del autor se limita a preguntas con una unica respuesta correcta.
- Con thinking activado y contexto de 2.048 tokens, el razonamiento puede agotar el contexto y no producir respuesta (7 de 30 casos medidos); usar `_ctx4096` en esos escenarios.
- La licencia LFM 1.0 impone restricciones de uso comercial; revisar el archivo LICENSE antes de desplegar en produccion.
- El archivo GPU composite requiere LiteRT-LM 0.21 nightly del 2026-12-03 o posterior; los archivos base requieren LiteRT-LM 0.18.1.
- La cuantizacion int4 puede alejarse de la redaccion exacta del modelo fuente; el fp16 es mas fiel en precision pero mas lento y con mayor uso de memoria.
- El repositorio ocupa 39,4 GB en total por incluir multiples archivos y paquetes AOT.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/LFM3-VL-2B-LiteRT
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Version GGUF: https://huggingface.co/LiquidAI/LFM3-VL-2B-GGUF
- Version MLX 4-bit: https://huggingface.co/LiquidAI/LFM3-VL-2B-MLX-4bit
- Licencia: https://huggingface.co/litert-community/LFM3-VL-2B-LiteRT/blob/main/LICENSE
