# d3vmeh/bdh-100m-bpe8k

## Resumen

bdh-100m-bpe8k es un modelo de lenguaje de tipo base de 109,1 millones de parametros que implementa la arquitectura Dragon Hatchling (BDH), la propuesta de referencia de pathwaycom/bdh descrita en el articulo arXiv:2509.26507. Lo publica el usuario d3vmeh en Hugging Face dentro de una serie de experimentos sobre modelos pequenos de la familia BDH, y se distingue por usar un vocabulario byte-pair de 8.192 tokens (frente a la variante byte a byte `bdh-100m-bytes`, con la que comparte receta de entrenamiento).

El modelo resuelve el problema de explorar arquitecturas con pesos compartidos entre capas y activacion dispersa a escala reducida, entrenable en una unica GPU de consumo (RTX 4090, 19,8 horas). Es relevante ahora porque la arquitectura BDH es reciente y este checkpoint permite reproducir el entrenamiento y evaluar el compromiso entre tokenizacion BPE y byte a byte con un coste muy bajo: 1,41B de tokens sobre mezcla de FineWeb-Edu (83 %) y TinyStories (17 %).

No es un modelo instruido ni afinado: es un modelo base con ventana de entrenamiento de 512 posiciones, pensado para investigacion en arquitecturas, no para despliegue en produccion sin ajuste adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BDH (Dragon Hatchling): 6 capas con pesos compartidos, 4 cabezas, anchura residual 512, 16.384 neuronas activadas de forma dispersa por cabeza |
| Parametros totales | 109,1M (100,7M en capas compartidas + 8,4M en matrices de vocabulario) |
| Parametros activos | no disponible (arquitectura con activacion dispersa; el autor indica una densidad de neuronas activas del 11,9 % por posicion) |
| Longitud de contexto | 512 posiciones (bloque de entrenamiento; sin estado entre bloques) |
| Tipos de cuantizacion | no disponible (checkpoint en punto flotante, `bf16` autocast durante el entrenamiento) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | `.pt` (checkpoint PyTorch con claves `config` y `model`), mas `bpe8k.json` para el tokenizador |

## Arquitectura y entrenamiento

El modelo sigue la implementacion de referencia de BDH (`pathwaycom/bdh`, arXiv:2509.26507): seis capas que comparten un unico conjunto de pesos, cuatro cabezas y una anchura residual de 512, con 16.384 neuronas por cabeza activadas de forma dispersa. Segun el autor, la densidad de neuronas activas por posicion es del 11,9 %, lo que explica que un modelo de 109,1M de parametros almacenados opere con una fraccion reducida de ellos en cada paso. La unica diferencia con el gemelo byte a byte `bdh-100m-bytes` esta en el alfabeto y las matrices de vocabulario: 8,4M de parametros de vocabulario aqui frente a 0,3M en la version byte, sobre los mismos 100,7M de capas compartidas.

El entrenamiento cubre 1,41B de tokens (aproximadamente 5,4 GB) con una mezcla del 83 % de FineWeb-Edu y el 17 % de TinyStories (split de entrenamiento), en bloques de 512 tokens sin estado arrastrado entre bloques. Se realizaron 86.000 pasos de 32 secuencias (16.384 tokens por paso) con AdamW, weight decay 0,1, tasa de aprendizaje de 1e-3 a 1e-4 con schedule coseno y 1.500 pasos de calentamiento, dropout 0,1 y autocast en bf16. El entrenamiento completo se ejecuto en una RTX 4090 durante 19,8 horas con una unica semilla. No se menciona RLHF ni DPO: es un modelo base sin ajuste posterior.

## Capacidades

- Generacion de texto en ingles a partir de modelos base, sin formato de chat ni instrucciones (la generacion se hace con `chat_stream.py` y `RAW=1`).
- Modelado de lenguaje y calculo de perplejidad/bits per character en bloques de 512 posiciones.
- Razonamiento de corto alcance dentro de la ventana de 512 tokens; no hay soporte documentado para cadenas de razonamiento largas.
- Recuperacion de informacion plantada en el contexto: el autor reporta un top-1 recall de la palabra plantada del 57 % a 64 caracteres, 53 % a 128 y 33 % a 256, sobre 30 ensayos por condicion.
- Capacidad multilingue limitada al ingles, idioma declarado en la model card y en los metadatos.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de pensamiento.

## Casos de uso

- Investigacion en arquitecturas con pesos compartidos: el checkpoint permite reproducir y comparar la familia BDH frente a transformers rotatorios con el mismo presupuesto de entrenamiento, dado que el autor publica el codigo y la receta completa en `d3vmeh/small-dragon-hatchling`.
- Estudio del efecto de la tokenizacion: al existir la pareja `bdh-100m-bpe8k` / `bdh-100m-bytes` con receta identica, sirve para medir cuanto aporta un vocabulario BPE de 8.192 tokens frente a un modelo byte a byte en bits per character.
- Prototipado de bajo coste en una GPU de consumo: con 0,4 GB de repositorio y 109,1M de parametros, cabe en cualquier GPU consumer moderna y permite experimentar con generacion en menos memoria que la mayoria de modelos de su rango.
- Evaluacion de memoria de contexto corta: la tarea de recordar una palabra plantada en el contexto a 64/128/256 caracteres es un banco de pruebas concreto para estudiar el comportamiento de la atencion con ventanas de 512 posiciones.
- Generacion de texto sencillo en ingles para demos y validaciones de pipeline: la mezcla con TinyStories (17 %) da al modelo una porcion de texto narrativo simple, util para comprobar el funcionamiento de un pipeline de inferencia sin coste.
- Ensenanza y divulgacion: el conjunto de hiperparametros, horas de GPU y resultados de bpc publicado permite usar el modelo como ejemplo reproducible de entrenamiento de un LM desde cero.
- Base para fine-tuning experimental en tareas de ingles con contextos inferiores a 512 tokens, partiendo de un modelo base con licencia MIT y sin restricciones de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta unicamente bits per character (bpc) sobre 3 MB de texto reservado (parte del shard 013 de FineWeb-Edu y del split de validacion de TinyStories), evaluado en bloques de 512 posiciones:

