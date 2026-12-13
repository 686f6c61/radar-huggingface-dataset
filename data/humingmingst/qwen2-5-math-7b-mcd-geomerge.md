# humingmingst/Qwen2.5-Math-7B-MCD-GeoMerge

## Resumen

Qwen2.5-Math-7B-MCD-GeoMerge es un modelo de lenguaje especializado en razonamiento matematico obtenido mediante la fusion geometrica por capas de dos modelos derivados de Qwen2.5-Math-7B: un modelo entrenado con ajuste supervisado (PRIME-RL/Eurus-2-7B-SFT) y un modelo entrenado con aprendizaje por refuerzo (sail/Qwen2.5-Math-7B-Oat-Zero). Lo desarrolla Mingming Hu, de la School of Computer Science de la Universidad de Fudan, y se publica bajo licencia MIT.

El metodo empleado, denominado Manifold Crystallization Dynamics (MCD), calcula pesos de fusion por capa mediante una formula cerrada basada en la geometria de covarianza de las representaciones internas, sin busqueda de hiperparametros sobre los conjuntos de evaluacion. Los pesos resultantes pasan de una proporcion aproximada de 51% SFT / 49% RL en capas superficiales a 32% SFT / 68% RL en capas profundas.

El modelo tiene 7.615.616.512 parametros (7,6 mil millones) y una arquitectura transformer tipo Qwen2. Es relevante porque propone una alternativa sin entrenamiento adicional para combinar las fortalezas de un modelo SFT (mejor rendimiento en conocimiento general) y un modelo RL (mejor razonamiento matematico), con resultados que superan a metodos de fusion establecidos como TIES-Merging, DARE-TIES, SLERP y Linear.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, con 28 capas (se citan indices de capa de 0 a 27 en la descripcion del metodo). No se ha entrenado desde cero: es el resultado de una fusion de pesos (model merging) sobre la base comun Qwen/Qwen2.5-Math-7B. Los dos modelos fusionados son PRIME-RL/Eurus-2-7B-SFT, un modelo de ajuste supervisado, y sail/Qwen2.5-Math-7B-Oat-Zero, un modelo entrenado con aprendizaje por refuerzo.

La innovacion tecnica es el metodo MCD (Manifold Crystallization Dynamics). Sobre un conjunto de calibracion sin etiquetas de 256 prompts (128 de entrenamiento de GSM8K y 128 de validacion de MMLU, disjuntos de los benchmarks de test), se mide por capa el desplazamiento espectral normalizado y el angulo de rotacion del subespacio principal de 16 componentes respecto al modelo base. A partir de estas medidas, una formula cerrada derivada de los articulos MCD 1, 5 y 6 asigna pesos de fusion por capa, atenuando la rotacion excesiva del modelo SFT (que llega hasta 31,1 grados en capas profundas) y preservando el afilado de la lectura del modelo RL (que rota solo entre 0,9 y 10,1 grados). No se realiza ningun ajuste de hiperparametros sobre los conjuntos de test.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso, con formato de respuesta final en caja (`\boxed{}`).
- Resolucion de problemas de matematicas competitivas (MATH-500, AIME 2024) y de aritmetica escolar (GSM8K).
- Conocimiento general y respuesta a preguntas de cultura general (MMLU-Gen).
- Generacion conversacional mediante plantilla de chat (apply_chat_template).
- Soporte de decodificacion greedy determinista para evaluacion reproducible.
- Capacidad multilingue limitada: la model card solo declara ingles.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Evaluacion de metodos de fusion de modelos: sirve como referencia reproducible para comparar MCD frente a TIES-Merging, DARE-TIES, SLERP y Linear en tareas de matematicas y conocimiento general.
- Tutoria matematica automatizada: el modelo genera soluciones paso a paso con respuesta final en caja, adecuado para entornos educativos que requieren trazabilidad del razonamiento.
- Generacion de problemas y soluciones para conjuntos de datos de entrenamiento: puede producir pares problema-solucion de nivel escolar y competitivo para aumentar corpus de matematicas.
- Verificacion de respuestas en pipelines de evaluacion: con decodificacion greedy y formato de salida fijo, se integra en sistemas de correccion automatica con math-verify.
- Investigacion en geometria de representaciones: el modelo y el codigo de reproduccion permiten estudiar la rotacion de subespacios y el desplazamiento espectral por capa en modelos ajustados con SFT y RL.
- Prototipado de asistentes de razonamiento en ingles: para aplicaciones que priorizan exactitud matematica sobre conocimiento enciclopedico, ofrece un equilibrio medido entre ambos.
- Base para experimentos de cuantizacion y despliegue: al ser un modelo de 7,6 mil millones de parametros con pesos safetensors, se puede cuantizar y servir con vLLM o transformers para medir el impacto de la cuantizacion en tareas de razonamiento.

## Benchmarks y rendimiento

Resultados publicados por el autor con vLLM, decodificacion greedy (`temperature=0.0`, `max_tokens=1024`) y correccion simbolica con math-verify. Todos los modelos comparten base, tokenizer y plantilla de prompt.

