# AltarionOfficial/Nova_1.0

## Resumen

Nova 1.0 es una pequena red neuronal de tipo transformer decoder-only desarrollada por AltarionOfficial (proyecto NeuroVise / RefractionAI), entrenada desde cero en CPU y sin pesos preentrenados ni llamadas a APIs de terceros. Con aproximadamente 4,82 millones de parametros, su proposito no es competir con modelos de lenguaje de gran escala, sino demostrar un pipeline completo y reproducible de tokenizacion, construccion de dataset, arquitectura, entrenamiento y generacion implementado integramente en PyTorch dentro del repositorio.

La arquitectura sigue el esquema clasico de GPT-2 a escala reducida: embeddings de token y posicion, bloques transformer con pre-LayerNorm, atencion causal multi-cabeza, feedforward Linear-GELU-Linear y una LM Head con pesos atados al embedding de tokens. El contexto maximo es de 256 tokens y el tokenizador es a nivel de caracter, con un vocabulario de 70 simbolos derivado del dataset de demostracion.

El propio autor advierte de que se trata de un modelo experimental: el dataset de entrenamiento contiene menos de 20 dialogos cortos y unos pocos parrafos, por lo que la calidad de generacion no es representativa. Su interes radica en la transparencia del codigo y en servir como base educativa para entender el ciclo completo de entrenamiento de un transformer autoregresivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (pre-LayerNorm, atencion causal multi-cabeza) |
| Parametros totales | 4.822.528 (~4,82 M) con vocab_size=70 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (block_size configurable a 512 reentrenando) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el dataset de demostracion esta en ruso) |
| Licencia | no disponible |
| Formato de pesos | no disponible (checkpoints PyTorch del propio repositorio) |

Hiperparametros de la configuracion actual (`src/config.py`):

| Parametro | Valor |
|---|---|
| d_model | 256 |
| n_layers | 6 |
| n_heads | 4 |
| d_ff | 1024 |
| block_size | 256 |
| dropout | 0,1 |
| vocab_size | 70 (derivado del dataset de demostracion) |

## Arquitectura y entrenamiento

Nova 1.0 es un transformer decoder-only con embeddings de token y de posicion absolutos y entrenables, seguido de dropout, seis bloques transformer con pre-LayerNorm y conexiones residuales, LayerNorm final y una cabeza lineal cuyos pesos estan atados al embedding de tokens. La atencion causal emplea una mascara triangular inferior explicita que impide que la posicion `t` atienda a posiciones posteriores, garantizando el comportamiento autoregresivo. El feedforward es Linear -> GELU -> Linear y procesa cada posicion de forma independiente.

El entrenamiento se realiza integramente en CPU, desde inicializacion aleatoria, sin pesos preentrenados ni APIs externas. El tokenizador es a nivel de caracter: el vocabulario se construye automaticamente a partir de los caracteres unicos del fichero `dataset.txt` mas seis tokens especiales (`<PAD>`, `<BOS>`, `<EOS>`, `<USER>`, `<ASSISTANT>`, `<UNK>`). El dataset de demostracion incluye menos de 20 dialogos cortos y un par de parrafos, y el autor indica explicitamente que solo sirve para validar que el ciclo de entrenamiento funciona (la loss baja en entrenamiento), no para evaluar calidad. El repositorio incluye pruebas unitarias de tokenizador, dataset, modelo (con tests de fuga de mascara causal) y entrenamiento (checkpoint y reanudacion).

## Capacidades

- Generacion autoregresiva de texto a nivel de caracter, con etiquetas de chat `<USER>` y `<ASSISTANT>` en el formato del dataset.
- Continuacion de secuencias de hasta 256 tokens en una sola pasada.
- Generacion interactiva mediante el script `generate.py`, que incluye modo de chat.
- Capacidad de reanudar entrenamiento desde checkpoint y guardar checkpoints.
- No dispone de tool calling, function calling, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidades multilingues no disponibles: el modelo se entrena solo con el dataset de demostracion, que esta en ruso y es de tamano minimo.

