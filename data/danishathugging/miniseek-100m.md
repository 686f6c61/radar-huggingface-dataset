# Danishathugging/miniseek-100m

## Resumen

MiniSeek-100M es un modelo de lenguaje decoder-only de 101,4 millones de parametros desarrollado por Danishathugging dentro del proyecto MiniSeek, una serie de experimentos que escalan desde una linea base de 17,7M de parametros entrenada sobre WikiText-103 hasta este checkpoint de 101,4M y, posteriormente, continuan el preentrenamiento sobre un corpus cientifico curado de aproximadamente 1.000 millones de tokens. El entrenamiento se realizo desde cero en una unica GPU NVIDIA A10G a traves de Modal, lo que lo convierte en un ejemplo reproducible de pipeline de preentrenamiento de bajo presupuesto.

Se trata de un Transformer decoder-only con arquitectura pre-norm, atencion con RoPE, SwiGLU en la capa feed-forward, RMSNorm y embeddings de entrada y salida atados, con una ventana de contexto de 1.024 tokens y un vocabulario BPE de GPT-2 de 50.257 entradas. El modelo resuelve el problema de disponer de un artefacto de investigacion pequeno, entrenado de principio a fin y con codigo de inferencia propio, para estudiar el efecto de la escala y del cambio de dominio (de WikiText-103 a prosa cientifica) en la perdida de validacion.

Su relevancia ahora es acotada y de caracter investigador: el propio autor lo describe como un artefacto de investigacion con alrededor de 1.600 millones de tokens de entrenamiento, capaz de generar prosa cientifica fluida a nivel de gramatica local pero con recuperacion factual, aritmetica y razonamiento debiles. Incluye un variante con SFT sobre 88 pares pregunta-respuesta que mejora ligeramente el formato de dialogo sin resolver la fiabilidad factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, pre-norm, SwiGLU, RMSNorm, RoPE (base 10000) |
| Parametros totales | 101.360.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (checkpoint en float32) |
| Idiomas soportados | no disponible (tokenizador GPT-2 BPE, entrenamiento en ingles) |
| Licencia | no disponible |
| Formato de pesos | PyTorch `.pt` (float32), con `config.json` y tokenizador local |
| Capas | 12 |
| Dimension oculta | 704 |
| Cabezas de atencion | 8 (dimension de cabeza 88) |
| Dimension oculta FFN | 1.664 |
| Vocabulario | 50.257 (GPT-2 BPE) |
| Dropout | 0,1 en entrenamiento, desactivado en inferencia |
| Variantes | `miniseek-100m.pt` (base) y `miniseek-100m-sft.pt` (SFT) |

## Arquitectura y entrenamiento

El modelo es un Transformer decoder-only de 12 capas con dimension oculta 704, 8 cabezas de atencion de dimension 88 cada una y una capa feed-forward SwiGLU de dimension intermedia 1.664. Emplea normalizacion pre-norm con RMSNorm (epsilon 1e-6), codificacion posicional rotatoria RoPE con base 10000 y embeddings de entrada y salida atados. La normalizacion y las activaciones estan implementadas en los modulos `norm_activation.py` y `attention.py` del paquete `src/`.

El entrenamiento se organizo en tres fases. La fase 1 entreno una linea base de 17,7M de parametros sobre WikiText-103, alcanzando una perdida de validacion de 3,6582 y una perplejidad de 38,79. La fase 2 entreno el modelo de 101,4M con el mismo presupuesto de tokens de WikiText-103, con perdida de validacion final de 3,1694 y perplejidad de 23,79. La fase 3 continuo el preentrenamiento sobre un corpus cientifico de aproximadamente 1.000 millones de tokens construido a partir de `mdonigian/fineweb-edu-curated`, cubriendo ciencias de la vida, fisica, matematicas y ciencias ambientales (quimica excluida); el segmento final alcanzo perdida de validacion de 3,5589 y perplejidad de 35,13 sobre el holdout cientifico, valor no directamente comparable con las cifras de WikiText-103.

