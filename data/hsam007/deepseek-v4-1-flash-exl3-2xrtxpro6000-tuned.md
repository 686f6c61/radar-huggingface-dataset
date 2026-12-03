# hsam007/DeepSeek-V4.1-Flash-EXL3-2xRTXPRO6000-tuned

## Resumen

DeepSeek-V4.1-Flash-EXL3-2xRTXPRO6000-tuned es una receta de servicio lista para ejecutar el cuantizado EXL3 de 3 bits del modelo DeepSeek-V4.1-Flash-1017, empaquetado originalmente por Diffbot y republicado por el usuario hsam007 con una capa de ajustes de rendimiento. No es un modelo nuevo: los pesos, el tokenizador y los ficheros del modelo son idénticos byte a byte a los de Diffbot, que a su vez cuantiza los pesos originales de DeepSeek. El repositorio añade una configuración de despliegue optimizada para dos GPU RTX PRO 6000 Blackwell (96 GB cada una) con un pool de expertos en CPU.

El modelo base es un transformer de mezcla de expertos (MoE) con 218.691.507.682 parámetros totales según los safetensors, orientado a generación de texto con soporte de decodificación especulativa, tool calling y entrada de imágenes. Su relevancia inmediata está en la receta: el autor documenta mejoras de throughput de hasta 4.7× en concurrencia alta (de 253 a 1.198 tok/s con 16 peticiones simultáneas) sin degradar la precisión, lo que lo convierte en una pieza práctica para servir el modelo en hardware de gama profesional.

La licencia es `mit-with-agpl-3.0-component`, con avisos de terceros en un fichero aparte. El proyecto no está afiliado ni a Diffbot ni a DeepSeek.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; etiqueta `deepseek_v41` |
| Parametros totales | 218.691.507.682 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card documenta needle-in-a-haystack encontrado a 100K, 250K y 448K tokens) |
| Tipos de cuantizacion | 3 bits (EXL3, exllamav3); drafter heads opcionales en fp8 |
| Idiomas soportados | no disponible |
| Licencia | mit-with-agpl-3.0-component |
| Formato de pesos | safetensors (EXL3), más drafter heads en fp8 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 218.691 millones de parámetros totales. La model card no detalla el número de parámetros activos, la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; estos datos corresponden al modelo original de DeepSeek y no se reproducen en la información disponible.

La innovación destacable de este repositorio no está en el entrenamiento sino en el despliegue. El cuantizado EXL3 de 3 bits reduce el peso a unos 332 GB (sin los drafter heads, que añaden 13,8 GB), y la receta incorpora: reparto de trabajo del pool de expertos en CPU ponderado por coste (`EXL3_CPU_EXPERTS_ROWCOST=50`), resultados del pool en fp16 para reducir el tráfico PCIe, 32 secuencias concurrentes con captura de grafos CUDA hasta 128 tokens, marcado de filas de padding muertas para que no enruten a expertos aleatorios (`DS41_PAD_DEAD=1`), longitud de borrador de decodificación especulativa según la carga (7 tokens con 1-4 peticiones, 5 con 5-8, 3 con 9-32) y un parche de búsqueda de grafos (`DS41_DYNSD_GRAPHS=1`). El autor documenta que cada cambio responde a un cuello de botella medido y va detrás de su propio interruptor.

## Capacidades

- Generación de texto con decodificación especulativa (drafter heads opcionales, incluidos `drafter-code-k7/` y `drafter-code-fp8/`).
- Razonamiento y matemáticas: la model card reporta GSM8K-200 con 197 y 196 aciertos sobre 200.
- Generación de código: HumanEval con 160 y 161 aciertos sobre 164.
- Tool calling / function calling: la model card indica que las llamadas a herramientas pasan las pruebas.
- Entrada de imágenes: la model card indica que la entrada de imagen pasa las pruebas.
- Contexto largo: needle-in-a-haystack encontrado a 100K, 250K y 448K tokens.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Servicio de generación de código en producción: con HumanEval de 160-161/164 y soporte de tool calling, el modelo puede atender peticiones de autocompletado y generación de parches en un pipeline de CI/CD, con la receta ajustada para 32 peticiones concurrentes.
- Asistente de atención al cliente multi-turno: el contexto largo verificado hasta 448K tokens permite mantener conversaciones extensas con historial completo sin truncar.
- Procesamiento de documentos largos con imagen: la entrada de imagen y el contexto largo permiten extraer información de informes escaneados y responder preguntas sobre ellos.
- Razonamiento matemático por lotes: GSM8K-200 en 197/200 lo hace adecuado para tareas de verificación aritmética y resolución de problemas en pipelines de evaluación.
- Despliegue en hardware de gama profesional: la receta está medida en 2× RTX PRO 6000 Blackwell (96 GB, PCIe) con un pool de expertos en CPU, lo que permite servir un modelo de 218.000 millones de parámetros en un nodo de dos GPU.
- Evaluación comparativa de cuantizaciones: al ser una copia byte a byte del pack de Diffbot con una capa de ajustes documentada, sirve como referencia reproducible para medir el impacto de la configuración de servicio en el throughput.
- Servicio con API compatible con OpenAI: la receta expone un endpoint en `127.0.0.1:8000` con el nombre de modelo `deepseek-v4.1-flash`, lo que facilita integrarlo en aplicaciones existentes.

