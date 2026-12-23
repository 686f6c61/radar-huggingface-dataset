# mogra-ai/Muse-Glimmer-1.5-30B-oQ5e

## Resumen

Muse-Glimmer-1.5-30B-oQ5e es una cuantización de precisión mixta en formato MLX del modelo vision-language Muse-Glimmer-1.5-30B, desarrollado por Meta Superintelligence Labs. El modelo original cuenta con aproximadamente 29,6 mil millones de parámetros (30.647.045.120 según el índice de pesos) y está orientado a tareas de imagen-texto-a-texto y conversación multimodal. Esta versión cuantizada ha sido producida por mogra-ai con la herramienta oMLX 0.8.7 y la receta oQ5e, una cuantización afín calibrada con matriz de importancia (imatrix) a 5 bits base, con módulos sensibles elevados a 6 y 8 bits.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de ~30B en Macs con Apple Silicon de 36 a 48 GB de memoria unificada, donde el checkpoint BF16 original (55-60 GB) no cabe y el build oQ6e (~27 GB) deja menos margen. El checkpoint ocupa 23,69 GB en 5 shards de safetensors, con 6,18 bits por parámetro de media, y mantiene la torre de visión, el adaptador y la proyección en BF16.

La cuantización está pensada para inferencia local con mlx-vlm en macOS, con soporte de tool calling, salidas estructuradas y entrada de imágenes, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (detalles internos no disponibles) |
| Parametros totales | 30.647.045.120 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la ficha; los benchmarks del autor cubren hasta 32K tokens |
| Tipos de cuantizacion | oQ5e: cuantización afín, group_size=64, base 5 bits; 24 módulos del LM elevados (lm_head a 8 bits; embed_tokens y proyecciones de atención seleccionadas a 6 bits); visión en BF16; medias de 6,18 bpw |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (5 shards, 23.692.232.289 bytes), librería mlx |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer-1.5-30B de Meta Superintelligence Labs, un modelo vision-language de ~29,6B parámetros con pipeline image-text-to-text. La model card de esta cuantización no detalla la arquitectura interna del transformer, los datos de entrenamiento, el número de tokens vistos ni si se aplicó RLHF o DPO; esos datos corresponden al modelo base y no están disponibles en la información proporcionada.

La innovación técnica destacable de esta ficha es el proceso de cuantización: oMLX 0.8.7 con receta oQ5e, que combina cuantización afín a 5 bits con group_size=64 y una matriz de importancia (imatrix) calibrada sobre el dataset `oqe_code_multilingual` (128 muestras × 512 tokens, 416 entradas de imatrix). Se elevan a 6 u 8 bits 24 módulos del modelo de lenguaje considerados sensibles, mientras que la torre de visión, el adaptador de visión y la proyección de visión permanecen en BF16, junto con las normas y otros pesos no lineales. El resultado son 2.272 claves de tensor y un tamaño de 23,69 GB.

## Capacidades

