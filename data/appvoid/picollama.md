# appvoid/picollama

## Resumen

picollama es un modelo de lenguaje de escala muy reducida desarrollado por el usuario appvoid y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo base (no instruido ni alineado) con 35.155.584 parámetros totales, entrenado sobre 23.000 millones de tokens y orientado a la experimentación con modelado de lenguaje a pequeña escala. Su nombre y planteamiento lo sitúan como una exploración deliberadamente minimalista del entrenamiento de transformers densos.

El modelo emplea el tokenizador de TinyLlama y se ha preentrenado con un corpus compuesto por FineWeb-Edu, CEAMFA/rewrite y Ultra-FineWeb-L3, todos ellos en inglés. No se ha publicado información sobre la arquitectura interna más allá de la etiqueta "llama" en los metadatos, ni sobre procesos de alineación como RLHF o DPO. Al ser un modelo base, su función principal es servir como banco de pruebas para investigar qué aprende y qué no aprende una red de 35 millones de parámetros con un presupuesto de cómputo relativamente alto para su tamaño.

La relevancia de picollama es fundamentalmente metodológica: permite estudiar curvas de escalado, calidad de datos y dinámica de entrenamiento en un régimen de parámetros muy bajo, donde los resultados son rápidos y baratos de reproducir. Sus métricas publicadas son modestas y así lo reconoce el propio autor, que lo etiqueta como "experimental by design". No está pensado para producción ni para tareas que requieran razonamiento fiable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo llama (según metadatos; detalles de capas y atención no disponibles) |
| Parámetros totales | 35.155.584 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF oficiales) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible indica únicamente que se trata de un modelo de lenguaje base con arquitectura compatible con la familia llama y tokenizador de TinyLlama. No se especifican el número de capas, la dimensión oculta, el número de cabezas de atención, el tipo de normalización ni la función de activación. El tamaño del repositorio (49,2 GB) es desproporcionado respecto a los 35 millones de parámetros, lo que sugiere la presencia de checkpoints intermedios, estados del optimizador u otros artefactos de entrenamiento además de los pesos finales.

El preentrenamiento se realizó sobre 23.000 millones de tokens, una cifra muy elevada en relación con el número de parámetros (aproximadamente 654 tokens por parámetro), lo que sitúa al modelo en un régimen de sobrentrenamiento deliberado típico de los experimentos de escalado tipo Chinchilla. El corpus combina FineWeb-Edu, un subconjunto educativo de web filtrada; CEAMFA/rewrite, presumiblemente datos reescritos o sintéticos; y Ultra-FineWeb-L3, otro corpus web de alta calidad. No se documentan fases de ajuste supervisado, RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto en inglés a partir de un prompt, en modo completación propio de un modelo base.
- Modelado de lenguaje y cálculo de perplejidad para experimentación académica.
- Capacidad limitada de razonamiento aritmético elemental, reflejada en un 33,10 % en ArithMark.
- Capacidad limitada de sentido común físico, con un 60,23 % en PIQA.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso.
- No dispone de modo de pensamiento explícito ni de etiquetas think.
- No dispone de capacidades de visión, audio ni multimodalidad.
- Multilingüismo no disponible: solo se declara inglés.

## Casos de uso

- Investigación sobre escalado y calidad de datos: picollama permite reproducir experimentos de preentrenamiento con presupuestos de cómputo bajos y comparar el efecto de distintas mezclas de corpus (FineWeb-Edu frente a Ultra-FineWeb-L3) sobre métricas como PIQA o HellaSwag.
- Docencia y formación en NLP: sirve para ilustrar el funcionamiento de un transformer denso, el pipeline de tokenización con TinyLlama y el cálculo de perplejidad sin necesidad de infraestructura costosa.
- Generación de texto de relleno y prototipado: útil para probar interfaces, pipelines de inferencia y herramientas de evaluación antes de sustituir el modelo por uno de mayor tamaño.
- Pruebas de integración de infraestructura: al ser tan pequeño, se puede desplegar en cualquier entorno para validar servidores de inferencia (vLLM, TGI, llama.cpp) y sistemas de monitorización sin consumir recursos relevantes.
- Experimentos de destilación y poda: actúa como estudiante o como referencia de baja capacidad para comparar técnicas de compresión aplicadas a modelos mayores.
- Análisis de sesgos y toxicidad en modelos pequeños: permite estudiar qué patrones del corpus web se filtran a un modelo de 35 millones de parámetros y cómo afectan a las generaciones.
- Benchmarking de hardware y cuantización: su reducido tamaño facilita medir latencia y throughput en CPU, GPU integrada y GPUs de consumo con distintas precisiones.

