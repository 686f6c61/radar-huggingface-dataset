# AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-hin-a-s2

## Resumen

`beetle-hnet125m-monolingual-fineweb-2b-hin-a-s2` es un modelo de lenguaje de 125 millones de parametros entrenado con la arquitectura H-Net (una variante de transformer con tokenizacion dinamica a nivel de byte) por el usuario AdaptiveChunking, dentro del proyecto open source `beetle-hnet`. El modelo se ha entrenado sobre un corpus de FineWeb de 2.000 millones de bytes con un objetivo de entrenamiento basado en ratio y una estrategia de dechunking por media movil exponencial (EMA), en la semilla 2.

La particularidad del modelo es su enfoque de tokenizacion: en lugar de usar un vocabulario BPE fijo, procesa bytes y agrupa dinamicamente secuencias en chunks, lo que permite adaptar la segmentacion al contenido y potencialmente mejorar el modelado de idiomas con escrituras no latinas o morfologia compleja. El nombre del checkpoint indica un ajuste orientado al hindi (`hin`), aunque la configuracion de entrenamiento lista 12 idiomas. Es relevante como pieza de investigacion reproducible en el area de tokenizacion adaptativa y arquitecturas byte-level, no como modelo de produccion.

El repositorio ocupa 21 GB e incluye multiples ramas `step-N` con checkpoints intermedios y estado completo del entrenador, lo que facilita la reproducibilidad y el analisis de la dinamica de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-Net (transformer byte-level con chunking dinamico) |
| Parametros totales | 124.979.328 (~125M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin GGUF publicado) |
| Idiomas soportados | Configuracion de entrenamiento con 12 idiomas: en, de, vi, tr, fi, ru, el, hi, ta, th, zh, my; checkpoint etiquetado como hindi (`hin`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `config.json["tied_weights"]` para tensores compartidos); estado del entrenador en PyTorch `checkpoint.pt` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura H-Net implementada en el repositorio `beetle-hnet` (`architecture=hnet`), con tokenizacion a nivel de byte y chunking dinamico. El objetivo de entrenamiento es `ratio`, con `schedule=None` y una estrategia de dechunking `dechunk=ema` (media movil exponencial). El entrenamiento se ejecuto durante 15.219 pasos con un batch de 32 secuencias de 2.048 bytes cada una, sobre un corpus monolingue de FineWeb de 2.000 millones de bytes (variante `hin` segun el identificador del checkpoint).

El repositorio conserva checkpoints en una programacion logaritmica por fases (`step-0`, `step-1`, `step-2`, `step-4`, `step-6`, `step-8`, `step-16`, ..., potencias de 2 desde el inicio de cada fase del objetivo, mas el paso final). Cada rama `step-N` incluye `model.safetensors`, `config.json`, `training_config.yaml` y el estado completo reanudable del entrenador (`training_state/checkpoint.pt`). La rama `main` contiene los pesos y la configuracion del ultimo paso, ademas de `log.jsonl`, `final.json` y las sondas de frontera FLORES+ en `probe/` una vez finalizado el entrenamiento. No se dispone de informacion sobre el uso de RLHF, DPO ni sobre la composicion exacta del dataset mas alla de la referencia a FineWeb.

## Capacidades

- Modelado de lenguaje a nivel de byte con segmentacion dinamica en chunks.
- Entrenado sobre datos multilingues (12 idiomas listados en la configuracion), con enfasis en hindi segun el identificador del checkpoint.
- Capacidad de reproducir el entrenamiento desde checkpoints intermedios gracias al estado completo del entrenador.
- Sondas de frontera FLORES+ incluidas en la rama `main` para evaluar la calidad de la segmentacion.
- No se ha documentado soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- No se ha documentado una ventana de contexto operativa ni un pipeline de inferencia publico.

## Casos de uso

- Investigacion en tokenizacion adaptativa: el modelo sirve como linea base reproducible para comparar chunking dinamico frente a BPE o SentencePiece en tareas de modelado de lenguaje, gracias a los checkpoints intermedios y al estado completo del entrenador.
- Estudio de idiomas con escrituras no latinas: al operar a nivel de byte, es adecuado para analizar como el chunking dinamico afecta al modelado de hindi, tamil, tailandes, birmano o chino, donde la tokenizacion fija suele fragmentar peor las palabras.
- Analisis de dinamica de entrenamiento: los logs (`log.jsonl`), `final.json` y las sondas FLORES+ permiten estudiar la evolucion de la perdida y de las fronteras de chunk a lo largo de los 15.219 pasos.
- Experimentos de ablacion: la rama `step-N` con programacion logaritmica facilita comparar el efecto de distintas fases del objetivo `ratio` sin reentrenar desde cero.
- Prototipado de pipelines de inferencia byte-level: util para validar implementaciones de dechunking EMA antes de escalar a modelos mayores de la misma familia.
- Docencia y formacion: el tamano de 125M y la licencia Apache 2.0 permiten usarlo en cursos sobre arquitecturas transformer y tokenizacion sin restricciones comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 500 MB solo para pesos (125M x 4 bytes), mas activaciones y cache; en fp16/bf16 rondaria los 250 MB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4070, RTX 4090) es suficiente; tambien cabe en CPU para pruebas.
- Cabe en GPU consumer sin problema por tamano, aunque la implementacion de chunking dinamico puede anadir overhead de computo no cuantificado en la informacion disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el modelo se distribuye como pesos PyTorch/safetensors y requiere cargar la implementacion de `beetle-hnet`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beetle-hnet125m-monolingual-fineweb-2b-hin-a-s2 | 125M | no disponible | H-Net byte-level con chunking dinamico | Apache 2.0 | Hugging Face (repo de 21 GB con checkpoints) |
| GPT-2 small | 124M | 1.024 tokens | Transformer con BPE | MIT | Ampliamente disponible |
| SmolLM-135M | 135M | 2.048 tokens | Transformer con BPE | Apache 2.0 | Hugging Face |
| Pythia-160M | 160M | 2.048 tokens | Transformer con BPE | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de tamano similar; no se dispone de datos de rendimiento del modelo H-Net para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Modelo de investigacion con 0 descargas y 1 like en el momento de la consulta: no hay evidencia de uso en produccion ni de validacion externa.
- No se han publicado benchmarks ni evaluaciones de calidad; el rendimiento real es desconocido.
- La longitud de contexto no esta documentada, lo que impide planificar aplicaciones que dependan de ventanas largas.
- El identificador sugiere un ajuste monolingue en hindi, pero la configuracion lista 12 idiomas; la cobertura real por idioma no esta verificada.
- No se documenta el pipeline de inferencia ni si existe soporte para cuantizacion (GGUF, AWQ, GPTQ), lo que complica el despliegue en entornos estandar.
- El repositorio de 21 GB incluye estado del entrenador y multiples checkpoints; descargar solo `main` o una rama `step-N` concreta es necesario para evitar consumo excesivo de disco.
- Riesgo de alucinacion no evaluado; al ser un modelo de 125M entrenado sobre 2.000 millones de bytes, la calidad generativa sera limitada en comparacion con modelos mayores.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluaciones y de soporte de inferencia desaconseja su uso en produccion sin validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-hin-a-s2
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
