# Beer-Gut-Boomer/MiniCPM5-15B-A2.5B-Pascal-sm61-GGUF

## Resumen

MiniCPM5-15B-A2.5B-Pascal-sm61-GGUF es una recopilación de pesos en formato GGUF del modelo base openbmb/MiniCPM5-15B-A2.5B, requantizados por Beer-Gut-Boomer para GPUs NVIDIA Pascal (arquitectura sm_61) y equipos x86 antiguos con soporte AVX1 y F16C. El modelo base es un MoE disperso de 15.000 millones de parámetros totales con 2.500 millones activos por token, etiquetado en la model card como "JustRL II sparse MoE", con un presupuesto de 8.192 tokens para razonamiento y una ventana de contexto de 32.768.

El valor de esta reedición no reside en el modelo en sí, sino en el proceso de cuantización: el autor aplica un pipeline de cuatro etapas que incluye calibración con matriz de importancia en FP64, adaptación QLoRA de 4 bits con estimador directo (STE) sobre Q4_K y fusión en precisión doble antes de la requantización final a formatos compatibles con Pascal. El objetivo es ofrecer fidelidad cercana al modelo original en tarjetas como la GTX 1080 Ti, la P6000 o la Tesla P40, que carecen de soporte nativo para ponderaciones BF16 o FP16 rápidas y para kernels de cuantización más modernos.

El repositorio está publicado con licencia Apache 2.0, ocupa 21,3 GB y ofrece dos variantes principales (Q4_K_M de 8,02 GiB y Q6_K de 11,61 GiB). Las etiquetas think indican que el modelo base emplea razonamiento explícito en dos fases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso (etiquetado "JustRL II sparse MoE" en la model card); detalles de capas y atención no disponibles |
| Parametros totales | 15B segun el nombre del modelo y del base_model (recuento sin verificar por la plataforma) |
| Parametros activos | 2.5B segun el nombre del modelo |
| Longitud de contexto | 32.768 tokens (con presupuesto de 8.192 tokens de razonamiento segun la model card) |
| Tipos de cuantizacion | Q4_K_M (8,02 GiB) y Q6_K (11,61 GiB); tensores con Q4_K, Q6_K, Q8_0 y F32 en normas, routers, SSM y PLE. Fallback automático a Q4_1/Q8_0 segun dimensiones. Sin Q3_K, Q5_K, IQ* ni BF16/F16 en el tronco |
| Idiomas soportados | No disponible (los idiomas no figuran en la informacion proporcionada) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (libreria: gguf) |

## Arquitectura y entrenamiento

El modelo base es un MoE disperso de 15B totales con 2,5B activos por token. La model card no detalla el número de capas, la configuración de atención ni la estrategia de enrutamiento, limitándose a identificarlo como "JustRL II sparse MoE" con un presupuesto de 8.192 tokens para razonamiento y 32.768 de contexto. Tampoco se documentan en la información disponible el volumen total de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo base.

La contribución específica de esta reedición es el pipeline de cuantización en cuatro etapas sobre los pesos publicados por openbmb: (1) reversión sin pérdida a un máster BF16 mediante escalas FP64; (2) adaptación con QLoRA de 4 bits y STE sobre Q4_K, fusionada en FP64; (3) calibración llama-imatrix de alta precisión sobre el máster BF16 no cuantizado con un corpus en tres dominios (codificación, Python y general); y (4) cuantización lineal Pascal en un solo paso con auditoría formal. Las normas, routers y SSM se mantienen en F32.

## Capacidades

