# MrFozan/fozan-mini-meme

## Resumen

Fozan-mini-meme v1.0 es un modelo de lenguaje de escala minima (1.000.142 parametros) entrenado desde cero por el autor independiente MrFozan para conversacion, generacion de pies de foto y comprension de memes en indonesio. No es un modelo de la familia `transformers`: los pesos son un checkpoint PyTorch personalizado de una clase propia (`FozanGPT`) que debe cargarse con el codigo del repositorio de GitHub del autor, no con `AutoModel.from_pretrained`.

El modelo esta deliberadamente acotado al dominio del meme indonesio: no es un asistente generalista, no procesa imagenes y no tiene acceso a internet ni memoria de conversacion. Se distribuye bajo licencia MIT y esta pensado para ejecutarse en CPU, sin necesidad de GPU.

Su relevancia es fundamentalmente didactica y experimental: demuestra un pipeline completo de entrenamiento (tokenizador BPE propio, preentrenamiento, ajuste fino supervisado con EMA y evaluacion held-out) a una escala que cabe en un portatil. Sus resultados medidos son muy bajos (F1 de tokens del 9,6% en 187 tareas held-out), por lo que no debe considerarse una herramienta de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA, SwiGLU, RMSNorm + QK-norm y RoPE (base 10.000) |
| Parametros totales | 1.000.142 (weight tying, sin bias) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch fp32/fp16 nativo; no se documentan variantes GGUF ni otras) |
| Idiomas soportados | indonesio (codigo `id`) |
| Licencia | MIT |
| Formato de pesos | `.pt` (checkpoint PyTorch personalizado, no safetensors ni GGUF) |

Otros detalles de arquitectura: 7 capas, dimension 104, atencion GQA con 4 cabezas de consulta y 2 de clave/valor, `head_dim` 26, MLP SwiGLU con hidden 280, dropout 0,05. Tokenizador BPE con vocabulario de 1536 tokens y 5 tokens especiales fijos en los ids 0-4: `PAD`, `USER`, `ASST`, `END`, `UNK`.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 7 capas y dimension 104, con atencion de consultas agrupadas (GQA) de 4 cabezas de consulta y 2 de clave/valor, MLP SwiGLU de hidden 280, normalizacion RMSNorm con QK-norm y embeddings posicionales rotatorios RoPE con base 10.000. Usa weight tying entre la capa de entrada y la de salida, no tiene terminos de bias y aplica dropout de 0,05. El tokenizador es un BPE subword propio de 1536 tokens entrenado sobre el corpus; los caracteres fuera del vocabulario se mapean a `UNK` en lugar de descartarse.

El entrenamiento se realizo en dos fases: un preentrenamiento de 30 epocas (13.440 pasos, 516 segundos, perdida de validacion 0,5015) sobre formato de chat y corpus de memes, seguido de un ajuste fino supervisado de 60 epocas (3.960 pasos, 175 segundos) con media movil exponencial (EMA) de pesos y una sonda de evaluacion cada 8 epocas. La infraestructura fueron 2 GPU Tesla T4 en Kaggle con DDP de 2 procesos y AMP en fp16. El dataset SFT contiene 2.357 pares derivados de 954 memes curados, con split por grupo de 2.118 de entrenamiento y 239 de validacion (1.135 y 154 grupos respectivamente), a partir del corpus `wittalistiyaningrum/corpus-image-meme-indonesia` (MIT). No se documenta uso de RLHF ni DPO.

La innovacion metodologica destacable no esta en la arquitectura sino en la seleccion del checkpoint: se guardaron 60 checkpoints EMA y se evaluaron 14 candidatos sobre las mismas 187 tareas held-out, eligiendo la epoca 16 (F1 9,6%) por encima de la epoca 1 (F1 13,2%) porque esta ultima fallaba en la prueba manual de identidad conversacional. El autor reconoce explicitamente que esta seleccion introduce un sesgo optimista respecto a la generalizacion.

## Capacidades

- Generacion de texto conversacional breve en indonesio informal, en formato de chat con turnos `USER`/`ASST` y parada en `END` o salto de linea (maximo 120 tokens nuevos).
- Generacion de pies de foto (caption) para memes descritos en texto.
- Explicacion del significado de memes indonesios y de expresiones coloquiales como "wkwk".
- Generacion de reacciones y respuestas tematicas dentro del dominio del meme.
- Clasificacion tematica aproximada de memes descritos textualmente.
- Presentacion de identidad propia ("Fozan Mini Meme v1.0") de forma consistente en el checkpoint de release.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No tiene vision, audio ni modo de razonamiento extendido.
- No mantiene memoria de conversacion entre turnos.

## Casos de uso

- Prototipado educativo de pipelines de lenguaje: sirve para demostrar de extremo a extremo como se construye un tokenizador BPE, se preentrena un transformer y se ajusta con SFT y EMA, con tiempos de entrenamiento de minutos en 2 T4.
- Pruebas de infraestructura en CPU: al ser un checkpoint de 1 millon de parametros, permite validar scripts de carga, generacion y evaluacion sin consumir GPU ni presupuesto de nube.
- Generacion de pies de foto para memes indonesios en herramientas internas de bajo riesgo: dado un texto que describa la imagen, el modelo produce una frase corta con el registro informal del corpus.
- Explicacion de jerga y expresiones coloquiales indonesias: util como capa de ayuda en comunidades o bots de Discord de tematica local, siempre con supervision humana.
- Banco de pruebas de evaluacion held-out: el repositorio incluye `results.json` y el script `tools/eval_meme.py`, lo que permite reproducir la metrica F1 de tokens y comparar variantes de entrenamiento.
- Docencia e investigacion sobre seleccion de checkpoints: el caso de la epoca 16 frente a la epoca 1 es un ejemplo concreto de como el mejor F1 agregado puede ocultar fallos conversacionales, util en materiales de formacion.
- Base para experimentos de destilacion o ajuste con datos propios: al ser MIT y entrenable en CPU/GPU de consumo, se puede reentrenar con un corpus de memes de otro idioma o dominio.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 187 tareas held-out (76 grupos de validacion) para el checkpoint de release (epoca 16):

