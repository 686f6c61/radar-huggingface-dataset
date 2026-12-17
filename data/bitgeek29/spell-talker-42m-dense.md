# BitGeek29/spell-talker-42m-dense

## Resumen

spell-talker-42m-dense es un modelo de lenguaje causal (decoder-only) de 41,8 millones de parámetros desarrollado por BitGeek29, construido desde cero en PyTorch como línea base densa para el benchmark de razonamiento y comprensión de tareas «spell-talker». Emplea una arquitectura Transformer densa con SwiGLU, RMSNorm y embeddings absolutos aprendidos, con una ventana de contexto de 512 tokens y un vocabulario de 32.000 tokens.

El modelo está entrenado exclusivamente con el dataset TinyStories (inglés), por lo que su dominio lingüístico se limita a texto narrativo sencillo en inglés. Su relevancia es experimental: sirve como referencia reproducible para comparar arquitecturas y estrategias de razonamiento dentro del proyecto spell-talker, no como modelo de propósito general. Se publica bajo licencia Apache 2.0 y el repositorio ocupa 0,3 GB.

Al tratarse de un modelo de 42M parámetros, cabe en cualquier GPU de consumo e incluso en CPU, lo que facilita su uso en experimentación educativa y en validación de pipelines de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (CustomGPT) |
| Parametros totales | 41.821.696 (~41,8M, embeddings con pesos compartidos) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens (block_size) |
| Tipos de cuantizacion | No disponible (pesos en PyTorch; cuantizacion no documentada) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (libreria pytorch; no se indica safetensors ni GGUF) |

Detalles adicionales de arquitectura: 8 capas, 8 cabezas de atencion (head_dim = 64, atencion causal con SDPA), dimension oculta de 512, feedforward SwiGLU con expansion 4x sin sesgo, RMSNorm con eps = 1e-6, embeddings posicionales absolutos aprendidos y vocabulario de 32.000 tokens.

## Arquitectura y entrenamiento

El modelo es un Transformer causal denso implementado desde cero en PyTorch bajo el nombre CustomGPT. Usa atencion causal con scaled dot-product attention (SDPA), normalizacion RMSNorm y capas feedforward SwiGLU sin terminos de sesgo. Los embeddings de entrada y salida comparten pesos (weight tying), lo que reduce el recuento total a 41,8M parametros. La codificacion posicional es absoluta y aprendida, con una longitud maxima de bloque de 512 tokens.

El entrenamiento se realizo sobre el dataset roneneldan/TinyStories, en ingles. La model card no documenta el numero de tokens vistos, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF, DPO o instruccion. Las metricas declaradas son perplexity y loss, sin valores publicados en la informacion disponible. No se mencionan innovaciones tecnicas destacadas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva en ingles, orientada a narrativa sencilla por el dominio de TinyStories.
- Razonamiento y comprension de tareas como linea base del benchmark spell-talker (etiqueta «reasoning» declarada por el autor).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles; no hay evidencia de otros idiomas.
- No se documentan modos especiales como thinking mode, vision o audio.

## Casos de uso

- Linea base de investigacion en razonamiento: el modelo se usa como referencia densa contra la que comparar variantes del benchmark spell-talker, midiendo perplexity y loss en tareas controladas.
- Experimentacion educativa en arquitecturas Transformer: permite estudiar desde cero el efecto de SwiGLU, RMSNorm y weight tying en un modelo de 42M entrenado en PyTorch.
- Generacion de cuentos cortos en ingles: el dominio TinyStories produce narrativas simples y coherentes dentro de los 512 tokens de contexto.
- Pruebas de pipelines de inferencia en CPU o GPU de consumo: su tamano permite validar integraciones de PyTorch, conversiones a otros formatos y scripts de generacion antes de escalar a modelos mayores.
- Evaluacion de tecnicas de cuantizacion: al ser pequeno, sirve para medir degradacion de perplexity al cuantizar pesos en entornos de laboratorio.
- Prototipado de decodificacion y muestreo: adecuado para comparar estrategias de sampling (greedy, top-k, top-p) con coste computacional minimo.
- Docencia y demostraciones de entrenamiento desde cero: el codigo de entrenamiento y arquitectura esta publicado en GitHub, lo que facilita reproducir el pipeline completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara las metricas perplexity y loss, pero no incluye valores numericos ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (41,8M parametros en float32 ocupan aproximadamente 167 MB, mas activaciones y cache KV para 512 tokens).
- GPU recomendadas: cualquier GPU moderna; cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, y tambien en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con al menos 1 GB de VRAM.
- Opciones de despliegue: PyTorch nativo (libreria declarada). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al no publicarse pesos en GGUF ni safetensors, seria necesario convertirlos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| spell-talker-42m-dense | 41,8M | 512 | Ingles | Apache 2.0 | Linea base densa del benchmark spell-talker; entrenado en TinyStories |
| Modelos TinyStories de ~30-40M | ~30-40M | Variable (no disponible) | Ingles | Variable | Familia de modelos pequenos entrenados en TinyStories; comparacion directa por dominio |
| GPT-2 small | 124M | 1024 | Ingles | MIT | Mayor tamano y contexto; referencia habitual para modelos pequenos en ingles |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Entrenado solo en TinyStories: el vocabulario y la estructura narrativa estan sesgados hacia cuentos infantiles en ingles; el rendimiento fuera de ese dominio sera pobre.
- Ventana de contexto muy corta (512 tokens), insuficiente para conversaciones largas o documentos.
- Riesgo alto de alucinacion y de incoherencia fuera del dominio de entrenamiento.
- Solo ingles; no hay soporte multilingue documentado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no esta disenado para produccion y carece de evaluaciones de seguridad o sesgo.
- No se documentan tecnicas de alineacion (RLHF, DPO) ni filtrado de datos, por lo que puede reproducir patrones del dataset TinyStories sin control de calidad.
- No se publican pesos en formatos estandar de despliegue (GGUF, safetensors); la integracion requiere cargar el checkpoint de PyTorch con el codigo del repositorio.
- Metricas de entrenamiento (perplexity, loss) declaradas pero sin valores, lo que impide verificar su calidad objetiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BitGeek29/spell-talker-42m-dense
- Codigo de entrenamiento y arquitectura: https://github.com/BitGeek29/spell-talker/tree/main/spell-talker-42m-dense-model
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
