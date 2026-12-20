# KhalilSid2000/darija-opus-coherence-l0-v2

## Resumen

`darija-opus-coherence-l0-v2` es un modelo de traduccion automatica neuronal (NMT) basado en la arquitectura Marian, obtenido mediante ajuste fino de `Helsinki-NLP/opus-mt-ar-en` sobre un corpus no documentado en la model card. El autor, KhalilSid2000, lo publica en Hugging Face con licencia Apache 2.0 y la etiqueta de tarea `text2text-generation`. Por el nombre del repositorio, el modelo esta orientado a la traduccion de darija (arabe dialectal marroqui) hacia ingles, aunque la model card no explicita el par de idiomas ni el dataset de entrenamiento.

Con 76,37 millones de parametros de pesos completos, es un modelo compacto de tipo encoder-decoder que puede ejecutarse en CPU o en GPU de gama baja. Su relevancia practica radica en que los modelos OPUS-MT multilingues estandar tienen un rendimiento limitado en dialectos arabes; un ajuste fino especifico puede mejorar la coherencia de las traducciones de darija, aunque la documentacion publicada es muy escasa y no permite verificar el alcance real del ajuste.

La model card reporta en el conjunto de evaluacion una perdida de 1,8927, un ChrF de 48,5658 y un BLEU de 30,2012, sin especificar el conjunto de test ni el numero de ejemplos. El repositorio ocupa 8,3 GB, un tamano desproporcionado para un modelo de 76 millones de parametros, lo que sugiere que contiene artefactos de entrenamiento (checkpoints intermedios, optimizador) ademas de los pesos finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder, seq2seq) |
| Parametros totales | 76.372.338 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no documentada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (por nombre del repo, darija a ingles; no confirmado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Biblioteca | transformers |
| Modelo base | Helsinki-NLP/opus-mt-ar-en |
| Tamano del repositorio | 8,3 GB |
| Tarea | text2text-generation (traduccion) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Marian de `Helsinki-NLP/opus-mt-ar-en`: un transformer encoder-decoder con atencion completa, disenado originalmente para traduccion automatica neuronal. No emplea mecanismos MoE, atencion lineal ni decodificacion especulativa. Los 76,37 millones de parametros corresponden a los pesos completos del checkpoint.

El ajuste fino se realizo con el `Trainer` de Hugging Face durante 10 epocas, con `learning_rate` de 5e-05, `train_batch_size` de 32, `eval_batch_size` de 32, semilla 42, optimizador AdamW (`betas=(0.9, 0.999)`, `epsilon=1e-08`), planificador lineal con 609 pasos de calentamiento y precision mixta nativa (AMP). El entrenamiento alcanzo el paso 10.971. No se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF, DPO o tecnicas de aumentacion de datos; la model card indica "None dataset" y "More information needed" en las secciones de descripcion, usos previstos y datos de entrenamiento.

La curva de entrenamiento muestra sobreajuste a partir de la epoca 5: la perdida de entrenamiento baja de 2,0993 a 0,5868, mientras que la perdida de validacion toca minimo en 1,7446 (epoca 4) y sube hasta 1,8927 en la epoca 10. El ChrF maximo se alcanza en la epoca 7 (48,7108) y el BLEU maximo en la epoca 6 (30,7815); el checkpoint final no es el mejor en ninguna de las dos metricas.

## Capacidades

- Traduccion automatica de texto (seq2seq) entre el par de idiomas del ajuste fino, presumiblemente darija a ingles.
- Generacion de texto condicionada a una secuencia de entrada mediante el pipeline `text2text-generation` de transformers.
- Compatible con los endpoints de Hugging Face (`endpoints_compatible`).
- No dispone de soporte documentado de tool calling ni de function calling.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso.
- No dispone de modo de razonamiento (etiquetas think) ni de capacidades de vision o audio.
- Capacidades multilingues: no disponibles; el modelo esta especializado en un unico par de idiomas.
- No se documentan capacidades de control de estilo, terminologia ni traduccion con restricciones.

## Casos de uso

- Traduccion de contenido en darija para moderacion de plataformas: el modelo puede procesar mensajes de usuarios en arabe dialectal marroqui y convertirlos a ingles para su clasificacion posterior con modelos de moderacion entrenados en ingles.
- Localizacion de contenidos de redes sociales: traduccion por lotes de comentarios y publicaciones en darija a ingles para analisis de sentimiento o extraccion de temas en pipelines de analitica.
- Subtitulado y transcripcion de audio en darija: combinado con un sistema ASR previo, el modelo traduce las transcripciones al ingles para generar subtitulos o resumenes.
- Atencion al cliente en mercados del norte de Africa: integrado en un sistema de ticketing, traduce las consultas de clientes en darija a ingles para que agentes o clasificadores automaticos las procesen.
- Investigacion en linguistica computacional: como punto de partida para experimentos de traduccion de dialectos arabes, comparando su rendimiento con el modelo base `opus-mt-ar-en` y con modelos multilingues de mayor tamano.
- Traduccion asistida en entornos con recursos limitados: al tener 76 millones de parametros, puede desplegarse en CPU o en GPU de gama baja para traduccion en tiempo real en aplicaciones de mensajeria o formularios web.
- Generacion de datos paralelos: uso del modelo para producir traducciones preliminares que luego se revisan manualmente, ampliando corpus darija-ingles para entrenar modelos mayores.

## Benchmarks y rendimiento

La model card declara los siguientes resultados en el conjunto de evaluacion (sin especificar el conjunto ni el numero de ejemplos):

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 1,8927 |
| ChrF | 48,5658 |
| BLEU | 30,2012 |

Evolucion durante el entrenamiento (mejores valores por metrica):

| Metrica | Mejor valor | Epoca |
|---|---|---|
| Validation loss | 1,7446 | 4 |
| ChrF | 48,7108 | 7 |
| BLEU | 30,7815 | 6 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El `model-index` del autor contiene una entrada sin resultados.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,3 GB para los pesos (76,37 M de parametros), mas memoria para activaciones y KV cache; en la practica, menos de 2 GB en la mayoria de configuraciones.
- VRAM estimada en FP16/BF16: aproximadamente 0,15 GB para los pesos; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050, RTX 2060, RTX 3060, RTX 4090); tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas, incluidas las integradas con suficiente memoria compartida.
- Opciones de despliegue: `transformers` (pipeline `text2text-generation`), `optimum` para exportacion a ONNX, y servidores de inferencia compatibles con modelos seq2seq como TGI o vLLM (soporte de Marian limitado en vLLM; conviene verificar). No se documenta soporte GGUF ni llama.cpp.
- Latencia y throughput estimados: no disponibles. Para un modelo de 76 M de parametros en GPU consumer se espera una latencia por frase del orden de decenas de milisegundos, pero no hay mediciones publicadas.
- Nota: el repositorio ocupa 8,3 GB, por lo que la descarga completa es pesada aunque la inferencia solo requiera los pesos finales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| darija-opus-coherence-l0-v2 | 76,37 M | no disponible | BLEU 30,20 / ChrF 48,57 (eval. propia) | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-ar-en | ~76 M (modelo base) | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-mul-en | ~76 M | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Modelos NMT multilingues tipo NLLB-200 (200M+) | >=200 M | no disponible | no disponible en esta ficha | CC-BY-NC 4.0 (variantes) | Hugging Face |

