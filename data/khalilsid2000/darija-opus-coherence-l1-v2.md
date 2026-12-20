# KhalilSid2000/darija-opus-coherence-l1-v2

## Resumen
`KhalilSid2000/darija-opus-coherence-l1-v2` es un modelo de traduccion automatica neuronal obtenido mediante ajuste fino de `Helsinki-NLP/opus-mt-ar-en`, un transformer encoder-decoder de la familia Marian, sobre un corpus de darija (arabe marroqui) orientado a la coherencia de traduccion. Lo desarrolla el usuario KhalilSid2000 y su proposito es traducir texto en darija a ingles con mayor consistencia que el modelo base, que fue entrenado principalmente con arabe estandar moderno.

El modelo tiene 76.372.338 parametros y se distribuye en formato `safetensors` dentro de la libreria `transformers`, con licencia Apache 2.0. Su relevancia practica radica en que cubre un par linguistico poco atendido: la darija se escribe con caracteres arabes y latinos, carece de normativa ortografica unificada y esta infrarrepresentada en los corpus de traduccion, por lo que los modelos genericos suelen producir salidas incoherentes al traducirla.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card del autor, que esta parcialmente sin completar (secciones de descripcion, usos previstos y datos de entrenamiento marcadas como "More information needed").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo Marian (familia OPUS-MT) |
| Parametros totales | 76.372.338 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible en metadatos; por el nombre y el modelo base, se orienta a darija como origen e ingles como destino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura Marian de `Helsinki-NLP/opus-mt-ar-en`: un transformer encoder-decoder con atencion completa, disenado para traduccion secuencia a secuencia. El ajuste fino se realizo con el `Trainer` de `transformers` (version 5.24.1), PyTorch 2.14.1+cu130, `datasets` 5.0.1 y `tokenizers` 0.23.3, usando precision mixta nativa (AMP).

Los hiperparametros documentados son: tasa de aprendizaje 5e-05, `train_batch_size` y `eval_batch_size` de 32, semilla 42, optimizador AdamW con betas (0.9, 0.999) y epsilon 1e-08, planificador lineal con 609 pasos de calentamiento y 10 epocas. El entrenamiento completo abarco 12.190 pasos. El autor no especifica el dataset utilizado (la model card lo indica como "None dataset") ni el numero de tokens de entrenamiento, por lo que no es posible evaluar la composicion del corpus ni si hubo etapas de RLHF o DPO, algo poco habitual en modelos de traduccion de esta familia.

## Capacidades
- Traduccion automatica de darija a ingles, tarea principal del modelo.
- Generacion de texto condicionada a una secuencia de entrada en modo `text2text-generation`.
- Coherencia a nivel de frase, segun el sufijo "coherence" del nombre del checkpoint.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico.
- No se documenta modo de razonamiento ni etiquetas think.
- No se documentan capacidades de vision, audio ni multimodalidad.
- Capacidades multilingues: no disponibles; el modelo base cubre arabe-ingles, pero el ajuste fino se limita al dominio darija-ingles segun la informacion disponible.

## Casos de uso
- Traduccion de contenido en redes sociales: el modelo puede procesar publicaciones y comentarios escritos en darija (arabe o latino) para generar versiones en ingles destinadas a moderacion o analisis de sentimiento, aprovechando que el ajuste fino se ha orientado a la coherencia de la salida.
- Localizacion de material de atencion al cliente: conversaciones de soporte en darija pueden traducirse a ingles para que equipos no arabofonos revisen tickets o chats; el modelo es ligero (76 millones de parametros) y adecuado para procesamiento por lotes.
- Construccion de corpus paralelos: traduccion de grandes volumenes de texto en darija para generar datos de entrenamiento o evaluacion de otros sistemas, con la cautela de que las salidas deben revisarse manualmente.
- Subtitulado y transcripcion: integracion en un pipeline de ASR seguido de traduccion para producir subtitulos en ingles de videos en darija, dado el bajo coste computacional del modelo.
- Analisis de opinion en mercados marroquies: traduccion previa de resenas y encuestas en darija a ingles para alimentar clasificadores entrenados solo en ingles.
- Investigacion linguistica: estudio de la variacion ortografica de la darija mediante la comparacion de traducciones generadas a partir de distintas grafias de una misma frase.

## Benchmarks y rendimiento
Los resultados declarados por el autor en la model card corresponden al conjunto de evaluacion del ajuste fino (no a benchmarks publicos estandar). El campo `model-index` no contiene entradas de resultados.

