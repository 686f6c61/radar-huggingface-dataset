# inspectorsolaris/gpt2_french_pre_trained

## Resumen

French GPT-2 — Reddit es un modelo de lenguaje causal en frances derivado de GPT-2 small, desarrollado por el usuario inspectorsolaris. Se trata de un ajuste fino por entrenamiento continuado sobre texto de Reddit en frances, partiendo del modelo `inspectorsolaris/gpt2_french` (a su vez entrenado sobre subtitulos). El checkpoint publico corresponde a la "parte 4" de una serie de cuatro etapas de entrenamiento continuado realizadas entre el 24 y el 27 de mayo de 2021.

El modelo emplea la arquitectura GPT-2 small estandar: 12 capas, 12 cabezas de atencion, 137 millones de parametros totales y una ventana de contexto de 1.024 tokens. Su relevancia actual es limitada pero documental: constituye un ejemplo temprano de adaptacion de GPT-2 a un idioma minoritario en los corpus originales, con una evaluacion retrospectiva publicada en 2026 que lo compara con otros checkpoints franceses de la misma familia.

La ficha del autor incluye mediciones de bits por byte sobre FLORES-200 y OpenAssistant, asi como pruebas de generacion local en CPU, lo que permite situar el modelo con precision frente a alternativas como BelGPT2 o `gpt2-french-small`. No obstante, la receta de entrenamiento completa (datos, preprocesado, divisiones) no esta documentada publicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 small), 12 capas, 12 cabezas de atencion |
| Parametros totales | 137.022.720 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (el repositorio solo incluye safetensors en fp32/fp16 sin variantes GGUF publicadas) |
| Idiomas soportados | frances (fr) |
| Licencia | no disponible |
| Formato de pesos | safetensors (conversion anadida en enero de 2026); pesos originales en PyTorch |

## Arquitectura y entrenamiento

El modelo es un GPT-2 small sin modificaciones estructurales: 12 bloques transformer decoder-only con atencion multi-cabeza completa, 12 cabezas por capa, embeddings de tokens y posiciones de 1.024 posiciones, y tokenizador rapido identico al del modelo de subtitulos del que parte. No incorpora innovaciones como atencion lineal, decodificacion especulativa ni mezcla de expertos.

El entrenamiento consistio en cuatro etapas de entrenamiento continuado sobre texto de Reddit en frances, partiendo de `inspectorsolaris/gpt2_french`. La fecha del checkpoint final es mayo de 2021. El autor no documenta el volumen de tokens, la composicion exacta del corpus de Reddit, el preprocesado, las divisiones de entrenamiento/validacion ni los hiperparametros. Tampoco se menciona el uso de RLHF, DPO ni tecnicas de alineacion. La unica informacion reproducible es el tokenizador (compartido con el modelo de subtitulos) y la configuracion arquitectonica en `config.json`.

## Capacidades

- Generacion de texto en frances con completado causal autoregresivo.
- Completado de frases y parrafos breves en contextos informales y conversacionales (Reddit, subtitulos, dialogo).
- Generacion condicionada a un prompt de hasta 1.023 tokens de entrada (verificado: genera un token tras una entrada de 1.023 tokens).
- Decodificacion greedy y por muestreo (temperatura 0,8 y top-p 0,92 en las pruebas del autor).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de agentes.
- No soporta vision, audio ni otras modalidades.
- No dispone de modo "thinking" ni etiquetas think.
- Capacidad multilingue practicamente nula: solo frances; el entrenamiento no cubre otros idiomas de forma explicita.

## Casos de uso

- Completado de texto frances en entornos editoriales o de prototipado: el modelo puede sugerir continuaciones de frases y parrafos en frances informal, util para borradores rapidos o generacion de variantes estilisticas en textos breves.
- Generacion de dialogos sinteticos para aumento de datos: dado su entrenamiento sobre Reddit y subtitulos, puede producir respuestas conversacionales en frances que sirvan como datos de aumento para entrenar clasificadores o sistemas de dialogo de mayor tamano.
- Pruebas de infraestructura de inferencia: con 137M de parametros cabe en CPU y en GPUs de gama baja, por lo que es adecuado para validar pipelines de transformers, text-generation-inference o endpoints compatibles antes de desplegar modelos mayores.
- Educacion e investigacion sobre modelos de lenguaje: su tamano reducido y su historial de checkpoints documentado lo hacen util para demostrar el efecto del entrenamiento continuado y la evaluacion por bits por byte en clases y talleres.
- Generacion de texto creativo breve en frances: poemas cortos, eslóganes o microrelatos, siempre con revision humana dado el riesgo de repeticion observado en decodificacion greedy.
- Benchmarking comparativo de modelos franceses pequenos: sirve como linea base en evaluaciones de perplejidad o bits por byte frente a BelGPT2, `gpt2-french-small` o GPT-2 original, gracias a los resultados publicados en FLORES-200 y OpenAssistant.

## Benchmarks y rendimiento

Resultados publicados por el autor (bits por byte, menor es mejor):

| Benchmark | Reddit checkpoint | Mejor baseline citado | GPT-2 original |
|---|---:|---:|---:|
| FLORES-200 frances (devtest, 256 frases) | 1,387 | 1,258 (`dbddv01/gpt2-french-small`) | 2,123 |
| OpenAssistant peticiones (99 arboles) | 1,382 | 1,894 (`gpt2-french-small`) | 2,181 |
| OpenAssistant respuestas (99 arboles) | 1,231 | 1,389 (`gpt2-french-small`) | 1,853 |

