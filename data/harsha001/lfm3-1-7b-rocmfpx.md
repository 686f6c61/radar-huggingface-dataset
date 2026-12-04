# Harsha001/LFM3-1.7B-ROCmFPX

## Resumen

LFM3-1.7B-ROCmFPX es una cuantización comunitaria del modelo LiquidAI/LFM3-1.7B, publicado por el usuario Harsha001. No se trata de un modelo nuevo, sino de un conjunto de pesos GGUF de baja precisión generados específicamente para ROCmFPX, un fork de llama.cpp orientado a GPUs AMD (Vulkan y HIP/ROCm) y, en particular, a la plataforma Strix Halo. El modelo base, desarrollado por Liquid AI, es un transformer de 1,7 mil millones de parámetros con una arquitectura híbrida denominada tri-hybrid (convoluciones cortas con compuerta, atención de ventana deslizante y atención global) y una ventana de contexto de hasta 256K tokens.

El objetivo de esta publicación es ofrecer variantes de 8, 6 y 4 bits que funcionen en hardware AMD con kernels de baja precisión propios del fork, incluyendo un formato FP4 pensado para Strix Halo. Según la model card, el archivo de 6 bits iguala el tamaño de un Q6_K estándar (1,43 GB) pero presenta menor divergencia KL respecto al BF16 (0,0132 frente a 0,0160), lo que lo convierte en la opción recomendada por el autor.

