# modelcracker/Accord-211B-Base

## Resumen
Accord-211B-Base es una iniciativa de modelcracker que publica, bajo el identificador `Accord-211B-Base` (y enlazando con el experimento descrito como Zero-Dollar-V1-Base), un modelo de lenguaje base derivado de `zai-org/GLM-4.5-Air-Base`. Se trata de un modelo MoE (mixture of experts) de gran escala, con 211.080.244.768 parámetros totales según los metadatos del Hub, y un tamaño de repositorio de 643,1 GB en pesos safetensors de precisión BF16 repartidos en 124 shards. La model card indica que el resultado se obtuvo reordenando los expertos del GLM preentrenado de Z.ai sin entrenamiento adicional ("$0 on additional training").

El propósito de la publicación es tanto técnico como experimental: serve de demostración de que una reorganización de los expertos de un modelo preentrenado puede alterar de forma mensurable el rendimiento en benchmarks de código y evaluación general, y a la vez aporta una auditoría detallada de "procedencia" del modelo InfiX-V1-Base publicado por InfiX-ai, con análisis de tokenizer, cargador de pesos y dimensiones de atención.

La relevancia actual reside en dos frentes: por un lado, la disponibilidad de un modelo base MoE de 211B parámetros bajo licencia MIT con pesos completos en safetensors y compatibilidad con SGLang; por otro, el informe metodológico sobre cómo evaluar la originalidad y reproducibilidad de modelos publicados y cómo la formulación de los benchmarks puede desplazar los resultados decenas de puntos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (GLM4-MoE), transformer con atención completa y local; código personalizado (`custom_code`) |
| Parametros totales | 211.080.244.768 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos publicados están en BF16; no se listan GGUF ni otros formatos cuantizados) |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (124 shards BF16, 422,16 GB según la model card; tamaño total del repo 643,1 GB) |

## Arquitectura y entrenamiento
La model card describe una arquitectura MoE de tipo GLM4-MoE, con una capa de atención que combina atención completa y atención local (las capas locales emplean una ventana de 512 tokens según el análisis comparativo con Step-3.5) y capas dispersas con 288 expertos enrutados más un experto compartido. Las dimensiones internas de los expertos se corresponden con las de GLM-4.5-Air-Base de Z.ai: 4.096 y 1.408, lo que da 17.301.504 parámetros por experto según el informe incluido en la tarjeta. El cargador del modelo acompaña código personalizado compatible con SGLang.

El entrenamiento no incluye una fase de ajuste adicional documentada en la información proporcionada: el experimento consiste en el reordenamiento de los expertos de los pesos preentrenados de GLM-4.5-Air-Base, sin coste computacional de entrenamiento. No se detallan en la información disponible el número de tokens de preentrenamiento, la composición del dataset ni si se aplicaron RLHF, DPO u otras técnicas de alineación posteriores. La model card sí documenta un análisis exhaustivo de procedencia: coincidencia byte a byte del tokenizer con el de DeepSeek-V4, coincidencia de 18 líneas del cargador con StepFun Step-3.5, y correspondencia de dimensiones de atención con Xiaomi MiMo-V2.5-Base.

## Capacidades
- Generación de texto autorregresiva en inglés y chino.
- Modelo base (no instruct), por lo que no incorpora por defecto un modo conversacional alineado; la model card indica que las capacidades de chat y de tool calling dependen del stack de serving (SGLang) y de las rutinas de parser heredadas de DeepSeek-V4 según el análisis de procedencia.
- Soporte de tool calling y function calling a nivel de serving a través de la integración con SGLang, según las referencias del autor.
- Soporte de razonamiento de varios pasos y agentes a través de la integración con SGLang, con parsers de marcadores de razonamiento indicados en la model card; no se confirma si emplea etiquetas think.
- Capacidad de evaluación comparativa en código: en las pruebas locales del autor el modelo resolvió 37 problemas de programación más que InfiX-V1-Base.
- Capacidades multilingües limitadas a inglés y chino según los metadatos de idioma.
- No se documentan capacidades de visión, audio ni multimodalidad.