| Modelo / metodo | MATH-500 (200) | AIME 2024 (30) | GSM8K (200) | MMLU-Gen (300) | Media matematicas | Media global |
|---|---|---|---|---|---|---|
| Base (Qwen2.5-Math-7B) | 51,00% | 16,67% | 58,00% | 53,33% | 41,89% | 44,75% |
| Pure-SFT (Eurus-2-7B-SFT) | 65,50% | 6,67% | 91,00% | 59,67% | 54,39% | 55,71% |
| Pure-RL (Oat-Zero-7B) | 72,50% | 26,67% | 90,50% | 52,67% | 63,22% | 60,59% |
| MCD-GeoMerge (este modelo) | 68,00% | 16,67% | 90,50% | 58,33% | 58,39% | 58,38% |
| TIES-Merging (NeurIPS'23) | 68,50% | 13,33% | 90,50% | 59,00% | 57,44% | 57,83% |
| Linear-50-50 | 72,00% | 6,67% | 90,00% | 58,33% | 56,22% | 56,75% |
| SLERP-50-50 | 67,50% | 10,00% | 90,50% | 58,33% | 56,00% | 56,58% |
| DARE-TIES (ICML'24) | 69,00% | 3,33% | 92,00% | 60,00% | 54,78% | 56,08% |

Segun el autor, MCD-GeoMerge obtiene la mejor media global (58,38%) y la mejor media en matematicas (58,39%) entre los metodos de fusion evaluados, ademas de recuperar 5,66 puntos de MMLU-General respecto al modelo Pure-RL. Queda por debajo del Pure-RL en MATH-500 (68,00% frente a 72,50%) y en AIME 2024 (16,67% frente a 26,67%).

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los 7,6 mil millones de parametros ocupan aproximadamente 15,2 GB de pesos, por lo que se necesitan en torno a 16-18 GB de VRAM contando cache de atencion y overhead.
- En cuantizacion de 8 bits, la huella estimada baja a unos 8-9 GB; en 4 bits, a unos 5-6 GB. Estas cifras son estimaciones a partir del tamano de los pesos, no datos publicados por el autor.
- GPU recomendadas: A100 (40 o 80 GB), H100, L40S o RTX A6000 para servicio en produccion. Para uso individual, una RTX 4090 (24 GB) permite inferencia en bfloat16.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bfloat16 y en GPUs de 8-12 GB con cuantizacion de 4 u 8 bits.
- Opciones de despliegue: transformers (segun la model card), vLLM (usado en la evaluacion del autor) y text-generation-inference (etiqueta `text-generation-inference` en el repositorio). No se documenta soporte explicito de llama.cpp u Ollama, aunque el formato safetensors permite convertirlo a GGUF.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | AIME 2024 | MMLU-Gen | Licencia |
|---|---|---|---|---|---|---|
| MCD-GeoMerge (este modelo) | 7,6 mil millones | no disponible | 68,00% | 16,67% | 58,33% | MIT |
| Qwen2.5-Math-7B (base) | 7,6 mil millones | no disponible | 51,00% | 16,67% | 53,33% | no disponible en la informacion |
| Eurus-2-7B-SFT | 7,6 mil millones | no disponible | 65,50% | 6,67% | 59,67% | no disponible en la informacion |
| Qwen2.5-Math-7B-Oat-Zero | 7,6 mil millones | no disponible | 72,50% | 26,67% | 52,67% | no disponible en la informacion |

La comparativa se limita a los modelos evaluados por el autor, todos derivados de la misma base. Frente a ellos, MCD-GeoMerge ofrece el mejor equilibrio global, mientras que el modelo Pure-RL mantiene la mejor precision en matematicas competitivas y el Pure-SFT la mejor en conocimiento general. No se dispone de datos de modelos de otros linajes (por ejemplo, Llama o Mistral) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; su rendimiento en castellano u otros idiomas no esta documentado.
- La evaluacion se limita a cuatro benchmarks (MATH-500, AIME 2024, GSM8K, MMLU-Gen) con tamanos de muestra pequenos, especialmente AIME 2024 con 30 problemas, lo que reduce la significacion estadistica.
- No se documenta la longitud de contexto soportada; conviene verificar la configuracion del modelo base antes de usarlo con prompts largos.
- Riesgo de alucinacion en razonamientos matematicos: aunque el formato de respuesta en caja facilita la verificacion, no se han publicado tasas de error ni estudios de calibracion.
- Los sesgos del modelo base y de los modelos fusionados se heredan y no se documentan analisis especificos.
- Aunque la licencia es MIT, los modelos de origen pueden tener condiciones adicionales que conviene revisar antes de un uso comercial.
- El modelo esta pensado para investigacion en fusion de modelos; su adopcion en produccion exigiria evaluaciones propias en el dominio objetivo.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento extendido, lo que limita su uso en pipelines agenticos.

## Enlaces

- Hugging Face: https://huggingface.co/humingmingst/Qwen2.5-Math-7B-MCD-GeoMerge
- Codigo, preprints y script de reproduccion: https://github.com/humingmingst/Manifold-Crystallization-Dynamics
- Articulo citado (Zenodo): https://doi.org/10.5281/zenodo.25140414
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Math-7B
- Modelo Pure-SFT: https://huggingface.co/PRIME-RL/Eurus-2-7B-SFT
- Modelo Pure-RL: https://huggingface.co/sail/Qwen2.5-Math-7B-Oat-Zero
