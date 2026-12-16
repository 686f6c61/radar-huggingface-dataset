# Harsha001/LFM3-1.7B-Base-ROCmFPX

## Resumen

LFM3-1.7B-Base-ROCmFPX es una cuantización comunitaria en formato GGUF del modelo base LiquidAI/LFM3-1.7B-Base, creada por el usuario Harsha001 para el fork de llama.cpp denominado ROCmFPX, orientado a GPUs AMD (ROCm/HIP), Vulkan y, en particular, al APU Strix Halo de AMD. El modelo original es un transformer de 1.728.801.742 parámetros (aproximadamente 1,7 mil millones) desarrollado por Liquid AI, publicado como modelo base pretrained sin ajuste conversacional, pensado para fine-tuning y generación de texto en modo continuación.

La relevancia de esta ficha radica en que ofrece cuantizaciones de baja precisión (8, 6 y 4 bits) con tipos de peso propietarios del fork ROCmFPX, junto con una matriz de importancia (imatrix) calculada sobre texto de calibración general. Según los datos del autor, la variante de 6 bits iguala o supera en fidelidad a la cuantización estándar Q6_K de llama.cpp al mismo tamaño de archivo, lo que resulta útil para desplegar el modelo en hardware de gama consumer y en equipos con memoria unificada.

Es importante señalar que no se trata de una publicación oficial de Liquid AI y que, en el momento de la model card, los archivos ROCmFPX solo se habían verificado en CPU, sin pruebas en hardware AMD real. Además, la model card anuncia que los archivos del repositorio se eliminarán en un plazo de una a dos semanas (aviso del 13 de diciembre de 2026), por lo que la disponibilidad futura de los pesos no está garantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base de Liquid AI; detalles de capas y atención no disponibles en la información proporcionada) |
| Parametros totales | 1.728.801.742 (aproximadamente 1,7B) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ROCmFPX 8-bit (Q8_0_ROCMFPX con escalas por tensor), ROCmFPX 6-bit (Q6_0_ROCMFPX con escalas por tensor), ROCmFP4-FAST 4-bit para Strix Halo (atención y capa de salida en 8-bit) |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (licencia "other", license_name: lfm1.0) |
| Formato de pesos | GGUF (librería gguf) |

## Arquitectura y entrenamiento

El modelo subyacente es LiquidAI/LFM3-1.7B-Base, un modelo base pretrained de aproximadamente 1,7 mil millones de parámetros sin ajuste conversacional (sin chat tuning). La información disponible no detalla la arquitectura interna (número de capas, tipo de atención, dimensiones de embedding) ni los datos de entrenamiento (número de tokens, composición del corpus, uso de RLHF o DPO). Se indica únicamente que es un modelo de la familia LFM3 de Liquid AI y que la cuantización se realizó a partir del checkpoint BF16.

El proceso de cuantización documentado por el autor consta de tres pasos: conversión del modelo a GGUF BF16 con el script `convert_hf_to_gguf.py` del fork ROCmFPX; cálculo de una matriz de importancia (imatrix) sobre el archivo BF16 usando un texto de calibración general (`calibration_datav3`) en fragmentos de 512 tokens; y cuantización con `llama-quantize --imatrix` para cada archivo. La variante de 6 bits se generó con `LLAMA_ROCMFPX_TENSOR_SCALE=1`, que almacena una escala potencia de dos por tensor de pesos y se aplica en tiempo de ejecución sin configuración adicional, junto con `--token-embedding-type q6_K`.

Las métricas de fidelidad reportadas por el autor, medidas sobre 40 fragmentos de 512 tokens de WikiText-2 (split de test) frente al GGUF BF16 en CPU, son: divergencia KL de 0,0007 y 98,7 % de coincidencia en el token top para el archivo 8-bit; 0,0031 y 96,9 % para el 6-bit; y 0,040 y 89,7 % para el 4-bit Strix. Como referencia, el Q6_K estándar de llama.cpp obtiene 0,0039 y 96,6 %, y el Q4_K_M estándar 0,0267 y 92,0 %. El autor advierte que los números de los archivos 8-bit y 4-bit provienen de una ejecución de octubre con recetas casi idénticas y que serán sustituidos por mediciones propias.