| Texto | bpc |
|---|---|
| FineWeb-Edu (parte reservada) | 1,039 |
| TinyStories (parte reservada) | 0,592 |
| Combinado | 0,964 |

| Comparacion | bpc combinado |
|---|---|
| bdh-100m-bpe8k (este modelo) | 0,964 |
| bdh-100m-bytes (gemelo byte a byte) | 1,042 |
| Transformer rotatorio emparejado | 0,980 (1,7 % mejor); primera ejecucion divergida: 0,988 |

Nota del autor: cuando ambos modelos reciben el mismo numero de caracteres de contexto, la diferencia se reduce a menos de 0,02 bpc; la brecha se atribuye a que cada posicion de token ve aproximadamente cuatro veces mas texto. De las 603 historias de validacion, 110 aparecen tambien en el corpus de entrenamiento (segun la seccion 7 del articulo).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 109,1M de parametros, el peso en bf16 ronda los 0,22 GB y en float32 unos 0,44 GB; a eso hay que sumar el estado de inferencia y el vocabulario. El repositorio completo ocupa 0,4 GB.
- GPU recomendadas: cualquier GPU consumer reciente es suficiente; el autor entreno el modelo en una unica RTX 4090 durante 19,8 horas. No se documentan requisitos para A100, H100 ni otros aceleradores.
- Cabe en GPU consumer: si, con amplio margen, al tratarse de un modelo de ~109M de parametros.
- Opciones de despliegue: el autor solo documenta carga con PyTorch (`torch.load` + `bdh.BDH` desde el repositorio de codigo) y generacion con `chat_stream.py` del mismo repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos publicado no es GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bdh-100m-bpe8k | 109,1M (100,7M compartidos) | 512 posiciones | 0,964 bpc combinado | MIT | Hugging Face, `.pt` |
| bdh-100m-bytes | 100,7M compartidos + 0,3M de vocabulario | 512 posiciones | 1,042 bpc combinado | MIT (mismo autor) | Hugging Face |
| Transformer rotatorio emparejado | no disponible | no disponible (mismo bloque de 512) | 0,980 bpc combinado | no disponible | no disponible |
| Modelos BDH de referencia (pathwaycom/bdh) | no disponible | no disponible | no disponible en la informacion proporcionada | no disponible | repositorio de codigo |

No se dispone de datos de benchmarks para establecer comparaciones con modelos de terceros del mismo rango de parametros; las unicas cifras comparables son las del gemelo byte y el transformer emparejado reportadas por el propio autor.

## Limitaciones y advertencias

- Modelo base sin ajuste: no responde a instrucciones ni mantiene formato conversacional; requiere prompting por continuacion o fine-tuning previo para uso aplicado.
- Ventana de contexto de 512 posiciones durante el entrenamiento y sin estado entre bloques: no es adecuado para tareas que exijan contexto largo.
- Corpus de entrenamiento pequeno (1,41B de tokens, 5,4 GB) y solo en ingles: el conocimiento del mundo y la cobertura linguistica son muy limitados.
- Riesgo alto de alucinacion y de texto incoherente fuera de los dominios del corpus (texto educativo y narrativa infantil sencilla).
- El vocabulario BPE se construyo a partir del propio corpus de entrenamiento, lo que puede favorecer ligeramente al modelo en texto del mismo tipo y penalizarlo en dominios distintos.
- Sesgos: no se documenta ningun analisis de sesgos; el modelo hereda los de FineWeb-Edu y TinyStories, con predominio de ingles y de contenido educativo.
- Unica semilla de entrenamiento y un unico tamano de vocabulario probado: los resultados tienen una variabilidad no caracterizada.
- Solapamiento reportado entre entrenamiento y validacion: 110 de las 603 historias de validacion de TinyStories aparecen en el corpus de entrenamiento, por lo que la cifra de 0,592 bpc en TinyStories puede estar optimista.
- Licencia MIT: permite uso comercial sin restricciones de atribucion adicionales mas alla de las de la propia licencia MIT, pero el estado de modelo base sin ajuste limita su uso directo en produccion.
- El formato `.pt` y la dependencia del codigo `bdh.py` del repositorio del autor implican que no hay soporte directo en runtimes estandar de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d3vmeh/bdh-100m-bpe8k
- Repositorio de codigo: https://github.com/d3vmeh/small-dragon-hatchling
- Articulo (Zenodo, CC BY 4.0): https://doi.org/10.5281/zenodo.23325933
- Articulo de la arquitectura BDH: https://arxiv.org/abs/2509.26507
- Implementacion de referencia: https://github.com/pathwaycom/bdh
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Gemelo byte a byte: https://huggingface.co/d3vmeh/bdh-100m-bytes
