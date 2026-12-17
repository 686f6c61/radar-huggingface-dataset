# jcking0827/m01-tinystories

## Resumen

m01-tinystories es un modelo de lenguaje de tipo GPT-2 entrenado desde cero con nanoGPT sobre el conjunto de datos TinyStories. Lo desarrolla el usuario jcking0827 como proyecto de aprendizaje, el primero de una serie de modelos pequenos construidos de extremo a extremo (preparacion de datos, entrenamiento, evaluacion y publicacion) sin coste asociado. Con 29,94 millones de parametros, 6 capas, 6 cabezas de atencion y una dimension de embedding de 384, su objetivo no es competir con modelos generalistas, sino demostrar que un modelo pequeno puede generar historias infantiles coherentes cuando se entrena sobre un corpus sintetico muy acotado.

El modelo emplea una arquitectura transformer de decodificacion estilo GPT-2 con una longitud de contexto de 256 tokens y un vocabulario BPE de GPT-2 de 50.257 tokens (ampliado a 50.304). Se entreno durante 5.000 iteraciones (aproximadamente 164 millones de tokens vistos, unas 0,35 epocas del dataset) en una unica GPU NVIDIA T4 de Kaggle en unos 50 minutos, alcanzando una perdida de validacion de 1,6272. Su relevancia radica en que es un ejemplo reproducible y de bajo coste de entrenamiento desde cero, util para quienes quieren entender el ciclo completo de construccion de un LLM sin infraestructura dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo GPT-2 (nanoGPT `model.py`) |
| Parametros totales | 29,94 M (excluyendo embeddings posicionales) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en fp32 y fp16; no se publican versiones cuantizadas) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (`ckpt.pt` en fp32 con estado del optimizador; `model_fp16.pt` en fp16 solo pesos) |

## Arquitectura y entrenamiento

El modelo sigue la implementacion de nanoGPT: un transformer de decodificacion con 6 capas, 6 cabezas de atencion y dimension de embedding de 384, sin dropout (0,0) y con sesgo segun la configuracion por defecto de nanoGPT. El vocabulario es el BPE de GPT-2 (50.257 tokens, rellenado a 50.304). No incorpora innovaciones como decodificacion especulativa, atencion lineal ni mezclas de expertos; es una arquitectura densa clasica de GPT-2.

El entrenamiento se realizo sobre TinyStories (Eldan y Li, 2023), un corpus de aproximadamente 2,1 millones de historias sinteticas cortas, con 474 millones de tokens de entrenamiento y 4,8 millones de validacion tras la tokenizacion con GPT-2, con un token de fin de texto tras cada historia. Se uso el optimizador AdamW con tasa de aprendizaje 1e-3, 200 iteraciones de calentamiento y decaimiento coseno hasta 1e-4 en 5.000 iteraciones. El lote efectivo fue de 32 secuencias x 256 tokens x 4 pasos de acumulacion de gradiente (32.768 tokens por iteracion). Se entreno en precision float16 con escalado de gradiente (la T4 no tiene bfloat16 rapido) y con `torch.compile` desactivado. La perdida de entrenamiento final fue 1,5958 y la mejor perdida de validacion 1,6272; una ejecucion identica anterior alcanzo 1,6252, lo que indica una reproducibilidad de aproximadamente 0,002. La configuracion exacta esta en `config/train_tinystories.py`.

## Capacidades

- Generacion de texto en ingles: produce historias infantiles cortas y simples a partir de un prompt, con un estilo coherente con el corpus TinyStories.
- Razonamiento basico y coherencia narrativa limitada: mantiene personajes y tramas sencillas durante ventanas cortas, aunque pierde el hilo con frecuencia.
- No dispone de ajuste por instrucciones (instruction tuning) ni de ajuste de seguridad.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles; no se documenta soporte para otros idiomas.
- No tiene modo de pensamiento, vision ni audio.
- El contexto maximo es de 256 tokens, lo que restringe la generacion a fragmentos muy cortos.

## Casos de uso

