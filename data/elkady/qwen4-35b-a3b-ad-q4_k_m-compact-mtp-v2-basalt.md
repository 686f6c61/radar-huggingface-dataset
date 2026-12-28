# elkady/Qwen4-35B-A3B-AD-Q4_K_M-Compact-MTP-v2-Basalt

## Resumen

Elkady/Qwen4-35B-A3B-AD-Q4_K_M-Compact-MTP-v2-Basalt es un empaquetado (pack) en formato Basalt de la cuantización GGUF Q4_K_M-Compact-MTP-v2, en variante abliterated (AD), del modelo multimodal Qwen/Qwen4-35B-A3B, preparado por el usuario elkady. El modelo base es un transformer de arquitectura MoE (mixture of experts) de 35.000 millones de parámetros totales y 3.000 millones de parámetros activos, con torre de visión y capacidad image-text-to-text.

El pack añade a la cuantización de texto dos componentes: la torre de visión y un drafter DFlash2 para decodificación especulativa, con el objetivo de habilitar inferencia multimodal con aceleración especulativa en una GPU de gama consumer como la Nvidia RTX 3060. La cuantización procede de AtomicChat (Qwen4-35B-A3B-GGUF) y los componentes de visión y drafter se copian del pack florian862-art/Qwen4-35B-A3B-STQ-Basalt.

Es relevante ahora porque demuestra que un MoE multimodal de ~35B parámetros puede empaquetarse en formato Q4_K_M con expertos en precisión mixta (IQ4_XS + Q5_K) y decodificación especulativa para ejecutarse en hardware de consumo, aunque requiere una versión específica del motor Basalt (≥ v0.11.0-ampere.4). El modelo se publica bajo licencia Apache 2.0 y es de reciente creación (28 de diciembre de 2026), sin descargas ni likes registrados en el momento de la búsqueda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) transformer, multimodal image-text-to-text; cuantización GGUF Q4_K_M-Compact-MTP-v2 con precisión mixta (IQ4_XS + Q5_K) en los bloques de expertos blk.17/18/20/22/23 |
| Parametros totales | 35B (según nombre del modelo) |
| Parametros activos | 3B (según nombre A3B; valor no desglosado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M-Compact-MTP-v2 (IQ4_XS + Q5_K mixto en expertos); otros tipos no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto, 2 shards) empaquetado en formato Basalt (library_name: basalt), con SHA256SUMS |
| Motor requerido | basalt ≥ v0.11.0-ampere.4 (kernels de decodificación GPU para tensores mixtos IQ4_XS/Q5_K) |
| Componentes incluidos | Torre de visión (copiada de florian862-art/Qwen4-35B-A3B-STQ-Basalt), drafter DFlash2 para decodificación especulativa |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un transformer de arquitectura Mixture of Experts (MoE) multimodal con aproximadamente 35.000 millones de parámetros totales y 3.000 millones activos por token (nomenclatura A3B), lo que reduce el coste de inferencia por token frente a un modelo denso del mismo tamaño total. El pack incluye una torre de visión para tareas image-text-to-text y un drafter DFlash2 que habilita decodificación especulativa, una técnica que predice varios tokens por paso y los verifica con el modelo principal para aumentar el throughput.

La cuantización Q4_K_M-Compact-MTP-v2 aplica precisión mixta en los tensores de expertos: IQ4_XS y Q5_K en los bloques 17, 18, 20, 22 y 23, lo que requiere kernels de decodificación específicos en GPU (basalt ≥ v0.11.0-ampere.4) y hace fallar la carga en motores anteriores. La variante AD es una versión abliterated, es decir, con el rechazo alineado del modelo base atenuado o eliminado mediante edición de pesos. No se dispone en la información proporcionada de datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni otros detalles del proceso de cuantización.

## Capacidades