La variante SFT se entreno mediante fine-tuning supervisado con enmascaramiento de la respuesta sobre 88 pares pregunta-respuesta curados, durante 12 epocas, logrando una perdida de validacion de 2,8648 sobre 24 pares disjuntos en contenido. No se documenta el uso de RLHF, DPO ni decodificacion especulativa. El checkpoint almacena `model_state_dict`, `config`, `epoch`, `global_step`, `val_loss` y `best_val_loss`, y se carga con `src/generate.py::load_model_from_checkpoint`.

## Capacidades

- Generacion de texto autoregresiva en ingles con decodificacion configurable (temperatura, top-k, top-p, penalizacion de repeticion).
- Generacion de prosa cientifica estilisticamente fluida en el dominio de las ciencias de la vida, fisica, matematicas y ciencias ambientales.
- Formato de dialogo basico pregunta-respuesta en la variante SFT, mediante plantilla `Q: ... \nA:`.
- Capacidad limitada de modelado gramatical local y continuacion coherente de texto a corto plazo.
- No dispone de tool calling ni function calling documentados.
- No dispone de capacidades de agente ni de razonamiento multi-paso documentadas.
- No dispone de modo de razonamiento explicito (etiquetas think) documentado.
- No dispone de capacidades de vision, audio ni multimodalidad.
- Multilingue: no disponible; el vocabulario proviene de GPT-2 BPE y el entrenamiento se realizo sobre corpus en ingles.

## Casos de uso

- Investigacion sobre escalado de modelos pequenos: reproducir la curva de perdida y perplejidad entre la linea base de 17,7M y el modelo de 101,4M con el mismo presupuesto de tokens de WikiText-103, para estudiar el efecto del numero de parametros en el regimen de 100M.
- Estudio de cambio de dominio en preentrenamiento: analizar como varia la perdida de validacion sobre el holdout cientifico tras continuar el entrenamiento con aproximadamente 1.000 millones de tokens de `fineweb-edu-curated`, un experimento util para disenar planes de datos en modelos pequenos.
- Banco de pruebas de inferencia en CPU y GPU: con 101,4M de parametros en float32 (unos 405 MB de pesos) cabe en CPU, lo que permite validar pipelines propios de carga de checkpoints, tokenizacion y decodificacion sin infraestructura dedicada.
- Generacion de texto de relleno con estilo cientifico: producir continuaciones de parrafos en dominios cientificos para tareas auxiliares de formateo o pruebas de interfaz, siempre con revision humana y sin valor factual.
- Demostracion didactica de un pipeline completo de preentrenamiento entrenado en una sola GPU NVIDIA A10G mediante Modal, desde la tokenizacion hasta la generacion, con codigo de inferencia incluido en el repositorio.
- Punto de partida para experimentos de fine-tuning de bajo coste: la variante SFT demuestra el formato `Q:`/`A:` y el enmascaramiento de respuesta sobre 88 pares, y sirve como plantilla para replicar SFT con presupuestos pequenos sobre dominios especificos.
- Pruebas de robustez y deteccion de alucinacion: evaluar heuristicas de verificacion de hechos sobre un modelo que, segun el autor, genera afirmaciones fabricadas con fluidez, lo que lo hace util como caso negativo de calibracion.

## Benchmarks y rendimiento

| Modelo / fase | Corpus de evaluacion | Perdida de validacion | Perplejidad |
|---|---|---:|---:|
| Fase 1: linea base 17,7M | WikiText-103 | 3,6582 | 38,79 |
| Fase 2: 101,4M | WikiText-103 | 3,1694 | 23,79 |
| Fase 3: 101,4M (continuado en ciencias) | Holdout cientifico | 3,5589 | 35,13 |
| Variante SFT (`miniseek-100m-sft.pt`) | 24 pares Q/A disjuntos | 2,8648 | no disponible |

