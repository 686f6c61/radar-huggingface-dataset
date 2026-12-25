# KhalilSid2000/darija-opus-coherence-l1-multi-conventions-v2

## Resumen

`darija-opus-coherence-l1-multi-conventions-v2` es un modelo de traduccion automatica neuronal obtenido por ajuste fino (fine-tuning) de `Helsinki-NLP/opus-mt-ar-en`, el modelo Marian de traduccion arabe-ingles desarrollado por el grupo Language Technology de la Universidad de Helsinki. El autor, KhalilSid2000, lo publica en Hugging Face con licencia Apache 2.0 y lo orienta a la traduccion de dariya marroqui (arabe dialectal magrebi) hacia ingles, segun se deduce del nombre del repositorio.

Se trata de un modelo encoder-decoder de tipo transformer de 76,37 millones de parametros, con la arquitectura Marian propia de la familia OPUS-MT. El repositorio pesa 9,2 GB, lo que sugiere la inclusion de multiples checkpoints o artefactos de entrenamiento ademas de los pesos finales en safetensors. La model card es la generada automaticamente por el `Trainer` de Transformers y no documenta el conjunto de datos de entrenamiento ni las limitaciones previstas.

Su relevancia es acotada pero practica: los modelos OPUS-MT para arabe estandar rinden de forma irregular sobre dariya, un registro con mucha variacion ortografica y poca cobertura en corpus paralelos. Un ajuste fino especifico con 10 epocas e hiperparametros publicados permite replicar el entrenamiento y evaluar si mejora la coherencia en la salida para este dialecto. Con 4 descargas y 0 likes en el momento de la consulta, es un modelo de investigacion incipiente, no un artefacto validado en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (MarianMT, familia OPUS-MT) |
| Parametros totales | 76.372.338 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no declarada en la model card; los modelos Marian de OPUS-MT trabajan con secuencias de hasta 512 tokens en la practica) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors en precision de entrenamiento; no se documentan versiones GGUF ni cuantizadas) |
| Idiomas soportados | no disponible en metadatos; por nombre del repositorio y modelo base, se orienta a dariya marroqui hacia ingles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Helsinki-NLP/opus-mt-ar-en`, un transformer encoder-decoder de arquitectura Marian con 76,37 millones de parametros entrenado originalmente para traducir arabe a ingles. El ajuste fino se ha realizado con el `Trainer` de Transformers usando `generated_from_trainer`, con los siguientes hiperparametros declarados: tasa de aprendizaje 5e-05, tamano de lote de entrenamiento 32, tamano de lote de evaluacion 32, semilla 42, optimizador AdamW con betas (0.9, 0.999) y epsilon 1e-08, planificador lineal con 609 pasos de calentamiento, 10 epocas y precision mixta nativa AMP. El entrenamiento alcanzo el paso 12.190, lo que implica aproximadamente 1.219 pasos por epoca.

El conjunto de datos de entrenamiento no se especifica: la model card indica literalmente "on the None dataset", por lo que no hay informacion sobre el numero de tokens, la composicion del corpus paralelo ni si hubo tecnicas de alineamiento, filtrado o aumento de datos. Tampoco se documenta el uso de RLHF, DPO ni ninguna innovacion tecnica mas alla del propio ajuste supervisado. El nombre del repositorio sugiere experimentos previos con variantes de coherencia y convenciones ortograficas (L1, multi-conventions), pero no hay detalle publicado al respecto. Las versiones de framework empleadas fueron Transformers 5.24.1, PyTorch 2.14.1+cu130, Datasets 5.0.1 y Tokenizers 0.23.3.

## Capacidades

- Traduccion automatica de texto en direccion dariya marroqui a ingles, heredada del modelo base arabe-ingles.
- Generacion de texto condicionada a secuencia de entrada (`text2text-generation`), no generacion abierta ni conversacional.
- Salida en ingles estandar para frases cortas y de longitud media, tipica de MarianMT.
- Compatible con el pipeline `text2text-generation` de Transformers y con `endpoints_compatible` del Hub.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo de pensamiento (etiquetas think) documentado.
- No dispone de capacidades de vision, audio ni multimodalidad.
- Soporte multilingue no documentado; no se declara cobertura de otros dialectos arabes ni de otras lenguas de destino.

## Casos de uso

- Traduccion de contenido en redes sociales de habla dariya: el modelo puede pasar comentarios, tuits y mensajes cortos de dariya a ingles para analisis de sentimiento o moderacion, aprovechando que hereda la arquitectura Marian optimizada para frases cortas.
- Localizacion de fichas de producto y resenas de comercio electronico: el encoder-decoder procesa descripciones breves con vocabulario coloquial magrebi y devuelve texto en ingles para catalogos internacionales.
- Subtitulado y transcripcion de videos cortos: al traducir segmentos de pocos segundos (10-30 tokens), encaja con el regimen de longitudes para el que MarianMT mantiene calidad estable.
- Punto de partida para investigacion en traduccion de dialectos: los hiperparametros y la curva de evaluacion publicados permiten reproducir el ajuste fino y comparar variantes de normalizacion ortografica de dariya.
- Etiquetado de corpus paralelos: generar traducciones de referencia preliminares para anotadores humanos que revisen y corrijan, reduciendo el coste de creacion de datasets dariya-ingles.
- Evaluacion comparativa de modelos OPUS-MT: sirve como baseline afinado frente a los modelos arabe-ingles genericos de Helsinki-NLP en tareas de dariya, dado que expone BLEU y chrF por epoca.

## Benchmarks y rendimiento

Los resultados declarados por el autor corresponden al conjunto de evaluacion del ajuste fino, no a benchmarks estandar publicos como MMLU, HumanEval o GSM8K. El `model-index` del repositorio aparece con la lista de resultados vacia (`results: []`).

| Metrica (conjunto de evaluacion) | Valor final (epoca 10) |
|---|---|
| Loss de validacion | 1,7310 |
| chrF | 49,4356 |
| BLEU | 31,5461 |

Evolucion por epoca segun la model card:

| Epoca | Paso | Loss de validacion | chrF | BLEU |
|---|---|---|---|---|
| 1 | 1219 | 2,0044 | 39,5310 | 23,2256 |
| 2 | 2438 | 1,7904 | 45,0820 | 27,0403 |
| 3 | 3657 | 1,7193 | 46,3092 | 28,8718 |
| 4 | 4876 | 1,6905 | 47,9756 | 29,5663 |
| 5 | 6095 | 1,6850 | 48,9893 | 31,2113 |
| 6 | 7314 | 1,6937 | 49,1221 | 31,3424 |
| 7 | 8533 | 1,7073 | 49,0892 | 30,5329 |
| 8 | 9752 | 1,7147 | 49,1291 | 31,4086 |
| 9 | 10971 | 1,7279 | 49,4351 | 31,8926 |
| 10 | 12190 | 1,7310 | 49,4356 | 31,5461 |

La perdida de validacion alcanza su minimo en la epoca 5 (1,6850) y aumenta ligeramente despues, mientras que chrF y BLEU siguen subiendo hasta la epoca 9-10, lo que indica un ligero sobreajuste en terminos de perdida sin degradacion inmediata de la metrica de traduccion. No se publican resultados frente a otros modelos ni sobre conjuntos de prueba independientes.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 305 MB solo para los pesos (76,37 millones de parametros a 4 bytes). En la practica, con overhead de activaciones y el tokenizador, cabe holgadamente en menos de 1 GB de VRAM.
- VRAM estimada en fp16/bf16: alrededor de 153 MB para los pesos, con margen amplio para lotes de decenas de secuencias.
- GPU recomendadas: no se requiere GPU de gama alta; cualquier GPU consumer con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, RTX 4090) es suficiente. En servidor, A100 o H100 no aportan ventaja significativa por el reducido tamano del modelo.
- Cabe en GPU consumer y tambien en CPU: la inferencia en CPU es viable para volumenes moderados, con latencias del orden de decenas a cientos de milisegundos por frase.
- Opciones de despliegue: Transformers con el pipeline `text2text-generation`, servidores de inferencia compatibles con Hugging Face Inference Endpoints (`endpoints_compatible` en los tags), y exportacion a ONNX para optimizacion. No se documentan conversiones a GGUF, vLLM, TGI ni Ollama; vLLM y TGI son tecnicamente viables pero no estan probadas en la model card.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| KhalilSid2000/darija-opus-coherence-l1-multi-conventions-v2 | 76,37 M | no disponible | Apache 2.0 | Dariya marroqui a ingles (ajuste fino) | Hugging Face, 4 descargas |
| Helsinki-NLP/opus-mt-ar-en | ~74-77 M (misma familia Marian) | no disponible | CC-BY-4.0 (modelo base OPUS-MT) | Arabe estandar a ingles generico | Hugging Face, ampliamente usado |
| Helsinki-NLP/opus-mt-ar-fr / otros destinos OPUS-MT | ~70-80 M | no disponible | CC-BY-4.0 | Arabe a otras lenguas europeas | Hugging Face |
| Modelos de traduccion multilingue tipo NLLB-200 | 600 M a 54 B segun variante | no disponible en esta ficha | CC-BY-NC 4.0 en variantes grandes | Multilingue, incluye arabe y dariya de forma parcial | Hugging Face |

Notas: la licencia del modelo base `Helsinki-NLP/opus-mt-ar-en` es CC-BY-4.0 segun la documentacion publica del proyecto OPUS-MT, mientras que este ajuste fino se declara bajo Apache 2.0; conviene revisar la compatibilidad de licencias antes de uso comercial. El rendimiento de NLLB sobre dariya no se compara aqui porque no hay datos en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta el conjunto de entrenamiento ni el de evaluacion: no se puede saber si hay fuga de datos entre ambos ni evaluar la representatividad del corpus.
- No se publican resultados sobre conjuntos de prueba independientes; las cifras de BLEU 31,55 y chrF 49,44 corresponden exclusivamente al conjunto de evaluacion del propio autor.
- El nombre del modelo sugiere su uso para dariya, pero la model card no confirma los idiomas reales de entrenamiento ni su cobertura geografica.
- La perdida de validacion aumenta desde la epoca 5 hasta la 10, lo que indica sobreajuste moderado; las epocas finales pueden no ser las optimas para generalizacion.
- Riesgo de alucinacion y traducciones infieles: como cualquier MarianMT de 76 M de parametros, puede producir traducciones fluidas pero incorrectas ante vocabulario coloquial, transliteraciones o jerga no vista.
- La variacion ortografica de la dariya (alfabeto arabe, latino, arabizi) no se aborda en la documentacion; el rendimiento puede degradarse gravemente segun la convencion de escritura de la entrada.
- Longitud de contexto no declarada; los modelos OPUS-MT de la familia suelen limitarse a 512 tokens, y la calidad cae en secuencias largas.
- Licencia: aunque el repositorio se declara Apache 2.0, el modelo base OPUS-MT usa CC-BY-4.0; verificar la obligacion de atribucion y la compatibilidad para uso comercial antes de desplegar.
- Con 4 descargas y 0 likes, no hay evidencia comunitaria de calidad ni soporte; no se recomienda su uso en produccion sin evaluacion propia.
- El repositorio ocupa 9,2 GB para un modelo de 76 M de parametros, por lo que probablemente incluye checkpoints intermedios; descargar solo los ficheros de safetensors necesarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KhalilSid2000/darija-opus-coherence-l1-multi-conventions-v2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-ar-en
- Guia de MarianMT en Transformers: https://huggingface.co/docs/transformers/model_doc/marian
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/OPUS-MT
