# dorti/LIFT-training-checkpoints

## Resumen

LIFT-training-checkpoints es un repositorio publicado por el usuario dorti (autoria del articulo: Dor Tirosh, Ido Amos y Mor Geva) que contiene el estado completo de entrenamiento de los tres runs principales —135M, 350M y 1B de parametros— de la arquitectura denominada LIFT (Latent Information Feedback Transformers with Teacher Supervision), una extension de OLMo. No son pesos listos para inferencia, sino checkpoints de entrenamiento con pesos en float32, estado de AdamW, contadores de pasos y tokens, configuracion de ejecucion y el codebook de 8 bits empleado para cuantizar la distribucion top-k del profesor durante el entrenamiento.

El valor del repositorio reside en la trazabilidad del proceso: incluye tanto el punto de bifurcacion (final del tronco con tasa de aprendizaje constante, a 4,5x Chinchilla) como el modelo final de cada escala, lo que permite reanudar el entrenamiento, repetir la fase de anneal y adaptacion desde ese punto, o aplicar post-entrenamiento conservando el estado del optimizador. El repositorio ocupa 55,0 GB y se distribuye bajo licencia Apache 2.0.

Es relevante ahora porque documenta de forma reproducible un metodo de supervision por profesor en transformers con retroalimentacion de informacion latente, con la codebase de entrenamiento abierta en un fork de OLMo. No hay pipeline de inferencia declarado ni idiomas documentados en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con retroalimentacion de informacion latente (LIFT), extension de OLMo |
| Parametros totales | Tres escalas: 135M, 350M y 1B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en float32; el codebook de 8 bits es parte del entrenamiento, no cuantizacion de despliegue) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.pt` (tensor dict en float32, cargable con `torch.load(..., weights_only=True)`); no safetensors ni GGUF |

## Arquitectura y entrenamiento

LIFT se describe en el articulo arXiv:2609.38149 como "Pretraining Latent Information Feedback Transformers with Teacher Supervision". La implementacion parte de OLMo y se distribuye en el repositorio GitHub `dortirosh1/LIFT`. El repositorio proporciona seis carpetas, correspondientes a dos puntos por escala:

| Carpeta | Step | Tokens | Descripcion |
|---|---|---|---|
| `LIFT-135M/step11343` | 11.343 | 13,4B | Punto de bifurcacion (4,5x), fin del tronco con LR constante |
| `LIFT-135M/step12604` | 12.604 | 13,4B | Modelo final |
| `LIFT-350M/step29948` | 29.948 | 34,9B | Punto de bifurcacion (4,5x), fin del tronco con LR constante |
| `LIFT-350M/step33275` | 33.275 | 34,9B | Modelo final |
| `LIFT-1B/step46080` | 46.080 | 107,4B | Punto de bifurcacion (4,5x), fin del tronco con LR constante |
| `LIFT-1B/step51200` | 51.200 | 107,4B | Modelo final |

Cada carpeta contiene `model.pt` (pesos float32), `optim.pt` (estado de AdamW como tensor dict), `train_state.json` (contadores de step y tokens y estados del generador aleatorio), `config.yaml` (configuracion de entrenamiento del run), `launch_flags.txt` (flags `--state_config.*`; los ajustes propios de LIFT se pasan por linea de comandos y no figuran en `config.yaml`) y `codebook.npy`, el codebook de 8 bits con el que se cuantizo la distribucion top-k del profesor durante el entrenamiento. El comando `python -m lift_hf.train_state restore <folder>` reconstruye exactamente el `train.pt` del entrenador a partir de `train_state.json`, tras lo cual la carpeta se comporta como un checkpoint OLMo no fragmentado para `--load_path`.

La composicion detallada del dataset de entrenamiento, el uso concreto de RLHF o DPO y los hiperparametros de la fase de anneal no estan documentados en la informacion disponible; el articulo arXiv:2609.38149 y el repositorio son las referencias indicadas por el autor. Se ofrecen checkpoints adicionales bajo peticion: intermedios cada 0,25 Chinchilla, estados completos de otros runs y las lineas base de Transformer, distillation y teacher.

## Capacidades

- Generacion de texto y modelado de lenguaje autoregresivo (capacidad implicita en los modelos OLMo subyacentes; no documentada explicitamente en la ficha).
- Continuacion de entrenamiento con estado de optimizador intacto (AdamW) desde los puntos de bifurcacion o desde el modelo final.
- Repeticion de la fase de anneal y adaptacion desde el punto de bifurcacion (step 11343 / 29948 / 46080).
- Post-entrenamiento (fine-tuning, SFT) partiendo del estado completo, incluido el estado del optimizador.
- Reconstruccion exacta del estado del entrenador mediante `lift_hf.train_state restore`.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio, modo de razonamiento extendido (etiquetas think) ni soporte multilingue verificado.

## Casos de uso

- Reanudacion de entrenamiento en un cluster: cargar `train_state.json` con `lift_hf.train_state restore`, apuntar `--load_path` a la carpeta y continuar el run desde el step exacto, conservando contadores de tokens y estados RNG para reproducibilidad.
- Barrido de hiperparametros de la fase de anneal: partir del punto de bifurcacion (por ejemplo `LIFT-350M/step29948`) con distintas recetas de decaimiento de LR y comparar curvas con el modelo final de referencia.
- Estudio de la supervision por profesor: reproducir la cuantizacion top-k del profesor con `codebook.npy` para analizar la fidelidad de la distribucion destilada en cada escala.
- Post-entrenamiento con optimizador caliente: aplicar SFT o DPO sobre `step51200` (1B) reutilizando `optim.pt` para evitar reinicializar el estado de AdamW.
- Investigacion academica sobre metodos de retroalimentacion latente: comparar la escalera 135M/350M/1B en puntos equivalentes (4,5x Chinchilla) para aislar el efecto de la escala.
- Auditoria de reproducibilidad: reconstruir el entrenador con `config.yaml` y `launch_flags.txt` para verificar los ajustes de `--state_config.*` que no aparecen en la configuracion YAML.
- Punto de partida para inferencia: convertir los pesos float32 a los formatos de despliegue (safetensors/GGUF) e integrarlos en los pesos de inferencia publicados en `dorti/LIFT-135M`, `dorti/LIFT-350M` y `dorti/LIFT-1B`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible en la ficha; a modo de referencia por tamano, 135M en float32 ocupa aproximadamente 0,54 GB de pesos, 350M unos 1,4 GB y 1B unos 4 GB, a los que hay que sumar optimizador y activaciones solo si se entrena.
- Entrenamiento: el repositorio incluye `optim.pt` (estado de AdamW) junto a los pesos, de modo que la continuacion de entrenamiento necesita aproximadamente el triple de memoria que los pesos en float32, mas activaciones; el repo completo ocupa 55,0 GB en disco para los seis checkpoints.
- GPU recomendadas: no disponibles en la informacion proporcionada; no se especifica hardware de entrenamiento.
- Cabe en GPU de consumo: no confirmado; por tamano de pesos, 135M y 350M son compatibles con GPU de consumo en float32 o cuantizados, pero la ficha no aporta mediciones.
- Opciones de despliegue: los checkpoints usan el formato `model.pt` de OLMo y el comando `python -m lift_hf.train_state restore`; para inferencia se remite a `dorti/LIFT-135M`, `dorti/LIFT-350M` y `dorti/LIFT-1B`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LIFT-135M / 350M / 1B (este repo) | 135M, 350M, 1B | No disponible | Apache 2.0 | Checkpoints de entrenamiento en HF; pesos de inferencia en repos separados |
| OLMo (linea base sobre la que se construye) | No disponible | No disponible | No disponible en la informacion | No disponible en la informacion |
| Alternativas comparables de la misma escala | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio contiene checkpoints de entrenamiento, no modelos listos para produccion: los pesos estan en float32 en `model.pt` dentro de un tensor dict, sin pipeline declarado y sin formatos safetensors ni GGUF.
- Para usar el checkpoint con el entrenador OLMo es obligatorio ejecutar `lift_hf.train_state restore`; sin ese paso la carpeta no es directamente un checkpoint OLMo no fragmentado.
- Los ajustes especificos de LIFT no estan en `config.yaml` sino en `launch_flags.txt`; ignorar ese archivo produce una configuracion de entrenamiento incorrecta.
- El codebook de 8 bits (`codebook.npy`) es necesario para reproducir la cuantizacion de la distribucion top-k del profesor; su ausencia invalida la reproducibilidad del metodo.
- No hay informacion sobre sesgos, tasas de alucinacion, idiomas soportados ni longitud de contexto efectiva.
- No hay resultados de benchmarks publicados en la ficha, por lo que no se pueden comparar cifras de rendimiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; creado y actualizado el 26 de diciembre de 2026, sin validacion de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero al tratarse de checkpoints de investigacion sin evaluacion de seguridad ni de sesgos, no se recomienda su despliegue directo en produccion sin auditoria previa.
- La referencia al articulo (arXiv:2609.38149) y al repositorio `dortirosh1/LIFT` son las unicas fuentes tecnicas aportadas; el contenido de la ficha se limita a lo indicado en la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dorti/LIFT-training-checkpoints
- Pesos de inferencia LIFT-135M: https://huggingface.co/dorti/LIFT-135M
- Pesos de inferencia LIFT-350M: https://huggingface.co/dorti/LIFT-350M
- Pesos de inferencia LIFT-1B: https://huggingface.co/dorti/LIFT-1B
- Codigo de entrenamiento: https://github.com/dortirosh1/LIFT
- Articulo: https://arxiv.org/abs/2609.38149