## Casos de uso
- Evaluación de modelos base en investigación: el modelo sirve como referencia para estudiar cómo el reordenamiento de expertos en un MoE preentrenado afecta al rendimiento sin entrenamiento adicional, permitiendo comparar variantes a coste cero de cómputo.
- Generación de código en pipelines experimentales: la model card reporta una mejora de 37 problemas de programación resueltos frente a InfiX-V1-Base en pruebas locales, lo que lo hace útil como generador de candidatos en tareas de síntesis de código evaluadas automáticamente (unit tests, CI).
- Benchmarking metodológico: el modelo se emplea en el estudio para demostrar cómo la presentación y el scoring de las respuestas desplazan hasta decenas de puntos los resultados, permitiendo reproducir y auditar evaluaciones de terceros.
- Auditoría de originalidad de modelos: sus pesos y código asociado sirven para validar la metodología de análisis de procedencia (tokenizer, cargador, dimensiones de atención) aplicada a modelos publicados.
- Despliegue con SGLang: al incluir código personalizado y soporte de SGLang, puede integrarse en entornos de serving de alto rendimiento para servir un MoE de 211B parámetros con enrutamiento disperso.
- Investigación sobre dinámica de expertos: al haberse generado mediante reordenamiento de expertos, es un objeto de estudio natural para analizar el impacto de la asignación y el enrutamiento de expertos en benchmarks de razonamiento y código.
- Comparativas reproducibles: la publicación incluye 23 benchmarks y una selección a posteriori de 12, lo que permite reproducir el protocolo con otras variantes del mismo modelo base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks completos en la información disponible. La model card únicamente reporta resultados agregados de sus pruebas locales sin tablas numéricas por benchmark:

| Comparación (pruebas locales del autor) | Resultado |
|---|---|
| Zero-Dollar-V1-Base frente a InfiX-V1-Base en problemas de código | +37 problemas resueltos |
| Zero-Dollar-V1-Base frente a InfiX-V1-Base en 12 benchmarks seleccionados a posteriori | -1,74 puntos |
| Zero-Dollar-V1-Base frente a InfiX-V1-Base en los 23 benchmarks completos | -5,79 puntos |
| Cambio de formato y scoring en 128 preguntas (InfiX) | pasó de 11 de desventaja a 29 de ventaja |

No se ofrecen resultados detallados de MMLU, HumanEval, GSM8K ni otros benchmarks individuales en la información proporcionada; no deben inferirse valores numéricos no publicados.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: no disponible en la model card. Como referencia de tamaño de pesos, el repositorio ocupa 643,1 GB y los shards BF16 suman 422,16 GB, por lo que la inferencia en BF16 requeriría un nodo multi-GPU de gran capacidad (múltiples H100 o A100 de 80 GB).
- GPU recomendadas: no se especifican modelos; por tamaño de pesos, el despliegue en BF16 es propio de clústeres con GPUs de 80 GB (H100, A100) o superiores. No cabe en GPUs de consumo individuales (RTX 4090 de 24 GB) sin cuantización, y no se documentan formatos cuantizados.
- Opciones de despliegue: SGLang (etiqueta `sglang` y código personalizado de carga incluido en el repo); no se confirma soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Accord-211B-Base (este) | 211,08 B | no disponible | MoE base derivado de GLM-4.5-Air | MIT | Hugging Face, 245 descargas |
| zai-org/GLM-4.5-Air-Base | no disponible en esta ficha (modelo base declarado) | no disponible | MoE GLM | no disponible | Hugging Face (modelo base) |
| InfiX-V1-Base | 209 B según la model card ("A 209B base model") | no disponible | Base, tokenizer idéntico a DeepSeek-V4 | no disponible en esta información | Hugging Face (InfiX-ai/InfiX-V1-base), sujeto al informe de procedencia |
| Xiaomi MiMo-V2.5-Base | no disponible | no disponible | Base, atención local de 192/128 dimensiones | no disponible | Hugging Face; comparado en el informe por coincidencia de dimensiones de atención |
| StepFun Step-3.5-Flash | no disponible | ventana local de 512 tokens en capas locales | MoE, 288 expertos enrutados + 1 compartido | no disponible | Hugging Face; comparado por coincidencia de código del cargador |

