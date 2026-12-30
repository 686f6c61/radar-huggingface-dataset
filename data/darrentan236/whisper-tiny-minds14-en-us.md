# darrentan236/whisper-tiny-minds14-en-us

## Resumen

`darrentan236/whisper-tiny-minds14-en-us` es un ajuste fino (fine-tuning) del modelo `openai/whisper-tiny` de OpenAI, especializado en reconocimiento automático del habla (ASR) sobre el subconjunto en ingles estadounidense del dataset `PolyAI/minds14`. Lo publica el usuario `darrentan236` en Hugging Face bajo licencia Apache 2.0 y con el formato estandar de `transformers`, lo que permite cargarlo directamente con la clase `WhisperForConditionalGeneration`.

El modelo conserva la arquitectura encoder-decoder de tipo transformer propia de la familia Whisper, con 37.760.640 parametros totales (aproximadamente 37,8 millones), lo que lo situa en la gama mas ligera de la familia. Su proposito es servir como punto de partida o demostracion de ajuste fino para transcripcion de audio en dominios concretos, en este caso el corpus MINDS-14 de PolyAI, orientado a grabaciones de consultas bancarias.

Su relevancia es limitada pero util como referencia: se trata de un modelo pequeno entrenado en apenas 112 pasos (4 epocas con batches de 16), con un WER declarado de 0,3196 sobre el conjunto de evaluacion. Es un ejemplo representativo de experimentos de fine-tuning rapidos sobre Whisper-tiny, adecuado para pruebas de concepto y para validar pipelines de ASR antes de escalar a modelos mayores o a datasets mas amplios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper, `WhisperForConditionalGeneration`) |
| Parametros totales | 37.760.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper-tiny trabaja con ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre el subconjunto en-US de MINDS-14) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-tiny`, un transformer encoder-decoder disenado para ASR que procesa espectrogramas Mel de audio de 30 segundos y genera tokens de texto. El ajuste fino se realizo con la libreria `transformers` (version 4.57.1), PyTorch 2.16.0+cu132, `datasets` 3.2.0 y `tokenizers` 0.22.2, mediante el flujo `Trainer` estandar.

Los hiperparametros declarados en la model card son: `learning_rate` 0,0001, `train_batch_size` 8, `eval_batch_size` 8, `gradient_accumulation_steps` 2 (batch efectivo de 16), `seed` 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, planificador lineal con 50 pasos de warmup y 4 epocas. El dataset de entrenamiento es `PolyAI/minds14`, del que no se especifica el numero de ejemplos ni la composicion exacta del split utilizado. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en ingles estadounidense, segun el ajuste sobre MINDS-14.
- Generacion de transcripciones sobre ventanas de audio de hasta 30 segundos, herencia directa de Whisper-tiny.
- No se documentan capacidades de traduccion, deteccion de idioma, tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multimodales adicionales (vision, audio generativo) mas alla del ASR.
- El modelo hereda la estructura de Whisper, por lo que tecnicamente soporta las tareas estandar de la arquitectura, pero la model card no declara explicitamente ninguna capacidad distinta del ASR.

## Casos de uso

- Transcripcion de grabaciones de consultas bancarias: el ajuste sobre MINDS-14 (corpus de llamadas a servicios financieros) lo hace adecuado para prototipos de transcripcion de atencion al cliente en ese dominio concreto, siempre que el audio sea en ingles estadounidense.
- Pruebas de concepto de pipelines de ASR: por su tamano reducido (37,8 millones de parametros) y su bajo coste de inferencia, sirve para validar integraciones con `transformers`, `pipeline("automatic-speech-recognition")` o servidores de inferencia antes de migrar a modelos mayores.
- Generacion de subtitulos en entornos con recursos limitados: puede ejecutarse en CPU o en GPU de gama baja, lo que permite prototipar subtitulado automatico en dispositivos sin acelerador dedicado.
- Ajuste fino adicional como base: al estar bajo Apache 2.0 y en formato `transformers`, puede reentrenarse sobre otros corpus de ASR para experimentos academicos o internos.
- Evaluacion comparativa de tecnicas de fine-tuning: el historial de entrenamiento (4 epocas, 112 pasos) y las metricas por epoca lo convierten en un caso de estudio util para analizar sobreajuste en Whisper-tiny.
- Docencia y formacion en ASR: sirve como ejemplo minimo y reproducible de ajuste fino de un modelo de reconocimiento de voz con `Trainer` y `datasets`.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor | Dataset | Verificado |
|---|---|---|---|
| WER | 0,3195558297347316 | PolyAI/minds14 | No |
| WER Ortho | 0,3264 | PolyAI/minds14 | No |
| Loss (evaluacion) | 0,7032 | PolyAI/minds14 | No |

Evolucion durante el entrenamiento:

| Epoca | Step | Training Loss | Validation Loss | WER | WER Ortho |
|---|---|---|---|---|---|
| 1.0 | 28 | 1,1338 | 0,6083 | 0,3270 | 0,3329 |
| 2.0 | 56 | 0,3907 | 0,6893 | 0,3572 | 0,3636 |
| 3.0 | 84 | 0,1081 | 0,6899 | 0,5620 | 0,5661 |
| 4.0 | 112 | 0,0345 | 0,7032 | 0,3196 | 0,3264 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 37,8 millones de parametros, la huella en precision FP32 ronda los 150 MB de pesos, por lo que es esperable que quepa en cualquier GPU consumer, aunque no se aporta medicion oficial.
- GPU recomendadas: no disponible. Por tamano, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) deberia ser suficiente; no hay datos especificos del autor.
- Cabe en GPU consumer: si, previsiblemente, dado el reducido numero de parametros, aunque no se documenta explicitamente.
- Opciones de despliegue: `transformers` (libreria declarada), pipeline `automatic-speech-recognition`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER en MINDS-14 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `darrentan236/whisper-tiny-minds14-en-us` | 37,8 M | no disponible | 0,3196 (no verificado) | Apache 2.0 | Hugging Face |
| `openai/whisper-tiny` (modelo base) | 37,8 M | no disponible | no disponible | Apache 2.0 | Hugging Face |
| `openai/whisper-base` | ~74 M | no disponible | no disponible | Apache 2.0 | Hugging Face |
| `openai/whisper-small` | ~244 M | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de resultados de WER de los modelos comparables sobre el mismo subconjunto de MINDS-14 en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- Model card generada automaticamente: las secciones de descripcion, usos previstos, limitaciones y datos de entrenamiento aparecen como "More information needed", por lo que no hay documentacion del autor sobre sesgos o restricciones.
- El WER de 0,3196 no esta verificado (`verified: false`) y procede de un entrenamiento muy corto (112 pasos), con sobreajuste visible: el training loss cae de 1,1338 a 0,0345 mientras la validation loss sube de 0,6083 a 0,7032.
- El WER empeora en la epoca 3 (0,5620) y mejora en la 4 (0,3196), lo que sugiere inestabilidad en la evaluacion y poca fiabilidad de las metricas.
- Dominio muy restringido: ajustado sobre el subconjunto en-US de MINDS-14 (consultas bancarias), por lo que su rendimiento fuera de ese dominio o en otros acentos e idiomas es desconocido.
- No se especifica la composicion del split de evaluacion ni el numero de ejemplos, lo que impide reproducir los resultados.
- Riesgo de alucinacion y errores de transcripcion propio de Whisper-tiny, agravado por el ajuste limitado.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de `openai/whisper-tiny` conviene revisar las condiciones del modelo base.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darrentan236/whisper-tiny-minds14-en-us
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Dataset: https://huggingface.co/datasets/PolyAI/minds14
- Repositorio de Whisper (OpenAI): https://github.com/openai/whisper
- Paper de Whisper: no disponible en la informacion proporcionada.
