# llaa33219/CWEM-KAN-LM-10.8M-en-base

## Resumen

CWEM-KAN-LM-10.8M-en-base es un modelo de lenguaje de pequeno tamano (10.767.104 parametros) desarrollado por el usuario independiente llaa33219, que opera a nivel de byte sobre texto en ingles. Forma parte de una serie de 30 modelos (5 tamanos x 3 recetas x 2 idiomas) construidos sobre una columna vertebral denominada V7 CWEM-KAN, una variante de Kolmogorov-Arnold Network que evalua funciones univariantes expandidas en una base de wavelets de Chebyshev. El modelo resuelve el problema de la generacion de texto sin tokenizador: predice directamente el siguiente byte UTF-8 sobre un vocabulario de 256 valores.

La relevancia de este modelo es fundamentalmente experimental y de investigacion: explora si una arquitectura KAN con base wavelet puede sustituir a las capas feed-forward convencionales en un transformer causal de muy baja escala. No esta pensado para produccion ni para tareas de razonamiento complejo, sino como banco de pruebas reproducible de una familia de arquitecturas alternativas. Su contexto es de solo 256 bytes y su perplexity de validacion a nivel de byte es 8,186 sobre FineWeb.

El modelo se distribuye con licencia Apache 2.0 en formato safetensors, con pesos en fp32 de extremo a extremo, y no incluye ajuste conversacional (es una variante "base" preentrenada). El repositorio ocupa menos de 0,1 GB y acumula 27 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con backbone V7 CWEM-KAN (Kolmogorov-Arnold Network con base de wavelets de Chebyshev), 2 mezcladores FIR causales depthwise y cabeza de salida atada |
| Parametros totales | 10.767.104 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 bytes |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32) |
| Vocabulario | 256 bytes UTF-8 (sin tokenizador, sin BPE) |
| d_model | 512 |
| hidden_dim | 1024 |
| Grado polinomico (degree) | 3 (ordenes locales T_0..T_3) |
| Niveles de soporte (levels) | 2 (N = 4 soportes) |
| EOS | byte 0 (NUL), byte ordinario del vocabulario |

## Arquitectura y entrenamiento

La arquitectura es un modelo de lenguaje causal a nivel de byte. La entrada es la codificacion UTF-8 del texto y la salida es una distribucion sobre los 256 valores de byte posibles; los limites de documento se marcan con el byte 0 (NUL), que no aparece en el corpus web y por tanto actua como frontera inequivoca. El modelo consta de una embedding de token mas una embedding posicional aprendida, dos mezcladores FIR causales depthwise (cada uno dentro de LayerNorm con conexion residual), una LayerNorm final y el backbone V7 dentro de una conexion residual, con cabeza de salida atada a la embedding de token.

El backbone V7 es una KAN de matriz de evaluacion: cada arista aprende una funcion univariante expandida en una base wavelet compacta y la capa se evalua como un producto matricial `Y = Psi @ W`. Los soportes compactos particionan el dominio mapeado `[-1, 1]`, la recurrencia de Chebyshev calcula los terminos `T_m(z)` de forma estable, y un warp de rejilla aprendido (N-1 logits por caracteristica de entrada) permite al modelo aprender donde mirar la base, no solo los coeficientes. La continuidad c0 es exacta en las fronteras de soporte y todo el calculo es fp32 (TF32 desactivado), con grafos CUDA estaticos multi-paso y AdamW fusionado capturable.

El entrenamiento se realizo desde cero (inicializacion aleatoria) sobre el subconjunto `sample-10BT` de HuggingFaceFW/fineweb en ingles: 205.520.896 bytes de entrenamiento y 4.194.304 bytes de validacion (200 MB en streaming, 67.592 documentos). Se ejecutaron 140.480 pasos, con 575.406.080 bytes vistos (aproximadamente 549 MiB, 2,8 epocas del subconjunto de 200 MB), en un tiempo total de 15.468,3 segundos (unas 4 horas y 18 minutos) y 0,03 ms por paso en mediana con replay de grafo CUDA estatico. Los pesos liberados corresponden al mejor checkpoint de validacion de la ejecucion extendida (presupuesto de 4x bytes). No se documenta RLHF ni DPO; la plantilla de chat usa etiquetas de rol planas (`User:`, `Assistant:`, `System:`) sin tokens especiales tipo ChatML.

## Capacidades

- Generacion de texto en ingles a nivel de byte, sin tokenizador ni reglas de merge.
- Modelado de lenguaje puro: prediccion del siguiente byte UTF-8 sobre un vocabulario de 256 valores.
- Capacidad de aprender fronteras de documento mediante el byte NUL como EOS.
- Soporte de plantilla de chat con etiquetas de rol planas (el modelo base no esta ajustado para conversacion; las variantes chat de la serie si).
- Capacidades multilingues: limitadas al ingles en esta variante (existe una variante coreana en la serie).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- No se documenta capacidad de codigo ni de matematicas mas alla de lo que pueda emerger del corpus web de FineWeb.

## Casos de uso

