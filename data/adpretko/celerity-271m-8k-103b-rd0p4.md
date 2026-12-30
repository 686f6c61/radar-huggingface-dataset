# adpretko/celerity-271m-8k-103b-rd0p4

## Resumen

Celerity 271M 8K — corrected 103B dataset es un checkpoint experimental de la familia Celerity, publicado por el usuario adpretko en Hugging Face. El identificador del experimento, `cp_271_msl8k_103b/rd_0.4_cbcore2.6.0`, sugiere un modelo de aproximadamente 271 millones de parametros, una longitud maxima de secuencia de 8K tokens y un entrenamiento sobre un corpus de 103B tokens, con un ratio de dropout de 0,4 (RD 0.4) y una revision del nucleo de codigo (`cbcore2.6.0`).

La model card es minima: describe unicamente el experimento, el checkpoint final (`checkpoint_13773.mdl`) y la revision del conversor utilizada. El repositorio pesa 0,5 GB y los pesos se han convertido a bfloat16 para inferencia. Se requiere `trust_remote_code=True` y ejecutar `model.eval()` antes de usarlo.

Su relevancia es limitada desde el punto de vista de produccion: se trata de un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, sin licencia, idiomas ni benchmarks declarados. Resulta interesante como referencia de escalado (271M parametros con ventana de 8K y 103B tokens vistos) y para reproducir experimentos de dropout, pero no como modelo listo para desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo decoder-only con codigo personalizado (`celerity`, `custom_code`); detalles internos no disponibles |
| Parametros totales | ~271 millones (inferido del nombre del modelo) |
| Parametros activos | no disponible (no es un MoE segun la informacion disponible) |
| Longitud de contexto | 8192 tokens (inferido de `msl8k`) |
| Tipos de cuantizacion | no disponible; pesos publicados en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Pesos PyTorch en bfloat16; el checkpoint original se denomina `checkpoint_13773.mdl`; no se indica GGUF ni safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo pertenece a la arquitectura Celerity, implementada como codigo personalizado (`custom_code`) sobre PyTorch y no soportada nativamente por `transformers` sin `trust_remote_code=True`. Por los datos del identificador del experimento, se trata de un modelo de ~271M de parametros entrenado con longitud maxima de secuencia de 8192 tokens. No se especifica si emplea atencion estandar, atencion lineal, un hibrido o preferencias de decodificacion, ni el numero de capas, dimensiones de modelo o cabezas de atencion.

El entrenamiento se realizo sobre un corpus de 103B tokens ("corrected 103B dataset"), lo que equivale a unos 380 tokens por parametro, un regimen habitual de over-training en modelos pequenos. La etiqueta `rd_0.4` indica una tasa de dropout de 0,4 durante el preentrenamiento, lo que sugiere un estudio sobre regularizacion agresiva, probablemente single-epoch. Los valores ILD mencionados en la model card se refieren a probabilidades maximas de dropout. El checkpoint final es `checkpoint_13773.mdl`; no se mencionan fases de RLHF, DPO ni instruccion-tuning. La revision del conversor utilizada para el formato de inferencia es `0e3d5d375695293479df9d2a3717f05f71a345b4`, y el repositorio incluye un archivo `training_provenance.json` con el detalle del proceso.

## Capacidades

- Generacion autoregresiva de texto en un modelo de ~271M de parametros con contexto de hasta 8192 tokens.
- Modelo base preentrenado: no se ha documentado instruction tuning ni alineamiento, por lo que las respuestas a instrucciones no se garantizan.
- Soporte de `tool calling` o `function calling`: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponibles.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Modo `thinking` o etiquetas think: no disponible.
- Vision, audio u otras modalidades: no disponibles.
- Require `trust_remote_code=True` y ejecucion de `model.eval()` para inferencia en modo evaluacion.

## Casos de uso