Otras metricas reportadas:

| Metrica | Resultado |
|---|---|
| Reduccion de bits por byte frente a GPT-2 original en FLORES-200 | 34,6% |
| Autocompletado ciego en Rhapsodie (media sobre 3) | 1,71 (17/34 continuaciones utilizables) |
| Perplejidad archivada | 6,5502 (procedimiento no documentado) |
| Repeticion de trigramas con decodificacion greedy | 9/12 ejecuciones |
| Repeticion de trigramas con muestreo | 2/12 ejecuciones |
| Ejecuciones que alcanzan el limite de 32 tokens sin EOS (greedy / muestreo) | 10/12 / 9/12 |

En la comparativa de OpenAssistant, el checkpoint Reddit obtiene el mejor resultado de seis checkpoints evaluados. En FLORES-200 queda segundo de cinco, por detras de `gpt2-french-small`.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 550 MB para pesos, mas overhead de activaciones y cache KV (del orden de 1-2 GB en total).
- VRAM estimada en fp16: aproximadamente 275 MB para pesos.
- Cabe holgadamente en cualquier GPU consumer: GTX 1060 6GB, RTX 3060, RTX 4090, e incluso en CPU.
- GPUs profesionales (A100, H100) no son necesarias; el modelo esta muy por debajo de su capacidad.
- Opciones de despliegue: transformers (libreria nativa), text-generation-inference (el autor etiqueta el modelo como compatible con endpoints), y conversion a GGUF para llama.cpp u Ollama aunque no se publican pesos GGUF oficiales.
- Latencia y throughput: no se publican mediciones formales; las pruebas del autor se realizaron en CPU local en macOS con 12 prompts por modo de decodificacion, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | FLORES-200 (bits/byte) | OpenAssistant peticiones (bits/byte) |
|---|---:|---:|---|---:|---:|
| French GPT-2 — Reddit (este) | 137M | 1.024 | no disponible | 1,387 | 1,382 |
| dbddv01/gpt2-french-small | ~124M | 1.024 | no disponible | 1,258 | 1,894 |
| antoinelouis/belgpt2 | ~124M | 1.024 | no disponible | 1,456 | 1,679 |
| openai-community/gpt2 | 124M | 1.024 | MIT | 2,123 | 2,181 |

El checkpoint Reddit destaca en texto conversacional (OpenAssistant) pero pierde frente a `gpt2-french-small` en prosa formal (FLORES-200). BelGPT2 queda en posicion intermedia en ambas metricas. Todos comparten la misma arquitectura GPT-2 small y ventana de contexto, por lo que la eleccion depende del dominio de uso.

## Limitaciones y advertencias

- Entrenado sobre texto de Reddit, lo que introduce sesgos de registro informal, jerga, opiniones y posibles contenidos toxicos presentes en ese corpus.
- Riesgo elevado de alucinacion y de repeticion: en decodificacion greedy, 9 de 12 ejecuciones produjeron trigramas repetidos y 10 de 12 no alcanzaron EOS en 32 tokens.
- Ventana de contexto de solo 1.024 tokens, insuficiente para documentos largos o conversaciones extensas.
- Soporte exclusivo de frances; no se debe esperar calidad en otros idiomas.
- Licencia no especificada: no hay garantia explicita de uso comercial; conviene contactar con el autor antes de desplegarlo en produccion.
- Receta de entrenamiento no documentada: no se puede auditar la composicion del dataset ni reproducir el entrenamiento.
- La perplejidad archivada (6,5502) procede de un split y procedimiento no documentados, por lo que no es comparable con otras cifras.
- Modelo de 2021 con evaluacion retrospectiva de 2026: no incorpora tecnicas modernas de alineacion ni instruccion, por lo que no es adecuado como asistente conversacional sin ajuste adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inspectorsolaris/gpt2_french_pre_trained
- Modelo base (subtitulos): https://huggingface.co/inspectorsolaris/gpt2_french
- Configuracion del checkpoint: https://huggingface.co/inspectorsolaris/gpt2_french_pre_trained/blob/a5017f1082f377ef4751367794341dd347681be4/config.json
- Commit de la parte 4: https://huggingface.co/inspectorsolaris/gpt2_french_pre_trained/commit/e3dfc872605c180df2a4a396bf27d1ef4a0b4cef
- Resultados de evaluacion archivados: https://huggingface.co/inspectorsolaris/gpt2_french_pre_trained/blob/main/eval_results.txt
- Baseline `dbddv01/gpt2-french-small`: https://huggingface.co/dbddv01/gpt2-french-small
- Baseline `antoinelouis/belgpt2`: https://huggingface.co/antoinelouis/belgpt2
- GPT-2 original: https://huggingface.co/openai-community/gpt2
- Dataset FLORES-200 (devtest frances): https://huggingface.co/datasets/DGME/FLORES-200/blob/8a8758a392e429432f6e95fcac1445550a4d3ccd/devtest/fra_Latn.devtest
- Dataset OpenAssistant Conversations (OASST1): https://huggingface.co/datasets/OpenAssistant/oasst1/tree/fdf72ae0827c1cda404aff25b6603abec9e3399b