Es relevante ahora porque el modelo base está orientado a agentes locales, tool calling y salida estructurada, y estas cuantizaciones permiten ejecutarlo en equipos de consumo con GPU integrada AMD. Conviene subrayar que los archivos no han sido probados en hardware AMD real: solo se validaron en CPU, y requieren el fork ROCmFPX, no llama.cpp estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido tri-hybrid: convoluciones cortas con compuerta, atención de ventana deslizante y atención global |
| Parametros totales | 1.728.801.742 (1,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 256K tokens en el modelo base |
| Tipos de cuantizacion | ROCmFPX 8 bits (Q8_0_ROCMFPX con escalas por tensor), ROCmFPX 6 bits (Q6_0_ROCMFPX con escalas por tensor), ROCmFP4-FAST 4 bits para Strix Halo con atención y capa de salida en 8 bits |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura tri-hybrid que combina convoluciones cortas con compuerta (gated short convolutions) con dos mecanismos de atención: ventana deslizante y atención global. Esta mezcla busca reducir el coste computacional y de memoria del contexto largo manteniendo capacidad de recuperación de información a distancia, y permite sostener una ventana de hasta 256K tokens. Liquid AI posiciona el modelo para agentes locales, tool calling y generación de salida estructurada.

Sobre el entrenamiento del modelo base no se proporciona información en la documentación disponible: no se detallan el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. Respecto a esta publicación concreta, el proceso de cuantización sí está documentado: conversión a GGUF BF16 con el script del fork, generación de una importance matrix sobre el corpus de calibración `calibration_datav3` en fragmentos de 512 tokens, y cuantización con `llama-quantize --imatrix`. El archivo de 6 bits se generó con `LLAMA_ROCMFPX_TENSOR_SCALE=1`, que almacena una escala potencia de dos por tensor de pesos, y con `--token-embedding-type q6_K`.

## Capacidades

- Generación de texto conversacional y respuestas de formato estructurado.
- Tool calling y function calling, orientado a flujos de agentes.
- Razonamiento multi-paso para tareas de agente local.
- Contexto largo de hasta 256K tokens en el modelo base, útil para documentos extensos y conversaciones multi-turno.
- Capacidades multilingües: no detalladas en la información disponible.
- Modo thinking: no confirmado en la información disponible para esta variante.
- Visión y audio: no soportados; la model card indica que LFM3-Omni y LFM3-Audio requerirán trabajo adicional en llama.cpp.

## Casos de uso

- Agentes locales en equipos con GPU AMD: el archivo de 6 bits (1,43 GB) permite ejecutar un modelo con tool calling en un portátil o mini-PC con gráfica integrada, usando el fork ROCmFPX con backend Vulkan o HIP.
- Asistente de atención al cliente en el borde: la ventana de 256K tokens del modelo base permite mantener historiales de conversación largos y contexto de catálogo sin truncar, siempre que se configure `-c` con un valor adecuado (la receta de ejemplo usa 32768).
- Extracción de datos estructurados: generación de JSON validable en pipelines de ingesta, aprovechando la orientación del modelo a salida estructurada y la temperatura baja recomendada (0,1).
- Automatización de tareas con herramientas: integración en un servidor `llama-server` con `--jinja` para exponer plantillas de chat y llamadas a funciones en un entorno de agentes.
- Prototipado en Strix Halo: el archivo FP4 de 1,06 GB está pensado para los kernels FP4 rápidos del fork, adecuado cuando prima la velocidad y el tamaño sobre la fidelidad al BF16.
- Evaluación comparativa de cuantizaciones: los datos de divergencia KL publicados permiten usar estos archivos como referencia para medir el impacto de la cuantización en un modelo híbrido de 1,7B.
- Procesamiento de documentos largos en local: resúmenes y preguntas sobre textos extensos con contexto amplio, en escenarios donde no se quiere enviar datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye métricas de fidelidad de la cuantización medida sobre 40 fragmentos de 512 tokens de WikiText-2 (test), comparadas con el GGUF BF16:

| Archivo | Tamano | Divergencia KL vs BF16 | Mismo token top que BF16 |
|---|---:|---:|---:|
| Q8_0_ROCMFPX (8 bits) | 1,80 GB | 0,0044* | 96,8%* |
| Q6_K_ROCMFPX (6 bits, recomendado) | 1,43 GB | 0,0132 | 94,3% |
| Q4_0_ROCMFP4_STRIX_O8 (4 bits) | 1,06 GB | 0,159* | 80,5%* |
| Q8_0 estándar (referencia) | 1,85 GB | 0,0031 | 97,2% |
| Q6_K estándar (referencia) | 1,43 GB | 0,0160 | 93,8% |
| Q4_K_M estándar (referencia) | 1,10 GB | 0,0922 | 85,5% |

*Los valores de los archivos de 8 y 4 bits proceden de una ejecución de octubre con recetas casi idénticas y serán sustituidos por las mediciones definitivas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB para el archivo de 4 bits, 1,5 GB para el de 6 bits y 1,9 GB para el de 8 bits, más la memoria de contexto y del runtime (el contexto de 32K consume memoria adicional).
- GPUs recomendadas: AMD Strix Halo (objetivo del archivo FP4, con `-DAMDGPU_TARGETS=gfx1151`), Radeon RX 7900 (gfx1100) para HIP, y cualquier GPU compatible con Vulkan.
- GPU de consumo: sí cabe en GPUs integradas y dedicadas de gama media por el reducido tamaño de los pesos; el cuello de botella será el ancho de banda de memoria, no la VRAM.
- Opciones de despliegue: exclusivamente el fork ROCmFPX de llama.cpp (`llama-server` o `llama-cli`), compilado con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON`. llama.cpp estándar, LM Studio y Ollama pueden no cargar estos archivos.
- Latencia y throughput: no disponibles. El autor no ha probado los archivos en hardware AMD, solo en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato y disponibilidad |
|---|---|---|---|---|
| LFM3-1.7B-ROCmFPX (esta ficha) | 1,7B | 256K (modelo base) | LFM Open License v1.0 | GGUF para fork ROCmFPX; requiere hardware AMD o CPU |
| LiquidAI/LFM3-1.7B (base) | 1,7B | 256K | LFM Open License v1.0 | Safetensors y GGUF oficiales; compatible con llama.cpp estándar |
| Cuantizaciones estándar Q6_K / Q4_K_M del mismo modelo | 1,7B | 256K | LFM Open License v1.0 | GGUF estándar; mayor compatibilidad, fidelidad ligeramente inferior en 6 bits según el autor |

No se dispone de datos de benchmarks que permitan comparar el rendimiento funcional con otros modelos de 1,7B de la misma categoría.

## Limitaciones y advertencias

- Los archivos no han sido probados en hardware AMD: la validación se hizo en CPU, por lo que el rendimiento real en GPU es incierto.
- Requieren el fork ROCmFPX; no funcionan con llama.cpp estándar, LM Studio ni Ollama, lo que limita su portabilidad.
- El archivo de 4 bits para Strix Halo se aleja más del BF16 que un Q4_K_M estándar (KL 0,159 frente a 0,0922), por lo que puede degradar la calidad en tareas sensibles.
- Las métricas de los archivos de 8 y 4 bits provienen de una ejecución anterior con recetas casi idénticas y están pendientes de medición definitiva.
- Riesgo de alucinación inherente a un modelo de 1,7B, especialmente en contextos largos y tareas de razonamiento complejo.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas soportados: no disponibles; conviene validar el comportamiento en castellano antes de usarlo en producción.
- Licencia: uso comercial permitido solo a empresas con ingresos anuales inferiores a 10 millones de dólares; por encima de ese umbral no está cubierto. Es imprescindible leer el archivo LICENSE.
- No es una publicación oficial de Liquid AI; el soporte y las garantías dependen del autor de la cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Harsha001/LFM3-1.7B-ROCmFPX
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio del fork ROCmFPX: https://github.com/HarshaVardhan3002/ROCmFPX
- Pull request de soporte LFM3 en llama.cpp: #31252 (referenciado en la model card)