- Investigacion sobre regularizacion y dropout: el modelo esta etiquetado con RD 0.4 y valores ILD, por lo que sirve para reproducir y comparar experimentos sobre probabilidades maximas de dropout en modelos de ~271M de parametros entrenados con 103B tokens.
- Estudio de escalado tokens-por-parametro: con aproximadamente 380 tokens por parametro, permite analizar el comportamiento en regimen de over-training y la saturacion de perdida en ventanas de 8K tokens.
- Punto de partida para fine-tuning experimental: al ser un modelo base pequeno (0,5 GB en bfloat16) y con contexto de 8K, puede utilizarse como inicializacion para tareas concretas con datasets propios cuando el presupuesto de GPU es bajo.
- Evaluacion de codigo personalizado: su dependencia de `custom_code` y `trust_remote_code=True` permite verificar implementaciones de atencion y carga de pesos en pipelines propios de PyTorch.
- Experimentos de longitud de contexto: la ventana de 8192 tokens permite comparar la degradacion de perdida por posicion frente a modelos de 2K o 4K del mismo presupuesto de parametros.
- Reproduccion de checkpoints intermedios: el identificador `checkpoint_13773.mdl` y `training_provenance.json` permiten analizar la trayectoria de entrenamiento y la estabilidad con dropout 0,4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,6 a 0,7 GB en bfloat16 o float16 solo para pesos; con cache KV para 8192 tokens el consumo crece de forma proporcional al numero de capas y cabezas, dato no disponible.
- Cabe holgadamente en cualquier GPU de consumo con >= 4 GB de VRAM (RTX 3050, RTX 4060, RTX 3060, RTX 4090), asi como en Apple Silicon y en CPU.
- GPU recomendadas para cargas de investigacion: RTX 4090 o A100 40/80 GB si se ejecutan barridos de hiperparametros o fine-tuning en lote; para inferencia puntual basta una GPU de gama media.
- Opciones de despliegue: `transformers`/PyTorch con `trust_remote_code=True`; no disponible vLLM, llama.cpp, Ollama ni TGI, ya que no se publican pesos GGUF y la arquitectura (`celerity`, `custom_code`) no esta soportada en estas herramientas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Celerity 271M 8K (`adpretko/celerity-271m-8k-103b-rd0p4`) | ~271M | 8K | no disponibles | no disponible | 0 descargas, 0 likes en HF; requiere `trust_remote_code=True` |
| Qwen2 0.5B | 0,5B | 32K | multiples publicados | Apache 2.0 | ampliamente soportado en vLLM, llama.cpp, Ollama |
| SmolLM2 135M | 135M | 8K | publicados | Apache 2.0 | ampliamente soportado |
| Pythia 160M | 160M | 2K | publicados | Apache 2.0 | ampliamente soportado |

La comparativa refleja que los modelos de referencia en el mismo rango (~135M a 500M) cuentan con licencias permisivas, benchmarks publicados y soporte en motores de inferencia habituales, mientras que el checkpoint Celerity 271M 8K se presenta como un artefacto experimental sin esas garantias.

## Limitaciones y advertencias

- Modelo experimental sin instruccion-tuning ni alineamiento: puede producir contenido incoherente, repetitivo o inadecuado.
- Riesgo de alucinacion elevado por el tamano (271M) y por la ausencia de evaluaciones publicadas.
- Idiomas soportados no declarados: el rendimiento fuera del idioma dominante del corpus (no especificado) es incierto.
- Licencia no disponible: no queda claro si se permite el uso comercial; debe consultarse al autor antes de cualquier despliegue productivo.
- Requiere ejecutar codigo remoto (`trust_remote_code=True`), lo que implica revisar el codigo del repositorio antes de cargar los pesos en un entorno de confianza.
- No se publican resultados de benchmarks ni evaluacion de sesgos.
- La ventana de 8K es una inferencia del nombre del modelo; el soporte efectivo de 8192 tokens no esta verificado y puede degradar antes.
- No dispone de formatos GGUF ni conversion a motores de inferencia comunes, lo que limita el despliegue en produccion.
- El repositorio incluye un archivo `training_provenance.json` del que no se proporciona contenido; la composicion exacta del dataset de 103B tokens no es verificable con la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-271m-8k-103b-rd0p4
- Paper: no disponible
- Blog: no disponible
- Repositorio de codigo: no disponible
- Demo: no disponible