La comparativa se limita a modelos de la misma familia OPUS-MT y a alternativas multilingues de mayor tamano. No hay datos de benchmarks comparativos publicados en la informacion disponible para establecer una comparacion cuantitativa con el modelo base.

## Limitaciones y advertencias

- Documentacion muy escasa: la model card no especifica el dataset de entrenamiento, el par de idiomas exacto, la longitud de contexto ni el conjunto de evaluacion, lo que impide reproducir o validar los resultados.
- Sobreajuste: la perdida de validacion empeora desde la epoca 4 hasta la 10, y el checkpoint final no es el mejor en BLEU ni en ChrF; conviene evaluar checkpoints intermedios si se dispone de ellos.
- Riesgo de alucinacion en traduccion: como todo modelo NMT, puede generar traducciones fluidas pero incorrectas, especialmente en segmentos ambiguos o con vocabulario dialectal poco representado.
- Cobertura limitada de darija: el modelo base esta entrenado en arabe estandar moderno; el ajuste fino sobre un corpus no documentado puede no cubrir la variabilidad dialectal, la code-switching con frances o la ortografia no estandar de la darija.
- Sesgos: no se documenta ningun analisis de sesgos; los modelos NMT heredan sesgos de genero y culturales de los corpus de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base `Helsinki-NLP/opus-mt-ar-en` tambien es Apache 2.0, por lo que no hay conflicto conocido; aun asi, conviene revisar las condiciones del corpus de ajuste fino, que no se documenta.
- Tamano del repositorio: 8,3 GB para un modelo de 76 M de parametros indica artefactos extra; verificar que los pesos finales estan en la raiz antes de integrarlo en produccion.
- Sin soporte documentado de cuantizacion ni de formatos GGUF, lo que limita su uso en herramientas como llama.cpp u Ollama.
- No apto para tareas generativas generales: es un modelo de traduccion especializado, no un modelo de proposito general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KhalilSid2000/darija-opus-coherence-l0-v2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-ar-en
- Repositorio OPUS-MT (Helsinki-NLP): https://github.com/Helsinki-NLP/OPUS-MT-train
- Documentacion de transformers (text2text-generation): https://huggingface.co/docs/transformers/tasks/translation
