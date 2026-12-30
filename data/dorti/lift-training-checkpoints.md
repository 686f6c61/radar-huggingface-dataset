# dorti/LIFT-training-checkpoints

## Resumen

LIFT es una tecnica de preentrenamiento propuesta por Dor Tirosh, Ido Amos y Mor Geva que anade supervision de un modelo profesor (teacher) durante el preentrenamiento de transformers, realimentando informacion latente al estudiante. Este repositorio, `dorti/LIFT-training-checkpoints`, no contiene pesos de inferencia listos para usar, sino el estado completo de entrenamiento de las tres ejecuciones LIFT de la Tabla 1 del articulo (arxiv:2609.38149), en tres escalas: 135M, 350M y 1B parametros.

Cada carpeta incluye pesos en float32 (`model.pt`), el estado del optimizador AdamW (`optim.pt`), contadores de paso y tokens con estados RNG (`train_state.json`), configuracion de entrenamiento (`config.yaml`), flags de lanzamiento y el codebook de 8 bits con el que se cuantizo la distribucion top-k del profesor. El objetivo es permitir reanudar el entrenamiento, repetir la fase de anneal y adaptacion desde el punto de bifurcacion (4.5x, codigo disponible en github.com/dortirosh1/LIFT, una extension de OLMo) o hacer post-entrenamiento conservando el estado del optimizador. Los pesos de inferencia de estos mismos modelos estan publicados por separado en `dorti/LIFT-135M`, `dorti/LIFT-350M` y `dorti/LIFT-1B`.

