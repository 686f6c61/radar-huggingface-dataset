# davidheineman/nanogpt-ladder-v3-base-16m-100tpp-seed-1337

## Resumen

NanoGPT 16M — Base — 100 tokens per parameter es un modelo de lenguaje de escala reducida (16 millones de parametros) desarrollado por davidheineman como parte de un proyecto de investigacion sobre ciencia de datos para aprendizaje por refuerzo (etiqueta `science-of-rl-data`). Se trata de un checkpoint intermedio de la familia "ladder" (escalera) del autor, en este caso la variante "v3-base" entrenada con 100 tokens por parametro y semilla 1337, lo que sugiere una rejilla experimental disenada para estudiar el efecto del volumen de datos y la inicializacion sobre el rendimiento.

El modelo no es un producto listo para uso en produccion, sino un artefacto de investigacion: un NanoGPT preentrenado sobre una "mezcla base" (base mixture) de datos. Su relevancia es metodologica, no de capacidades: sirve como punto de referencia en experimentos controlados sobre escalado de datos, y como base para estudios posteriores de post-entrenamiento con RL. El repositorio incluye los pesos finales en formato nativo de PyTorch (`model.pt`) y el codigo de arquitectura (`model.py`), lo que permite reproducir la inferencia sin dependencias de frameworks de alto nivel.

La ficha se limita a lo declarado en la model card y en los metadatos de Hugging Face; no se dispone de informacion sobre composicion del dataset, resultados de evaluacion ni detalles de entrenamiento mas alla de la relacion tokens/parametro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT (NanoGPT, decoder-only) |
| Parametros totales | 16 millones (16M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato nativo PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch nativo, compatible con NanoGPT) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only al estilo GPT, implementado en el codigo `model.py` que acompana al checkpoint, siguiendo la tradicion de NanoGPT (la implementacion minimalista de GPT de Andrej Karpathy). Con 16 millones de parametros, se situa en el rango de los modelos de juguete o de investigacion, muy por debajo de los modelos de produccion; el objetivo declarado es servir de eslabon en una "escalera" de tamanos y regimenes de datos.

El entrenamiento se realizo sobre la "mezcla base" (base mixture) del autor durante 100 tokens por parametro, es decir, aproximadamente 1.600 millones de tokens (16M x 100). La semilla 1337 identifica la ejecucion concreta dentro de la rejilla experimental. No se especifican en la model card la composicion del dataset, la longitud de contexto usada durante el preentrenamiento, ni si hubo fases de ajuste fino supervisado, RLHF o DPO; las etiquetas `reinforcement-learning` y `science-of-rl-data` apuntan a que el modelo forma parte de un estudio mas amplio sobre datos para RL, pero no confirman que este checkpoint concreto haya recibido entrenamiento por refuerzo.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el tamano del modelo (16M parametros).
- Capacidad de continuacion de texto y modelado de lenguaje a nivel de token.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles (no se especifica el corpus de entrenamiento).
- No se declara modo de razonamiento (thinking), vision ni audio.
- Uso previsto como checkpoint de investigacion y linea base experimental, no como asistente.

## Casos de uso

- Linea base en experimentos de escalado de datos: comparar el rendimiento de este checkpoint (100 tokens por parametro) con otros eslabones de la "escalera" para medir el efecto del volumen de datos sobre la perdida y las capacidades emergentes.
- Estudio de reproducibilidad con semillas: la semilla 1337 permite replicar exactamente esta ejecucion y contrastarla con otras semillas de la misma configuracion para estimar la varianza del entrenamiento.
- Punto de partida para post-entrenamiento con RL: al ser un modelo "base", puede usarse como inicializacion en pipelines de aprendizaje por refuerzo sobre datos, que es el tema declarado del proyecto.
- Pruebas de infraestructura y tooling de entrenamiento: su tamano reducido (repositorio de 0,1 GB) permite validar pipelines de carga de datos, checkpoints y evaluacion en minutos, antes de escalar a modelos mayores.
- Educacion y divulgacion: sirve para explicar el funcionamiento interno de un transformer GPT con codigo de arquitectura incluido (`model.py`) y pesos inspeccionables.
- Analisis de mezclas de datos: al haberse entrenado sobre una "mezcla base" concreta, permite estudiar como esa mezcla afecta a la distribucion de salida en un regimen de datos controlado (100 tokens por parametro).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (16M parametros x 4 bytes ≈ 64 MB de pesos, mas activaciones y overhead del runtime); cualquier GPU consumer reciente es suficiente.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (por ejemplo, GTX 1060, RTX 3060, RTX 4090) es mas que suficiente.
- Cabe en cualquier GPU consumer y en la mayoria de entornos integrados con memoria suficiente.
- Opciones de despliegue: inferencia directa con PyTorch usando `model.py` y `model.pt`; no se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI (los pesos no estan en GGUF ni en safetensors).
- Latencia y throughput estimados: no disponibles; por el tamano del modelo, la latencia sera del orden de milisegundos por token en GPU y decenas de milisegundos en CPU, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NanoGPT 16M — Base — 100 tpp (este modelo) | 16M | no disponible | no disponible | `model.pt` (PyTorch) | Hugging Face |
| GPT-2 small (OpenAI) | 124M | 1024 tokens | MIT | safetensors, TF, PyTorch | Hugging Face |
| NanoGPT (implementacion de referencia de Karpathy) | configurable (tipicamente 10M–124M) | configurable | MIT (codigo) | PyTorch | GitHub |
| Pythia-14M (EleutherAI) | 14M | 2048 tokens | Apache 2.0 | safetensors, PyTorch | Hugging Face |

La comparacion es orientativa: este checkpoint se distingue por su caracter experimental (semilla fija, regimen de 100 tokens por parametro) y por la ausencia de licencia e idiomas declarados, frente a alternativas como Pythia-14M o GPT-2 small, que cuentan con licencias permisivas y documentacion de entrenamiento publica.

## Limitaciones y advertencias

- Modelo de 16M parametros: la calidad de generacion sera muy limitada y no es adecuado para tareas de produccion ni para uso como asistente.
- Riesgo elevado de alucinacion y de generar texto incoherente, especialmente fuera de la distribucion de la mezcla base de entrenamiento.
- No se declara la licencia, por lo que el uso comercial queda sin autorizacion explicita y debe consultarse con el autor.
- No se especifican los idiomas ni la composicion del dataset, lo que impide evaluar sesgos o cobertura linguistica.
- Longitud de contexto no documentada; no debe asumirse ninguna ventana concreta.
- Los pesos estan en formato nativo PyTorch (`model.pt`), no en safetensors ni GGUF, lo que limita la integracion con runtimes de inferencia estandar y requiere cargar codigo Python del repositorio (riesgo de seguridad si no se audita `model.py`).
- Es un checkpoint de investigacion: no hay garantia de mantenimiento, soporte ni actualizaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidheineman/nanogpt-ladder-v3-base-16m-100tpp-seed-1337
- Repositorio NanoGPT de referencia (codigo base de la arquitectura): https://github.com/karpathy/nanoGPT
- Perfil del autor en Hugging Face: https://huggingface.co/davidheineman
