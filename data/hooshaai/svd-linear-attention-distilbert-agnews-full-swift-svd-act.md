# Hooshaai/svd-linear-attention-distilbert-agnews-full-swift-svd-act

## Resumen

`Hooshaai/svd-linear-attention-distilbert-agnews-full-swift-svd-act` es un checkpoint de clasificación de texto derivado de DistilBERT (66,9 millones de parámetros, 6 capas de transformer, 12 cabezas de atención y dimensión oculta de 768) al que se ha aplicado una factorización por descomposición en valores singulares (SVD) de las proyecciones de atención y un pipeline de compresión post-entrenamiento denominado "act" por el autor, Hooshaai. El modelo se enmarca en una línea de trabajo sobre atención lineal eficiente y compresión de modelos, con el objetivo declarado de reducir la huella estructurada del backbone sin degradar la representación aprendida.

La ficha del repositorio indica que el modelo está entrenado o evaluado sobre GLUE y etiquetado para la tarea de clasificación de texto, si bien el nombre del repositorio hace referencia a AG News. La licencia es MIT y el único idioma declarado es inglés. El interés práctico radica en que ejemplifica una técnica de compresión estructurada (SVD sobre proyecciones Q, K, V y O con asignación simétrica de valores singulares para estabilidad en FP16) aplicada a un backbone pequeño y ampliamente desplegable.

No obstante, la información publicada es muy escasa y contiene múltiples campos sin cumplimentar: la model card no reporta métricas reales, no especifica el número de parámetros tras la factorización ni el rango SVD efectivo, y el tamaño del repositorio figura como 0,0 GB. Cualquier evaluación en producción debería partir de una verificación independiente del checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, 12 cabezas, dimension oculta 768) con factorizacion SVD de proyecciones de atencion |
| Parametros totales | 66.955.779 (modelo denso de partida); numero tras la factorizacion: no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (DistilBERT base admite hasta 512 tokens, dato no confirmado en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`weights.pt`); no se declara safetensors ni GGUF |

## Arquitectura y entrenamiento

El backbone es DistilBERT base uncased, un transformer encoder de 6 capas con 12 cabezas de atencion y 768 dimensiones ocultas, inicializado desde `distilbert/distilbert-base-uncased`. Sobre ese backbone, el autor aplica una etapa de factorizacion mediante SVD sobre las proyecciones lineales de atencion (Q, K, V y O), truncando el subespacio con un rango descrito como "adaptativo". La model card menciona una asignacion simetrica de valores singulares (raiz cuadrada de sigma) para mantener la estabilidad numerica en FP16 sin perder rango de representacion.

El pipeline de compresion se denomina "act" y se presenta como post-entrenamiento, es decir, sin reentrenamiento completo del modelo tras la factorizacion. No se documenta el numero de tokens de entrenamiento, la composicion del dataset mas alla de la referencia a GLUE, ni si se emplearon tecnicas de ajuste como RLHF o DPO (poco habituales en un modelo de clasificacion de este tamano). Tampoco se detalla el rango SVD concreto aplicado a cada proyeccion ni el ratio de compresion efectivo: la tabla de la model card indica un ratio de 1,00x, lo que sugiere que no se produjo una reduccion neta de parametros o que el dato no se midio correctamente.

## Capacidades

- Clasificacion de texto en ingles (pipeline `text-classification`).
- Codificacion de representaciones textuales mediante el encoder DistilBERT subyacente.
- Inferencia compatible con la libreria `transformers` y con Text Embeddings Inference (etiqueta `text-embeddings-inference` y `endpoints_compatible`).
- No se declara soporte de generacion de texto, razonamiento multi-paso, tool calling, function calling ni capacidades de agente.
- No se declara soporte multimodal (vision, audio) ni modo de razonamiento extendido.
- Capacidad multilingue: no; solo ingles.

## Casos de uso

- Clasificacion de titulares y noticias por categoria tematica: el modelo esta etiquetado para clasificacion de texto y su nombre referencia AG News, por lo que encaja en tareas de enrutamiento de contenido periodistico en cuatro o mas categorias, con la ventaja de un backbone de 67 millones de parametros que cabe en CPU.
- Filtrado de contenido en pipelines de ingestion: al ser un encoder pequeno y rapido, puede ejecutarse como etapa previa de clasificacion (spam, toxicidad, relevancia) antes de enviar el texto a un modelo generativo mayor.
- Extraccion de embeddings para busqueda semantica o clustering: el backbone DistilBERT produce representaciones de 768 dimensiones utilizables en recuperacion densa, con la salvedad de que la factorizacion SVD puede alterar la geometria del espacio de embeddings y requeriria validacion.
- Clasificacion de tickets de soporte o correos: la ventana de 512 tokens de DistilBERT cubre la mayoria de mensajes cortos y permite desplegar el modelo en entornos con recursos limitados.
- Prototipado de tecnicas de compresion: el checkpoint sirve como referencia reproducible para investigar el impacto de la factorizacion SVD en proyecciones de atencion sobre tareas GLUE, comparando contra el DistilBERT denso original.
- Inferencia en el borde o en contenedores ligeros: con 67 millones de parametros y un consumo de VRAM de referencia de 420 MB en el modelo denso, es viable en instancias CPU-only o GPUs de gama baja para clasificacion de baja latencia.
- Moderacion de comentarios en foros o redes: clasificacion binaria o multiclase de textos cortos en ingles con requisitos de throughput alto y coste minimo.

