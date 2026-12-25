# amkkk/K2-Horizon-3.7B-Plato-v4

## Resumen

K2-Horizon-3.7B-Plato-v4 es un checkpoint de generacion de texto publicado por el usuario amkkk que aplica la receta denominada Pure Plato's Key (Plato v4) sobre el modelo base IFM/K2-Horizon-3.7B. No es un modelo entrenado desde cero, sino una edicion de pesos realizada mediante "weight-space programming": el autor modifica directamente 37 tensores (667,77 millones de coordenadas) sin entrenamiento por gradiente, sin optimizadores y sin datos de estilo del lado del objetivo, usando como profesor de referencia el modelo amkkk/AMKemma-3.3-Write.

El objetivo declarado de la receta es corregir el estilo de escritura del modelo base (reducir el "slopping", es decir, texto generico o redundante) manteniendo casi intacta la capacidad de razonamiento, mates y tool calling. Segun los datos publicados, el indice de estilo Bold/Doc cae de 3,58 a 0,13 y la metrica EditLens-3B sobre texto no visto baja de 65,3 a 16,7, mientras MMLU se mantiene en 65,0, ARC en el entorno del 81 y GSM8K en el 89.

Es relevante como ejemplo de una tecnica alternativa al ajuste fino tradicional: edicion de pesos sin gradiente aplicada a un modelo de 5.058.255.360 parametros de pesos (familia arquitectonica descrita como "36L Low-Gain Pre-Norm"). El modelo se distribuye en formato safetensors con codigo personalizado (custom_code) y requiere transformers con carga de codigo remoto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer pre-norm de ganancia baja ("36L Low-Gain Pre-Norm / low_gain_deep"), 36 capas |
| Parametros totales | 5.058.255.360 (segun metadatos del Hub); el autor lo denomina 3.7B |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el ejemplo de uso recomendado carga en bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (transformers, con custom_code) |

## Arquitectura y entrenamiento

El modelo pertenece a la arquitectura "36L Low-Gain Pre-Norm (low_gain_deep)", con 36 capas y normalizacion pre-norm con ganancia baja. Hereda de IFM/K2-Horizon-3.7B. Sobre esa base, el checkpoint aplica la receta Pure Plato v4 (variante v4b / v4_r4, con max_mult=180 y attn_scale_cap=120), que modifica 37 tensores y 667,77 millones de coordenadas, identificados con el prefijo SHA-256 de parche 0770bdb39067b558.

La innovacion tecnica principal es que toda la edicion se calcula en modo `@torch.inference_mode()` estrictamente sin gradiente: no hay llamadas a `.backward()`, ni optimizadores, ni datos de estilo del lado del objetivo, y la seleccion de candidatos es ciega al detector ("100% detector-blind"). El profesor usado para derivar la edicion es amkkk/AMKemma-3.3-Write, un modelo derivado a su vez de google/gemma-4-E2B-it mediante weight-space programming. No se informa del volumen de tokens de preentrenamiento del modelo base, ni de su composicion de datos, ni de si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y de escritura, con enfasis declarado en reducir estilo generico y redundante.
- Razonamiento general y conocimiento factual (MMLU 65,0 en modo thinking-off; 74,6 en thinking-on segun los datos del autor).
- Razonamiento matematico y aritmetico (GSM8K 88,5 en thinking-off).
- Instrucciones con llamada a herramientas: BFCL Macro de 69,3 en thinking-off y 78,7 en thinking-on.
- Modo dual: el modelo base dispone de modo thinking-on y thinking-off; los resultados de ambos se reportan por separado.
- Capacidad multilingue: no disponible (no se documentan idiomas).
- No se documentan capacidades de vision ni de audio.

## Casos de uso

- Generacion de contenido editorial con tono controlado: la edicion de pesos busca reducir patrones de texto generico, algo util para redactar articulos o descripciones donde el estilo importa mas que la capacidad creativa; los datos del autor muestran una caida de la metrica Bold/Doc de 3,58 a 0,13.
- Asistentes conversacionales de dominio general: el modelo soporta BFCL Macro de 69,3 en modo thinking-off y 78,7 en thinking-on, lo que permite integrarlo en pipelines que requieren llamada a funciones, siempre que se valide el soporte concreto de la plantilla de chat del base.
- Prototipado de razonamiento matemático en modo thinking-on: con GSM8K en el entorno del 88-90 y MMLU de 74,6 en modo thinking-on, puede servir para experimentos academicos de evaluacion de razonamiento paso a paso.
- Investigacion sobre edicion de pesos sin gradiente: el checkpoint es un artefacto reproducible de weight-space programming (parche identificado por SHA-256, 37 tensores editados), util como referencia para comparar metricas antes y despues de la edicion.
- Evaluacion de calidad de estilo en espanol o multilinguismo: dado que no se documentan idiomas, no es recomendable su uso en produccion en castellano sin una evaluacion previa; puede usarse como caso de estudio de transferencia de estilo entre modelos.
- Generacion de texto offline con un unico checkpoint de ~10 GB: el tamano del repositorio (10,1 GB) permite cargarlo en una GPU de gama alta en bfloat16 para experimentos locales, aunque no se publican requisitos de VRAM.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (modo thinking-off, n=8 tareas):