- Generación de texto conversacional, indicado en el campo pipeline como text-generation y en la etiqueta conversational.
- Sigue instrucciones generales y se orienta a asistencia de código, según la sección de usos sugeridos de la model card.
- Soporte de tool calling y function calling, mencionado explícitamente en la model card.
- Razonamiento con etiquetas think y un presupuesto específico de 8.192 tokens según la documentación del autor.
- Capacidad de conversación local con contexto largo, hasta 32.768 tokens.
- Ejecución en GPUs Pascal mediante kernels dp4a (operaciones enteras de 4 bytes), con requisito de driver 580 LTS y CUDA 12.6 a 12.9 (inferior a 13.0).
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistencia de código en estaciones de trabajo antiguas: equipos con GTX 1080 Ti o Tesla P40 cuentan con 11 a 24 GB de VRAM y no pueden ejecutar modelos densos de 30B o 70B; esta variante Q4_K_M de 8,02 GiB permite completar y explicar código en local.
- Chat multi-turno con contexto largo en local: los 32.768 tokens de ventana cubren conversaciones extensas y documentos técnicos sin fragmentación, con un presupuesto de razonamiento independiente de 8.192.
- Agentes con tool calling: el modelo base y la cuantización GGUF son compatibles con llama.cpp y con formatos de function calling que permiten integrarlo en flujos de automatización de tareas.
- Razonamiento previo a la respuesta en tasks técnicas: el modo con etiquetas think sirve para descomponer problemas antes de producir la respuesta final en tareas de depuración o análisis de código.
- Despliegue en servidores legacy: la combinación de CUDA 12.6-12.9 y sm_61 permite aprovechar equipos ya instalados en centros de cálculo con Pascal, reduciendo costes frente a reemplazar hardware.
- Requantización para otros ajustes de memoria: los archivos publicados sirven como referencia de la pipeline FP64 imatrix + QLoRA, replicable para otros modelos base MoE en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,02 GiB por archivo Q4_K_M y 11,61 GiB por archivo Q6_K, más el headroom necesario para la caché KV y el contexto activo. El autor recomienda un rango de 8 a 16 GB según variante.
- GPUs recomendadas: GTX 1080 Ti (11 GB) o TITAN Xp (12 GB) para Q4_K_M; Quadro P5000 (16 GB) o doble GTX 1080 (16 GB) para Q6_K. La documentación menciona también GT 1030, GTX 1050 Ti, 1060, 1070, 1080, Tesla P40 y Quadro P6000.
- Compatibilidad con consumer GPU: sí, dentro de la gama Pascal de media y alta capacidad de la propia generación, incluidas configuraciones de dos tarjetas con tensor-split.
- Opciones de despliegue: llama.cpp, Ollama y Hugging Face Hub como origen de los archivos GGUF; el pipeline soporta splits multi-GPU. La model card no indica compatibilidad con vLLM, TGI ni otros servidores.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Pascal-sm61-GGUF (esta variante) | 15B totales / 2,5B activos | 32.768 | Apache 2.0 | GGUF v3 en Hugging Face, 571 descargas |
| openbmb/MiniCPM5-15B-A2.5B (modelo base) | 15B totales / 2,5B activos | 32.768 | Apache 2.0 | Hugging Face |
| Cuantizaciones GGUF convencionales Q4_K_M/Q6_K | mismos parametros | mismos | Apache 2.0 | Hugging Face, llama.cpp |

Las diferencias con cuantizaciones estándar residen en el pipeline: esta variante incorpora calibración FP64 imatrix y fusión QLoRA en FP64, junto con la restricción de que todos los tensores del tronco usen exclusivamente formatos compatibles con sm_61 (sin Q5_K, IQ* ni BF16/F16).

## Limitaciones y advertencias

- Modelo base de 15B totales con 2,5B activos: su fidelidad tras cuantización a 4 bits y a 6 bits no está respaldada por benchmarks publicados en la información disponible.
- Licencia Apache 2.0: uso comercial permitido, con las obligaciones habituales de atribución y transmisión de la licencia.
- Idiomas soportados no disponibles en la documentación del repositorio.
- La cuantización está orientada específicamente a NVIDIA Pascal (sm_61); en GPUs más recientes el rendimiento no está garantizado por el autor, que exige CUDA 12.6-12.9 y driver 580 LTS.
- El recuento de parámetros en la plataforma está marcado como no verificado; tampoco se detallan los hiperparámetros del modelo base (capas, cabezas, tamaño de los expertos).
- Riesgo de alucinación propio de un modelo de su escala, agravado por la cuantización a 4 bits en la variante Q4_K_M.
- La model card advierte de que los nombres de archivo emplean etiquetas estándar (Q4_K_M, Q6_K) por compatibilidad con Ollama y llama.cpp, aunque los tensores reales siguen un esquema mixto Q4_K/Q6_K/Q8_0 más F32.
- El repositorio ocupa 21,3 GB por las dos variantes; descargar ambas requiere ese espacio libre, aunque durante la inferencia solo se carga una.

## Enlaces

- Hugging Face: https://huggingface.co/Beer-Gut-Boomer/MiniCPM5-15B-A2.5B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Guía de arquitectura Pascal sm_61 con buscador de GPU: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/index.html
- Pipeline FP64: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/training.html
- Colección Pascal Factory GP104 Mid-Range (8-16 GB): https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-gp104-mid-range-tier-816-gb-6b28a1b99c724b64abd44f47
- Suite completa sm_61: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Enlace de apoyo al autor: https://buy.stripe.com/6oU28r4U30UCfmmd4G2Nq00
