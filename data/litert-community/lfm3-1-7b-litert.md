# litert-community/LFM3-1.7B-LiteRT

## Resumen
LFM3-1.7B-LiteRT es la conversión a LiteRT-LM del modelo de texto LiquidAI/LFM3-1.7B, publicada por la comunidad litert-community para ejecución en dispositivo (on-device) en móviles, ordenadores Apple y otros entornos edge. El modelo original pertenece a Liquid AI y está concebido para agentes locales y aplicaciones especializadas, con 1,73B parámetros distribuidos en 24 capas y un vocabulario de 128.000 tokens.

La relevancia de esta versión radica en que proporciona paquetes `.litertlm` listos para consumir en dispositivos con GPU o CPU, además de paquetes AOT precompilados para NPU (Snapdragon SM8850 y Google Tensor G6). La conversión conserva el tokenizador, la plantilla de chat, el canal de razonamiento con etiquetas think y el formato XML para llamadas a herramientas del modelo base, así que el modelo mantiene sus capacidades conversacionales, multilingües y de uso de herramientas en un despliegue totalmente local.

La ventaja práctica es el tamaño: los ficheros van de 0,99 GB (int4 en todas las capas para GPU) a 1,80 GB (int8), con cachés KV de 2.048 o 4.096 tokens. Esto permite desplegar un modelo de 1,73B en un móvil con GPU dedicada o en un portátil sin servidor, manteniendo 16 idiomas y un formato de cuantización compatible con LiteRT-LM 0.21.0.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Red híbrida con 24 capas: 13 convoluciones cortas con compuerta (gated short convolutions), 5 capas de atención con ventana deslizante y 6 capas de atención global |
| Parametros totales | 1,73B |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | Caché KV de 2.048 o 4.096 tokens según el fichero; el modelo base declara ventana amplia nativa (no se indica el máximo exacto en la información proporcionada) |
| Tipos de cuantizacion | int4 (blockwise, 32 pesos por bloque) para gate/up de MLP y en la versión `int4_gpu` para todas las capas; int8 por canal para el resto de pesos en `mixed_int4`; filtros de convolución corta en float32; activaciones fp16 en GPU |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (16 idiomas) |
| Licencia | lfm1.0 (licencia del modelo base, sin modificar) |
| Formato de pesos | `.litertlm` (LiteRT-LM); el modelo base tiene además versiones GGUF, MLX, ONNX, FP8 y NVFP4 |

## Arquitectura y entrenamiento
LFM3-1.7B es una arquitectura híbrida no transformer pura: de sus 24 capas, 13 son convoluciones cortas con compuerta y 11 son capas de atención (5 con ventana deslizante y 6 globales). Esta combinación reduce el coste de recuperación de contexto frente a un transformer convencional y es una de las razones por las que el modelo es viable en GPU de móvil. El vocabulario es de 128.000 tokens y cubre 16 idiomas.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Sí se indica que el modelo base, por defecto, razona dentro de un bloque con etiquetas think antes de responder y emite las llamadas a herramientas en XML. La conversión a LiteRT-LM se realizó con litert-torch (commit f61d0b7 de la rama main) y litert-lm-builder 0.18.1, y mantiene el tokenizador, la plantilla de chat y el canal de pensamiento. La variante `int4_gpu_ekv2048` se cuantizó con texto en los 16 idiomas soportados y reexportó con composites de GPU, verificándose con LiteRT-LM 0.21.0 en Apple M4 Max, Snapdragon Galaxy S26, Pixel 11 Pro e iPhone 18 Pro.

## Capacidades
- Generación de texto conversacional multi-turno con plantilla de chat propia.
- Razonamiento con canal de pensamiento: el modelo genera deliberación interna antes de la respuesta (etiquetas think).
- Llamadas a herramientas en formato XML (tool / function calling).
- Agentes locales y razonamiento en varios pasos, con la advertencia de que el autor no recomienda el modelo para programación agéntica ni cadenas de razonamiento complejas.
- Capacidades multilingües en 16 idiomas, con una única tabla de embeddings y salida compartida.
- Ejecución on-device en CPU, GPU (Metal, WebGPU) y NPU precompilada (Tensor G6, Snapdragon SM8850).