- Generacion de cuentos infantiles sinteticos: el modelo puede producir historias cortas y simples a partir de un prompt como "Once upon a time", adecuadas para prototipos de contenido educativo o demostraciones de generacion de texto.
- Docencia y aprendizaje sobre LLM: sirve como ejemplo reproducible de entrenamiento desde cero en una GPU T4 en menos de una hora, ideal para cursos o talleres sobre el ciclo completo de construccion de un modelo.
- Experimentacion con nanoGPT: al incluir el checkpoint completo con estado del optimizador (`ckpt.pt`), permite reanudar el entrenamiento y estudiar el efecto de hiperparametros en un modelo pequeno.
- Pruebas de pipelines de inferencia en CPU: con solo 60 MB en fp16 y ejecucion correcta en CPU de portatil, es util para validar integraciones de tokenizacion, muestreo y carga de pesos sin depender de GPU.
- Baseline para investigacion sobre datos sinteticos: permite comparar el rendimiento de arquitecturas o recetas de entrenamiento sobre TinyStories frente a un punto de referencia conocido (perdida de validacion 1,6272).
- Generacion de texto de bajo coste en entornos embebidos: su tamano reducido lo hace viable en dispositivos con recursos muy limitados para tareas de generacion de texto simple en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son las perdidas de entrenamiento y validacion:

| Metrica | Valor |
|---|---|
| Perdida de entrenamiento final | 1,5958 |
| Mejor perdida de validacion | 1,6272 (split de validacion de TinyStories, tokens GPT-2) |
| Perdida de validacion en paso 4.000 | 1,6332 |
| Perdida de validacion en paso 4.500 | 1,6222 |
| Perdida de validacion en paso 5.000 | 1,6272 |
| Reproducibilidad | aproximadamente 0,002 (ejecucion previa: 1,6252) |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 (pesos de unos 60 MB) y aproximadamente 120 MB en fp32 (pesos de unos 120 MB), mas el coste del contexto de 256 tokens.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento se realizo en una NVIDIA T4. No requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer (RTX 3060, RTX 4090, etc.), y tambien en CPU de portatil, como indica el autor.
- Opciones de despliegue: inferencia mediante nanoGPT (`sample.py`), carga directa con PyTorch (`model_fp16.pt`), y tokenizacion con tiktoken. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El unico dato de tiempo es el entrenamiento (aproximadamente 0,61 s por iteracion en una T4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| m01-tinystories | 29,94 M | 256 tokens | Perdida de validacion 1,6272 en TinyStories | MIT | Hugging Face (0 descargas, 0 likes) |
| GPT-2 small | 124 M | 1.024 tokens | No comparable directamente (entrenado en WebText) | MIT | Ampliamente disponible |
| TinyStories-1M / 33M (Eldan y Li) | 1 M / 33 M | 256 tokens (tipico) | Perdidas publicadas en el paper original | MIT (dataset CDLA-Sharing-1.0) | Hugging Face |

No se dispone de datos comparativos de benchmarks en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas. La comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Solo conoce el mundo acotado de TinyStories: vocabulario simple e historias infantiles cortas. No es un asistente general.
- No tiene ajuste por instrucciones ni ajuste de seguridad.
- Con 30 M de parametros, pierde el hilo de la historia, se repite o cambia las emociones de los personajes sin motivo con frecuencia.
- La ventana de contexto es de solo 256 tokens.
- TinyStories fue generado por GPT-3.5 y GPT-4, por lo que las salidas reflejan ese estilo sintetico y los sesgos que pueda contener.
- La licencia MIT cubre los pesos y el codigo del repositorio; el conjunto de datos TinyStories se publica bajo CDLA-Sharing-1.0, con condiciones propias que deben revisarse para uso comercial.
- Uso comercial: la licencia MIT permite uso comercial del modelo, pero la procedencia de los datos sinteticos y sus condiciones deben verificarse.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/jcking0827/m01-tinystories
- Repositorio nanoGPT: https://github.com/karpathy/nanoGPT
- Paper TinyStories: https://arxiv.org/abs/2305.07759
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
