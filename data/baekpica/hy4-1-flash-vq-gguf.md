# Baekpica/Hy4.1-flash-VQ-GGUF

## Resumen

Hy4.1-flash VQ GGUF es una cuantización vectorial (hVQ, *hybrid vector quantization*) del modelo multimodal y MoE tencent/Hy4.1-flash, publicada por el usuario independiente Baekpica el 25 de diciembre de 2026. El objetivo es hacer viable un modelo de 220.260 millones de parámetros totales sobre una única NVIDIA DGX Spark de 128 GB, manteniendo intactas las capacidades del original: contexto de 1.048.576 tokens, torre de visión, *drafter* DFly2.1 y memorias Engram.

La innovación principal es comprimir los 20.992 expertos enrutados a 5,125 bits por peso mediante un código vectorial de 12 bits (4 pesos por índice en un libro de magnitudes de menos de 17 KiB), 4 bits de signo, 4 bits de índice residual y una ganancia F16 cada 128 pesos. El ajuste con realimentación de error sobre las estadísticas de entrada de cada experto reduce a la mitad el error de salida de los expertos frente a la cuantización por codeword más cercano, y en 50.185 tokens reservados la perplejidad queda en 1,012 veces la del modelo original en FP32.

Es relevante ahora porque demuestra un despliegue local de un MoE multimodal de escala frontera con prefill en frío de 1.347,2 tokens/s y decodificación de 21,32 tokens/s en hardware de consumo profesional, lo que abre la puerta a experimentación abierta sobre inferencia de modelos gigantes que normalmente exigen clústeres multinodo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text) según modelo base; transformador híbrido, detalles no disponibles |
| Parametros totales | 220.260 millones (modelo base, 132 shards, 1.968 tensores); 6.627.615.309 según metadatos del Hub para el repo GGUF |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | hVQ 5,125 bits por peso de experto (12 bits índice + 4 bits signo + 4 bits residual, ganancia F16 cada 128 pesos); Q8_0 (DFly2.1); body-q8_0; dense-overlay; bf16 opcional |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (license:other) |
| Formato de pesos | GGUF (repo de 248,8 GB; incluye SHA256SUMS) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4.1-flash es un MoE multimodal de 220.260 millones de parámetros con 20.992 expertos enrutados, ventana de 1 millón de tokens, torre de visión con proyector, un *drafter* especulativo DFly2.1 y cuatro memorias de n-gramas Engram sin pérdida almacenadas en SSD. Los archivos de Engram (128,7 GB) se leen fila a fila y nunca se cargan completos en memoria; los expertos ocupan 88,89 GiB en disco y permanecen residentes en 128 GB de memoria unificada.

El proceso de cuantización hVQ aplica la idea de GPTQ a un código vectorial: cada bloque de 4 pesos se representa como un índice de 12 bits en un libro de magnitudes, 4 bits de signo, un índice residual de 4 bits en un segundo libro pequeño y una ganancia F16 cada 128 pesos, con libros de menos de 17 KiB. El ajuste se hace con realimentación de error a través de las estadísticas de entrada de cada experto. Según el autor, sobre texto reservado esto reduce a la mitad el error que transporta la salida del experto respecto a elegir el codeword más cercano del mismo libro. No se indica información detallada del entrenamiento original (tokens, composición del dataset, RLHF/DPO); a continuación se citan los datos que sí proporciona la model card.

## Capacidades

- Generación de texto conversacional multirroldo con hasta 1.048.576 tokens de contexto.
- Comprensión de imagen y texto (`image-text-to-text`), con torre de visión y proyector preservados de la conversión original.
- Decodificación especulativa con el *drafter* DFly2.1 Q8_0 en profundidad 2, que acelera la generación en modo greedy.
- Razonamiento multi-paso y uso de herramientas implícito en el modelo base; no se documenta tool calling específico en esta ficha.
- Memoria de n-gramas Engram sin pérdida (cuatro memorias) apoyada en SSD.
- Compatibilidad con endpoints y protocolo estilo OpenAI (chat, completions, messages y responses) mediante el servidor `ds4-server`.
- Preserva el tokenizador, la plantilla de chat y los archivos de procesador originales.