## Capacidades

- Generación de texto en modo continuación: es un modelo base, por lo que se le debe proporcionar texto a completar, no instrucciones de chat.
- Fine-tuning: el modelo está pensado para ajuste posterior en tareas específicas.
- Razonamiento y código: no hay información disponible sobre capacidades específicas verificadas en la documentación proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas soportados no están documentados.
- Capacidades especiales: no se documentan modo de pensamiento, visión ni audio para esta variante. La model card menciona que LFM3-Omni y LFM3-Audio requieren trabajo adicional en llama.cpp upstream y llegarán más tarde.
- Compatibilidad de despliegue: los archivos ROCmFPX requieren el fork HarshaVardhan3002/ROCmFPX; llama.cpp estándar, LM Studio, Ollama y otras builds de ROCmFPX pueden no cargarlos.

## Casos de uso

- Fine-tuning de dominio específico: al ser un modelo base de 1,7B sin ajuste conversacional, puede adaptarse con LoRA o ajuste completo a tareas concretas (clasificación de texto, extracción de entidades, resumen) partiendo de un checkpoint ligero y fácil de entrenar en una sola GPU consumer.
- Generación de texto en dispositivos edge: las cuantizaciones de 1,06 GB (4-bit) y 1,43 GB (6-bit) permiten ejecutar el modelo en equipos con poca memoria, como mini-PCs o portátiles, usando Vulkan o ROCm.
- Despliegue en AMD Strix Halo: la variante ROCmFP4-FAST de 4 bits está diseñada específicamente para los kernels FP4 rápidos del fork en APUs Strix Halo, con atención y capa de salida en 8-bit, lo que facilita la inferencia local en memoria unificada.
- Experimentación con cuantización de baja precisión: el repositorio incluye métricas de divergencia KL y coincidencia de token top frente a BF16, lo que lo convierte en un caso de estudio para evaluar el impacto de tipos de peso ROCmFPX frente a cuantizaciones estándar de llama.cpp.
- Completado de texto en pipelines de generación: para tareas de autocompletado o continuación de documentos donde no se requiere formato conversacional, el modelo base puede integrarse mediante `llama-completion` con prompts de continuación.
- Evaluación comparativa de fidelidad de cuantizaciones: los archivos 6-bit y 8-bit, con métricas documentadas frente a Q6_K y Q8_0 estándar, sirven para comparar el compromiso entre tamaño, velocidad y calidad en hardware AMD.
- Prototipado de aplicaciones de texto en investigación: con 1,7B de parámetros y licencia que permite uso comercial por debajo de 10 millones de dólares de ingresos anuales, es adecuado para prototipos y pruebas de concepto en entornos académicos o de pymes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente reporta métricas de fidelidad de cuantización frente al modelo BF16, medidas sobre 40 fragmentos de 512 tokens de WikiText-2 (split de test) en CPU:

| Archivo | Tamano | Tipo de pesos | Divergencia KL vs BF16 | Coincidencia token top |
|---|---:|---|---:|---:|
| LFM3-1.7B-Base-Q8_0_ROCMFPX.gguf | 1,80 GB | ROCmFPX 8-bit | 0,0007* | 98,7 %* |
| LFM3-1.7B-Base-Q6_K_ROCMFPX.gguf (recomendado) | 1,43 GB | ROCmFPX 6-bit | 0,0031 | 96,9 % |
| LFM3-1.7B-Base-Q4_0_ROCMFP4_STRIX_O8.gguf | 1,06 GB | ROCmFP4-FAST 4-bit (atención y salida en 8-bit) | 0,040* | 89,7 %* |
| Q8_0 estándar (referencia, no subido) | 1,85 GB | llama.cpp Q8_0 | 0,0006 | 98,7 % |
| Q4_K_M estándar (referencia, no subido) | 1,10 GB | llama.cpp Q4_K_M | 0,0267 | 92,0 % |
| Q6_K estándar (referencia, no subido) | 1,43 GB | llama.cpp Q6_K | 0,0039 | 96,6 % |

