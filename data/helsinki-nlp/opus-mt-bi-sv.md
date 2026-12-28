# Helsinki-NLP/opus-mt-bi-sv

## Resumen

opus-mt-bi-sv es un modelo de traduccion automatica neuronal desarrollado por el grupo Helsinki-NLP (Universidad de Helsinki) dentro del proyecto OPUS-MT. Traduce de bielorruso (codigo `bi`) a sueco (codigo `sv`) y forma parte de la familia de modelos Marian que cubre cientos de pares de idiomas con arquitectura transformer.

El modelo emplea una arquitectura transformer-align (seq2seq) entrenada sobre datos paralelos del corpus OPUS, con preprocesamiento basado en normalizacion y tokenizacion SentencePiece. Es un modelo compacto (el repositorio ocupa 0,9 GB en pesos PyTorch) pensado para despliegue ligero y traduccion de texto, no para generacion abierta.

Su relevancia practica es acotada pero clara: cubre un par de idiomas de bajos recursos (bielorruso-suECO) que los modelos multilingues grandes suelen tratar de forma deficiente, con licencia Apache 2.0 y compatibilidad directa con la libreria `transformers` y los endpoints de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq (transformer-align, Marian) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Bielorruso (bi) como origen; sueco (sv) como destino |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch y TensorFlow (repo de 0,9 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian de traduccion automatica neuronal, en la variante `transformer-align`, con encoder y decoder transformer y mecanismo de atencion. El preprocesamiento combina normalizacion de texto y tokenizacion SentencePiece.

Los datos de entrenamiento provienen del corpus OPUS, agregacion de corpus paralelos multilingues. La model card no detalla el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO; en el proyecto OPUS-MT el entrenamiento es supervisado sobre pares de frases paralelas. Los pesos originales corresponden al paquete `opus-2020-01-20`.

## Capacidades

- Traduccion de texto de bielorruso a sueco.
- Generacion de texto condicionada a la tarea de traduccion (pipeline `translation`).
- Compatible con la libreria `transformers` y con endpoints hospedados de Hugging Face.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking ni capacidades de vision o audio.
- Capacidad multilingue limitada al par bi-sv.

## Casos de uso

- Traduccion de documentacion tecnica bielorrusa a sueco: el modelo puede procesar parrafos y fichas de producto en pipelines por lotes mediante el pipeline `translation` de `transformers`, aprovechando su bajo coste de inferencia al ser un modelo compacto.
- Localizacion de contenido web: para sitios con secciones en bielorruso que necesiten version en sueco, se puede integrar en un flujo de preprocesado que normalice el texto y llame al modelo por frases.
- Traduccion de articulos de noticias o prensa: el corpus de entrenamiento (OPUS) incluye datos de dominios como noticias y textos religiosos, por lo que el modelo es adecuado para traduccion de prosa estandar.
- Investigacion en traduccion de bajos recursos: util como linea base para experimentos sobre pares linguisticos eslavo-nordico con poca cobertura en modelos multilingues masivos.
- Traduccion en entornos con recursos limitados: al ocupar 0,9 GB el repositorio completo, puede desplegarse en CPU o GPUs modestas para tareas de traduccion sin requisitos de baja latencia estrictos.
- Generacion de subtitulos o transcripciones: traduccion de segmentos cortos en flujos de post-edicion donde el texto en bielorruso se convierte a sueco antes de revision humana.

## Benchmarks y rendimiento

| Test set | BLEU | chr-F |
|---|---|---|
| JW300.bi.sv | 22,7 | 0,403 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano del repositorio (0,9 GB) es probable que la inferencia en precision completa requiera menos de 2 GB, pero es una estimacion, no un dato confirmado.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: previsiblemente si, dado el tamano reducido, pero no se especifican modelos concretos.
- Opciones de despliegue: `transformers` (PyTorch y TensorFlow), endpoints de Hugging Face. No se indica soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables del mismo par linguistico ni del mismo proyecto con datos de rendimiento equiparables.

## Limitaciones y advertencias

- Riesgo de alucinacion y errores de traduccion: al ser un modelo seq2seq entrenado sobre corpus paralelos, puede generar traducciones fluidas pero incorrectas en terminos de contenido, especialmente en terminologia tecnica o nombres propios.
- Cobertura linguistica limitada: solo traduce de bielorruso a sueco; no soporta direccion inversa ni otros idiomas.
- Sesgos de dominio: los datos de OPUS estan sesgados hacia ciertos generos (noticias, textos religiosos, contenido web), lo que puede degradar la calidad en dominios especializados.
- Longitud de contexto no documentada: el modelo no especifica ventana maxima, y los transformers seq2seq suelen limitarse a frases o parrafos cortos, lo que exige segmentar entradas largas.
- Licencia Apache 2.0: permite uso comercial y modificacion siempre que se mantenga el aviso de licencia y la atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Calidad moderada: el BLEU de 22,7 sobre JW300 indica un rendimiento aceptable pero no competitivo con modelos neuronales de mayor tamano; es recomendable revision humana en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-bi-sv
- README del proyecto OPUS-MT para el par bi-sv: https://github.com/Helsinki-NLP/OPUS-MT-train/blob/master/models/bi-sv/README.md
- Pesos originales: https://object.pouta.csc.fi/OPUS-MT-models/bi-sv/opus-2020-01-20.zip
- Traducciones del test set: https://object.pouta.csc.fi/OPUS-MT-models/bi-sv/opus-2020-01-20.test.txt
- Puntuaciones del test set: https://object.pouta.csc.fi/OPUS-MT-models/bi-sv/opus-2020-01-20.eval.txt
- Paper de OPUS-MT: https://doi.org/10.1007/s10579-023-09704-w
