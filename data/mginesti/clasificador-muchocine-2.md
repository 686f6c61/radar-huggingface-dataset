# mginesti/clasificador-muchocine-2

## Resumen

clasificador-muchocine-2 es un modelo de clasificación de texto en castellano obtenido mediante fine-tuning supervisado del modelo base mrm8488/electricidad-base-discriminator, un encoder tipo ELECTRA preentrenado en espanol. Lo publica el usuario mginesti en Hugging Face y esta disenado especificamente para la tarea de clasificacion sobre el dataset muchocine, un corpus de resenas cinematograficas en castellano. El modelo resuelve el problema de asignar una etiqueta categorica a fragmentos de texto, en este caso presumiblemente relacionada con la valoracion o el contenido de las criticas de cine.

Tecnicamente se trata de un transformer encoder de aproximadamente 110 millones de parametros, con una ventana de contexto heredada del modelo base (tipicamente 512 tokens en ELECTRA). El repositorio ocupa 0,4 GB en formato safetensors y es compatible con la libreria transformers y con endpoints de inferencia. No es un modelo generativo: su salida es una distribucion de probabilidad sobre las clases definidas durante el entrenamiento.

Su relevancia es limitada y muy especifica: se trata de un experimento de fine-tuning con resultados moderados (accuracy de 0,5258 en validacion) y documentacion minima. Resulta util como referencia para quien quiera reproducir o mejorar un clasificador de resenas cinematograficas en espanol, pero no esta pensado para uso general ni para produccion sin una evaluacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo ELECTRA (base discriminator) |
| Parametros totales | 109.854.725 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, tipicamente 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base es de espanol) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tarea | text-classification |
| Modelo base | mrm8488/electricidad-base-discriminator |
| Tamano del repositorio | 0,4 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de mrm8488/electricidad-base-discriminator, un ELECTRA en espanol. ELECTRA emplea un esquema de preentrenamiento con un discriminador que distingue tokens reales de tokens sustituidos por un generador, lo que resulta mas eficiente en computo que el enmascaramiento clasico de BERT. Sobre esta base se anade una cabeza de clasificacion y se ajusta de forma supervisada sobre el dataset muchocine.

Los hiperparametros documentados en la model card son: learning rate de 5e-05, batch de entrenamiento y evaluacion de 8, semilla 42, optimizador AdamW (variante fused) con betas (0,9, 0,999) y epsilon 1e-08, scheduler lineal y 3 epocas. El entrenamiento consta de 1161 pasos (387 por epoca). No se documenta el numero de tokens de entrenamiento ni la composicion del dataset, y no consta que se haya aplicado RLHF ni DPO, algo esperable en un clasificador encoder. La model card fue generada automaticamente por el Trainer y no incluye descripcion del modelo, usos previstos ni limitaciones.

## Capacidades

- Clasificacion de texto en castellano sobre el dominio de resenas cinematograficas (muchocine).
- Salida de etiquetas categoricas con sus probabilidades asociadas via pipeline de text-classification.
- Compatibilidad con la libreria transformers y con endpoints de inferencia (tag endpoints_compatible).
- No dispone de generacion de texto, razonamiento libre ni codigo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues no documentadas; el modelo base es de espanol.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Clasificacion de criticas de cine: dado un texto de resena, el modelo devuelve la etiqueta aprendida durante el fine-tuning, util para etiquetado automatico de un corpus de resenas en castellano.
- Filtrado y moderacion de resenas: se puede emplear como primer filtro para separar resenas positivas de negativas antes de una revision humana.
- Analisis de sentimiento acotado al dominio: si las clases del dataset muchocine se corresponden con polaridad, el modelo sirve para agregar opiniones sobre peliculas.
- Etiquetado de datos a escala: procesar grandes volumenes de resenas con un encoder de 110 millones de parametros es barato en GPU, lo que permite preetiquetar datasets para revision posterior.
- Punto de partida para fine-tuning adicional: al ser un checkpoint ELECTRA ajustado, puede servir como inicializacion para otras tareas de clasificacion en espanol.
- Investigacion y docencia: ejemplo reproducible de pipeline de fine-tuning con Trainer, util para comparar estrategias de entrenamiento sobre un dataset publico.
- Deteccion de contenido en resenas: si las clases lo permiten, para marcar resenas que requieran atencion editorial.

## Benchmarks y rendimiento

La model card declara los siguientes resultados en el conjunto de evaluacion:

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 1,1225 |
| Accuracy | 0,5258 |

Evolucion durante el entrenamiento:

| Epoca | Step | Validation loss | Accuracy |
|---|---|---|---|
| 1 | 387 | 1,3191 | 0,4134 |
| 2 | 774 | 1,0984 | 0,4974 |
| 3 | 1161 | 1,1225 | 0,5258 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K ni otros) en la informacion disponible. Tampoco se aporta comparacion con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, unos 0,44 GB de pesos mas overhead de activaciones; en fp16, aproximadamente 0,22 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050, RTX 2060, RTX 3060, RTX 4090, A100, H100). Para lotes grandes conviene una GPU con mas memoria, pero el modelo es muy ligero.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en CPU para inferencia de baja latencia.
- Opciones de despliegue: transformers con pipeline de text-classification, TGI, vLLM (soporte de modelos encoder limitado), ONNX Runtime y TorchScript. No se documenta soporte GGUF ni Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera una latencia de milisegundos por muestra en GPU y throughput alto con batching, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clasificador-muchocine-2 | 109,8 M | no disponible | Clasificacion de resenas (muchocine) | no disponible | Hugging Face |
| mrm8488/electricidad-base-discriminator | ~110 M | no disponible | Encoder base espanol | no disponible | Hugging Face |
| BETO (dccuchile/bert-base-spanish-wwm-cased) | ~110 M | 512 | Encoder base espanol | no disponible | Hugging Face |
| robertuito (pysentimiento/robertuito-base-uncased) | ~110 M | 512 | Encoder base espanol (tweets) | no disponible | Hugging Face |

La comparacion directa de rendimiento no es posible porque no hay benchmarks publicados para este checkpoint mas alla de la accuracy de validacion. Los tres modelos alternativos son encoders de tamano similar en espanol que sirven como base para tareas de clasificacion; la eleccion entre ellos depende del dominio y del fine-tuning realizado.

## Limitaciones y advertencias

- Accuracy de validacion de 0,5258: el rendimiento es moderado y probablemente insuficiente para produccion sin mejoras.
- Documentacion minima: la model card esta generada automaticamente y no describe el modelo, los usos previstos ni las limitaciones.
- Licencia no disponible: no se puede confirmar el uso comercial; hay que contactar con el autor o asumir restricciones.
- Idiomas no documentados: aunque el modelo base es de espanol, no se garantiza el comportamiento en otros idiomas ni en variedades del espanol distintas a las del dataset.
- Dominio muy acotado: entrenado sobre resenas de cine (muchocine); su comportamiento fuera de ese dominio es incierto.
- Riesgo de sesgos: al derivar de un corpus de resenas, puede heredar sesgos de opinion, genero o cultura presentes en los datos.
- Riesgo de alucinacion no aplica en sentido generativo, pero si puede producir clasificaciones erroneas con alta confianza.
- Sin garantias de robustez ante texto adversarial, ruido ortografico o resenas muy largas que excedan la ventana del encoder.
- Sin datos de evaluacion fuera del conjunto de validacion; no hay test independiente reportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mginesti/clasificador-muchocine-2
- Modelo base: https://huggingface.co/mrm8488/electricidad-base-discriminator