## Casos de uso

- Asistente de conversación de contexto ultra largo: con 1M tokens de ventana se puede mantener una conversación sobre un corpus completo (por ejemplo, un expediente, un repositorio o un libro) sin recortes, y en DGX Spark se ha probado una sesión que creció hasta 1.048.320 tokens de prompt repartidos en 320 peticiones.
- Análisis de documentos e imágenes: al ser image-text-to-text puede procesar capturas, diagramas o escaneos junto con texto técnico, útil para revisión documental en local.
- Inferencia local en un nodo DGX Spark: el despliegue con `ds4-server` sobre una sola máquina permite servir el modelo con protocolo OpenAI sin depender de nube ni de varios nodos.
- Evaluación de modelos grandes en investigación: servir el modelo con hVQ en un solo equipo reduce la barrera para experimentar con un MoE de escala frontera y validar técnicas de cuantización vectorial.
- Procesamiento por lotes de prompts largos: con prefill medio de 1.347,2 tokens/s medido en 32 prompts de 2K a 64K, es adecuado para tareas de resumen, extracción o clasificación sobre entradas largas en local.
- Decodificación interactiva en prototipos de agentes: los 21,32 tokens/s de decodificación con DFly2.1 permiten iteraciones de un agente conversacional en hardware único, siempre que se acepte la latencia de un solo usuario.
- Ajuste fino o investigación sobre el modelo base: al preservarse el tokenizador, la plantilla y el procesador originales, el repositorio sirve como base cuantizada reproducible para trabajos de evaluación entre versiones.

## Benchmarks y rendimiento

Calidad frente al original, medida sobre 50.185 tokens reservados con forward de referencia en FP32 y el modelo en hVQ:

| Metrica | Resultado |
|---|---|
| Coincidencia del token top-1 con el original en FP32 | 93,1 % |
| Perplejidad relativa frente al original en FP32 | 1,012x |
| Variación de NLL | +0,0116 ± 0,0038 |
| Referencia: original en BF16 frente a su propio FP32 | 94,1 % de coincidencia top-1 |

Rendimiento medido en una NVIDIA DGX Spark (contexto cargado 65.665 tokens, `--max-seqs 1`, `--prefix-reuse off`, DFly2.1 Q8_0 a profundidad 2, 128 tokens greedy por petición):

| Tokens/s | Media | 2K | 4K | 16K | 32K | 64K |
|---|---:|---:|---:|---:|---:|---:|
| Prefill en frío | 1.347,2 | 1.236,7 | 1.335,9 | 1.368,8 | 1.360,1 | 1.341,5 |
| Decodificación | 21,32 | 22,5 | 18,9 | 22,1 | 21,6 | 19,9 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: los 20.992 expertos en hVQ ocupan 88,89 GiB y deben residir en memoria unificada; las memorias Engram (128,7 GB) requieren SSD porque se leen fila a fila y no se cargan completas. El descargable completo son 248,9 GB, reducible a unos 234 GB excluyendo tres archivos opcionales (14,8 GB).
- Hardware objetivo principal: una NVIDIA DGX Spark (GB10) con 128 GB de memoria unificada, validada por el autor para contexto de hasta 1.048.576 tokens.
- GPU recomendadas: DGX Spark como plataforma de referencia; no se documentan requisitos para A100, H100 ni RTX 4090 en la información proporcionada. El tamaño de expertos (88,89 GiB) más los archivos del cuerpo y del drafter supera la VRAM de una RTX 4090 (24 GB), por lo que no entra en tarjetas de consumo habituales.
- Despliegue: el runtime previsto es `ds4-dfm-rs` (build fijado 9926491df05d654cce7088ec2da095679bb13f81, compilación `make cuda-spark`), que expone OpenAI chat, completions, messages y responses. No se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Límites de chunking: el servidor aplica por defecto un tope de prefill de 4.096 tokens para Hy4.1 y puede reducirlo según memoria; el usuario puede fijar `--ctx 16384` o `--ctx 1048576 --max-seqs auto --prefix-reuse auto`.
- Throughput y latencia: prefill en frío medio de 1.347,2 tokens/s y decodificación de 21,32 tokens/s con un solo usuario y contexto hasta 64K; no se documentan latencias p99 ni rendimiento con múltiples secuencias.

