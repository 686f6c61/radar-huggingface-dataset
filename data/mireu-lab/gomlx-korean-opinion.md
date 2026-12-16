# Mireu-Lab/gomlx-korean-opinion

## Resumen

GoMLX Korean Opinion (`ko_hub_cnn_relu`) es un conjunto de pesos entrenados con la libreria GoMLX para tres tareas de analisis de opinion en coreano: clasificacion de temas del corpus KLUE-YNAT, analisis de sentimiento del dataset NSMC y una taxonomia propia denominada Nuclear Feeling Checklist con 16 etiquetas. Lo desarrolla Mireu-Lab y se distribuye a traves de Hugging Face bajo licencia CC-BY-SA-4.0.

El modelo parte del checkpoint `leewaay/klue-roberta-base-klueNLI-klueSTS-MSL128`, un RoBERTa base afinado previamente sobre tareas KLUE (NLI y STS) con longitud maxima de secuencia de 128 tokens, y se reentrena con una cabeza CNN con activacion ReLU para las tareas de opinion. El repositorio ocupa 0,3 GB e incluye unicamente checkpoints, el vocabulario (`vocab.json`) y la taxonomia en YAML; el codigo de inferencia y entrenamiento reside en GitHub.

Su relevancia es limitada pero especifica: cubre un nicho poco atendido como es el opinion mining en coreano con una taxonomia emocional de 16 etiquetas, y lo hace con un runtime nativo en Go (GoMLX) en lugar de PyTorch, lo que facilita el despliegue en servicios escritos en Go sin dependencias de Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa base (encoder transformer) con cabeza CNN + ReLU para clasificacion; pesos en GoMLX |
| Parametros totales | No disponible (modelo base RoBERTa base, aproximadamente 110-125 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (segun el sufijo MSL128 del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Coreano (ko) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | Checkpoints GoMLX (directorio `checkpoints/relu_nlp`), `vocab.json` y taxonomia YAML |

## Arquitectura y entrenamiento

El modelo se construye sobre `leewaay/klue-roberta-base-klueNLI-klueSTS-MSL128`, un RoBERTa base preentrenado y afinado sobre las tareas KLUE de inferencia de lenguaje natural y similitud semantica textual, con una longitud maxima de secuencia de 128 tokens. Sobre ese encoder se anade una cabeza convolucional (`ko_hub_cnn_relu`, proveedor `ko_hub_cnn_relu`) con activacion ReLU, orientada a clasificacion de texto corto.

El entrenamiento cubre tres objetivos: clasificacion de topicos de KLUE-YNAT, sentimiento de NSMC y la Nuclear Feeling Checklist de 16 etiquetas. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta de los datasets, ni si se aplicaron tecnicas de RLHF o DPO (poco probable en un clasificador). Tampoco se detalla el esquema de congelacion de capas ni hiperparametros. El checkpoint de preentrenamiento KO-Hub se referencia en `checkpoints/ko_hub_pretrain`.

## Capacidades

- Clasificacion de topicos en coreano segun la taxonomia KLUE-YNAT.
- Analisis de sentimiento binario/polaridad sobre resenas coreanas (NSMC).
- Clasificacion emocional multi-etiqueta con 16 categorias (Nuclear Feeling Checklist).
- Opinion mining sobre texto corto en coreano (hasta 128 tokens).
- Inferencia nativa en Go mediante GoMLX, con backend por defecto `go`.
- No se documentan capacidades de generacion de texto, razonamiento multi-paso, tool calling, agentes, vision ni audio.

## Casos de uso

- Analisis de resenas de productos en coreano: el modelo clasifica polaridad (NSMC) sobre resenas cortas, adecuado para pipelines de moderacion o agregacion de opiniones en e-commerce con mercado coreano.
- Monitorizacion de sentimiento en redes sociales: con entradas de hasta 128 tokens, permite procesar publicaciones y comentarios individuales para detectar quejas o quejas recurrentes.
- Clasificacion de topicos de noticias y comentarios: la cabeza KLUE-YNAT asigna categorias tematicas a titulares y textos breves, util para enrutado automatico en agregadores.
- Deteccion de emociones finas en atencion al cliente: la taxonomia de 16 etiquetas permite etiquetar tickets o mensajes con matices emocionales mas alla de positivo/negativo.
- Servicios backend en Go sin Python: al ejecutarse con GoMLX y un backend Go, se integra directamente en microservicios Go existentes sin introducir un runtime de Python.
- Analisis de encuestas abiertas: clasificacion de respuestas cortas en coreano por tema y emocion para informes automatizados.
- Filtrado previo en pipelines de anotacion: preetiquetado de corpus coreanos para reducir el trabajo manual de anotadores humanos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repo (0,3 GB) y la arquitectura RoBERTa base, la inferencia en precision completa cabe holgadamente en GPUs consumer (menos de 2 GB en fp32 para pesos y activaciones de secuencias de 128 tokens).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; para lotes grandes en servidor, A100 o H100 no son necesarias pero acelerarian el throughput.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 2-4 GB de VRAM, e incluso en CPU para cargas moderadas.
- Opciones de despliegue: runtime GoMLX con backend `go` (documentado en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GoMLX Korean Opinion (`ko_hub_cnn_relu`) | No disponible (base RoBERTa base) | 128 tokens | Clasificacion de opinion en coreano (YNAT, NSMC, 16 emociones) | CC-BY-SA-4.0 | Hugging Face + GitHub |
| `leewaay/klue-roberta-base-klueNLI-klueSTS-MSL128` | RoBERTa base (~110-125 M, no confirmado) | 128 tokens | NLI y STS en coreano (KLUE) | No disponible | Hugging Face |
| Modelos KLUE-RoBERTa base genericos | ~110-125 M | 128-512 tokens | Clasificacion general en coreano | Variable | Hugging Face |

La comparativa se limita al modelo base y a la familia KLUE-RoBERTa, ya que no se dispone de datos de rendimiento ni de otros clasificadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta coreano; no hay capacidades multilingues documentadas.
- Ventana de contexto de 128 tokens: no apta para documentos largos sin truncado o segmentacion previa.
- Licencia CC-BY-SA-4.0: permite uso comercial pero exige atribucion y compartir derivados bajo la misma licencia (copyleft), lo que puede ser restrictivo en productos propietarios.
- No se han publicado benchmarks, por lo que el rendimiento real frente a alternativas no esta verificado.
- Riesgo de sesgo y alucinacion no evaluado en la informacion disponible; al ser un clasificador, el riesgo principal es la mala calibracion en dominios distintos a los de entrenamiento (YNAT, NSMC).
- El repo contiene solo pesos, vocabulario y taxonomia; el codigo de inferencia debe obtenerse del repositorio GitHub, lo que anade una dependencia externa.
- La taxonomia "Nuclear Feeling Checklist" de 16 etiquetas es propia del autor y no cuenta con validacion publica conocida.
- No se documentan cuantizaciones ni soporte en runtimes distintos de GoMLX.

## Enlaces

- Hugging Face: https://huggingface.co/Mireu-Lab/gomlx-korean-opinion
- Repositorio GitHub (codigo fuente e inferencia): https://github.com/Mireu-Lab/gomlx-korean-opinion
- Modelo base: https://huggingface.co/leewaay/klue-roberta-base-klueNLI-klueSTS-MSL128
