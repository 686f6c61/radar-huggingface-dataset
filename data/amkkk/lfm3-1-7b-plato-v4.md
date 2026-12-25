# amkkk/LFM3-1.7B-Plato-v4

## Resumen

LFM3-1.7B-Plato-v4 es un checkpoint derivado de LiquidAI/LFM3-1.7B publicado por el usuario amkkk dentro de la coleccion "UnSlopping AI: WSP & Pure Plato's Key". El modelo aplica una edicion de pesos en el espacio de parametros (weight-space programming) guiada por un modelo profesor, amkkk/AMKemma-3.3-Write, que a su vez deriva de google/gemma-4-E2B-it. El objetivo declarado es ajustar el estilo de escritura del modelo base sin reentrenamiento tradicional.

La propuesta tecnica es poco convencional: todas las ediciones de pesos se calculan sin gradientes, en modo `torch.inference_mode()`, sin optimizadores, sin datos de estilo del lado del objetivo y sin acceso al detector durante la seleccion de candidatos. Se modifican 25 tensores que suman 290,82 millones de coordenadas sobre un modelo de 1.728.801.536 parametros. El resultado reportado por el autor es una mejora marcada en metricas de estilo de escritura (reduccion de negritas y formato de documento, menor divergencia Jensen-Shannon frente a referencia humana) con impacto minimo en capacidades de razonamiento y codigo.

