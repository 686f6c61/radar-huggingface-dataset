# akashiitkanpur/indian-legal-lm-58m

## Resumen

Indian Legal LM 58M es un modelo de lenguaje decoder-only de 58,7 millones de parametros, entrenado desde cero por el autor akashiitkanpur (proyecto de fin de carrera CS781 del IIT Kanpur, dentro del reto *Legal Language Modelling Challenge*). Su proposito es la continuacion y el modelado de texto juridico indio en ingles, cubriendo sentencias del Tribunal Supremo, tribunales superiores, ordenes de tribunales especializados y leyes.

El modelo adopta una arquitectura Llama estandar (RMSNorm pre-norm, RoPE, SwiGLU, embeddings de entrada y salida compartidos) con 10 capas, dimension oculta 576 y 9 cabezas de atencion, y una ventana de contexto de 1.024 tokens. Fue preentrenado sobre 200 millones de tokens del corpus oficial de la competicion, con un tokenizador BPE a nivel de byte de 32.768 entradas entrenado tambien desde cero.

Su relevancia es principalmente academica y metodologica: demuestra que un modelo de menos de 60M de parametros, entrenado en una unica GPU Tesla T4 de 16 GB, puede alcanzar una perplejidad de validacion de 12,00 en texto juridico indio y superar a otras arquitecturas de presupuesto equivalente (MLA, GQA prefix-LM y encoder-decoder). No es un modelo de instrucciones ni un asistente juridico: esta pensado como base para fine-tuning e investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama: RMSNorm pre-norm, RoPE (theta = 10.000), SwiGLU, embeddings de entrada/salida compartidos, sin sesgos |
| Parametros totales | 58.699.584 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en float32; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Ingles (ingles juridico indio) |
| Licencia | other (sin licencia open source elegida; permiso de Exploration Lab para los pesos, consultar al autor para usos fuera de investigacion y docencia) |
| Formato de pesos | safetensors (float32, `model.safetensors`) |

Detalles adicionales de arquitectura: 10 capas x 576 de dimension oculta x 9 cabezas (dimensión de cabeza 64, atencion multi-cabeza completa), tamano oculto de FFN 1.536. Tokenizador byte-level BPE de 32.768 tokens; ids 0-3 reservados para `<pad>`, `<unk>`, `<s>` y `</s>`, ids 4-259 para los 256 bytes crudos, de modo que ningun texto se mapea a `<unk>`.

## Arquitectura y entrenamiento

La arquitectura es un decoder-only estandar de la familia Llama, cargable con `transformers` sin `trust_remote_code`. El modelo original se entreno con codigo PyTorch propio y se convirtio al formato Llama de Hugging Face renombrando pesos y separando la proyeccion QKV fusionada; la conversion se verifico contra el codigo original (ids de token identicos en 708 textos de desarrollo, logits identicos con diferencia maxima absoluta de 0,0, misma perdida de validacion y mismas generaciones greedy).

El entrenamiento uso 200 millones de tokens con la siguiente composicion: 30% Tribunal Supremo, 40% tribunales superiores, 22,5% tribunales especializados y 7,5% leyes. Se realizo 1 epoca en 6.103 pasos, con 32.768 tokens por paso (micro-batch de 8 x 1.024 tokens x 4 pasos de acumulacion). Optimizador AdamW con beta = (0,9, 0,95), weight decay 0,1, recorte de gradiente 1,0, tasa de aprendizaje maxima 5e-4 con 305 pasos de calentamiento y decaimiento coseno hasta 5e-5. Precision fp16 en una unica Tesla T4 de 16 GB (Colab). No se documenta RLHF, DPO ni instruccion alguna: el modelo fue entrenado exclusivamente para continuar texto juridico.

## Capacidades

- Continuacion de texto juridico en ingles: genera el texto siguiente a un pasaje legal dado (sentencias, ordenes, articulos de leyes).
- Modelado de lenguaje de dominio: perplejidad baja en texto juridico indio (12,00 global en validacion).
- Tokenizacion robusta a nivel de byte: ningun byte queda fuera del vocabulario, por lo que no produce `<unk>`.
- Generacion autoregresiva con decodificacion greedy y ajustes recomendados (repetition_penalty 1,15, sin 4-gramas repetidos).
- No soporta instrucciones ni preguntas: no es un modelo instruction-tuned.
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades multimodales.
- Multilingue: no; solo ingles juridico indio.
- Capacidad de backbone para fine-tuning en tareas de PLN juridico (NER, roles retoricos, prediccion de sentencias, identificacion de estatutos, resumen y recuperacion de casos, segun el proyecto del autor).

## Casos de uso

