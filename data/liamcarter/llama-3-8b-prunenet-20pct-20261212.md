# LiamCarter/Llama-3-8B-PruneNet-20pct-20261212

## Resumen
Llama-3-8B-PruneNet-20pct-20261212 es un checkpoint derivado de meta-llama/Meta-Llama-3-8B al que se ha aplicado una poda estructurada del 20 % mediante el metodo PruneNet, en su variante de linea base original. El modelo lo publica el usuario LiamCarter en Hugging Face como referencia reproducible de un experimento de poda, no como un modelo afinado para tareas concretas. El checkpoint resultante conserva 6.902.517.760 parametros, frente a los 8.030 millones del Llama 3 8B original, lo que confirma que la reduccion efectiva ronda el 14 % del total de pesos pese a que la tasa nominal solicitada fuera del 20 %.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, sin evaluacion publicada ni reparacion posterior a la poda. Resulta util para quien quiera reproducir o comparar tecnicas de pruning estructurado sobre la arquitectura Llama 3, pero no esta pensado para despliegue en produccion. La model card documenta el proceso de poda con marcas de tiempo en hora de Pekin (inicio 2026-12-12 20:04:17+08:00, fin 20:30:37+08:00, 1580 segundos de ejecucion) y remite a un fichero provenance.json para la revision exacta del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de Llama 3 (herencia del modelo base; no se detalla configuracion tras la poda) |
| Parametros totales | 6.902.517.760 (segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3 8B soporta 8192 tokens) |
| Tipos de cuantizacion | No disponible; solo se distribuyen pesos en safetensors en precision original |
| Idiomas soportados | No disponible en los metadatos del Hub (el modelo base declara soporte para 8 idiomas oficiales) |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | Safetensors fragmentado (checkpoint de Transformers) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de Llama 3 8B: un transformer decoder-only denso con atencion por grupos (GQA), normalizacion RMSNorm y activaciones SwiGLU, entrenado originalmente por Meta sobre del orden de 15 billones de tokens. Sobre esa base, el autor aplica una poda estructurada con el metodo PruneNet en su configuracion de linea base original, solicitando una tasa nominal del 20 %. La operacion se ejecuto en 1580 segundos y produjo un checkpoint de Transformers en safetensors fragmentados de 13,8 GB.

No hay informacion sobre el criterio exacto de seleccion de canales o cabezas podadas, ni sobre si se aplico reentrenamiento o destilacion posterior. La model card indica explicitamente que se trata de la linea base original sin reparacion tras la poda ("no post-pruning repair"), lo que implica que no hubo ajuste fino de recuperacion. Tampoco se documentan datos de entrenamiento adicionales, RLHF, DPO ni innovaciones tecnicas mas alla del propio procedimiento de poda. El porcentaje nominal del 20 % puede diferir de la fraccion real de parametros eliminados, como reconoce la propia model card; en este caso la reduccion efectiva es de aproximadamente 1.130 millones de parametros, es decir, cerca del 14 % de los 8.030 millones del modelo original.

## Capacidades
- Generacion de texto autoregresiva en el mismo dominio que el modelo base Llama 3 8B, aunque con calidad degradada por la poda sin reparacion.
- Razonamiento, codigo y matematicas: capacidades heredadas del modelo base, pero sin evaluacion publicada que cuantifique la perdida.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible; depende de que la poda no haya degradado el formato de chat de Llama 3.
- Soporte de agentes y razonamiento multi-paso: no verificado.
- Capacidades multilingues: no disponibles en los metadatos; el modelo base declara 8 idiomas.
- Capacidades especiales: ninguna adicional; no hay modo thinking, vision ni audio.
- Carga mediante AutoModelForCausalLM y AutoTokenizer de Transformers.