- Generación de texto conversacional con plantilla de chat propia del checkpoint.
- Comprensión de imágenes y respuesta multimodal (image-text-to-text): OCR sobre imágenes sintéticas, lectura de gráficos de barras, diálogos de confirmación y capturas de código.
- Tool calling y salidas estructuradas: el autor verifica llamadas de clima, suma de enteros, búsqueda de documentación con preservación de cadenas de versión y respuestas JSON.
- Razonamiento controlable mediante el parámetro `reasoning_effort` de la plantilla de chat (etiquetas think; en los benchmarks se usó `reasoning_effort="low"`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de agentes multi-paso: no verificado explícitamente, aunque el soporte de tools y salidas estructuradas lo habilita.

## Casos de uso

- Atención al cliente multimodal: el modelo puede recibir capturas de pantalla o fotos de productos junto con texto y responder en conversaciones multi-turno, aprovechando la ventana de contexto verificada hasta 32K tokens en los benchmarks del autor.
- Procesamiento de documentos y facturas: la verificación de visión del autor incluye OCR de facturas sintéticas; el modelo puede extraer texto y campos estructurados de imágenes en un flujo local sin salida a la nube.
- Automatización de agentes con herramientas: el soporte de tool calling verificado (clima, cálculos, búsqueda documental) permite integrarlo en pipelines de agentes que invocan APIs externas y devuelven JSON.
- Asistente de código local: la prueba de visión con captura de código y la evaluación de perplejidad sobre extractos de Python indican uso viable para explicar o revisar fragmentos de código en un Mac.
- Análisis de gráficos y paneles: la verificación con un gráfico de barras etiquetado muestra que puede describir y responder preguntas sobre visualizaciones de datos.
- Inferencia local en Apple Silicon: con ~24-26 GB de pico en prompts cortos y hasta ~29,9 GB a 32K con KV en 8 bits, es adecuado para estaciones de trabajo M4 Max de 48 GB que necesitan multimodalidad sin GPU dedicada.
- Generación de texto con contexto largo: los benchmarks a 16K y 32K mantienen ~19-20 tok/s de generación, útil para resumir documentos extensos o mantener historiales largos.

## Benchmarks y rendimiento

Rendimiento medido por el autor en un Apple M4 Max (Mac16,6) con 48 GB de memoria unificada, macOS 26.6.2, mlx-vlm 0.8.5 y mlx 0.33.0, decodificación greedy y `reasoning_effort="low"`:

| Test | Prompt tokens | Generated tokens | Prompt tok/s | Generation tok/s | Peak memory |
|---|---|---|---|---|---|
| Texto | 167 | 127 | 175,0 | 19,7 | 24,16 GB |
| Imagen + texto | 912 | 142 | 140,6 | 19,2 | 24,75 GB |
| ~4K contexto, KV FP16 | 4293 | 32 | 166,5 | 19,0 | 25,23 GB |
| ~4K contexto, KV 8-bit | 4293 | 32 | 162,0 | 18,8 | 25,23 GB |
| ~8K contexto, KV FP16 | 8397 | 32 | 65,3 | 3,4 | 25,34 GB |
| ~8K contexto, KV 8-bit | 8397 | 32 | 70,8 | 6,6 | 26,12 GB |
| 16K contexto, KV FP16 | 16389 | 16 | 154,8 | 19,8 | 25,57 GB |
| 16K contexto, KV 8-bit | 16389 | 16 | 133,0 | 19,2 | 27,37 GB |
| 32K contexto, KV FP16 | 32805 | 16 | 149,4 | 20,3 | 25,89 GB |
| 32K contexto, KV 8-bit | 32805 | 16 | 137,4 | 18,3 | 29,90 GB |

Fidelidad frente al build oQ6e (no frente a BF16, que no cabe en 48 GB):

| Check | oQ5e | oQ6e | oQ5e vs oQ6e |
|---|---|---|---|
| Perplejidad WikiText-2 | 8,256 | 8,247 | 96,0% de acuerdo top-1, KL medio 0,0095 |
| Perplejidad extracto de código | 1,111 | 1,110 | 99,8% de acuerdo top-1, KL medio 0,0005 |
| Checks de tools / salida estructurada | 5/5 | 5/5 | mismo conjunto aprobado |
| Checks de visión | 4/4 | 4/4 | mismo conjunto aprobado |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~24,2 GB de pico para texto y ~24,8 GB para imagen+texto en prompts cortos; hasta ~29,9 GB a 32K de contexto con KV en 8 bits (medido en M4 Max de 48 GB).
- El checkpoint pesa 23,69 GB en disco; el modelo base BF16 ocupa 55-60 GB y no cabe en 48 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada de 36-48 GB o superior (M4 Max de 48 GB validado por el autor). No hay datos de ejecución en GPU NVIDIA (A100, H100, RTX 4090) porque el formato es MLX.
- Cabe en GPU consumer: sí, en Macs con Apple Silicon de 36-48 GB; no aplica a GPUs consumer NVIDIA en formato MLX.
- Opciones de despliegue: mlx-vlm (runtime validado por el autor), librería MLX; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: ~19-20 tok/s de generación en prompts cortos y hasta 32K de contexto; prompt processing de 133-175 tok/s según el caso. El caso de ~8K con KV FP16 mostró una caída anómala (3,4 tok/s) atribuida por el autor a un escritorio ocupado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-oQ5e (esta ficha) | 30,65B | Hasta 32K verificado | MLX safetensors, 6,18 bpw | Apache 2.0 | Pico ~24-30 GB en M4 Max |
| Muse-Glimmer-1.5-30B-oQ6e | 30,65B (base) | Hasta 32K verificado | MLX safetensors | Apache 2.0 | Pico 27,6-29,4 GB; 96,0% de acuerdo top-1 con oQ5e en WikiText-2 |
| Muse-Glimmer-1.5-30B (BF16) | 30,65B | No disponible | BF16, 55-60 GB | Apache 2.0 | No cabe en 48 GB de memoria unificada |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La fidelidad se ha medido frente al build oQ6e, no frente al BF16 original, porque este último no cabe en 48 GB de memoria unificada; el impacto real de la cuantización frente a BF16 no está cuantificado.
- Riesgo de alucinación: en la prueba de respuesta JSON sobre Tokio, oQ5e devolvió 9,7 y oQ6e devolvió 37,4, lo que indica variabilidad entre cuantizaciones en tareas factuales.
- El caso de ~8K de contexto con KV FP16 mostró una caída de rendimiento (3,4 tok/s) en la medición del autor; conviene validar el throughput en el entorno de producción.
- El KV en 8 bits consumió más memoria pico que FP16 en contextos largos (29,90 GB frente a 25,89 GB a 32K) y no mejoró la velocidad de decodificación.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; el modelo base es de Meta Superintelligence Labs y conviene revisar sus términos adicionales.
- El formato MLX limita el despliegue a Apple Silicon; no hay pesos GGUF ni safetensors estándar para GPU NVIDIA en esta ficha.
- El recuento de parámetros figura como no verificado en los metadatos de Hugging Face; el dato de 30.647.045.120 procede de la model card.
- El checkpoint tiene 154 descargas y 0 likes en el momento de la consulta: es un artefacto reciente con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/mogra-ai/Muse-Glimmer-1.5-30B-oQ5e
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Informe de imatrix: `oq_imatrix_report.json` (referenciado en la model card del repositorio)
- MLX: https://github.com/ml-explore/mlx