## Benchmarks y rendimiento

| Benchmark | picollama |
|---|---|
| PIQA | 60,23 % |
| ARC Easy | 37,21 % |
| BananaMind | 33,43 % |
| ArithMark | 33,10 % |
| HellaSwag | 28,38 % |
| ARC Challenge | 22,87 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de comparativas directas con otros modelos en la información disponible. Los valores de HellaSwag y ARC Challenge son próximos o inferiores al azar en tareas de cuatro opciones (25 %), lo que confirma el carácter experimental del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 140 MB para los pesos (35,2 M de parámetros × 4 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en fp16/bf16: aproximadamente 70 MB para los pesos.
- VRAM estimada en cuantización de 8 bits: aproximadamente 35 MB; en 4 bits, aproximadamente 18 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; cabe holgadamente en GTX 1050, RTX 3050, RTX 4090, A100 y H100.
- Cabe en GPU de consumo y también en CPU, e incluso en dispositivos embebidos con suficiente RAM.
- Opciones de despliegue: Transformers con safetensors; llama.cpp, Ollama o vLLM si se convierte a los formatos correspondientes, aunque no se publican pesos GGUF oficiales.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera una latencia de milisegundos por token en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| picollama | 35,2 M | no disponible | Apache 2.0 | Hugging Face | PIQA 60,23 %, HellaSwag 28,38 % |
| TinyLlama 1.1B | 1.100 M | 2.048 tokens | Apache 2.0 | Hugging Face | Muy superior en todos los benchmarks publicados |
| Pythia-70M | 70 M | 2.048 tokens | Apache 2.0 | Hugging Face | Superior en HellaSwag y ARC |
| SmolLM-135M | 135 M | 2.048 tokens | Apache 2.0 | Hugging Face | Superior en benchmarks de sentido común |

La comparación cuantitativa directa no está disponible porque no se han publicado evaluaciones cruzadas. La diferencia de tamaño con TinyLlama (31 veces más parámetros) hace esperable una brecha amplia en todas las tareas.

## Limitaciones y advertencias

- Modelo base sin alineación: no sigue instrucciones de forma fiable y puede generar continuaciones incoherentes o repetitivas.
- Riesgo elevado de alucinación y de afirmaciones factualmente incorrectas, acentuado por su baja capacidad.
- Rendimiento en HellaSwag (28,38 %) y ARC Challenge (22,87 %) cercano al azar, lo que indica ausencia de razonamiento de sentido común utilizable.
- Solo entrenado en inglés; no se garantiza un comportamiento aceptable en castellano ni en otros idiomas.
- Longitud de contexto no documentada; se desconoce el máximo de tokens soportado.
- Sesgos heredados de los corpus web (FineWeb-Edu, Ultra-FineWeb-L3) y de datos reescritos, sin filtrado ni mitigación documentados.
- No apto para uso en producción, atención al cliente ni decisiones automatizadas.
- La licencia Apache 2.0 permite uso comercial, pero el estado experimental y la falta de garantías desaconsejan cualquier despliegue real.
- El tamaño del repositorio (49,2 GB) incluye artefactos de entrenamiento; conviene revisar qué ficheros se descargan para no consumir espacio innecesario.
- No se publican pesos cuantizados oficiales ni instrucciones de conversión, lo que añade fricción al despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/appvoid/picollama
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset CEAMFA/rewrite: https://huggingface.co/datasets/CEAMFA/rewrite
- Dataset Ultra-FineWeb-L3: https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L3
- Tokenizador TinyLlama: https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