El autor indica que la perdida del holdout cientifico no es directamente comparable con las cifras de WikiText-103. En la evaluacion SFT, el informe `SFT.md` recoge entre 5 y 7 respuestas correctas de 47 en sondas factuales. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 405 MB para los pesos en float32 (101.360.512 parametros x 4 bytes), mas memoria de activaciones y cache KV para 1.024 tokens de contexto; en inferencia en GPU es esperable un consumo inferior a 2 GB con activaciones para una secuencia de 1.024 tokens.
- GPU recomendadas: el modelo fue entrenado en una unica NVIDIA A10G (24 GB) via Modal; para inferencia cualquier GPU con 2 GB o mas de VRAM es suficiente.
- Compatibilidad con GPU de consumo: cabe en cualquier GPU de consumo contemporanea (RTX 3060, RTX 4060, RTX 4090) y tambien en CPU, como demuestra el ejemplo de la model card con `device="cpu"`.
- Opciones de despliegue: `vLLM`, `llama.cpp`, `Ollama` y `TGI` no estan documentados ni verificados; el unico camino soportado en la model card es el codigo propio del repositorio (`src/generate.py::load_model_from_checkpoint`) con PyTorch, `transformers` y `huggingface_hub`. No se publican pesos en safetensors ni GGUF.
- Latencia y throughput: no disponibles. El tamaño del repositorio es de 0,8 GB, coherente con dos checkpoints en float32 mas codigo y tokenizador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Corpus de entrenamiento | Licencia | Benchmark estandar | Disponibilidad |
|---|---:|---:|---|---|---|---|
| MiniSeek-100M (Danishathugging) | 101,4M | 1.024 tokens | ~1.600M tokens (WikiText-103 + corpus cientifico) | no disponible | no disponible | Hugging Face y GitHub |
| GPT-2 small | 124M | 1.024 tokens | WebText | MIT (segun publicacion de OpenAI) | no disponible en esta ficha | Ampliamente disponible |
| No disponible | - | - | - | - | - | - |

La comparativa con alternativas del mismo orden de magnitud (modelos de 100M a 150M con contexto de 1.024 tokens) no puede completarse con datos verificados en la informacion proporcionada; se indica GPT-2 small como referencia de categoria por tamano y contexto, sin cifras de rendimiento comparables en esta ficha.

## Limitaciones y advertencias

- Fiabilidad factual baja: el autor advierte explicitamente de que el modelo puede producir hechos confiados y fabricados que se leen con fluidez; no debe usarse en aplicaciones factuales, medicas, legales ni criticas para la seguridad.
- Razonamiento y aritmetica debiles: con aproximadamente 1.600 millones de tokens de entrenamiento, el modelo aprende estilo de prosa cientifica y gramatica local, pero no recuperacion factual ni calculo.
- Evaluacion SFT insuficiente: la variante SFT obtiene entre 5 y 7 aciertos de 47 en sondas factuales, segun `SFT.md`, por lo que el formato Q/A funcional no implica exactitud.
- Ventana de contexto corta: 1.024 tokens limitan el dialogo multi-turno y el procesamiento de documentos; no hay extension de contexto documentada.
- Idiomas: no hay datos de soporte multilingue; el vocabulario es GPT-2 BPE y el entrenamiento se hizo sobre corpus en ingles, por lo que el rendimiento en castellano no esta verificado.
- Licencia no disponible: al no especificarse licencia en la model card ni en los metadatos, no se puede confirmar el permiso de uso comercial; debe consultarse al autor antes de cualquier despliegue productivo.
- Sesgos: no se documenta ninguna evaluacion de sesgos; el corpus proviene de `fineweb-edu-curated`, con la composicion y los sesgos de dicha fuente y de WikiText-103.
- Formato de pesos no estandar para servidores de inferencia: solo hay checkpoints PyTorch `.pt` en float32, sin safetensors ni GGUF, lo que exige usar el codigo del autor para cargar el modelo.
- Artefacto de investigacion: repo con 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado y con metadatos de licencia e idioma vacios; no hay garantia de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Danishathugging/miniseek-100m
- Repositorio GitHub del proyecto: https://github.com/danishnaseer00/miniseek-100M
- Dataset de la fase 3: https://huggingface.co/datasets/mdonigian/fineweb-edu-curated
- Dataset de las fases 1 y 2: WikiText-103 (no se proporciona enlace en la informacion disponible)
- Paper, blog o demo: no disponibles