*Los valores de los archivos 8-bit y 4-bit proceden de una ejecución de octubre con recetas casi idénticas; el autor indica que serán sustituidos por mediciones propias. El archivo 4-bit Strix se desvía más del BF16 que el Q4_K_M estándar (0,027) en este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,06 GB para el archivo 4-bit, 1,43 GB para el 6-bit y 1,80 GB para el 8-bit, más la memoria adicional para el contexto KV y buffers de ejecución (no cuantificada en la información disponible).
- GPU recomendadas: el fork ROCmFPX soporta Vulkan y HIP/ROCm; se mencionan como objetivos de compilación `gfx1151` (Strix Halo) y `gfx1100` (RX 7900). No se proporcionan recomendaciones de GPU de datacenter (A100, H100) en la información disponible.
- Cabe en GPU consumer: sí, por tamaño de pesos cabe en prácticamente cualquier GPU con más de 2 GB de VRAM, incluidas GPUs integradas y APUs con memoria unificada.
- Opciones de despliegue: el fork HarshaVardhan3002/ROCmFPX de llama.cpp (compilación con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151`), ejecutando `llama-completion` con `-ngl 99`. llama.cpp estándar, LM Studio, Ollama y otras builds de ROCmFPX pueden no cargar los archivos ROCmFPX.
- Latencia y throughput estimados: no disponible en la información proporcionada.
- Advertencia de pruebas: los archivos ROCmFPX se verificaron en CPU y no se han probado todavía en hardware AMD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Base-ROCmFPX (esta ficha) | 1,728B | No disponible | Métricas de fidelidad de cuantización frente a BF16 (KL 0,0007–0,040) | LFM Open License v1.0 | Repositorio HF con aviso de eliminación de archivos |
| LiquidAI/LFM3-1.7B-Base | 1,728B | No disponible | Modelo original BF16 de referencia | LFM Open License v1.0 | Repositorio oficial en HF |
| Cuantizaciones estándar Q6_K / Q8_0 / Q4_K_M de llama.cpp | 1,728B | No disponible | KL de 0,0039 (Q6_K), 0,0006 (Q8_0), 0,0267 (Q4_K_M) frente a BF16 | LFM Open License v1.0 (heredada del modelo base) | No subidas en este repositorio; disponibles en otras fuentes de cuantización |

La comparativa con modelos de otros autores de tamaño similar (por ejemplo, modelos de 1–2B de otras familias) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base sin ajuste conversacional: no debe usarse directamente como asistente de chat; para conversación hay que emplear LFM3-1.7B (la versión ajustada) o fine-tunear esta base.
- Los archivos ROCmFPX requieren el fork HarshaVardhan3002/ROCmFPX; llama.cpp estándar, LM Studio, Ollama y otras builds pueden no cargarlos.
- Los archivos ROCmFPX solo se han verificado en CPU y no se han probado en hardware AMD real; el rendimiento y la corrección en GPU AMD no están confirmados.
- La variante 4-bit Strix se desvía más del BF16 que el Q4_K_M estándar en este modelo (KL 0,040 frente a 0,0267); para priorizar calidad conviene elegir la 6-bit o la 8-bit.
- Los números de los archivos 8-bit y 4-bit provienen de una ejecución de octubre con recetas casi idénticas y están pendientes de medición propia.
- Restricción de licencia: la LFM Open License v1.0 permite uso comercial solo a empresas con ingresos anuales inferiores a 10 millones de dólares; por encima de esa cifra no está cubierto por la licencia. Hay que leer el archivo LICENSE antes de usar los archivos.
- La model card anuncia (13 de diciembre de 2026) que los archivos del repositorio se eliminarán en una o dos semanas; la disponibilidad futura de los pesos no está garantizada.
- No es una publicación oficial de Liquid AI; todo el crédito del modelo corresponde a sus autores.
- No hay información disponible sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto.
- LFM3-Omni y LFM3-Audio requieren trabajo adicional en llama.cpp upstream y no están soportados por el fork en el momento de la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/LFM3-1.7B-Base-ROCmFPX
- Modelo base oficial: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Fork ROCmFPX de llama.cpp: https://github.com/HarshaVardhan3002/ROCmFPX
- Pull request de llama.cpp con soporte para LFM3: https://github.com/ggml-org/llama.cpp/pull/31252
- Modelo relacionado del mismo autor (DeepSeek-V4.1-Flash-1214 para Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
