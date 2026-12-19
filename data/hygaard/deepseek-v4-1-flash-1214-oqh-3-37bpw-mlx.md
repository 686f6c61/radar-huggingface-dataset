# Hygaard/DeepSeek-V4.1-Flash-1214-oQh-3.37bpw-MLX

## Resumen

DeepSeek-V4.1-Flash-1214-oQh-3.37bpw-MLX es una conversión cuantizada del modelo DeepSeek-V4.1-Flash-1214 (desarrollado por DeepSeek) realizada por el usuario Hygaard, empaquetada en formato MLX para su ejecución en Apple Silicon. Se trata de una cuantización agresiva a 3,37 bits por peso (excluyendo las tablas Engram) que comprime el checkpoint original hasta 411,10 GiB repartidos en 26 ficheros de pesos, con el objetivo de que un modelo MoE de gran tamaño quepa en un Mac de 256 GB de memoria unificada dejando espacio para contextos largos.

El modelo base es un transformer MoE (mixture of experts) con capacidad multimodal image-text-to-text y soporte de MTP (multi-token prediction), según las etiquetas del repositorio. La conversión emplea el formato de cuantización oQh v2 trellis, que requiere oMLX 0.8.6rc2 o superior. El autor reporta haber validado cuatro peticiones concurrentes de 1M de tokens, ocho de 512K y dieciséis de 64K en un M5 Ultra, con picos del 95-96% de memoria unificada.

Su relevancia radica en que permite ejecutar localmente en hardware de consumo Apple un modelo de escala de cientos de miles de millones de parámetros con ventanas de contexto de hasta 1M de tokens, algo inviable con el checkpoint original en FP8/BF16 en esa plataforma. La licencia es MIT y el pipeline declarado es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MTP (multi-token prediction), multimodal image-text-to-text |
| Parametros totales | 258.314.847.266 (metadatos del Hub); 566.591.466.194 segun la model card (excluyendo Engram en el calculo de bpw) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1M de tokens (probado por el autor) |
| Tipos de cuantizacion | oQh v2 trellis a 3,37 bits por peso (excluyendo Engram); tablas Engram en FP8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 26 ficheros, 411,10 GiB totales |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts con capacidad multimodal (entrada de imagen y texto) y multi-token prediction (MTP), según las etiquetas del repositorio y el pipeline declarado. La model card no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de RLHF o DPO; esa información no está disponible en la documentación proporcionada.

La innovación destacable de esta ficha es la propia cuantización: el autor convirtió el checkpoint original a 3,37 bits por peso (222,27 GiB para 566.591.466.194 parámetros, excluyendo Engram), manteniendo las tablas Engram en FP8 (188,83 GiB). La fidelidad de la cuantización se evaluó comparando 33.746 predicciones de siguiente token en 126 ejemplos contra el checkpoint original: coincidencia top-1 del 91,96% global (96,60% en código), top-2 del 98,09% y top-5 del 99,81%, con una KL media de 0,03367 nats. Cuando el modelo original asignaba al menos un 80% de probabilidad a su primera opción, solo hubo desacuerdo en 5 de 14.241 posiciones; con confianza del 90% o superior, la coincidencia fue total en 12.013 posiciones.

## Capacidades

- Generación de texto y razonamiento multi-turno, con modo de razonamiento (etiquetas think) inferido de las categorías de evaluación de la model card.
- Generación de código: el autor reporta la mayor fidelidad de cuantización en esta categoría (96,60% top-1) y picos de decodificación de hasta 187,09 tokens/s con MTP en prompts de Python.
- Soporte de JSON y tool calling, evaluado explícitamente en la comparativa de fidelidad (93,83% top-1).
- Capacidad multimodal image-text-to-text según el pipeline declarado.
- Multilingüe: la model card incluye una categoría de evaluación multilingüe, aunque no se enumeran los idiomas soportados.
- Contexto largo: hasta 1M de tokens, con pruebas de concurrencia a 64K, 128K, 256K, 512K y 1M.
- Decodificación especulativa mediante MTP (multi-token prediction).