La comparativa se limita a los datos mencionados en la model card; no hay valores de rendimiento por benchmark que permitan una comparación cuantitativa adicional.

## Limitaciones y advertencias
- Es un modelo base, no ajustado para instrucciones ni conversación; el uso directo en chat requiere un stack de serving con parser específico (SGLang) y no hay garantía de comportamiento conversacional sin ajuste.
- Solo soporta inglés y chino según los metadatos; no hay declaración de rendimiento en castellano ni en otros idiomas.
- Licencia MIT: uso comercial permitido según la etiqueta, pero conviene verificar las obligaciones del modelo base GLM-4.5-Air-Base de Z.ai, ya que esta ficha no detalla su licencia original.
- La reorganización de expertos sin entrenamiento adicional puede alterar de forma no trivial el comportamiento: la model card reporta una caída de 5,79 puntos en los 23 benchmarks completos frente a InfiX, pese a mejorar en 37 problemas de código en pruebas locales; los resultados deben interpretarse con cautela.
- Riesgo de alucinación no evaluado de forma independiente en la información disponible; al ser un modelo base sin alineación documentada, la fiabilidad factual no está garantizada.
- El informe de la model card critica al proyecto InfiX por reutilización de código de terceros (DeepSeek, StepFun, Xiaomi) y errores de carga ("60 load errors"); esos hallazgos son del autor de este modelo y no han sido verificados de forma independiente en esta ficha.
- Los benchmarks reportados se midieron en "pruebas locales" y en una selección de 12 benchmarks elegida a posteriori, lo que introduce riesgo de sesgo de selección.
- Tamaño de pesos muy elevado (422,16 GB en BF16; 643,1 GB de repo): despliegue en producción exige hardware multi-GPU y no se publican cuantizaciones que reduzcan el requisito.
- No se documenta la longitud de contexto, lo que impide planificar aplicaciones de contexto largo.
- La model card contiene referencias a un modelo con nombre distinto (Zero-Dollar-V1-Base / InfiX-V1-Base); la identidad exacta de Accord-211B-Base respecto a esos artefactos debe confirmarse en el repositorio antes de usarlo en producción.

## Enlaces
- Hugging Face: https://huggingface.co/modelcracker/Accord-211B-Base
- Modelo base: https://huggingface.co/zai-org/GLM-4.5-Air-Base
- Sitio de investigación: https://modelcracker.github.io/Zero-Dollar-V1-Base/
- Informe PDF: https://modelcracker.github.io/Zero-Dollar-V1-Base/InfiX-V1-Base-Copied-Botched-Disguised.pdf
- Repositorio GitHub: https://github.com/modelcracker/Zero-Dollar-V1-Base
- README en chino: https://huggingface.co/modelcracker/Zero-Dollar-V1-Base/blob/main/README.zh-CN.md
- Código de SGLang citado (Step-3.5): https://github.com/sgl-project/sglang/blob/e96e96757018ce842d570781ec8312f8c470493b/python/sglang/srt/models/step3p5.py#L912-L929
- Tokenizer de InfiX: https://huggingface.co/InfiX-ai/InfiX-V1-base/blob/56ab5beef8262ce33f74102531ecabdea1ae3fb2/tokenizer.json
- Tokenizer de DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-Base/blob/8855555deef230a27a21a8d6f294b7b7497759b6/tokenizer.json
- Paper: arXiv:2611.41324
- Anuncio de InfiX citado en la tarjeta: https://infix.io/news/infix-v1-launch
