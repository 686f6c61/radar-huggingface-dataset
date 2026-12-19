# lindazeng979/gpt2-zh-124m

## Resumen

`gpt2-zh-124m` es un checkpoint de GPT-2 Small (124 millones de parametros) publicado por el usuario lindazeng979 como parte del proyecto "bilingual-llms", orientado al estudio de modelos de lenguaje bilingues ingles-chino. El repositorio contiene multiples ejecuciones de entrenamiento organizadas por condicion experimental y semilla (`<condition>/seed_<n>/`), incluyendo condiciones "solo ingles" del directorio `rerun_2026/` reentrenadas en diciembre de 2026.

El modelo sigue la arquitectura GPT-2 clasica (transformer decoder-only) y se distribuye en formato compatible con la libreria `transformers` de Hugging Face, con pesos y tokenizadores por subcarpeta. Su relevancia es principalmente academica: sirve como linea base controlada para experimentos de transferencia bilingue, tokenizacion y efectos de datos de entrenamiento en modelos pequenos.

El repositorio ocupa 9,1 GB, lo que indica que agrupa decenas de checkpoints y artefactos de entrenamiento, no un unico modelo. No se proporcionan datos de licencia, idiomas ni pipeline en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 Small) |
| Parametros totales | 124 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (GPT-2 estandar: 1024 tokens, no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el nombre y la descripcion sugieren ingles y chino) |
| Licencia | no disponible |
| Formato de pesos | pesos de Hugging Face `transformers` (safetensors o pytorch, no especificado) |

## Arquitectura y entrenamiento

La arquitectura corresponde a GPT-2 Small, un transformer decoder-only con 124 millones de parametros, atencion causal y embeddings posicionales aprendidos. El proyecto "bilingual-llms" organiza los checkpoints por condicion experimental y semilla, lo que sugiere un diseno de ablacion para comparar configuraciones de entrenamiento (por ejemplo, monolingue frente a bilingue, o distintas mezclas de datos).

Cada carpeta incluye el modelo final, su tokenizador, `trainer_state.json` con el registro de entrenamiento, los resultados de evaluacion guardados con la ejecucion y `run_info.json` con el nombre y la ubicacion originales de la ejecucion. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en ingles y, presumiblemente, chino (segun el nombre del modelo y la descripcion del proyecto).
- Modelado de lenguaje causal y continuacion de texto.
- Fine-tuning sobre tareas especificas (clasificacion, generacion condicionada) dado su tamano reducido.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta modo de razonamiento extendido, vision ni audio.
- Capacidades multilingues limitadas por el tamano del modelo y por la ausencia de datos confirmados sobre el corpus de entrenamiento.

## Casos de uso

- Linea base de investigacion en NLP bilingue: usar los distintos checkpoints (`<condition>/seed_<n>/`) para comparar el efecto de condiciones de entrenamiento sobre el rendimiento en ingles y chino, aprovechando que cada carpeta incluye su `trainer_state.json` y resultados de evaluacion.
- Experimentos de tokenizacion: analizar como distintos tokenizadores afectan la eficiencia y la calidad en chino frente a ingles con un modelo de 124M parametros.
- Fine-tuning academico de bajo coste: ajustar el modelo en tareas de clasificacion o generacion con datasets pequenos, ya que 124M parametros permiten entrenar en una unica GPU consumer.
- Reproducibilidad de experimentos: el repositorio conserva semillas, logs y `run_info.json`, lo que facilita replicar resultados de investigacion sobre mezclas de datos.
- Prototipado educativo: demostrar el ciclo completo de carga con `AutoModelForCausalLM` y `AutoTokenizer` usando subcarpetas, util en cursos de transformers.
- Evaluacion de sesgos y degradacion linguistica: estudiar como un modelo pequeno entrenado en condiciones controladas pierde competencia en uno de los idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB de pesos mas overhead de activaciones y KV cache (del orden de 1-2 GB en total).
- VRAM estimada en fp16/bf16: aproximadamente 0,25 GB de pesos.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060 6GB, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: `transformers` (metodo documentado en la model card), y previsiblemente llama.cpp, Ollama o vLLM si se convierten los pesos, aunque no se documenta en la ficha.
- Latencia y throughput: no disponibles; con 124M parametros se esperan decenas o cientos de tokens por segundo en GPU consumer, pero no hay mediciones publicadas.
- Nota: el repositorio completo ocupa 9,1 GB, por lo que conviene descargar solo la subcarpeta deseada mediante `subfolder`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gpt2-zh-124m | 124M | no disponible | no disponible | Hugging Face (repo de investigacion) |
| GPT-2 Small oficial (openai-community/gpt2) | 124M | 1024 | MIT (segun el repositorio oficial) | Hugging Face |
| GPT-2 Medium | 355M | 1024 | MIT (segun el repositorio oficial) | Hugging Face |
| Qwen2.5-0.5B | 494M | 32K | Apache 2.0 | Hugging Face |

La comparativa se basa en caracteristicas publicas de los modelos alternativos; no hay datos de rendimiento de `gpt2-zh-124m` para comparar numericamente.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial permitido; hay que contactar con el autor antes de cualquier despliegue productivo.
- Modelo de investigacion con 0 descargas y 0 likes: no hay evidencia de validacion por la comunidad ni de mantenimiento.
- Tamano de 124M parametros: capacidad limitada de razonamiento, conocimiento factual y coherencia en contextos largos; no apto para tareas complejas de produccion.
- Riesgo de alucinacion alto en modelos de este tamano, especialmente fuera del dominio de entrenamiento.
- Idiomas y composicion del corpus no confirmados: el rendimiento real en chino depende de la condicion experimental concreta de cada subcarpeta.
- Longitud de contexto no documentada; si sigue la configuracion estandar de GPT-2, sera de 1024 tokens, insuficiente para documentos largos.
- El repositorio agrupa multiples ejecuciones; es imprescindible seleccionar la subcarpeta correcta para evitar cargar el checkpoint equivocado.
- No hay informacion sobre sesgos especificos ni sobre filtrado de datos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lindazeng979/gpt2-zh-124m
- GPT-2 Small oficial (referencia): https://huggingface.co/openai-community/gpt2