## Casos de uso
- Asistentes conversacionales en móvil sin conexión: el fichero `int4_gpu_ekv2048.litertlm` (0,99 GB) puede desplegarse en la GPU de un smartphone y gestionar conversaciones en los 16 idiomas soportados con latencias compatibles con uso interactivo.
- Automatización de tareas del sistema mediante llamadas a herramientas en XML: el modelo emite las invocaciones en un formato estructurado que un orquestador local puede interpretar para tareas de agenda, notas o configuración.
- Razonamiento con moderación de coste: el canal de pensamiento (etiquetas think) permite obtener una respuesta reflexionada o deshabilitar el bloque para priorizar latencia, algo útil en aplicaciones de toma de decisiones sencilla en local.
- Procesamiento de documentos cortos en edge: con caché KV de 2.048 o 4.096 tokens, encaja en resúmenes y extracción de información de facturas, correos o tickets sin salir del dispositivo.
- Aplicaciones Apple en silicio (M4 Max y similares): mediante LiteRT-LM con WebGPU sobre Metal se puede integrar en herramientas de escritorio para generación de texto y asistentes de redacción multilingües.
- Prototipos de agentes locales para investigación: el modelo es un banco de pruebas barato para arquitecturas híbridas (convolución + atención) y flujos agénticos de pocos pasos en entornos sin servidor.
- Atención al cliente en kioscos o terminales: la cuantización int8 o mixta en CPU (1,44-1,80 GB) permite desplegar respuestas en español, francés, alemán, italiano, portugués y otros idiomas en hardware sin GPU dedicada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento medido es la velocidad de decodificación: en `mixed_int4_ekv2048` sobre la GPU de un Galaxy S26 se alcanzaron 32,42 tokens/s tras un prefill de 1.024 tokens (media de dos ejecuciones, 2026-10-29). La variante `int4_gpu_ekv2048` decodificó más rápido que la `mixed_int4_gpu_ekv2048` en las cuatro GPUs probadas (M4 Max, Galaxy S26, Pixel 11 Pro e iPhone 18 Pro), aunque la información no incluye las cifras exactas de esas pruebas.

## Requisitos de hardware
- VRAM estimada: entre 1,0 GB (int4 en todas las capas) y 1,8 GB (int8), más el espacio de caché KV (2.048 o 4.096 tokens) y los búferes de activación en fp16 para GPU.
- GPU recomendadas: GPUs de móvil (Snapdragon SM8850 / Galaxy S26, Google Tensor G6) y GPU de Apple (M4 Max, iPhone 18 Pro) para las variantes GPU; NPU precompilada AOT para Tensor G6 y Snapdragon SM8850.
- Cabe en consumidor: sí, en la GPU de un smartphone de gama alta y en Apple Silicon; las variantes en CPU (1,44-1,80 GB) caben en dispositivos con poca memoria dedicada.
- Opciones de despliegue: LiteRT-LM 0.21.0 (requerido para las variantes GPU), litert_lm_advanced_main, framework iOS de LiteRT-LM, y WebGPU sobre Metal en Mac.
- Latencia y throughput: 32,42 tokens/s en GPU de Galaxy S26 tras prefill de 1.024 tokens con el fichero mixed int4; el resto de combinaciones no tienen cifras publicadas. El modelo base también tiene checkpoints GGUF, MLX, ONNX, FP8 y NVFP4 para otros entornos.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-1.7B-LiteRT | 1,73B | Caché KV 2.048/4.096 en LiteRT; modelo base con ventana nativa no detallada | lfm1.0 | `.litertlm` (CPU, GPU, NPU AOT) |
| LiquidAI/LFM3-1.7B (base) | 1,73B | No disponible | lfm1.0 | Safetensors; formatos GGUF, MLX, ONNX, FP8, NVFP4 |
| Modelos tipo 1-2B (p. ej. Qwen, Phi, Gemma) | ~1-2B | No disponible en esta información | No disponible | No disponible en esta información |

No se dispone de benchmarks públicos del modelo en la información proporcionada, por lo que la comparación de rendimiento con alternativas de tamaño similar no queda cubierta.

## Limitaciones y advertencias
- El propio autor del modelo advierte que LFM3-1.7B no está recomendado para programación agéntica ni para razonamiento complejo en varios pasos.
- Riesgo de alucinación: como cualquier modelo de 1,73B, puede inventar datos; el bloque de pensamiento (etiquetas think) aumenta la robustez pero no la elimina.
- Limitación de contexto en LiteRT: los ficheros empaquetados tienen caché KV de 2.048 o 4.096 tokens, inferior a las capacidades del modelo base en otros formatos.
- Licencia lfm1.0: es una licencia personalizada, no una licencia open source permisiva; deben revisarse sus términos para uso comercial antes de producción.
- La ejecución en GPU exige LiteRT-LM 0.21.0; las cuatro variantes originales CPU/GPU se generaron con la versión 0.18.1, por lo que el entorno de ejecución debe corresponderse con el fichero elegido.
- El sampling por defecto fijado en los ficheros es top-k 50 con temperatura 0,1, sin la penalización de repetición del modelo base; conviene ajustarlo según la aplicación.
- Los pesos están cuantizados (int4/int8), con la consiguiente pérdida de precisión frente al modelo original en fp32/bf16; el fichero `int4_gpu_ekv2048` es el más agresivo en cuantización.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/litert-community/LFM3-1.7B-LiteRT
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- GGUF: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- MLX 4bit: https://huggingface.co/LiquidAI/LFM3-1.7B-MLX-4bit
- ONNX: https://huggingface.co/LiquidAI/LFM3-1.7B-ONNX
- FP8: https://huggingface.co/LiquidAI/LFM3-1.7B-FP8
- NVFP4: https://huggingface.co/LiquidAI/LFM3-1.7B-NVFP4
- Licencia: https://huggingface.co/litert-community/LFM3-1.7B-LiteRT/blob/main/LICENSE