Es relevante para desarrolladores e investigadores interesados en tecnicas de edicion de pesos sin gradientes, en la familia de modelos LFM3 de Liquid AI (arquitectura hibrida conv+attention) y en evaluar hasta que punto se puede reprogramar el estilo de un modelo de 1,7B sin degradar sus capacidades funcionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida conv+attention (`conv_hybrid`), familia LFM3 |
| Parametros totales | 1.728.801.536 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; el repo contiene pesos en `safetensors` en `bfloat16` |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | `safetensors` (repo de 3,5 GB, `torch_dtype=torch.bfloat16`) |
| Modelo base | LiquidAI/LFM3-1.7B |
| Modo de derivacion | Edicion en espacio de pesos sin gradientes (WSP), receta Pure Plato v4i / v4_ray3 |
| Tensiones editadas | 25 tensores, 290,82 M de coordenadas, prefijo SHA-256 `dcc1908f445e2370` |
| Libreria | transformers (requiere `trust_remote_code` por `custom_code`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de LiquidAI/LFM3-1.7B, descrita por el autor como `conv_hybrid`, es decir, una combinacion de capas convolucionales y de atencion. No se detallan en la model card ni el numero de capas, ni la dimension de los estados ocultos, ni la ventana de contexto, ni la composicion del dataset original de entrenamiento del modelo base.

Sobre ese base, el checkpoint aplica la receta "Pure Plato v4", variante v4i con v4_ray3, que incluye `bpe_contraction_apostrophe_shield`, omite las capas convolucionales (`skip conv`) y usa un esquema de ray de dos pasos. El proceso de edicion se ejecuta integramente en `torch.inference_mode()`: se declaran cero llamadas a `.backward()`, cero optimizadores, cero datos de estilo del lado del objetivo y una seleccion de candidatos "100% detector-blind". El profesor que guia las ediciones es amkkk/AMKemma-3.3-Write, a su vez un WSP sobre google/gemma-4-E2B-it. No se aportan detalles adicionales sobre el algoritmo de transferencia, el numero de pasos de busqueda ni el coste computacional del proceso.

## Capacidades

- Generacion de texto en modo conversacional y de escritura creativa, con especial enfasis declarado en calidad estilistica del texto.
- Razonamiento y conocimiento general, con MMLU y ARC practicamente invariantes respecto al modelo base.
- Matematicas de nivel escolar, con GSM8K ligeramente por debajo del base (79,8% frente a 81,1%).
- Soporte de function calling / tool calling, evaluado con BFCL Macro (81,9% en modo thinking-off, 85,3% en thinking-on).
- Capacidades de seguimiento de instrucciones medidas con IFEval, con una mejora declarada de +2,5 pp en modo thinking-on.
- Modo dual: el autor reporta telemetria para thinking-off y thinking-on. En el modo thinking-on se menciona la etiqueta `lfm3_official` con temperatura 0,1 y la etiqueta `lfm3_stem` con temperatura 1,0.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de prosa y contenido editorial: el checkpoint esta orientado a reducir artefactos de formato que degradan la legibilidad (negritas y encabezados de documento pasan de 2,17 a 0,16 en la metrica Bold/Doc). Se usaria con `T=1.0, top_p=0.95`, ajuste que el propio autor recomienda para prosa natural frente al modo casi-greedy `T=0.1`.
- Limpieza estilistica de respuestas en asistentes conversacionales: si un asistente produce listas excesivas o negritas no deseadas, este checkpoint puede desplegarse como alternativa al modelo base sin cambiar el pipeline de inferencia.
- Evaluacion de tecnicas WSP sin gradientes en investigacion: sirve como caso de estudio reproducible para medir cuanto se puede modificar el estilo de un modelo de 1,7B editando solo 25 tensores y 290,82 M de coordenadas.
- Routing y ejecucion de herramientas en agentes ligeros: con BFCL Macro del 81,9% en thinking-off, puede actuar como modelo de planificacion de bajo coste en pipelines de function calling donde no se requiere un modelo de decenas de miles de millones de parametros.
- Despliegue en entornos con presupuesto de VRAM reducido: al ser un modelo de 1,7B en `bfloat16` (repo de 3,5 GB), cabe en GPUs de consumo, lo que permite usar una version de estilo afinado donde no es viable servir modelos mayores.
- Generacion de borradores documentados para revision humana: la reduccion reportada de la metrica EditLens-3B (de 62,9 a 12,5 en datos no vistos, con suelo de referencia humano en 5,00) lo hace adecuado para flujos donde un editor humano posprocesa texto generado.
- Experimentacion con modo thinking-on para tareas de razonamiento e instrucciones: el propio autor reporta mejor IFEval (+2,5 pp) y BFCL del 85,3% en modo thinking-on con `T=0.1`, util en tareas de seguimiento estricto de instrucciones.

## Benchmarks y rendimiento

Datos reportados por el autor del modelo (comparativa Base -> Pure Plato v4, thinking-off, 8/8):

| Metrica | Base | Pure Plato v4 | Notas |
|---|---|---|---|
| MMLU | 52,6% | 52,5% | Variacion de -0,1 pp |
| ARC | 67,5% | 67,7% | Variacion de +0,2 pp |
| GSM8K | 81,1% | 79,8% | Variacion de -1,3 pp |
| BFCL Macro | 81,8% | 81,9% | Variacion de +0,1 pp |
| H2 JSD | 0,137 | 0,096 | Referencia humana: 0,0477 |
| Bold / Doc | 2,17 | 0,16 | Menor es mejor |
| GingerNut P(H) | 7,3% | 35,6% | Referencia humana: 87,24% |
| EditLens-3B (no visto) | 62,9 | 12,5 | Referencia no vista: 5,00% |

Modo thinking-on (`lfm3_official`, T=0,1), segun el autor: BFCL se mantiene en 85,3% (100% cerrado), IFEval mejora +2,5 pp, Bold pasa de 19,9 a 2,50 y GingerNut P(H) de 5,8% a 8,0%. Con `lfm3_stem` (T=1,0, n=40), las trazas no vacias completadas alcanzan 30,1% en GingerNut y 17,4% en EditLens.

No hay datos de benchmark adicionales a los publicados en la model card. Los resultados no incluyen comparaciones frente a modelos alternativos de otro autor.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3,5 GB en `bfloat16`, correspondientes al tamano del repo de pesos; con cuantizacion a 8 bits cabria anticipar en torno a 1,8 GB y a 4 bits en torno a 1,0 GB, aunque el autor no publica pesos cuantizados ni cifras verificadas.
- GPU recomendadas: el modelo cabe con holgura en GPU de consumo como RTX 3090, RTX 4070 Ti, RTX 4090 o incluso tarjetas de 8 GB en cuantizacion de 8 bits o inferior. Para despliegue en servidor, cualquier A10G, L4, A100 o H100 es ampliamente suficiente.
- Cabe en consumer GPU: si, previsiblemente en tarjetas con 6-8 GB o mas en `bfloat16` y en tarjetas de 4-6 GB con cuantizacion, a falta de datos oficiales.
- Opciones de despliegue: la model card utiliza `transformers` con `AutoModelForCausalLM` y `trust_remote_code` por requerir codigo personalizado. No se mencionan pesos GGUF ni repositorios preparados para vLLM, llama.cpp, Ollama o TGI; la compatibilidad de esos motores depende de que soporten la arquitectura `conv_hybrid` de LFM3.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento comparable | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| amkkk/LFM3-1.7B-Plato-v4 | 1,73 B | No disponible | MMLU 52,5%, GSM8K 79,8%, BFCL 81,9% (autor) | No disponible | Hugging Face, descargas 0, likes 0 |
| LiquidAI/LFM3-1.7B (base) | 1,73 B | No disponible | MMLU 52,6%, GSM8K 81,1%, BFCL 81,8% (autor) | No disponible en la ficha | Hugging Face |
| amkkk/AMKemma-3.3-Write | No disponible | No disponible | Profesor WSP sobre google/gemma-4-E2B-it | No disponible | Hugging Face |

El unico punto de comparacion con cifras es el modelo base, y ahi la diferencia se concentra en metricas de estilo: la ganancia funcional es nula o marginal y la unica perdida apreciable es GSM8K, con 1,3 pp. Frente a alternativas de otros autores (por ejemplo modelos de 1-3 B de la familia Qwen, Llama o Gemma) no hay datos comparativos en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. La model card no documenta evaluaciones de sesgo demografico ni toxicos.
- Riesgo de alucinacion: no se aportan mediciones especificas; al derive de un modelo de 1,7 B, la capacidad de conocimiento factual es limitada (MMLU 52,5%), lo que aumenta el riesgo de respuestas plausibles pero incorrectas en dominios especializados.
- Calidad estilistica aun lejos de referencia humana: el autor declara GingerNut P(H) de 35,6% frente a una referencia humana de 87,24%, y H2 JSD de 0,096 frente a 0,0477. Es decir, la mejora es real pero no se alcanza el nivel humano.
- Aviso explicito del autor sobre la temperatura: el uso casi-greedy (`T=0.1`) comprime la entropia lexica incluso en el profesor AMKemma 3.3 (de 81,3% a 22,1%), y recomienda `T=1.0, top_p=0.95` para prosa natural.
- Restricciones de licencia: no disponibles. Al derivar de LiquidAI/LFM3-1.7B, las condiciones de uso comercial dependen de la licencia del modelo base, que no aparece en la informacion proporcionada; conviene verificarla antes de cualquier uso productivo.
- Idiomas: no se especifican. No hay garantia de comportamiento en castellano u otros idiomas distintos del ingles.
- Modelo con codigo personalizado (`custom_code`): requiere `trust_remote_code=True` y puede no cargarse con bibliotecas de inferencia de terceros sin soporte explicito de la arquitectura `conv_hybrid`.
- Reputacion y soporte: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia externa de validacion de los resultados reportados por el autor.
- Reproducibilidad: los benchmarks los publica unicamente el autor del checkpoint y no se acompanan de codigo de evaluacion ni de semillas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amkkk/LFM3-1.7B-Plato-v4
- Coleccion UnSlopping AI (WSP y Pure Plato's Key): https://huggingface.co/collections/amkkk/unslopping-ai-wsp-and-pure-platos-key-6b2eab46e7f229f19a120e5c
- Profesor WSP: https://huggingface.co/amkkk/AMKemma-3.3-Write
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Modelo original del profesor: https://huggingface.co/google/gemma-4-E2B-it
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