| Tipo de tarea | n | Exact match | F1 de tokens | Contain |
|---|---:|---:|---:|---:|
| Caption | 27 | 0,0% | 3,5% | 0,0% |
| Explain | 40 | 0,0% | 13,5% | 0,0% |
| Reaction | 40 | 0,0% | 13,5% | 0,0% |
| Text | 40 | 0,0% | 3,5% | 0,0% |
| Topic | 40 | 0,0% | 12,0% | 30,0% |
| **Total** | **187** | **0,0%** | **9,6%** | **6,4%** |

Comparativa interna de candidatos:

| Checkpoint | Exact match | F1 de tokens | Contain | Observaciones |
|---|---:|---:|---:|---|
| Epoca 1 (solo benchmark) | 1,1% | 13,2% | 4,8% | Falla la identidad en chat |
| Epoca 2 (solo benchmark) | 1,1% | 11,4% | 5,3% | Conversacion inconsistente |
| **Epoca 16 (release)** | **0,0%** | **9,6%** | **6,4%** | Sonda 6/14, val 3,2719 |
| Epoca 60 (EMA final) | 0,0% | 9,4% | 6,4% | Peor F1 que la 16 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor advierte que las puntuaciones del checkpoint elegido son selection-optimistic al haberse evaluado sobre las mismas tareas usadas para seleccionar.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32; el modelo cabe holgadamente en cualquier GPU moderna e incluso en memoria unificada de un miniportatil.
- GPU recomendadas: no requiere GPU. El autor entreno en 2x Tesla T4 y declara que la inferencia funciona en CPU.
- GPU de consumo: cabe en cualquier RTX, GTX o iGPU con mas de 1 GB de memoria disponible.
- Opciones de despliegue: unicamente el codigo propio del repositorio de GitHub (`scripts/chat.py`, `tools/eval_meme.py`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, y al no ser un modelo `transformers` no se puede cargar con `AutoModel.from_pretrained`.
- Latencia y throughput: no disponibles de forma medida; el autor reporta 516 segundos de preentrenamiento y 175 segundos de ajuste fino en 2 T4, pero no publica latencia de inferencia.
- Parametros de muestreo por defecto: temperature 0,3, top-k 20, top-p 0,85, repetition penalty 1,25, maximo 120 tokens nuevos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables publicados para este modelo frente a alternativas. La comparacion se limita a caracteristicas estructurales:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Fozan-mini-meme v1.0 | 1.000.142 | 256 | Indonesio | MIT | `.pt` propio | Especializado en memes, requiere codigo propio |
| TinyLlama 1.1B | ~1.100 millones | 2.048 | Ingles principalmente | Apache 2.0 | safetensors, GGUF | Modelo generalista, compatible con `transformers` |
| SmolLM-135M | ~135 millones | 2.048 | Ingles | Apache 2.0 | safetensors, GGUF | Generalista, ecosistema estandar |
| Qwen2.5-0.5B | ~500 millones | 32.768 | Multilingue | Apache 2.0 | safetensors, GGUF | Generalista, soporte de tool calling |

La diferencia de escala es de dos a tres ordenes de magnitud; cualquier comparacion de calidad con estos modelos carece de sentido sin datos medidos en el mismo conjunto de evaluacion, que no estan disponibles.

## Limitaciones y advertencias

- Capacidad muy limitada: 1 millon de parametros y 256 tokens de contexto restringen el conocimiento del mundo y la coherencia mas alla de una o dos frases.
- Rendimiento medido bajo: exact match del 0,0% y F1 de tokens del 9,6% en el conjunto held-out; no es apto para produccion sin supervision humana.
- Sesgo de seleccion: el checkpoint de release se eligio evaluando 14 candidatos sobre las mismas 187 tareas, por lo que las metricas publicadas son optimistas respecto a datos nuevos.
- Dominio restringido: solo indonesio informal y tematica de memes; no es un asistente general y fallara en consultas fuera de dominio.
- Sin vision: no procesa imagenes; hay que enviar una descripcion textual del meme.
- Sin memoria: no recuerda turnos anteriores de la conversacion.
- Sin acceso a internet ni tool calling.
- Riesgo de alucinacion alto en cualquier consulta factica; el modelo no esta alineado con RLHF ni DPO.
- Dependencia de codigo propietario del autor: requiere clonar el repositorio de GitHub y cargar el checkpoint con la clase `FozanGPT`; no es portable a ecosistemas estandar como `transformers`, vLLM o llama.cpp.
- Dataset de origen limitado a 954 memes curados; posibles sesgos culturales y de registro del corpus indonesio de memes.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, sin validacion independiente por parte de la comunidad.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MrFozan/fozan-mini-meme
- Dataset del modelo: https://huggingface.co/datasets/MrFozan/fozan-mini-meme-dataset
- Repositorio de codigo (GitHub): https://github.com/mahakammoonlightstudio-beep/llm-fozan
- Kernel de entrenamiento (Kaggle): https://www.kaggle.com/code/mahakammoonlight/fozan-mini-meme-v1-epochs-2
- Dataset de origen: https://huggingface.co/datasets/wittalistiyaningrum/corpus-image-meme-indonesia