## Casos de uso

- Análisis de repositorios completos en local: con hasta 1M de tokens de contexto, el modelo puede ingerir bases de código extensas y responder preguntas sobre ellas sin fragmentar el contexto, algo útil para desarrolladores que trabajan en Mac con datos sensibles que no deben salir de la máquina.
- Asistentes de programación con tool calling: la fidelidad del 96,60% top-1 en código y el soporte de JSON/tool calls permiten integrarlo en flujos de edición de código, generación de parches y llamadas a herramientas locales.
- Procesamiento de documentos largos con imágenes: al ser image-text-to-text, puede extraer información de PDFs escaneados, capturas o diagramas junto con texto extenso en una sola ventana de contexto.
- Servidor local multiusuario en Apple Silicon: el autor validó 4 peticiones concurrentes de 1M, 8 de 512K y 16 de 64K, lo que permite montar un endpoint oMLX compartido para un equipo pequeño con throughput combinado de 94-167 tokens/s según configuración.
- Agentes multi-paso con contexto persistente: la combinación de contexto de 1M, tool calling y MTP encaja en bucles de agente que acumulan historial largo y necesitan latencia de decodificación razonable (hasta 187 tokens/s en picos de un solo stream).
- Evaluación de razonamiento y diálogo multi-turno en local: las categorías de reasoning y multi-turn dialogue de la comparativa de fidelidad indican que el modelo mantiene calidad aceptable tras la cuantización para prototipado de asistentes conversacionales.
- Investigación sobre cuantización extrema: el repositorio incluye datos reproducibles de fidelidad (top-1/2/5, KL) y benchmarks de throughput que sirven como referencia para estudiar el compromiso precisión/memoria en MoE de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la información disponible. Los datos publicados son de rendimiento de inferencia y fidelidad de cuantización en un M5 Ultra.

Throughput de inferencia (tokens/s, medianas por petición; prefill sin caché):

| Contexto | Streams | Prefill por petición | Prefill combinado | Decode por petición | Decode combinado |
|---|---:|---:|---:|---:|---:|
| 8K | 1 | 2.473 | 2.473 | 102,3 | 102,3 |
| 8K | 4 | 482 | 1.681 | 33,6 | 142,0 |
| 64K | 1 | 2.604 | 2.604 | 105,6 | 105,6 |
| 64K | 16 | 121 | 1.906 | 11,1 | 166,8 |
| 128K | 1 | 2.868 | 2.868 | 106,5 | 106,5 |
| 256K | 1 | 2.856 | 2.856 | 98,1 | 98,1 |
| 512K | 1 | 2.713 | 2.713 | 121,2 | 121,2 |
| 1M | 1 | 1.413 | 1.413 | 108,7 | 108,7 |
| 1M | 4 | 269 | 1.075 | 24,0 | 94,3 |

Fidelidad de cuantización frente al checkpoint original (33.746 predicciones):

| Categoria | Tokens | Top 1 | Top 2 | Top 5 | KL media (nats) |
|---|---:|---:|---:|---:|---:|
| Codigo | 8.961 | 96,60% | 99,27% | 99,93% | 0,01352 |
| JSON y tool calls | 3.873 | 93,83% | 98,76% | 99,92% | 0,02317 |
| Razonamiento | 4.300 | 90,95% | 98,28% | 99,84% | 0,03345 |
| Dialogo multi-turno | 3.852 | 90,06% | 97,27% | 99,56% | 0,05728 |
| Multilingue | 5.732 | 89,45% | 97,17% | 99,77% | 0,04616 |
| Escritura tecnica | 3.396 | 88,87% | 96,97% | 99,82% | 0,04614 |
| Prosa | 3.632 | 88,57% | 97,63% | 99,70% | 0,03846 |
| Global | 33.746 | 91,96% | 98,09% | 99,81% | 0,03367 |

## Requisitos de hardware