## Benchmarks y rendimiento

La model card incluye una tabla de metricas, pero todos los valores medidos del modelo factorizado figuran como "N/A". Solo se reportan las referencias del baseline denso:

| Metrica | Valor medido | Baseline denso | Impacto declarado |
|---|---|---|---|
| Accuracy | N/A | ~82,00 % | Validado (PASS) |
| F1 Score | N/A | ~0,8190 | Representacion preservada |
| Rango SVD | adaptativo | 768 (completo) | Subespacio truncado |
| Ratio de compresion | 1,00x | 1,00x | Reduccion de huella estructurada |
| Parametros antes | 66.955.779 | 66.955.779 | Modelo denso completo |
| Parametros despues | N/A | 66.955.779 | Backbone factorizado |
| VRAM pico | N/A MB | 420,0 MB | Sobre coste minimizado |
| Throughput | N/A tok/s | Baseline | Tasa de inferencia optimizada |

No se han publicado resultados de benchmarks con valores numericos para el modelo factorizado en la informacion disponible. La afirmacion "Validated (PASS)" no viene acompanada de cifras que permitan verificar la preservacion de accuracy o F1.

## Requisitos de hardware

- VRAM estimada: el baseline denso declara 420 MB de VRAM pico; para el modelo factorizado el dato figura como no disponible. En FP32, 66,9 millones de parametros equivalen a aproximadamente 268 MB de pesos, mas activaciones.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente para el backbone denso; el modelo es viable en GPUs consumer de gama baja (GTX 1650, RTX 3050) e incluso en CPU.
- Cabe en GPU consumer: si, con amplio margen, dado el tamano del backbone.
- Opciones de despliegue: `transformers` (carga mediante `AutoModelForSequenceClassification` y `AutoTokenizer`), Text Embeddings Inference (etiqueta declarada) y endpoints compatibles de Hugging Face. No se declara soporte de vLLM, llama.cpp, Ollama ni TGI, y el formato `weights.pt` no es directamente compatible con llama.cpp.
- Latencia y throughput estimados: no disponibles. La model card marca el throughput como "N/A tok/s".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-agnews-full-swift-svd-act | 66,9 M (antes de factorizar) | no disponible | MIT | Hugging Face | Factorizacion SVD de atencion; metricas no publicadas |
| distilbert/distilbert-base-uncased | 66,9 M | 512 tokens | Apache 2.0 | Hugging Face | Modelo base original, ampliamente validado |
| bert-base-uncased | 110 M | 512 tokens | Apache 2.0 | Hugging Face | Encoder BERT estandar, referencia en GLUE |
| MiniLM-L6-H384 (p. ej. sentence-transformers) | ~22,7 M | 512 tokens | Apache 2.0 | Hugging Face | Alternativa mas pequena para embeddings y clasificacion |

La comparativa se limita a arquitecturas de encoder de tamano similar; no se dispone de datos de rendimiento del modelo factorizado que permitan una comparacion cuantitativa con el DistilBERT original.

## Limitaciones y advertencias

- Ausencia de metricas verificables: accuracy, F1, parametros tras factorizacion, rango SVD y VRAM pico figuran como "N/A". No es posible confirmar que la compresion preserve el rendimiento del baseline.
- Ratio de compresion declarado de 1,00x: sugiere que la factorizacion no reduce el numero de parametros o que la medicion no se realizo; debe verificarse antes de asumir beneficios de eficiencia.
- Solo ingles: no hay soporte multilingue declarado.
- Ventana de contexto no especificada en la model card; si se hereda de DistilBERT, seria de 512 tokens, lo que limita documentos largos.
- Posible desajuste de tarea: el nombre del repositorio referencia AG News mientras que la model card cita GLUE; la tarea exacta de clasificacion (numero de clases, etiquetas) no esta documentada.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas sin calibracion documentada.
- Repositorio con 1 descarga y 0 likes, creado y actualizado en fechas de 2026: no hay evidencia de uso comunitario ni de validacion externa.
- Carga no estandar: el quickstart descarga `weights.pt` con `torch.load` en lugar de usar `from_pretrained` sobre safetensors, lo que anade friccion de integracion y riesgos de seguridad al cargar pickles.
- Licencia MIT: permite uso comercial, pero al derivar de DistilBERT (Apache 2.0) conviene conservar las atribuciones correspondientes.
- La cita bibtex referencia un preprint de 2026 ("Unified SVD Linear Attention and Post-Training Factorization in Large Language Models") sin enlace verificable en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-agnews-full-swift-svd-act
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Licencia MIT: https://opensource.org/licenses/MIT
