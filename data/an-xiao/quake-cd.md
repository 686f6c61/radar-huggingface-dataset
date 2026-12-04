# An-Xiao/QUAKE-CD

## Resumen

QUAKE-CD es un modelo de visión-lenguaje (VLM) especializado en detección de cambios sobre imágenes de teledetección bi-temporales. Dado un par de imágenes co-registradas del mismo terreno en dos fechas distintas, el modelo genera una justificación textual, un resumen conciso del cambio y una máscara binaria de cambio codificada como una secuencia estructurada QUAKE. Lo desarrolla An-Xiao y colaboradores (Xiao An, Ruikang Zhang, Chen Zhong, Xuli Shen, Jiaxing Sun, Jiang Wu y Wei He), y el trabajo asociado fue aceptado en AAAI 2027.

La contribución técnica central es reformular la predicción densa de máscaras como generación estructurada verificable sintácticamente: la máscara binaria se representa mediante tokens de quadtree restringidos por gramática, lo que la hace compacta, comprobable y decodificable de forma determinista dentro del espacio de generación autorregresiva del modelo. Esto evita depender de decodificadores externos o de serializaciones planas "texto como máscara", que funcionan peor en cambios pequeños y fragmentados.

El modelo se inicializa a partir de Qwen3-VL-8B-Instruct y se afina con un currículo progresivo de dos etapas seguido de aprendizaje por refuerzo con doble recompensa y compuerta gramatical. Con 8.767 millones de parámetros y pesos en safetensors, es relevante para investigadores que necesitan un VLM capaz de producir simultáneamente razonamiento visual y máscaras densas en un único espacio generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (inicializado desde Qwen3-VL-8B-Instruct) con generación autorregresiva de secuencias quadtree |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (el código del repositorio usa MIT; ms-swift incluido mantiene Apache-2.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

QUAKE-CD parte de Qwen3-VL-8B-Instruct, un transformer multimodal que procesa pares de imágenes junto con texto. Sobre esa base, el ajuste convierte la predicción de máscaras densas en una tarea de generación de secuencias: la máscara se divide en teselas de 32 × 32; las teselas uniformes se codifican con los tokens `<BG>` o `<FG>`, y las mixtas se serializan como tokens de quadtree en recorrido preorden. La secuencia resultante se decodifica de forma determinista a una máscara binaria, lo que permite verificar la sintaxis durante la generación.

El entrenamiento sigue un currículo de dos etapas: primero el modelo aprende la sintaxis de máscara QUAKE y después integra el razonamiento bi-temporal y los resúmenes. Sobre el dataset QUAKE-CoT, que empareja estas secuencias con trazas de cadena de pensamiento ancladas en evidencia visual, se aplica aprendizaje por refuerzo con doble recompensa y compuerta gramatical: una recompensa espacial para máscaras válidas y precisas tras la decodificación, y una recompensa aprendida para el razonamiento y la respuesta. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Detección de cambios bi-temporal: compara un par de imágenes co-registradas y produce una máscara binaria de cambio.
- Generación de justificación textual del cambio observado, además de un resumen conciso.
- Codificación estructurada de máscaras como secuencias quadtree verificables y decodificables de forma determinista.
- Razonamiento visual encadenado (chain-of-thought) anclado en evidencia visual, entrenado vía QUAKE-CoT.
- Generación de texto e interacción conversacional heredadas de la base Qwen3-VL-8B-Instruct.
- Procesamiento de imagen y texto en pipeline image-text-to-text.
- Soporte de tool calling, agentes o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Monitorización de deforestación: el modelo recibe pares de imágenes satelitales de dos fechas y genera la máscara de áreas taladas junto con una descripción del cambio, útil para informes periódicos de cobertura forestal.
- Evaluación de daños por desastres: tras un incendio o inundación, comparar imágenes previas y posteriores para delimitar la zona afectada y obtener un resumen textual que acompañe la máscara.
- Expansión urbana y cambios de uso del suelo: detectar nuevas construcciones o transiciones de suelo entre ortofotos de distintas campañas, con justificación textual para revisión por analistas.
- Verificación de cumplimiento ambiental: comparar imágenes de una parcela en dos momentos para comprobar si se han producido cambios no declarados, aprovechando la naturaleza verificable de la secuencia QUAKE.
- Investigación en generación estructurada: usar el modelo como base para estudiar serializaciones de máscaras, gramáticas restringidas y decodificación determinista en VLMs.
- Anotación asistida de datasets de cambio: generar máscaras y razonamientos preliminares que luego se revisan y corrigen por anotadores humanos, reduciendo el coste de etiquetado denso.
- Seguimiento de cultivos y regadíos: comparar imágenes multitemporales de parcelas agrícolas para identificar cambios en la superficie cultivada o en infraestructura de riego.

## Benchmarks y rendimiento

| Benchmark | Modelo | Resultado |
|---|---|---|
| QUAKE-CoT (F1 acumulado) | QUAKE-CD | 78,31 % |

Según la model card, QUAKE-CD supera en QUAKE-CoT a los VLMs basados en decodificadores externos y a los que usan serialización plana "texto como máscara", además de producir razonamiento bi-temporal más fiel. No se han publicado en la información disponible resultados desglosados de otros benchmarks (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 8.767 millones de parámetros, en precisión completa (fp16/bf16) los pesos ocupan aproximadamente 17,5 GB, a lo que hay que sumar la memoria del codificador visual y de las activaciones.
- GPU recomendadas: no especificadas por el autor; por tamaño, una GPU con 24 GB o más (por ejemplo, A100, H100 o RTX 4090) resulta adecuada para inferencia en bf16.
- GPU de consumo: cabe en GPUs de consumo de gama alta con 24 GB o más en bf16; en cuantizaciones de 8 o 4 bits podría caber en GPUs de 16 GB o menos, aunque no se han publicado cuantizaciones oficiales.
- Opciones de despliegue: la librería indicada es transformers; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia. Soporte para vLLM, llama.cpp, Ollama o TGI: no disponible en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QUAKE-CD | 8,767 mil millones | no disponible | Detección de cambios bi-temporal con máscara estructurada | Apache-2.0 | Hugging Face |
| Qwen3-VL-8B-Instruct (base) | ~8 mil millones | no disponible | VLM generalista image-text-to-text | no disponible en esta ficha | Hugging Face |
| VLMs de change captioning | no disponible | no disponible | Descripción de cambios sin máscara densa | no disponible | no disponible |
| VLMs con decodificador externo para máscaras | no disponible | no disponible | Detección de cambios con decodificador separado | no disponible | no disponible |

La model card compara cualitativamente con VLMs basados en decodificadores externos y con serialización plana de máscaras, pero no aporta cifras por modelo comparable. No se dispone de datos numéricos de alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- Ámbito restringido: está pensado para investigación en detección de cambios bi-temporal sobre teledetección; no es un VLM generalista validado para otras tareas.
- Dependencia de imágenes co-registradas: la comparación presupone pares de imágenes alineadas; desalineaciones o diferencias de resolución pueden degradar la máscara.
- Resolución de máscara limitada por la rejilla de 32 × 32 teselas, lo que puede afectar a cambios muy pequeños o de bordes complejos.
- Riesgo de alucinación en la justificación textual y en el resumen, herencia de la base Qwen3-VL; conviene validar las máscaras decodificadas antes de usarlas en producción.
- Sesgos: no se documentan sesgos específicos en la información disponible; al entrenarse sobre datos de teledetección, puede reflejar sesgos de cobertura geográfica del dataset QUAKE-CoT.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe uniforme.
- Licencia Apache-2.0 para el modelo, pero el código del repositorio usa MIT y el ms-swift incluido mantiene Apache-2.0; deben revisarse los términos del dataset QUAKE-CoT y del modelo base antes de un uso comercial.
- Adopción muy baja (30 descargas, 0 likes en el momento de la consulta), lo que implica escasa validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/An-Xiao/QUAKE-CD
- Dataset QUAKE-CoT: https://huggingface.co/datasets/An-Xiao/QUAKE-CoT
- Repositorio de código: https://github.com/ShawnAn-WHU/QUAKE-CD
- Paper (arXiv): https://arxiv.org/abs/2609.09876