- Memoria: el repositorio ocupa 411,10 GiB en disco; el autor lo ejecutó en un Mac con 256 GB de memoria unificada, con picos del 95-96% de uso de memoria en oMLX. No cabe en GPUs de consumo con 24 GB ni en Macs de 64/128 GB.
- GPU recomendadas: Apple Silicon de gama alta con 256 GB de memoria unificada (el autor usó un M5 Ultra). No hay datos de ejecución en A100, H100 ni RTX 4090, y el formato MLX no está pensado para CUDA.
- Runtime obligatorio: oMLX 0.8.6rc2 o superior, necesario para el formato oQh v2 trellis.
- Concurrencia recomendada: cuatro slots concurrentes; el autor señala que duplicar de cuatro a ocho solo mejora el decode combinado un 3,3% mientras la velocidad mediana por petición cae un 57%.
- Latencia y throughput: prefill de 1.413-2.868 tokens/s por petición en un stream; decode de 98-121 tokens/s por petición en un stream; hasta 187,09 tokens/s de pico con MTP en un prompt de Python de 1K con 8K de salida; 94-167 tokens/s combinados según concurrencia y contexto.
- Otras opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles para este formato oQh/MLX.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La model card solo referencia el checkpoint original deepseek-ai/DeepSeek-V4.1-Flash-1214, del que esta ficha es una cuantización, sin ofrecer cifras de otros modelos de la misma categoría.

| Modelo | Parametros | Contexto | Licencia | Formato | Datos de rendimiento |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-oQh-3.37bpw-MLX | 258.314.847.266 (Hub) / 566.591.466.194 (model card) | hasta 1M | MIT | MLX safetensors, 3,37 bpw | throughput y fidelidad de cuantización |
| DeepSeek-V4.1-Flash-1214 (original) | no disponible | no disponible | no disponible | no disponible | usado como referencia de fidelidad |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantización a 3,37 bits introduce degradación medible: coincidencia top-1 del 91,96% global frente al original, con el peor caso en prosa (88,57%) y diálogo multi-turno (90,06%). En tareas sensibles a tokens exactos conviene validar antes de producción.
- El modelo solo se ha probado en Apple Silicon con oMLX; no hay evidencia de funcionamiento en CUDA ni en otros runtimes, y el formato oQh v2 trellis exige oMLX 0.8.6rc2 o superior.
- Los requisitos de memoria (256 GB de memoria unificada, picos del 95-96%) dejan poco margen para otras aplicaciones en la misma máquina.
- La concurrencia alta degrada fuertemente la latencia por petición (caída del 57% al pasar de 4 a 8 streams en decode).
- No se enumeran los idiomas soportados ni los sesgos conocidos del modelo base; la información sobre entrenamiento, dataset y alineación no está disponible.
- La licencia MIT del repositorio de cuantización no aclara si se heredan restricciones del modelo base DeepSeek; conviene verificar la licencia del checkpoint original antes de uso comercial.
- Riesgo de alucinación no cuantificado en la documentación; los benchmarks publicados miden fidelidad de cuantización, no calidad factual.
- Los parámetros reportados difieren entre metadatos del Hub (258.314.847.266) y model card (566.591.466.194); la discrepancia no se explica en la documentación disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Hygaard/DeepSeek-V4.1-Flash-1214-oQh-3.37bpw-MLX
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Revisión del modelo base citada: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/1589ebaad349c28fa53ee02584ff0b48c1728522
- Runtime oMLX 0.8.6rc2: https://github.com/jundot/omlx/releases/tag/v0.8.6rc2
- Gráfico de líneas de rendimiento: https://huggingface.co/Hygaard/DeepSeek-V4.1-Flash-1214-oQh-3.37bpw-MLX-256GB/resolve/main/charts/1214-lines-8k.png
- Gráfico de barras de rendimiento: https://huggingface.co/Hygaard/DeepSeek-V4.1-Flash-1214-oQh-3.37bpw-MLX-256GB/resolve/main/charts/1214-bars-8k.png
