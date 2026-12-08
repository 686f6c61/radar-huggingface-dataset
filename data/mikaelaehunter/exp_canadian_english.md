# mikaelaehunter/exp_canadian_english

## Resumen

Whisper tiny canadian_english es un ajuste fino (fine-tuning) del modelo de reconocimiento automatico del habla openai/whisper-tiny, desarrollado por el usuario mikaelaehunter y publicado en Hugging Face bajo licencia Apache 2.0. El objetivo declarado es especializar el modelo base de OpenAI en la transcripcion de ingles canadiense, una variante del ingles con particularidades foneticas y lexicas propias, a partir de un dataset denominado canadian_english.

Se trata de un modelo de la familia Whisper, una arquitectura transformer encoder-decoder disenada originalmente por OpenAI para tareas de speech-to-text multilingue. Al partir de la variante tiny, el modelo conserva el tamano reducido del original (37,7 millones de parametros) y su vocacion de despliegue ligero, lo que lo hace adecuado para entornos con recursos limitados o para inferencia en tiempo real en CPU.

La relevancia de esta ficha es acotada: se trata de un experimento de ajuste fino con escasa documentacion (la model card indica explicitamente "More information needed" en varias secciones), 50 descargas y un unico like en el momento de la consulta. Resulta util como referencia de un caso de especializacion dialectal de Whisper, pero no debe considerarse un modelo de produccion sin una evaluacion adicional por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) |
| Parametros totales | 37.760.640 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; al ser un modelo transformers con safetensors, es compatible con cuantizaciones estandar (int8, float16) mediante herramientas externas |
| Idiomas soportados | en (ingles; el ajuste se orienta a ingles canadiense) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper de OpenAI, un transformer encoder-decoder que convierte espectrogramas Mel de audio en tokens de texto. La variante tiny es la mas pequena de la familia y esta pensada para inferencia rapida con un coste computacional bajo. El ajuste fino se realizo sobre el checkpoint openai/whisper-tiny, por lo que conserva la tokenizacion y el preprocesado originales del modelo base.

Los hiperparametros de entrenamiento documentados en la model card son: learning rate de 2,93e-05, batch de entrenamiento de 8, batch de evaluacion de 16, semilla 42, optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal con 40 pasos de warmup, 400 pasos de entrenamiento totales y precision mixta nativa AMP. El entrenamiento se ejecuto con Transformers 5.23.0.dev0, PyTorch 2.11.0+cu130, Datasets 5.1.0 y Tokenizers 0.23.3. No se documenta el numero de tokens de audio ni la composicion del dataset canadian_english, ni si se aplicaron tecnicas de RLHF o DPO (no procede en un modelo ASR de este tipo). Tampoco se describe ninguna innovacion tecnica adicional mas alla del propio ajuste fino supervisado.

## Capacidades

- Reconocimiento automatico del habla (speech-to-text) en ingles, con especializacion en la variante canadiense.
- Transcripcion de audio de hasta 30 segundos por ventana, segun el diseno estandar de Whisper.
- Generacion de texto a partir de audio con puntuacion y mayusculas inferidas por el modelo.
- No dispone de soporte documentado de tool calling ni de function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- Capacidad multilingue limitada: el ajuste se declara solo para ingles; el modelo base tiny soporta mas idiomas, pero el fine-tuning puede haber degradado ese comportamiento y no se documenta.
- No se documentan modos especiales (thinking, vision, audio mas alla del propio ASR).

## Casos de uso

- Transcripcion de reuniones y llamadas en ingles canadiense: el modelo puede convertir audio de reuniones cortas en texto, aprovechando la especializacion dialectal para reducir errores en terminos y acentos canadienses.
- Subtitulado automatico de contenido audiovisual: adecuado para generar subtitulos en ingles canadiense en pipelines de bajo coste, dado el reducido tamano del modelo.
- Prototipado rapido de asistentes de voz: su huella de 37,7 millones de parametros permite integrarlo en demos y pruebas de concepto sin infraestructura GPU dedicada.
- Transcripcion en entornos con recursos limitados: puede ejecutarse en CPU o en GPUs de gama baja, lo que lo hace util para dispositivos edge o servidores modestos.
- Generacion de datos etiquetados para otros modelos: las transcripciones pueden servir como pseudoetiquetas para entrenar o evaluar sistemas ASR mayores.
- Evaluacion comparativa de especializacion dialectal: util como baseline en experimentos academicos sobre adaptacion de Whisper a variantes regionales del ingles.
- Atencion al cliente con transcripcion de llamadas: puede transcribir conversaciones telefonicas cortas en ingles canadiense para su posterior analisis, aunque requiere validacion previa por la escasa documentacion.

## Benchmarks y rendimiento

Los resultados declarados por el autor en la model card (no verificados) son los siguientes:

| Metrica | Dataset | Split | Valor |
|---|---|---|---|
| WER (Word Error Rate) | canadian_english | test | 7,2531 % |
| Loss (validacion) | canadian_english | validacion | 0,2167 |
| Loss (entrenamiento) | canadian_english | entrenamiento | 0,0670 (epoca 1,7778, paso 400) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (37,7 millones de parametros); en float16 o int8, por debajo de 500 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona correctamente en RTX 3060, RTX 4060, T4, e incluso en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en GPUs integradas.
- Opciones de despliegue: transformers (libreria nativa), pipeline de automatic-speech-recognition; compatible con endpoints de Hugging Face (tag endpoints_compatible). No se documenta soporte especifico para vLLM, llama.cpp u Ollama, aunque al ser un modelo transformers podria convertirse a otros formatos con herramientas externas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera una latencia baja en GPU y moderada en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mikaelaehunter/exp_canadian_english | 37,7 M | 30 s por ventana | 7,25 % (canadian_english, no verificado) | apache-2.0 | Hugging Face |
| openai/whisper-tiny (base) | 37,7 M | 30 s por ventana | no disponible en esta ficha | apache-2.0 | Hugging Face |
| openai/whisper-base | 74 M | 30 s por ventana | no disponible en esta ficha | apache-2.0 | Hugging Face |

La comparacion con whisper-tiny y whisper-base es la mas directa por tamano y familia. No se dispone de datos de rendimiento de esos modelos en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Documentacion muy escasa: la model card contiene secciones marcadas como "More information needed" (descripcion, usos previstos, datos de entrenamiento), lo que impide conocer la composicion del dataset y el alcance real del ajuste.
- Resultados no verificados: el WER de 7,25 % figura con "verified: false" en el model-index; no hay validacion independiente.
- Riesgo de sobreajuste al dataset canadian_english: con solo 400 pasos de entrenamiento y un dataset no documentado, el modelo puede degradar su rendimiento en otras variantes del ingles o en audio con ruido.
- Sesgos desconocidos: no se documenta la demografia, los acentos ni las condiciones de grabacion del dataset, por lo que no se pueden evaluar sesgos de genero, edad o procedencia.
- Riesgo de alucinacion en ASR: como todos los modelos Whisper, puede generar texto plausible en segmentos de silencio o ruido.
- Limitacion de idioma: el ajuste se declara solo para ingles; el uso en otros idiomas no esta soportado y probablemente produzca resultados deficientes.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario debe asumir la responsabilidad de validar el modelo en su dominio concreto.
- Caveat para produccion: con 50 descargas y un unico like, no hay evidencia de uso en produccion; se recomienda evaluacion exhaustiva antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mikaelaehunter/exp_canadian_english
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Repositorio de Whisper en OpenAI: https://github.com/openai/whisper
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- Documentacion de Transformers para ASR: https://huggingface.co/docs/transformers/tasks/asr