## Benchmarks y rendimiento

Rendimiento de decodificación con prompts de código y respuestas de 512 tokens, medido en 2× RTX PRO 6000 Blackwell Server Edition (96 GB, PCIe), AMD EPYC 9B45 (48 núcleos / 96 hilos) y 354 GB de RAM:

| Peticiones concurrentes | Diffbot por defecto, modo CPU | Esta receta | Cambio |
|---:|---:|---:|---:|
| 1 | 254 tok/s | 282 tok/s | +11% |
| 4 | 532 tok/s | 645 tok/s | +21% |
| 8 | 736 tok/s | 937 tok/s | +27% |
| 16 | 253 tok/s | 1.198 tok/s | 4.7× |
| 32 | 325 tok/s | 1.450 tok/s | 4.5× |

Precisión reportada: GSM8K-200 con 197 y 196 (la puerta publicada de la receta es 197/200), HumanEval con 160 y 161 sobre 164, needle-in-a-haystack encontrado a 100K, 250K y 448K tokens, y tool calling e imagen superados. No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: el pack completo ocupa unos 332 GB (sin drafter heads); con 2× RTX PRO 6000 de 96 GB (192 GB de VRAM) se sirve con el pool de expertos en CPU.
- GPU recomendadas: 2× RTX PRO 6000 Blackwell Server Edition (96 GB, PCIe, sm120).
- GPU de consumo: no cabe en una GPU de consumo; el modelo cuantizado a 3 bits supera los 300 GB.
- CPU: AMD EPYC 9B45 (48 núcleos / 96 hilos) con AVX-512 y unos 300 GB/s de lectura de RAM host medida; el script `cpuexp/check_host.sh` valida si la CPU es apta para el modo de expertos en CPU.
- Memoria del sistema: 354 GB de RAM en la máquina de referencia.
- Opciones de despliegue: imagen Docker propia (`dsv41-flash-1017-exl3-3bpw-sm120`), kernels de la receta, runtime de expertos en CPU compilado para el host, API compatible con OpenAI mediante `serve/serve.sh`; arranque de unos 15 minutos.
- Throughput: hasta 1.450 tok/s con 32 peticiones concurrentes en la configuración medida; el autor advierte que los números dependen de la CPU y que su host de referencia es distinto del de Diffbot.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-EXL3-2xRTXPRO6000-tuned (este) | 218.691.507.682 | no disponible (verificado a 448K) | 3 bits EXL3 | mit-with-agpl-3.0-component | Hugging Face, 202 descargas |
| Diffbot DeepSeek-V4.1-Flash-EXL3-3bpw-2x-RTX-PRO-6000 | mismos pesos | no disponible | 3 bits EXL3 | no disponible | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (base) | no disponible | no disponible | sin cuantizar | no disponible | Hugging Face |

La comparativa con modelos de otros desarrolladores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no es un modelo nuevo: es una copia de los pesos de Diffbot con una receta de servicio; cualquier limitación del modelo base se hereda.
- La model card no documenta sesgos conocidos, tasas de alucinación ni limitaciones idiomáticas.
- El contexto máximo no está declarado; solo se verifica la recuperación de aguja en pajar hasta 448K tokens.
- Los parámetros activos del MoE no están disponibles, lo que dificulta estimar el coste computacional por token.
- La licencia `mit-with-agpl-3.0-component` incluye un componente AGPL-3.0; es necesario revisar `THIRD_PARTY_NOTICES.md` antes de un uso comercial o de redistribución.
- El proyecto no está afiliado a Diffbot ni a DeepSeek, y el autor no ofrece garantías sobre los resultados en hardware distinto del medido.
- Los números de throughput dependen fuertemente de la CPU y del ancho de banda de memoria host; en otras CPUs los resultados pueden diferir.
- El arranque tarda unos 15 minutos y requiere compilar kernels y el runtime de CPU, lo que complica el despliegue automatizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hsam007/DeepSeek-V4.1-Flash-EXL3-2xRTXPRO6000-tuned
- Repositorio GitHub de la receta: https://github.com/hsamrat007/DeepSeek-V4.1-Flash-EXL3-2xRTXPRO6000-tuned
- Pack original de Diffbot: https://huggingface.co/diffbot/DeepSeek-V4.1-Flash-EXL3-3bpw-2x-RTX-PRO-6000
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Avisos de terceros: https://huggingface.co/hsam007/DeepSeek-V4.1-Flash-EXL3-2xRTXPRO6000-tuned/blob/main/THIRD_PARTY_NOTICES.md
- Resultados completos: results/RESULTS.md dentro del repositorio