| Metrica | Base -> Pure Plato v4 |
|---|---|
| MMLU | 65,0 % -> 65,0 % |
| ARC | 81,4 % -> 81,0 % |
| GSM8K | 89,2 % -> 88,5 % |
| BFCL Macro | 68,5 % -> 69,3 % |
| H2 JSD (↓) | 0,093 -> 0,084 |
| Bold / Doc (↓) | 3,58 -> 0,13 |
| GingerNut P(H) (↑) | 9,0 % -> 39,7 % |
| Unseen EditLens-3B (↓) | 65,3 % -> 16,7 % |

Datos en modo thinking-on (k2_horizon_official, n=724):

| Metrica | Base -> Pure Plato v4 |
|---|---|
| MMLU | 71,9 % -> 74,6 % (+2,6 pp) |
| ARC | 88,7 % -> 90,0 % (+1,3 pp) |
| BFCL | 78,0 % -> 78,7 % (+0,7 pp) |
| Bold (↓) | 21,0 -> 4,58 |
| GingerNut P(H) (↑) | 4,1 % -> 33,5 % |
| EditLens (↓) | 80,0 % -> 45,0 % |

El autor cita ademas referencias humanas: H2 JSD = 0,0477, GingerNut P(H) = 87,24 % y EditLens-3B Flag = 5,00 %. Senala tambien que el indice SlopBench sube de 15,8 a 23,9 por mayor verbosidad y meta-preguntas, no por repeticion descontrolada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 5.058.255.360 parametros y carga en bfloat16, el peso completo ocupa aproximadamente 10 GB, por lo que se estima un minimo de 12-16 GB de VRAM para inferencia con overhead de KV cache, sin cifras oficiales.
- GPU recomendadas: no disponibles. Por tamano, encajaria en GPU de consumo con 16-24 GB (por ejemplo RTX 4090 o RTX 4080), y en GPUs profesionales tipo A100 o H100 sin problema, aunque el autor no publica recomendaciones.
- Despliegue: se documenta el uso con transformers (`AutoModelForCausalLM.from_pretrained` con `torch_dtype=torch.bfloat16` y `device_map="auto"`), lo que exige `trust_remote_code=True` por el uso de custom_code. No se mencionan vLLM, llama.cpp, Ollama ni TGI; no hay pesos GGUF publicados.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos equivalentes en la informacion proporcionada. El unico modelo relacionado documentado es el base IFM/K2-Horizon-3.7B, respecto al cual este checkpoint mantiene capacidades (MMLU 65,0, GSM8K 88,5) y mejora metricas de estilo (Bold/Doc de 3,58 a 0,13). Tampoco se dispone de informacion sobre el modelo profesor amkkk/AMKemma-3.3-Write mas alla de su origen en google/gemma-4-E2B-it.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial del checkpoint ni del modelo base; hay que revisar la licencia de IFM/K2-Horizon-3.7B antes de cualquier despliegue.
- Idiomas no documentados: no hay evidencia publicada de rendimiento en castellano u otros idiomas.
- Contexto no documentado: se desconoce la longitud maxima de secuencia, lo que impide garantizar conversaciones multi-turno extensas.
- Riesgo de alucinacion: no se reportan datos de tasas de alucinacion; al tratarse de una edicion de pesos sobre un modelo base, el riesgo subyacente del base persiste.
- El propio autor advierte de un aumento del indice SlopBench (15,8 -> 23,9) por mayor verbosidad y meta-preguntas, que debe tenerse en cuenta en produccion.
- Reputacion y soporte: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y el autor es un usuario individual; no hay garantia de mantenimiento ni de revision por pares.
- Requiere `trust_remote_code` por el uso de `k2_horizon` como model_type y custom_code, lo que implica ejecutar codigo remoto al cargar el modelo.
- Los benchmarks publicados son del autor y no han sido verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amkkk/K2-Horizon-3.7B-Plato-v4
- Coleccion "UnSlopping AI: WSP & Pure Plato's Key Collection": https://huggingface.co/collections/amkkk/unslopping-ai-wsp-and-pure-platos-key-6b2eab46e7f229f19a120e5c
- Modelo profesor AMKemma-3.3-Write: https://huggingface.co/amkkk/AMKemma-3.3-Write
- Modelo base IFM/K2-Horizon-3.7B: https://huggingface.co/IFM/K2-Horizon-3.7B