## Casos de uso

- Fines educativos y de aprendizaje: el repositorio permite estudiar de principio a fin un transformer decoder-only en PyTorch (tokenizacion, batching, forward, loss, checkpoint y generacion) con codigo legible y pruebas unitarias.
- Verificacion de pipelines de entrenamiento: sirve como smoke test para validar que un entorno de entrenamiento en CPU funciona correctamente antes de escalar a modelos mayores.
- Experimentacion con tokenizadores: al ser char-level y con vocabulario derivado del dataset, permite comparar el efecto de cambios en el corpus sobre el vocabulario y el comportamiento del modelo.
- Prototipado de interfaces de chat: el script `generate.py` con etiquetas `<USER>`/`<ASSISTANT>` ofrece una base minima para probar formatos de dialogo en un entorno controlado.
- Pruebas de mascara causal: los tests incluidos (incluidos los de fuga de mascara) permiten validar implementaciones de atencion causal en proyectos propios.
- Base para extensiones: la arquitectura permite cambiar `block_size` a 512 y reentrenar, o sustituir el tokenizador char-level por BPE, como punto de partida de versiones futuras del proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la calidad de generacion no debe evaluarse con el modelo actual, ya que el dataset de demostracion es insuficiente para aprender lenguaje, gramatica o aritmetica de forma general.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con ~4,82 M de parametros en float32 el modelo ocupa aproximadamente 19 MB de pesos, mas el estado de atencion para secuencias de hasta 256 tokens.
- GPU recomendadas: no requiere GPU; el entrenamiento y la inferencia estan disenados para CPU.
- Cabe en cualquier GPU consumer, incluso integradas, y en CPU sin problemas.
- Opciones de despliegue: el propio repositorio con PyTorch (`src/generate.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo y el contexto de 256 tokens, la inferencia en CPU es inmediata en terminos practicos, pero no se han publicado medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokenizador | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nova 1.0 | ~4,82 M | 256 | Char-level (vocab 70) | no disponible | Hugging Face (AltarionOfficial/Nova_1.0) |
| GPT-2 small | 124 M | 1024 | BPE (vocab 50.257) | MIT (segun OpenAI) | Hugging Face |
| TinyStories-1M (referencia) | ~1 M | 512 | BPE | no disponible en la informacion | Hugging Face |

La comparativa se limita a ordenes de magnitud: Nova 1.0 es aproximadamente 25 veces menor que GPT-2 small y usa un tokenizador a nivel de caracter en lugar de BPE, lo que reduce drasticamente la eficiencia por token. No se dispone de datos de rendimiento para comparar calidad.

## Limitaciones y advertencias

- Modelo experimental de ~5 M de parametros entrenado sobre un dataset de demostracion de menos de 20 dialogos; no es un asistente funcional.
- Riesgo alto de generacion incoherente o incorrecta, incluidos errores en aritmetica, como consecuencia directa del tamano del dataset.
- El tokenizador char-level y el vocabulario de 70 simbolos limitan severamente la expresividad; no hay BPE ni tokenizacion subword.
- Contexto maximo de 256 tokens; ampliarlo a 512 exige reentrenar desde cero porque los embeddings de posicion son entrenables.
- No hay informacion sobre sesgos, composicion del dataset ni idiomas soportados; el dataset de demostracion esta en ruso.
- Licencia no disponible: no debe asumirse uso comercial permitido sin consultar al autor.
- No se han publicado benchmarks ni evaluaciones de calidad; cualquier uso en produccion seria inapropiado con el estado actual del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/AltarionOfficial/Nova_1.0
- Repositorio del proyecto (NeuroVise, referenciado en la model card): no disponible como URL en la informacion proporcionada
- Paper, blog o demo: no disponibles en la informacion proporcionada