- Investigacion de arquitecturas KAN: el modelo sirve como banco de pruebas reproducible para estudiar si las capas KAN con base wavelet de Chebyshev pueden sustituir a las feed-forward convencionales en transformers de muy baja escala, comparando curvas de perplexity frente a los otros tamanos de la serie.
- Estudio de modelos a nivel de byte: permite analizar el comportamiento de modelos sin tokenizador en corpus web, incluyendo el aprendizaje de fronteras de documento mediante el byte NUL y la robustez ante texto con codificaciones raras.
- Experimentos de escalado controlado: la serie de 5 tamanos (1k, 9,98k, 100k, 1,11M, 10,8M) con el mismo harness y recetas permite trazar leyes de escalado internas para esta arquitectura concreta.
- Docencia y divulgacion: por su tamano reducido (10,8M de parametros) y su contexto de 256 bytes, es adecuado para explicar el funcionamiento interno de una KAN y de un modelo de lenguaje a nivel de byte en entornos educativos.
- Pruebas de infraestructura de entrenamiento: los grafos CUDA estaticos y el AdamW fusionado capturable documentados permiten usar el modelo como caso de prueba para pipelines de entrenamiento de bajo coste (0,03 ms por paso en mediana).
- Generacion de texto muy corta en ingles para tareas de completado de fragmentos de hasta 256 bytes, siempre con expectativas de calidad limitadas por la escala del modelo.
- Reproduccion de resultados: los pesos, la receta y el manifiesto de la serie permiten reproducir la perplexity de validacion declarada (8,186) sobre el flujo de validacion de FineWeb.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son la perplexity de validacion a nivel de byte sobre FineWeb. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

| Metrica | Dataset | Valor | Verificado |
|---|---|---|---|
| Perplexity de validacion a nivel de byte | HuggingFaceFW/fineweb | 8,186 | No (declarado por el autor) |

Nota del autor: la perplexity a nivel de byte no es comparable con la perplexity a nivel de token, ya que aqui un "token" es un solo byte. Ademas, las tres recetas de la serie se validan sobre datos distintos, por lo que las columnas no son directamente comparables entre recetas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (10,8M de parametros, aproximadamente 43 MB de pesos mas activaciones y cache de contexto de 256 bytes); en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte CUDA, incluidas GTX 1060, RTX 2060, RTX 3060, RTX 4090, A100 o H100; tambien es viable en CPU.
- Cabe en GPU consumer: si, con enorme margen; incluso en GPUs integradas o en CPU.
- Opciones de despliegue: al publicarse solo en safetensors fp32, requiere un runtime que cargue pesos safetensors (PyTorch, Transformers con implementacion propia del backbone, o el codigo del repositorio GitHub del autor). No se documentan conversiones a GGUF, llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponibles para inferencia; el autor solo reporta 0,03 ms por paso (mediana) durante el entrenamiento con replay de grafo CUDA estatico, dato no trasladable directamente a inferencia.

## Comparativa con modelos similares

No hay modelos directamente comparables en la informacion proporcionada, ya que las alternativas habituales de texto a nivel de byte o de muy baja escala (por ejemplo, variantes byte-level de ByT5 o modelos TinyStories) no se documentan en la busqueda. Se ofrece como referencia la comparacion interna dentro de la propia serie CWEM-KAN-LM.

| Modelo | Parametros | Contexto | Perplexity byte (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CWEM-KAN-LM-10.8M-en-base | 10.767.104 | 256 | 8,19 | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-1.11M-en-base | 1.112.096 | 256 | 4,95 | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-100k-en-base | 100.048 | 256 | 5,64 | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-9.98k-en-base | 9.984 | 128 | 8,74 | Apache 2.0 | Hugging Face |

Nota: la perplexity mas baja de la serie en la receta base en ingles corresponde al modelo de 1,11M (4,95), no al de 10,8M (8,19), segun el manifiesto del autor; esta inversion debe interpretarse con cautela porque los datos de validacion y las ejecuciones no son homogeneos entre tamanos.

## Limitaciones y advertencias

- Escala muy reducida: con 10,8M de parametros y contexto de 256 bytes, la calidad de generacion es limitada y no es adecuada para tareas de produccion reales.
- Solo ingles: la variante cubre unicamente texto en ingles; existe una variante coreana separada en la serie.
- Contexto muy corto: 256 bytes equivalen a unas pocas decenas de palabras, lo que impide conversaciones multi-turno largas o documentos extensos.
- Modelo base sin ajuste conversacional: no esta alineado para dialogo; las respuestas pueden ser incoherentes o divagantes.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de baja escala y sin alineacion; no se documentan evaluaciones de factualidad.
- Sesgos conocidos: no documentados por el autor; al entrenarse sobre FineWeb (corpus web en ingles) puede heredar sesgos de ese corpus.
- Perplexity no verificada: el valor 8,186 esta declarado por el autor y marcado como no verificado en el model-index.
- Comparaciones entre recetas no validas: las columnas de la tabla de la serie se validan sobre datos distintos, por lo que no deben compararse directamente.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no esta pensado para ello por sus limitaciones tecnicas.
- Sin soporte documentado de cuantizacion ni de runtimes de inferencia populares (GGUF, vLLM, TGI, Ollama), lo que complica el despliegue sin usar el codigo del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llaa33219/CWEM-KAN-LM-10.8M-en-base
- Repositorio de codigo: https://github.com/llaa33219/cwem-kan
- Logo del proyecto: https://raw.githubusercontent.com/llaa33219/cwem-kan/main/logo.svg
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb
