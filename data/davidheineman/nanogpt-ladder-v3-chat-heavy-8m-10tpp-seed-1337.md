# davidheineman/nanogpt-ladder-v3-chat-heavy-8m-10tpp-seed-1337

## Resumen

NanoGPT 8M — Chat heavy — 10 tokens per parameter es un modelo de lenguaje de escala reducida (8 millones de parametros) construido sobre la implementacion NanoGPT de Andrej Karpathy. Lo publica el usuario davidheineman dentro de un conjunto de experimentos etiquetados como "science-of-rl-data", una linea de trabajo orientada a estudiar como la composicion de los datos de entrenamiento y las tecnicas de aprendizaje por refuerzo afectan al comportamiento de modelos pequenos. El modelo se ha preentrenado sobre una mezcla de datos con sesgo hacia conversacion ("chat-heavy") durante 10 tokens por parametro, es decir, unos 80 millones de tokens de entrenamiento.

El interes de esta publicacion no reside en su rendimiento como asistente, sino en su valor como pieza de investigacion reproducible: forma parte de una familia de modelos "ladder" con distintas mezclas de datos y semillas (el identificador incluye la semilla 1337), pensada para comparar configuraciones de entrenamiento manteniendo el resto de variables constante. Es, por tanto, un modelo de laboratorio util para estudiar dinamicas de entrenamiento, no para despliegues en produccion.

La informacion publicada es muy escasa: la model card se limita a indicar el tamano, la mezcla de datos, la relacion tokens/parametro y que los pesos finales estan en `model.pt` con el codigo de arquitectura en `model.py`. No hay datos sobre arquitectura exacta, contexto, licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo NanoGPT (detalles no disponibles) |
| Parametros totales | 8 millones (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato nativo PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch nativo, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card indica que se trata de un NanoGPT, la implementacion de referencia de GPT-2 en PyTorch mantenida por Andrej Karpathy. Esto implica una arquitectura transformer decoder-only con atencion causal, aunque no se detallan el numero de capas, dimensiones ocultas, cabezas de atencion ni la longitud de contexto. El codigo de arquitectura se distribuye junto con los pesos en `model.py`, por lo que la definicion exacta debe consultarse en ese fichero.

El entrenamiento se realizo sobre una mezcla de datos "chat-heavy" (con mayor peso de conversacion) durante 10 tokens por parametro, lo que con 8 millones de parametros equivale a unos 80 millones de tokens vistos. No se especifican la composicion exacta del dataset, el tokenizador, si hubo fases de ajuste fino supervisado, RLHF/DPO ni tecnicas de optimizacion adicionales. La etiqueta "reinforcement-learning" del repositorio sugiere que el modelo forma parte de una linea experimental sobre datos para RL, pero la model card no describe ninguna fase de RL aplicada a este checkpoint concreto.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por su escala de 8 millones de parametros.
- Modelado de dialogos y conversaciones, dado el sesgo "chat-heavy" de los datos de entrenamiento.
- Capacidad de continuacion de texto y respuesta a prompts cortos en el estilo de los datos vistos.
- No hay evidencia publicada de soporte de tool calling ni function calling.
- No hay evidencia publicada de capacidades de agente ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; probablemente limitadas al idioma dominante del dataset de entrenamiento, que no se especifica.
- No se documentan capacidades especiales (vision, audio, modo de razonamiento explicito).

## Casos de uso

- Investigacion sobre mezclas de datos: el modelo sirve como punto de comparacion en experimentos que varian la proporcion de datos conversacionales frente a otros dominios, manteniendo fija la semilla 1337 y la relacion de 10 tokens por parametro.
- Reproducibilidad de experimentos de scaling: al ser un modelo de 8M con codigo incluido, permite reproducir el pipeline de entrenamiento en una sola GPU y estudiar curvas de perdida.
- Docencia y formacion: util para explicar el funcionamiento interno de un transformer decoder-only y el efecto de la composicion del dataset en un entorno de coste minimo.
- Pruebas de infraestructura de entrenamiento: sirve como modelo de humo para validar pipelines de tokenizacion, carga de datos y checkpoints antes de escalar a modelos mayores.
- Estudios de sesgo y toxicidad a pequena escala: permite analizar que tipo de respuestas emergen de una mezcla chat-heavy en un modelo minimo, como control experimental.
- Generacion de texto de relleno o sintetico en entornos de prueba: su tamano permite ejecutarlo en CPU para generar datos de prueba en pipelines de software, sin expectativas de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (8M de parametros en fp32 ocupan unos 32 MB de pesos, mas activaciones y overhead del runtime).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe incluso en CPU.
- Cabe en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) y en la mayoria de entornos integrados.
- Opciones de despliegue: al distribuirse en formato PyTorch nativo con codigo propio, requiere cargar `model.pt` con `model.py`; no hay conversion publicada a GGUF, por lo que llama.cpp u Ollama requeririan conversion manual. vLLM y TGI no estan soportados de forma nativa para esta arquitectura.
- Latencia y throughput: no disponibles; por el tamano, la latencia por token seria del orden de milisegundos en GPU y decenas de milisegundos en CPU, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NanoGPT 8M chat-heavy (este modelo) | 8M | no disponible | no disponible | Hugging Face, pesos PyTorch |
| NanoGPT 8M otras mezclas (familia ladder del mismo autor) | 8M | no disponible | no disponible | Hugging Face |
| GPT-2 small (OpenAI) | 124M | 1024 tokens | MIT | Hugging Face, ampliamente soportado |
| TinyStories / modelos pequenos de investigacion | variable (1M-30M) | variable | variable | Hugging Face |

La comparacion relevante es con otros checkpoints de la misma familia "ladder" del autor, que comparten arquitectura y difieren en mezcla de datos y semilla; no se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Escala muy reducida (8M de parametros): la calidad del texto generado sera muy inferior a la de modelos de uso general; no es apto para tareas de produccion.
- Riesgo alto de alucinacion y de generar texto incoherente o repetitivo, inherente a su tamano y a los ~80 millones de tokens de entrenamiento.
- Sesgos desconocidos: no se documenta la composicion del dataset ni filtros aplicados, por lo que pueden aparecer sesgos y contenido toxico presente en los datos.
- Licencia no disponible: no se puede asumir permiso para uso comercial; debe contactarse con el autor antes de cualquier uso fuera de investigacion.
- Idiomas no documentados: no hay garantia de comportamiento correcto en castellano ni en ningun idioma concreto.
- Formato de pesos no estandar (`model.pt`): requiere el codigo del repositorio y no es directamente compatible con runtimes de inferencia habituales.
- Contexto no documentado: no se puede planificar su uso en conversaciones largas sin consultar `model.py`.
- Modelo de investigacion con muy pocas descargas (29) y sin validacion externa: tratar cualquier resultado como preliminar.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/nanogpt-ladder-v3-chat-heavy-8m-10tpp-seed-1337
- Repositorio NanoGPT de referencia: https://github.com/karpathy/nanoGPT
