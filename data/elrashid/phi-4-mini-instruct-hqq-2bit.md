# elrashid/Phi-4-mini-instruct-HQQ-2bit

## Resumen

Phi-4-mini-instruct-HQQ-2bit es una versión cuantizada a 2 bits del modelo microsoft/Phi-4-mini-instruct, publicada por el usuario elrashid mediante la herramienta HQQ (Half-Quadratic Quantization) en su versión 0.2.8.post1. El modelo base es un transformer denso de Microsoft orientado a instrucciones, razonamiento y código, y esta réplica conserva la licencia MIT del original. El repositorio ocupa 2,3 GB y contiene únicamente los pesos cuantizados guardados, no una model card ampliada ni documentación de evaluación.

La relevancia de esta ficha es doble: por un lado, documenta una cuantización agresiva (2 bits con group size 64) que reduce drásticamente el espacio de almacenamiento frente al modelo original; por otro, advierte de que se trata de una publicación de terceros sin métricas de calidad publicadas, por lo que su uso en producción exige validación propia. La información disponible sobre el proceso de cuantización es explícita en cuanto a herramienta y ajustes, pero no hay datos sobre degradación de rendimiento, idiomas soportados ni resultados de benchmarks.

No se dispone de datos verificados sobre parámetros totales, longitud de contexto o composición del entrenamiento del modelo base en la información proporcionada; se indican como no disponibles para no inventar cifras.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Phi-4-mini-instruct); cuantización HQQ |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 2 bits, HQQ, group size 64, aritmética en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | pesos cuantizados HQQ guardados (custom_code); no se indica GGUF ni safetensors estándar |
| Herramienta de cuantización | hqq 0.2.8.post1 |
| Versiones de entorno | torch 2.13.0, transformers 5.20.2 |
| Tamaño del repositorio | 2,3 GB |
| Modelo base | microsoft/Phi-4-mini-instruct |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de la familia Phi-4-mini de Microsoft, ajustado para instrucciones. Sobre esa base, esta publicación aplica cuantización HQQ (Half-Quadratic Quantization) con tamaño de grupo 64 y aritmética en bfloat16, generando pesos de 2 bits. Según la model card, el método cuantiza el modelo fuente en memoria en cada carga y los archivos publicados son una copia guardada de los pesos cuantizados; los mismos pesos pueden regenerarse a partir del modelo fuente con la misma herramienta y ajustes.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si el modelo base empleó RLHF, DPO u otras técnicas de alineación. Tampoco se documentan innovaciones técnicas adicionales más allá del propio esquema de cuantización HQQ.

## Capacidades

- Generación de texto y seguimiento de instrucciones, heredadas del modelo base Phi-4-mini-instruct.
- Razonamiento y resolución de problemas, presumiblemente conservados aunque degradados por la cuantización a 2 bits (sin métricas publicadas).
- Generación de código, sujeta a la misma incertidumbre sobre degradación.
- Matemáticas, sin datos de evaluación disponibles en esta publicación.
- Soporte de tool calling / function calling: no documentado en esta model card; depende de las capacidades del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado en esta publicación.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no documentadas en esta publicación.

## Casos de uso

- Despliegue en entornos con memoria muy limitada: al ocupar 2,3 GB, el modelo puede cargarse en dispositivos con poca VRAM o RAM, lo que permite prototipado rápido en hardware de gama baja, siempre que se acepte la posible pérdida de calidad por la cuantización a 2 bits.
- Evaluación comparativa de cuantizaciones: útil para investigadores que quieran medir la degradación de HQQ a 2 bits frente al modelo original en tareas de razonamiento o código, usando el mismo prompt y comparando salidas.
- Experimentación académica con modelos pequeños cuantizados: adecuado para estudios sobre eficiencia de memoria y latencia en transformers densos, dado que la receta de cuantización está documentada (hqq 0.2.8.post1, group size 64, bfloat16).
- Pruebas de integración con transformers 5.20.2: sirve para validar pipelines que requieran esa versión concreta y el código personalizado (custom_code) del formato HQQ.
- Generación de texto offline en estaciones de trabajo sin GPU dedicada: el tamaño reducido permite ejecución en CPU con suficiente RAM, aunque la latencia no está documentada.
- Reproducibilidad de cuantizaciones: al poder regenerar los pesos desde el modelo fuente con la misma herramienta y ajustes, es útil como referencia en pipelines de CI que verifiquen la reproducibilidad de HQQ.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el repositorio ocupa 2,3 GB, por lo que se puede inferir un requisito de almacenamiento en torno a esa cifra, pero la VRAM de ejecución depende del runtime y del overhead de custom_code.
- GPU recomendadas: no disponibles en la información proporcionada.
- ¿Cabe en GPU de consumo? Por tamaño de archivo (2,3 GB) es plausible en GPUs de consumo con 4-8 GB de VRAM, pero no hay confirmación del autor.
- Opciones de despliegue: requiere transformers 5.20.2 y la librería hqq 0.2.8.post1 según la model card; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| elrashid/Phi-4-mini-instruct-HQQ-2bit | no disponible | no disponible | MIT | Hugging Face | Cuantización HQQ a 2 bits, 2,3 GB, sin benchmarks |
| microsoft/Phi-4-mini-instruct | no disponible en esta ficha | no disponible en esta ficha | MIT | Hugging Face | Modelo base sin cuantizar; referencia de calidad |
| Otras cuantizaciones del mismo base (GGUF, AWQ, GPTQ) | no disponible | no disponible | MIT (heredada) | Hugging Face | No se dispone de datos concretos en la información proporcionada |

No se dispone de información suficiente para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- La cuantización a 2 bits con group size 64 puede degradar de forma notable la calidad de generación, el razonamiento y el código; no hay métricas publicadas que cuantifiquen esa pérdida.
- Publicación de terceros (elrashid), no oficial de Microsoft; no hay garantía de mantenimiento ni soporte.
- La model card no documenta idiomas soportados, sesgos conocidos ni riesgos de alucinación específicos de esta versión.
- Requiere versiones concretas de dependencias (hqq 0.2.8.post1, torch 2.13.0, transformers 5.20.2) y código personalizado (custom_code), lo que puede complicar el despliegue en entornos estándar.
- No se documenta compatibilidad con runtimes de inferencia habituales (vLLM, llama.cpp, Ollama, TGI).
- Licencia MIT heredada del modelo base, lo que en principio permite uso comercial, pero conviene verificar los términos del modelo fuente y de las dependencias (hqq, transformers) antes de producción.
- Al ser una copia guardada de pesos cuantizados, cualquier cambio en la herramienta o en el modelo fuente puede alterar la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/elrashid/Phi-4-mini-instruct-HQQ-2bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Herramienta HQQ: no se proporciona enlace en la información disponible.
