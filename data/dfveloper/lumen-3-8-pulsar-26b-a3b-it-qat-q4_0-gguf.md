# DFveloper/Lumen-3.8-Pulsar-26B-A3B-it-qat-q4_0-gguf

## Resumen

Lumen 3.8 Pulsar 26B-A3B es un modelo de lenguaje multimodal (image-text-to-text) de arquitectura Mixture-of-Experts (MoE) dispersa y asimetrica, desarrollado por Aeonthic. Con unos 25.230 millones de parametros totales y un presupuesto de parametros activos que varia segun la fase de inferencia (aproximadamente 3.820 millones en prefill y 3.080 millones en decode), el modelo se posiciona en la clase de 26B con un coste computacional por token mucho menor que un modelo denso equivalente. Su ventana de contexto alcanza los 262.144 tokens con una ventana de atencion deslizante de 1.024 tokens.

El modelo parte de `google/gemma-4-26B-A4B` mediante fine-tuning y se distribuye como GGUF de referencia con cuantizacion principal Q4_0, entrenado con Quantization-Aware Training (QAT) y optimizado mediante Weight Space Programming Optimization (WSPO), una metodologia propia del autor que modifica pesos sin retropropagacion clasica. Incorpora seis niveles configurables de esfuerzo de razonamiento y afirma una reduccion de hasta el 45% en memoria de KV-cache frente a Gemma 4 cuando se usa el motor aikar-engine.

Es relevante ahora porque combina tres tendencias practicas: eficiencia MoE con parametros activos reducidos, cuantizacion nativa durante el entrenamiento (en lugar de post-entrenamiento) y compatibilidad bit-exacta declarada entre aikar-engine y llama.cpp bajo configuraciones validadas. Segun la model card, las ediciones compressed-tensors del modelo alcanzaron el puesto 2 (W8A16, 0.549) y el puesto 3 (W4A16, 0.545) en el leaderboard NIA K-AI a fecha de 28 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts dispersa asimetrica (transformer) |
| Parametros totales | 25.233.142.046 (~25,2B) |
| Parametros activos | ~3,82B en prefill; ~3,08B en decode |
| Longitud de contexto | 262.144 tokens (ventana deslizante de 1.024 tokens) |
| Tipos de cuantizacion | Q4_0 (principal), Q8_0 y precision mixta; QAT |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (segun badge de la model card; campo de licencia del repo no disponible) |
| Formato de pesos | GGUF (referencia); ediciones compressed-tensors W8A16 y W4A16 |
| Tamano del repo | 14,8 GB |
| Niveles de esfuerzo de razonamiento | 6 |
| Optimizacion | QAT + WSPO |
| Modelo base | google/gemma-4-26B-A4B (fine-tune) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE dispersa con un diseno asimetrico que diferencia el presupuesto de computo entre el procesamiento del prompt (prefill) y la generacion autorregresiva (decode). Durante decode, el modelo activa aproximadamente un 19,4% menos de parametros que en prefill, lo que reduce el coste por token generado sin penalizar de la misma forma la fase de prefill. La ventana de atencion deslizante de 1.024 tokens se combina con una capacidad de contexto total de 262.144 tokens, lo que sugiere un esquema de atencion hibrido o por capas para gestionar contextos largos con coste de memoria controlado.

El entrenamiento incorpora Quantization-Aware Training, de modo que los pesos se optimizan teniendo en cuenta la cuantizacion Q4_0 final en lugar de aplicarla a posteriori. Ademas, se aplica WSPO, una metodologia que analiza activaciones y comportamiento de salida para introducir modificaciones directas en el espacio de pesos sin retropropagacion convencional. La revision descrita en la model card preve actualizaciones de bajo rango de rango 32 sobre los tensores de down-projection del FFN (`ffn_down`), expresadas como W' = W + BA con rank(BA) <= 32, fusionadas directamente en los pesos y almacenadas en Q8_0 tras la fusion para preservar la fidelidad numerica. No se especifican en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que habilita entrada multimodal.
- Razonamiento configurable mediante seis niveles de esfuerzo, permitiendo ajustar el coste computacional a la dificultad de la tarea.
- Inferencia eficiente en decode gracias a la arquitectura asimetrica con menor presupuesto de parametros activos.
- Compatibilidad declarada bit-exacta entre aikar-engine y llama.cpp bajo configuraciones validadas, sin necesidad de checkpoints GGUF especificos por motor.
- Reduccion de memoria de KV-cache de hasta el 45% frente a Gemma 4 con aikar-engine.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; los niveles de esfuerzo de razonamiento son el unico indicio.
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno largas apoyandose en su contexto de 262.144 tokens, lo que permite incluir historial extenso, documentacion de producto y politicas internas en el mismo prompt sin truncar.
- Analisis de documentos extensos con imagenes: al ser image-text-to-text, puede procesar informes con graficos, capturas o diagramas junto con el texto asociado, util para auditoria documental o extraccion de datos.
- Generacion de codigo en pipelines de desarrollo: su bajo coste por token en decode (3,08B parametros activos) lo hace viable para autocompletado y generacion en entornos con presupuesto de computo limitado; la integracion con llama.cpp facilita el despliegue local.
- Despliegue en hardware de gama media: el checkpoint GGUF Q4_0 de 14,8 GB cabe en GPUs de consumo con 16-24 GB de VRAM, lo que permite prototipado y servicios internos sin infraestructura de datacenter.
- Razonamiento con coste adaptativo: los seis niveles de esfuerzo permiten usar el nivel minimo para tareas triviales (clasificacion, resumen corto) y el maximo para problemas complejos, optimizando latencia y coste en produccion.
- Procesamiento por lotes de contexto largo: tareas como resumen de contratos, analisis de logs extensos o revision de codigo de repositorios completos se benefician del contexto de 262.144 tokens y de la reduccion de KV-cache con aikar-engine.
- Investigacion en edicion de modelos: la publicacion del metodo WSPO y del paper asociado permite reproducir y estudiar tecnicas de modificacion de pesos sin retropropagacion sobre una base MoE real.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible son los del leaderboard NIA K-AI para las ediciones compressed-tensors:

| Edicion | Posicion NIA K-AI | Puntuacion |
|---|---|---|
| W8A16 compressed-tensors | #2 | 0,549 |
| W4A16 compressed-tensors | #3 | 0,545 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo GGUF ocupa 14,8 GB, por lo que la inferencia Q4_0 requiere aproximadamente 15-16 GB de VRAM para pesos, mas la KV-cache. Con contexto de 262.144 tokens la KV-cache puede ser significativa, aunque la ventana deslizante de 1.024 tokens y la reduccion declarada del 45% con aikar-engine mitigan el coste.
- GPU recomendadas: para contexto completo o lotes grandes, A100 40/80 GB o H100; para uso con contexto moderado, RTX 4090 (24 GB) o RTX 4080 (16 GB) son suficientes para los pesos Q4_0.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas de VRAM (RTX 4080, 4090, 4060 Ti 16 GB) para contexto corto o moderado.
- Opciones de despliegue: llama.cpp (soporte nativo GGUF), aikar-engine (motor propio del autor con compatibilidad bit-exacta declarada), y por extension cualquier runtime compatible con GGUF. Soporte de vLLM, TGI u Ollama: no disponible en la informacion proporcionada.
- Latencia y throughput estimados: no disponible. La model card indica que las mejoras reales dependen de hardware, ancho de banda de memoria, batching, comportamiento del routing y la implementacion del backend.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Lumen 3.8 Pulsar 26B-A3B | ~25,2B | ~3,82B (prefill) / ~3,08B (decode) | 262.144 | Apache 2.0 | GGUF, compressed-tensors |
| google/gemma-4-26B-A4B (base) | ~26B | ~4B (aproximado por designacion) | no disponible | no disponible | no disponible |
| AIKAR 3.2 Pro (referencia del autor) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con Gemma 4 26B-A4B es la mas directa, ya que Lumen 3.8 Pulsar es un fine-tune del mismo. La model card declara que el objetivo de desarrollo fue superar a AIKAR 3.2 Pro en capacidad global, pero no se aportan datos numericos de esa comparacion en la informacion disponible. No se dispone de resultados de benchmarks estandar que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Los resultados de benchmarks publicados se limitan al leaderboard NIA K-AI; no hay evaluaciones independientes de MMLU, HumanEval, GSM8K u otros estandares, lo que dificulta validar las afirmaciones de capacidad.
- El metodo WSPO se describe como una revision planificada (rank-32 sobre `ffn_down`); la model card indica que la implementacion anterior tenia capacidad representacional limitada, por lo que la eficacia de la version actual no esta validada de forma independiente.
- La designacion A3B es aproximada y los recuentos de parametros pueden variar segun como cada libreria cuente embeddings, componentes de routing y parametros auxiliares.
- La compatibilidad bit-exacta entre aikar-engine y llama.cpp solo esta garantizada bajo configuraciones validadas; no se especifican cuales son esas configuraciones.
- La edicion W4A16 compressed-tensors es una conversion con perdida que no preserva la asignacion de precision mixta en los tensores FFN, por lo que su fidelidad respecto a la referencia GGUF es menor.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingue, especialmente en castellano.
- Sesgos conocidos: no disponible. Al derivar de Gemma 4, es previsible heredar los sesgos del modelo base, pero no se documentan.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Licencia: el badge indica Apache 2.0, pero el campo de licencia del repositorio aparece como no disponible; conviene verificar los terminos exactos antes de uso comercial, especialmente por la relacion con el modelo base Gemma 4.
- El contexto de 262.144 tokens combinado con una ventana deslizante de 1.024 tokens puede implicar degradacion en la recuperacion de informacion en posiciones muy alejadas; no se aportan datos de pruebas de aguja en pajar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DFveloper/Lumen-3.8-Pulsar-26B-A3B-it-qat-q4_0-gguf
- Paper WSP (arXiv:2611.09382): https://arxiv.org/abs/2611.09382
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