- Investigacion academica sobre modelos de lenguaje pequenos de dominio: sirve como referencia reproducible de preentrenamiento desde cero con presupuesto de una sola GPU T4, util para comparar arquitecturas (MLA, GQA, encoder-decoder) bajo el mismo regimen de entrenamiento.
- Fine-tuning para NER juridico: el modelo actua como backbone para etiquetar entidades (partes, jueces, articulos, fechas) en sentencias indias; su vocabulario BPE entrenado en el propio corpus reduce la fragmentacion de terminos legales.
- Clasificacion de roles retoricos en sentencias: partiendo del modelo preentrenado se anade una cabeza de clasificacion para segmentar y etiquetar las partes de una resolucion judicial.
- Autocompletado y continuacion de borradores legales: en un editor de documentos, el modelo puede sugerir la continuacion de un parrafo a partir de un contexto de hasta 1.024 tokens, siempre con revision humana obligatoria.
- Experimentos de recuperacion y similitud de casos: los embeddings internos o la perplejidad del modelo pueden usarse como senal para agrupar o recuperar resoluciones similares en un corpus juridico.
- Docencia en PLN juridico: permite ilustrar de forma practica el ciclo completo de tokenizacion, preentrenamiento, evaluacion con perplejidad/BERTScore/ROUGE y limitaciones de los modelos pequenos.
- Generacion de datos sinteticos de dominio para aumentacion: a partir de prompts legales se pueden generar pasajes plausibles (no fiables facticamente) para entrenar clasificadores auxiliares.

## Benchmarks y rendimiento

Perplejidad de validacion sobre 2 millones de tokens reservados (500.000 por fuente):

| Global | Tribunal Supremo | Tribunales superiores | Tribunales especializados | Leyes |
|---|---|---|---|---|
| 12,00 | 24,14 | 4,95 | 12,99 | 13,33 |

Tarea de la competicion (fase 1: dado un pasaje de 512 palabras, generar las siguientes ~128 palabras), resultados oficiales en test:

| Metrica | Valor |
|---|---|
| BERTScore F1 | 0,8355 |
| ROUGE-L | 0,1885 |
| BLEU-4 | 0,0482 |
| Posicion | 29 de 141 participantes |

Comparacion interna entre arquitecturas de 50-75M de parametros entrenadas con el mismo presupuesto (perplejidad de validacion):

| Arquitectura | Perplejidad de validacion |
|---|---|
| Atencion multi-cabeza (este modelo) | 12,00 |
| Atencion latente multi-cabeza (MLA) | 13,03 |
| Prefix-LM con GQA | 14,04 |
| Encoder-decoder | 17,51 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 235 MB en float32 (58,7M de parametros x 4 bytes) mas el estado de la cache KV para 1.024 tokens; en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el propio autor lo entreno en una Tesla T4 de 16 GB.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1060, RTX 3060, RTX 4090, etc.), y tambien en CPU para inferencia interactiva.
- Opciones de despliegue: `transformers` (libreria nativa, sin `trust_remote_code`), text-generation-inference (etiqueta `text-generation-inference` en el Hub), endpoints compatibles, y demo en el navegador con transformers.js mediante el Space del autor. No se documenta soporte GGUF/llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos publicados de modelos comparables de la misma categoria (modelos legales indios de ~50-75M de parametros entrenados desde cero) en la informacion proporcionada. La unica comparacion disponible es la interna del propio proyecto, recogida en la seccion de benchmarks, frente a tres arquitecturas de presupuesto equivalente (MLA, GQA prefix-LM y encoder-decoder).

| Modelo | Parametros | Contexto | Perplejidad de validacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Indian Legal LM 58M | 58,7M | 1.024 | 12,00 | other (permiso del autor) | Hugging Face + Space demo |
| Arquitectura MLA (mismo proyecto) | 50-75M | no disponible | 13,03 | no disponible | no disponible |
| Prefix-LM con GQA (mismo proyecto) | 50-75M | no disponible | 14,04 | no disponible | no disponible |
| Encoder-decoder (mismo proyecto) | 50-75M | no disponible | 17,51 | no disponible | no disponible |

## Limitaciones y advertencias

- No es asesoramiento legal: con 58M de parametros produce texto fluido pero factualmente incorrecto con frecuencia (numeros de articulo, nombres de casos, fechas y fallos inventados). Nunca debe usarse para decisiones legales.
- Solo ingles y solo derecho indio: no ha visto practicamente otros idiomas ni otros sistemas juridicos.
- Sesgos: reproduce el lenguaje, las suposiciones y los sesgos de los documentos judiciales con los que se entreno.
- Contexto corto: maximo de 1.024 tokens entre prompt y texto generado.
- No es instruction-tuned: no sigue instrucciones ni responde preguntas; solo continua texto.
- Licencia restrictiva: no hay licencia open source elegida; los pesos se comparten con permiso de Exploration Lab y para usos fuera de investigacion y docencia, o para redistribuirlos, hay que consultar al autor mediante la pestana Community.
- Corpus de entrenamiento restringido: el dataset `Exploration-Lab/CS-781-Capstone` es gated, lo que limita la reproducibilidad completa del entrenamiento.
- Sin cuantizaciones oficiales ni soporte documentado para llama.cpp/Ollama, lo que reduce las opciones de despliegue en entornos sin Python/transformers.
- Uso en produccion no recomendado: el propio autor lo orienta a investigacion, docencia y fine-tuning.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akashiitkanpur/indian-legal-lm-58m
- Demo en el navegador (transformers.js): https://huggingface.co/spaces/akashiitkanpur/indian-legal-lm-58m-demo
- Codigo de las siete fases del proyecto (preentrenamiento y fine-tuning): https://github.com/akashiitkanpur/cs781-capstone
- Dataset de entrenamiento (gated): https://huggingface.co/datasets/Exploration-Lab/CS-781-Capstone