- Generación de texto y razonamiento en el modelo base Qwen4-35B-A3B.
- Procesamiento multimodal image-text-to-text mediante la torre de visión incluida en el pack.
- Inferencia con decodificación especulativa mediante el drafter DFlash2, orientada a reducir la latencia por token.
- Ejecución en GPU consumer Nvidia RTX 3060 según la validación declarada por el autor ("packaged & tested on Nvidia RTX 3060").
- Variante abliterated (AD): menor probabilidad de rechazo de peticiones marcadas como sensibles o potencialmente inseguras.
- Capacidades de tool calling, function calling, agentes y multi-step reasoning: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles (idiomas soportados no especificados).
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistentes multimodales en equipos de gama consumer: un desarrollador con una RTX 3060 puede desplegar un asistente que acepte imágenes y texto (por ejemplo, describir capturas o explicar gráficos) gracias a la torre de visión empaquetada y a la cuantización Q4_K_M pensada para esta GPU.
- Procesamiento local de documentos con imágenes: el modelo puede recibir páginas escaneadas o capturas y generar resúmenes o extracciones de texto descriptivo en un flujo local, sin depender de APIs externas.
- Prototipado de aplicaciones image-text-to-text sobre motor Basalt: el pack está pensado para cargarse directamente en Basalt ≥ v0.11.0-ampere.4, por lo que sirve para evaluar la inferencia multimodal con decodificación especulativa antes de escalar a hardware mayor.
- Redacción de descripciones de imágenes en pequeño corpus: con 3B parámetros activos por token y cuantización de ~4 bits, el coste por inferencia permite ejecutar lotes de descripciones en una sola GPU de consumo.
- Evaluación de cuantizaciones y comparación de packs: al incluir SHA256SUMS y estar construido sobre la cuantización de AtomicChat, sirve como referencia reproducible para comparar variantes IQ4_XS/Q5_K y medir el impacto de la decodificación especulativa (DFlash2) en latencia.
- Investigación sobre modelos abliterated: la variante AD permite estudiar el comportamiento de un MoE multimodal tras eliminar mecanismos de rechazo, tanto en calidad de respuesta como en tasas de alucinación y sesgo.
- Pruebas de inferencia especulativa con drafter: DFlash2 integrado permite medir speedups de decodificación especulativa en un MoE multimodal sin construir un pipeline adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K, MMMU ni de throughput/latencia; únicamente declara que el pack ha sido empaquetado y probado en una Nvidia RTX 3060.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra en la model card. Con 35B parámetros totales en cuantización Q4_K_M (≈4-4,5 bits por parámetro con escalas), el peso en disco ronda la mitad de una cuantización de 4 bits homogénea; el modelo se distribuye en 2 shards GGUF, más torre de visión y drafter DFlash2. Como referencia, el autor indica que funciona en una RTX 3060 (12 GB o versión de 6-8 GB, no especificado), lo que sugiere que el pack cabe en torno a 12 GB de VRAM para los componentes cargados simultáneamente; no se dispone de desglose por componente.
- GPU recomendadas: Nvidia RTX 3060 (validación del autor). No se especifican otras GPU (A100, H100, RTX 4090, etc.) en la información proporcionada.
- GPU consumer: sí, Nvidia RTX 3060 según la model card.
- Motor de despliegue: Basalt ≥ v0.11.0-ampere.4 obligatorio; motores anteriores carecen de kernels de decodificación GPU para los tensores IQ4_XS + Q5_K de blk.17/18/20/22/23 y fallan al cargarlos. No se indican otros motores (vLLM, llama.cpp, Ollama, TGI) para este pack.
- Latencia y throughput: no disponibles. La inclusión del drafter DFlash2 está orientada a mejorar la decodificación especulativa, pero no se publican cifras.
- Verificación de integridad: SHA256SUMS incluido en el repositorio para comprobar la descarga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| elkady/Qwen4-35B-A3B-AD-Q4_K_M-Compact-MTP-v2-Basalt | 35B totales / 3B activos | No disponible | Apache 2.0 | GGUF en pack Basalt | Variante abliterated, multimodal, con drafter DFlash2, validado en RTX 3060 |
| AtomicChat/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | No disponible | No disponible en la información proporcionada (base Apache 2.0) | GGUF | Cuantización upstream de texto en 2 shards; sin torre de visión ni drafter declarados en este pack |
| florian862-art/Qwen4-35B-A3B-STQ-Basalt | 35B totales / 3B activos | No disponible | No disponible en la información proporcionada (base Apache 2.0) | Basalt | Origen de la torre de visión y del drafter DFlash2; fuente de los componentes multimodales y de decodificación especulativa |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | Apache 2.0 | Pesos originales | Modelo base sin cuantizar ni abliterar |

No se dispone de rendimiento comparado (benchmarks) entre estas variantes en la información suministrada.

## Limitaciones y advertencias

- Alucinación: no hay datos publicados sobre tasas de alucinación; al ser una variante abliterated y cuantizada a ~4 bits con precisión mixta en expertos, la fiabilidad de las respuestas no está verificada en la model card.
- Sesgos: los sesgos del modelo base Qwen/Qwen4-35B-A3B no están documentados en la información disponible; la ablación de mecanismos de rechazo puede incrementar la exposición a contenido sensible.
- Idiomas: no se especifican los idiomas soportados; no asumir cobertura multilingüe sin verificación.
- Contexto: la longitud de contexto no está declarada en la información suministrada.
- Compatibilidad de motor: el pack exige basalt ≥ v0.11.0-ampere.4; versiones anteriores fallan al cargar los tensores de expertos mixtos IQ4_XS/Q5_K. No se garantiza el funcionamiento en llama.cpp, Ollama, vLLM ni TGI.
- Licencia: Apache 2.0, permite uso comercial y modificación con atribución; no obstante, las licencias del modelo base y de la cuantización upstream deben respetarse igualmente (Apache 2.0 para el base, según la card).
- Integridad de la cuantización: el uso de precisión mixta en bloques concretos de expertos introduce una degradación de calidad no cuantificada en la documentación.
- Bajo impacto comunitario: 0 descargas y 0 likes en el momento de la consulta; el pack es de creación muy reciente (28 de diciembre de 2026) y no cuenta con validación externa.
- Variante abliterated: puede producir respuestas que el modelo base rechazaría, por lo que no se recomienda en producción orientada a usuarios sin filtros adicionales.

## Enlaces

- Repositorio Hugging Face del pack: https://huggingface.co/elkady/Qwen4-35B-A3B-AD-Q4_K_M-Compact-MTP-v2-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización upstream (AtomicChat): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-GGUF
- Pack de origen de visión y drafter (florian862-art): https://huggingface.co/florian862-art/Qwen4-35B-A3B-STQ-Basalt
- Archivo de integridad: https://huggingface.co/elkady/Qwen4-35B-A3B-AD-Q4_K_M-Compact-MTP-v2-Basalt/blob/main/SHA256SUMS
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0.txt