## Casos de uso
- Reproduccion de experimentos de poda estructurada: el checkpoint sirve como referencia de linea base para comparar metodos de pruning sobre Llama 3 8B, gracias a que la model card documenta tiempos, tasa nominal y provenance.json con la revision del modelo base.
- Investigacion academica sobre compresion de modelos: util para medir la caida de perplejidad y de benchmarks tras eliminar aproximadamente el 14 % de los parametros sin reparacion posterior.
- Estudio de escalado de hardware: al reducir el peso en disco a 13,8 GB en safetensors, permite probar cargas en GPUs con menos VRAM que las necesarias para el Llama 3 8B completo, siempre en entornos de laboratorio.
- Validacion de pipelines de evaluacion: como checkpoint intermedio para comprobar que los arneses de evaluacion (lm-evaluation-harness, etc.) funcionan correctamente con pesos podados y configuraciones de Transformers.
- Comparacion de estrategias de reparacion: punto de partida para aplicar tecnicas de recuperacion (ajuste fino breve, destilacion del modelo original) y medir la ganancia obtenida frente a la linea base sin reparar.
- Docencia sobre pruning: ejemplo real y trazable de un proceso de poda estructurada con marcas de tiempo y tasa nominal declarada, adecuado para explicar la diferencia entre tasa nominal y reduccion efectiva de parametros.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en precision original (fp16/bf16): en torno a 14-16 GB solo para pesos, mas la cache KV y overhead del runtime; el repo ocupa 13,8 GB en safetensors.
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 7-8 GB de pesos; con 4 bits, alrededor de 4 GB, aunque no se distribuyen versiones cuantizadas oficiales.
- GPU recomendadas para precision completa: A100 40 GB, H100 80 GB o L40S 48 GB para servir con margen de contexto.
- GPU de consumo: cabe en una RTX 4090 (24 GB) en fp16/bf16 con contexto moderado; en GPUs de 12-16 GB requeriria cuantizacion.
- Opciones de despliegue: Transformers (via AutoModelForCausalLM, segun la model card); vLLM, llama.cpp, Ollama o TGI no estan confirmados para este checkpoint, aunque al ser un checkpoint de Transformers deberia poder convertirse a GGUF con las herramientas habituales.
- Latencia y throughput: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-8B-PruneNet-20pct-20261212 | 6.902.517.760 | No disponible (base: 8192) | No disponible | llama3 | Hugging Face, 0 descargas |
| meta-llama/Meta-Llama-3-8B | 8.030 millones | 8192 | Si, publicado por Meta | llama3 | Hugging Face, ampliamente usado |
| Llama-3.1-8B | 8.030 millones | 131072 | Si, publicado por Meta | llama3.1 | Hugging Face |
| Modelos podados equivalentes de la comunidad | Variable | Variable | Habitualmente no disponible | Segun base | Hugging Face, uso reducido |

La comparativa se limita al modelo base y a su sucesor de la familia Llama 3, ya que no se han identificado en la informacion proporcionada otros checkpoints de poda comparables con evaluacion publicada.

## Limitaciones y advertencias
- La poda se aplico sin reparacion posterior, por lo que es esperable una degradacion de calidad frente al Llama 3 8B original; no hay mediciones que la cuantifiquen.
- La tasa nominal del 20 % no coincide con la reduccion efectiva de parametros (aproximadamente 14 %), lo que puede inducir a error al comparar con otros trabajos.
- Riesgo de alucinacion incrementado respecto al modelo base por la perdida de capacidad, sin datos publicados que lo confirmen.
- Sesgos conocidos: hereda los sesgos del modelo base Llama 3 8B; no se ha realizado ninguna mitigacion adicional.
- Idiomas soportados no documentados en los metadatos del Hub; se asume el comportamiento del modelo base.
- Restricciones de licencia: la Llama 3 Community License impone condiciones de uso, incluida la politica de uso aceptable del modelo base; conviene revisar LICENSE, Notice y USE_POLICY.md del repositorio antes de cualquier uso comercial.
- El checkpoint no ha sido evaluado ni validado por terceros; con cero descargas y cero likes, no hay evidencia de uso en produccion.
- La model card esta parcialmente en chino e ingles; la informacion tecnica sobre el metodo PruneNet es escasa y no se detalla el algoritmo.
- No se garantiza compatibilidad con plantillas de chat, tool calling ni con pipelines de agentes sin verificacion previa.

## Enlaces
- Hugging Face: https://huggingface.co/LiamCarter/Llama-3-8B-PruneNet-20pct-20261212
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B
- Fichero de procedencia: https://huggingface.co/LiamCarter/Llama-3-8B-PruneNet-20pct-20261212/blob/main/provenance.json
- Licencia: https://huggingface.co/LiamCarter/Llama-3-8B-PruneNet-20pct-20261212/blob/main/LICENSE
- Aviso: https://huggingface.co/LiamCarter/Llama-3-8B-PruneNet-20pct-20261212/blob/main/Notice
- Politica de uso aceptable: https://huggingface.co/LiamCarter/Llama-3-8B-PruneNet-20pct-20261212/blob/main/USE_POLICY.md