## Comparativa con modelos similares

| Criterio | Hy4.1-flash VQ GGUF (hVQ 5,125 bits) | tencent/Hy4.1-flash (original) | Otras cuantizaciones GGUF de Hy4.1-flash |
|---|---|---|---|
| Parámetros | 220.260 M totales (base) | 220.260 M totales | no disponible |
| Contexto | 1.048.576 tokens | 1.048.576 tokens | no disponible |
| Calidad vs FP32 | 93,1 % top-1, perplejidad 1,012x en 50.185 tokens | Referencia (BF16 94,1 % top-1) | no disponible |
| Hardware | DGX Spark 128 GB + SSD para Engram | no disponible | no disponible |
| Licencia | tencent-hy-license | tencent-hy-license | no disponible |
| Disponibilidad | GGUF (248,9 GB) en Hugging Face | Modelo base en Hugging Face | no disponible |

No se dispone de datos de modelos rivales cuantizados de la misma categoría en la información proporcionada, por lo que la comparativa se limita al modelo original y a versiones genéricas de referencia.

## Limitaciones y advertencias

- La cuantización introduce pérdida: la coincidencia top-1 baja del 94,1 % (BF16 frente a FP32) al 93,1 % (hVQ), con perplejidad 1,012x; para tareas sensibles puede requerirse el modelo base o una verificación adicional.
- El soporte de ejecución está limitado al proyecto `ds4-dfm-rs` en un commit concreto; la compatibilidad con otros runtimes GGUF habituales no está documentada y puede romperse en actualizaciones.
- El repositorio completo ocupa 248,9 GB y las memorias Engram exigen SSD de gran capacidad; no es un modelo que quepa en una sola GPU de consumo estándar.
- Rendimiento medido solo con un usuario y greedy; con `--max-seqs` mayor o generación con muestreo no hay datos publicados.
- No se documentan resultados de benchmarks estándar ni idiomas soportados; el modelo base está orientado al ecosistema Hunyuan y el multilingüismo no está verificado aquí.
- La licencia tencent-hy-license puede imponer condiciones al uso comercial; debe leerse el enlace de licencia antes de producción.
- Los sesgos del modelo base no se analizan en esta ficha; al tratarse de una cuantización, los sesgos y el riesgo de alucinación del original se conservan.
- Riesgo de alucinación: no hay evaluación específica en la información disponible; conviene aplicar salvaguardas en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Baekpica/Hy4.1-flash-VQ-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Revisión fijada del modelo base: https://huggingface.co/tencent/Hy4.1-flash/tree/e08355106a4203e212bc512c809912a28d2509ff
- Licencia: https://huggingface.co/tencent/Hy4.1-flash/blob/e08355106a4203e212bc512c809912a28d2509ff/LICENSE
- Runtime de inferencia: https://github.com/Baekpica/ds4-dfm-rs
- Pull request del build utilizado: https://github.com/Baekpica/ds4-dfm-rs/pull/187
- Benchmarks y datos de la ejecución en DGX Spark: https://github.com/Baekpica/ds4-dfm-rs/blob/9926491df05d654cce7088ec2da095679bb13f81/docs/benchmarks/hy41-vq-spark-64k-2026-12-26/README.md
- Muestras CSV de la ejecución: https://github.com/Baekpica/ds4-dfm-rs/blob/9926491df05d654cce7088ec2da095679bb13f81/docs/benchmarks/hy41-vq-spark-64k-2026-12-26/run-1.csv
- Avisos de financiación: https://www.buymeacoffee.com/baekpica y https://github.com/sponsors/Baekpica
- Referencias citadas en tags de Hugging Face: arXiv:2210.17323, arXiv:2208.11580, arXiv:2402.15319, arXiv:2503.08668, arXiv:2402.04396, arXiv:2401.06118, arXiv:2409.17066 y arXiv:2209.05433
- Formatos y recursos de Hugging Face mencionados en el README:modelos compatibles con `hf`-CLI y el proyecto `ds4-dfm-rs`
