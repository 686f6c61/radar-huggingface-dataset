# davidheineman/nanogpt-ladder-v3-web-heavy-8m-30tpp-seed-1337

## Resumen

NanoGPT 8M — Web heavy — 30 tokens per parameter es un modelo de lenguaje de escala reducida (aproximadamente 8 millones de parametros) entrenado con la arquitectura NanoGPT sobre PyTorch. Lo publica el usuario davidheineman en Hugging Face dentro de una familia de experimentos etiquetada como "ladder", con semilla 1337, orientada a la ciencia de los datos de entrenamiento y del aprendizaje por refuerzo (science-of-rl-data). No es un modelo destinado a produccion, sino una pieza de investigacion reproducible para estudiar como afectan la composicion del corpus y el presupuesto de tokens al comportamiento de un transformer pequeno.

El nombre del checkpoint indica dos decisiones de diseno concretas: una mezcla de datos con mayor peso de contenido web ("web-heavy") y un presupuesto de entrenamiento de 30 tokens por parametro. Con 8 millones de parametros, esto equivale a unos 240 millones de tokens vistos durante el preentrenamiento, una cifra modesta que sitúa el modelo en la categoria de juguete experimental, util para ablaciones controladas y comparaciones entre semillas.

Su relevancia actual es metodologica: los checkpoints de esta clase permiten aislar el efecto de variables de datos (mezcla, repeticion, calidad) sin los costes de computo de modelos grandes. El repositorio incluye los pesos finales en formato nativo de NanoGPT/PyTorch (`model.pt`) y el codigo de arquitectura (`model.py`), pero no se ha publicado informacion sobre licencia, idiomas soportados ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT (implementacion NanoGPT) |
| Parametros totales | aproximadamente 8 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato nativo PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch nativo de NanoGPT); codigo en `model.py` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura NanoGPT, una implementacion minimalista y reproducible de un transformer decoder-only con atencion causal, pensada para entrenamiento desde cero sobre corpus pequenos. No se dispone de informacion sobre el numero de capas, dimensiones de embedding, numero de cabezas de atencion ni funcion de activacion concretos; el unico dato estructural confirmado es el total de aproximadamente 8 millones de parametros.

El entrenamiento se realizo sobre una mezcla de datos con mayor peso de contenido web ("web-heavy") y con un presupuesto de 30 tokens por parametro, lo que implica del orden de 240 millones de tokens procesados. La semilla 1337 forma parte del identificador del checkpoint, lo que sugiere que el autor entrena replicas con distintas semillas para medir varianza en los resultados, una practica habitual en estudios de ciencia de datos de entrenamiento. No hay informacion publicada sobre el dataset exacto, el uso de RLHF/DPO, la tokenizacion ni innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el tamano del modelo y por el corpus de preentrenamiento.
- Modelado de lenguaje a nivel de token para tareas de continuacion de secuencia y perplejidad.
- Uso como banco de pruebas reproducible en experimentos de ciencia de datos de entrenamiento (mezclas de corpus, presupuestos de tokens, semillas).
- No hay evidencia de soporte de tool calling, function calling ni razonamiento en multiples pasos.
- No hay evidencia de capacidades multilingues declaradas.
- No hay evidencia de modo de razonamiento extendido, vision ni audio.

## Casos de uso

- Ablaciones de mezcla de datos: comparar este checkpoint "web-heavy" con variantes de la misma familia y presupuesto para medir el impacto de la composicion del corpus en la perplejidad de validacion.
- Estudio de escalado de tokens por parametro: usar los 30 tokens por parametro como punto de una curva y contrastarlo con checkpoints entrenados a 10 o 100 tokens por parametro.
- Analisis de varianza entre semillas: al incluir la semilla 1337 en el nombre, el checkpoint sirve para estimar cuanto varia el rendimiento entre ejecuciones identicas salvo por la semilla.
- Docencia y prototipado de pipelines de entrenamiento: el codigo `model.py` y los pesos `model.pt` permiten reproducir el ciclo completo de entrenamiento e inferencia en una sola GPU de consumo.
- Pruebas de infraestructura de evaluacion: validar harness de benchmarks, tokenizadores y scripts de logging antes de escalar a modelos mayores.
- Referencia de linea base en investigacion de RL sobre datos: al estar etiquetado como science-of-rl-data, puede actuar como punto de partida antes de aplicar tecnicas de seleccion o curado de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa para los aproximadamente 8 millones de parametros (unos 32 MB en fp32 solo para los pesos); el consumo real dependera del contexto y del batch.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo cabe holgadamente en GTX 1650, RTX 3060, RTX 4090, A100 o H100. No requiere aceleradores de gama alta.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: al usar formato nativo PyTorch y codigo NanoGPT, el despliegue requiere cargar `model.pt` con `model.py`; no hay conversion publicada a GGUF, por lo que llama.cpp u Ollama requeririan una conversion manual. vLLM y TGI no ofrecen soporte directo para este formato.
- Latencia y throughput: no disponibles; por el tamano del modelo se espera un throughput muy alto en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NanoGPT 8M — Web heavy — 30 tpp (este) | aproximadamente 8 M | no disponible | no disponible | `model.pt` (PyTorch) | Hugging Face, 29 descargas |
| NanoGPT (implementacion original de Karpathy) | configurable (tipicamente 10 M-124 M) | configurable | MIT (codigo) | PyTorch | GitHub y Hugging Face |
| GPT-2 small | 124 M | 1024 tokens | MIT | safetensors, GGUF | Hugging Face, ampliamente distribuido |
| TinyStories (variantes de 1 M-33 M) | 1 M-33 M | 512-1024 tokens | variable segun checkpoint | PyTorch | Hugging Face |

La comparacion con GPT-2 small y con las variantes de TinyStories es solo orientativa: este checkpoint es entre 4 y 15 veces mas pequeno y no dispone de evaluacion publicada, por lo que no puede establecerse una comparacion de rendimiento rigurosa.

## Limitaciones y advertencias

- Modelo de investigacion de aproximadamente 8 millones de parametros: su calidad de generacion sera muy inferior a la de modelos de miles de millones de parametros y no es apto para uso en produccion.
- Sin licencia declarada: no puede asumirse permiso de uso comercial; es necesario contactar con el autor antes de cualquier explotacion.
- Sin idiomas declarados ni evaluacion multilingue: se desconoce el comportamiento fuera del dominio del corpus web-heavy de entrenamiento.
- Riesgo elevado de alucinacion y de generar texto incoherente, especialmente en contextos largos o prompts fuera de distribucion.
- Sesgos desconocidos: al entrenarse sobre datos web sin documentacion de filtrado, puede reproducir sesgos presentes en ese corpus.
- Longitud de contexto no documentada: no debe asumirse una ventana concreta sin inspeccionar `model.py`.
- Formato de pesos no estandar: la integracion con servidores de inferencia habituales requiere trabajo adicional de conversion.
- Sin resultados de benchmarks publicados: cualquier afirmacion sobre su rendimiento relativo carece de respaldo empirico.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/nanogpt-ladder-v3-web-heavy-8m-30tpp-seed-1337
- NanoGPT (implementacion original de Andrej Karpathy): https://github.com/karpathy/nanoGPT
- Perfil del autor en Hugging Face: https://huggingface.co/davidheineman