| Metrica | Valor (epoca 10, evaluacion final) | Mejor valor observado |
|---|---|---|
| Loss de evaluacion | 1.7375 | 1.6888 (epoca 5) |
| ChrF | 49.3695 | 49.3778 (epoca 9) |
| BLEU | 31.1665 | 31.7102 (epoca 9) |

Evolucion por epocas segun la model card:

| Epoca | Paso | Validation Loss | ChrF | BLEU |
|---|---|---|---|---|
| 1 | 1219 | 1.9989 | 39.7994 | 23.4182 |
| 2 | 2438 | 1.7872 | 45.4062 | 27.2582 |
| 3 | 3657 | 1.7224 | 46.5049 | 28.5214 |
| 4 | 4876 | 1.6910 | 48.1480 | 30.0981 |
| 5 | 6095 | 1.6888 | 48.8425 | 30.1962 |
| 6 | 7314 | 1.6960 | 49.2341 | 31.6375 |
| 7 | 8533 | 1.7116 | 49.3636 | 30.4699 |
| 8 | 9752 | 1.7219 | 49.2802 | 31.6896 |
| 9 | 10971 | 1.7343 | 49.3778 | 31.7102 |
| 10 | 12190 | 1.7375 | 49.3695 | 31.1665 |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros no aplican a un modelo de traduccion y no figuran datos).

## Requisitos de hardware
- VRAM estimada para inferencia en precision FP32: aproximadamente 305 MB solo para pesos (76,4 millones de parametros x 4 bytes), mas memoria para activaciones y cache de atencion; en la practica suele requerir menos de 1 GB en FP32.
- En FP16/BF16: unos 153 MB de pesos, con un consumo total de inferencia por debajo de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente, incluidas GTX 1060 6 GB, RTX 2060, RTX 3060, RTX 4090; tambien funciona en CPU, ya que el modelo es pequeno.
- Cabe holgadamente en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM.
- Opciones de despliegue: `transformers` (pipeline `text2text-generation`), servidores de inferencia compatibles con modelos Marian como Hugging Face Inference Endpoints (el tag `endpoints_compatible` esta presente), y conversiones a ONNX o CTranslate2 para mayor rendimiento. No se documentan pesos GGUF para llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera una latencia de decenas de milisegundos por frase en GPU consumer, pero no hay mediciones publicadas.
- Nota sobre el repositorio: el tamano del repo es de 9,2 GB, muy superior al de los pesos del modelo, lo que sugiere la presencia de checkpoints intermedios de entrenamiento u otros artefactos; conviene revisar los archivos antes de descargar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| darija-opus-coherence-l1-v2 | 76,4 M | no disponible | BLEU 31,17 / ChrF 49,37 en su conjunto de evaluacion | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-ar-en (modelo base) | ~77 M (familia OPUS-MT) | no disponible | No disponible en esta ficha; entrenado principalmente con arabe estandar | Apache 2.0 | Hugging Face |
| Otros modelos de traduccion darija-ingles | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificados de otros modelos especificos de darija en la informacion proporcionada, por lo que la comparativa cuantitativa con alternativas queda limitada al modelo base.

## Limitaciones y advertencias
- La model card esta incompleta: las secciones de descripcion, usos previstos y datos de entrenamiento no estan redactadas, lo que impide conocer el corpus, su procedencia y su cobertura dialectal.
- El dataset de entrenamiento figura como "None dataset", por lo que no se puede verificar la calidad, el tamano ni la licencia de los datos usados en el ajuste fino.
- Riesgo de alucinacion y de traducciones incoherentes en entradas con ortografia no vista, mezcla de arabe y latin, o darija muy coloquial, dado el caracter no normalizado de la lengua.
- La evaluacion se limita a un unico conjunto de validacion del propio entrenamiento (BLEU 31,17, ChrF 49,37); no hay evaluacion en benchmarks publicos ni comparacion con sistemas externos.
- El modelo parece estar especializado en darija como origen e ingles como destino; no se documenta traduccion inversa ni a otros idiomas.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero el autor no ofrece garantias sobre los datos de entrenamiento subyacentes.
- El tag `region:us` y el reducido numero de descargas (3) y likes (0) indican un modelo recien publicado y sin validacion comunitaria.
- El tamano del repositorio (9,2 GB) frente a los ~305 MB de pesos sugiere archivos adicionales que pueden complicar el despliegue; se recomienda descargar solo los ficheros necesarios.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/KhalilSid2000/darija-opus-coherence-l1-v2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-ar-en
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