El conjunto de tokens de entrenamiento llega a 13.4B para 135M, 34.9B para 350M y 107.4B para 1B, lo que indica un presupuesto cercano a Chinchilla en las tres escalas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo OLMo (2) con supervision LIFT de un profesor; configuracion exacta en `config.yaml` de cada carpeta |
| Parametros totales | 135M, 350M y 1B segun variante |
| Parametros activos | no aplica (denso, no MoE; no especificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para inferencia; el codebook de 8 bits (`codebook.npy`) corresponde unicamente a la cuantizacion de la distribucion top-k del profesor durante el entrenamiento |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.pt` (float32, tensor dict `torch.load(..., weights_only=True)`), `optim.pt` (estado AdamW), `train_state.json`, `config.yaml`, `launch_flags.txt`, `codebook.npy`; los pesos de inferencia se publican por separado en repos `dorti/LIFT-*` |

Tabla de checkpoints incluidos:

| Carpeta | Paso | Tokens | Descripcion |
|---|---|---|---|
| `LIFT-135M/step11343` | 11,343 | 13.4B | Punto de bifurcacion 4.5x, fin del trunk con LR constante |
| `LIFT-135M/step12604` | 12,604 | 13.4B | Modelo final |
| `LIFT-350M/step29948` | 29,948 | 34.9B | Punto de bifurcacion 4.5x, fin del trunk con LR constante |
| `LIFT-350M/step33275` | 33,275 | 34.9B | Modelo final |
| `LIFT-1B/step46080` | 46,080 | 107.4B | Punto de bifurcacion 4.5x, fin del trunk con LR constante |
| `LIFT-1B/step51200` | 51,200 | 107.4B | Modelo final |

## Arquitectura y entrenamiento

La arquitectura base es la de OLMo (2), un transformer decoder-only denso; el repositorio no detalla numero de capas, dimension oculta, cabezas de atencion ni presupuesto de contexto, que deben consultarse en `config.yaml` de cada carpeta. Sobre esa base, LIFT introduce supervision de un profesor durante el preentrenamiento: la distribucion top-k del profesor se cuantiza con un codebook de 8 bits (`codebook.npy`) y se realimenta como senal al estudiante.

El entrenamiento se divide en dos fases por ejecucion: un trunk con learning rate constante que termina en el punto de bifurcacion 4.5x (pasos 11,343 / 29,948 / 46,080) y una fase posterior de anneal y adaptacion hasta el modelo final (pasos 12,604 / 33,275 / 51,200). Los presupuestos de tokens son 13.4B (135M), 34.9B (350M) y 107.4B (1B). Los datos concretos del dataset, composicion, uso de RLHF o DPO no aparecen en la ficha del repositorio: el detalle debe estar en el articulo arxiv:2609.38149.

Cada carpeta permite reconstruir el estado exacto del trainer mediante `python -m lift_hf.train_state restore <folder>`, que regenera `train.pt` a partir de `train_state.json`; tras esa restauracion la carpeta es un checkpoint OLMo sin shardear para `--load_path`. Los flags `--state_config.*` se guardan en `launch_flags.txt`, ya que los parametros propios de LIFT se pasan por linea de comandos y no figuran en `config.yaml`.

## Capacidades

- Pesos de modelo de lenguaje para generacion de texto autoregresiva (capacidad inferida de la arquitectura OLMo; el repositorio no aporta evaluaciones).
- Reanudacion exacta de entrenamiento, incluyendo pesos, estado AdamW y estados RNG.
- Repeticion de la fase de anneal y adaptacion desde el punto de bifurcacion 4.5x.
- Post-entrenamiento (SFT u otras tecnicas) partiendo del estado completo del optimizador.
- Analisis y replicacion de la tecnica LIFT con el codebook de cuantizacion del profesor.
- Tool calling, function calling, agentes, modo thinking, vision o audio: no disponibles / no documentados en este repositorio (corresponden a los repos de inferencia `dorti/LIFT-*`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en preentrenamiento con supervision distilada: reanudar las ejecuciones 135M, 350M o 1B desde el punto de bifurcacion para medir el efecto de LIFT frente a transformers y destilacion pura con el mismo presupuesto de tokens.
- Reproduccion de resultados del articulo: `restore` + `--load_path` reconstruye el trainer exacto para repetir anneal y adaptacion y contrastar cifras de la Tabla 1.
- Post-entrenamiento con estado de optimizador: continuar con SFT o DPO conservando los momentos de AdamW, algo que no permiten los repos de solo pesos.
- Realimentacion continua de checkpoints: reanudar el trunk de 1B (46,080 pasos, 107.4B tokens) y extender el entrenamiento o cambiar la tasa de aprendizaje para estudios de scaling.
- Analisis de la cuantizacion de distribuciones top-k: `codebook.npy` permite estudiar el impacto del codebook de 8 bits en la senal del profesor.
- Experimentos de ablacion de arquitectura sobre OLMo: al ser checkpoints OLMo no shardeados, se pueden cargar en variantes del trainer con cambios en atencion o FFN.
- Punto de partida para modelos pequenos de dominio: el 1B con 107.4B tokens y estado completo es un candidato razonable para ajuste en tareas especificas con pocos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este repositorio no incluye cifras de MMLU, HumanEval, GSM8K ni de perplejidad; los resultados de la Tabla 1 deberian estar en arxiv:2609.38149.

## Requisitos de hardware

- Almacenamiento: el repositorio ocupa 55.0 GB en total (seis carpetas con `model.pt` float32 y `optim.pt`).
- VRAM para entrenamiento: el estado completo incluye pesos float32 mas AdamW (dos momentos), aproximadamente 4 veces los parametros en float32; el 1B con 107.4B tokens requiere una GPU con al menos decenas de GB de memoria y activaciones, no cabe en consumidor de gama media.
- Entrenamiento del 135M y 350M: viables en GPUs de 24-80 GB segun batch y gradientes acumulados configurados en `config.yaml`.
- Inferencia: no es el proposito de este repositorio; para inferencia usar `dorti/LIFT-135M`, `dorti/LIFT-350M` y `dorti/LIFT-1B`, donde si aplica cuantizacion a GGUF o similar depende de esos repos (no disponible aqui).
- Despliegue: el flujo documentado es `python -m lift_hf.train_state restore <folder>` seguido del trainer de github.com/dortirosh1/LIFT; formatos vLLM, llama.cpp, Ollama o TGI no estan documentados para estos checkpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tokens de entrenamiento | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| LIFT training checkpoints (este repo) | 135M / 350M / 1B | 13.4B / 34.9B / 107.4B | no disponible | Apache 2.0 | estado completo de entrenamiento (float32 + AdamW) |
| LIFT-135M / 350M / 1B (dorti) | mismos | mismos | no disponible | Apache 2.0 | pesos de inferencia |
| OLMo (base) | escalas comparables | no disponible | no disponible | Apache 2.0 | pesos safetensors/OLMo |
| Otros baselines del articulo (Transformer, Destilacion) | 135M / 350M / 1B | mismos presupuestos | no disponible | no disponible | estados de entrenamiento, bajo peticion |

No se dispone de cifras de rendimiento para comparar en esta ficha; la comparativa relevante del articulo es la de la Tabla 1 (LIFT frente a Transformer y destilacion con los mismos presupuestos de tokens).

## Limitaciones y advertencias

- No son pesos de inferencia: `model.pt` es un tensor dict float32 sin shardear y no sigue el formato de un repo de modelo estandar; usar `dorti/LIFT-*` para inferencia.
- El repositorio ocupa 55.0 GB y no tiene descargas ni likes registrados: la disponibilidad y el soporte son limitados.
- Restaurar el estado requiere el codigo de github.com/dortirosh1/LIFT y `lift_hf`, no disponible en este repo.
- Sesgos, alucinaciones y calidad de generacion: no documentados en la model card; al ser modelos pequenos preentrenados, cabe esperar riesgo alto de alucinacion y falta de alineacion.
- Idiomas: no disponibles; no se declara soporte multilingue ni del castellano.
- Longitud de contexto no declarada: no asumir ventanas largas sin consultar `config.yaml`.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero no hay garantias de rendimiento en produccion ni evaluaciones publicadas en este repo.
- Los checkpoints intermedios cada 0.25 Chinchilla y los estados de otros runs estan solo bajo peticion mediante issue en GitHub.

## Enlaces

- https://huggingface.co/dorti/LIFT-training-checkpoints
- https://arxiv.org/abs/2609.38149
- https://github.com/dortirosh1/LIFT
- https://huggingface.co/dorti/LIFT-135M
- https://huggingface.co/dorti/LIFT-350M
- https://huggingface.co/dorti/LIFT-1B
