# ICTNLP/HybridEmo

## Resumen
HybridEmo es un modelo de síntesis de voz (text-to-speech) con seguimiento de instrucciones y modelado multiemoción, desarrollado por ICTNLP. Se obtiene mediante post-entrenamiento de Fun-CosyVoice3-0.5B-2512, un modelo base de aproximadamente 0,5 millones de parámetros activos en su configuracion original (0.5B), orientado a voz neuronal y alineado con la arquitectura de CosyVoice 3. Su propuesta principal es permitir trayectorias emocionales secuenciales y mezcla simultánea de emociones dentro de una misma locucion, algo que los modelos TTS convencionales abordan de forma limitada.

El modelo responde a instrucciones en lenguaje natural para controlar la emocion a lo largo del audio, lo que lo hace relevante para aplicaciones de doblaje, agentes conversacionales y generacion de contenido donde la expresividad secuencial importa. El repositorio pesa 8,7 GB e incluye pesos en formato ONNX y safetensors, además de una licencia Apache 2.0.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal basada en CosyVoice 3 (modelo base Fun-CosyVoice3-0.5B-2512); post-entrenamiento con control instruccional de emociones. Detalle arquitectonico completo no disponible |
| Parametros totales | Aproximadamente 0,5B (heredados del modelo base; distribucion exacta no disponible) |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Incluye versiones cuantizadas derivadas del modelo base (tag quantized). Niveles exactos (INT8, INT4, etc.) no disponibles |
| Idiomas soportados | Ingles (en) segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y safetensors |
| Tamano del repositorio | 8,7 GB |
| Tarea | Text-to-speech (speech) |
| Modelo base | FunAudioLLM/Fun-CosyVoice3-0.5B-2512 |

## Arquitectura y entrenamiento
HybridEmo parte del modelo Fun-CosyVoice3-0.5B-2512 de FunAudioLLM y se obtiene mediante post-entrenamiento orientado a instrucciones emocionales. La innovacion central es el modelado hibrido de emociones: el modelo admite trayectorias emocionales secuenciales dentro de una locucion y la mezcla simultanea de varias emociones en el mismo fragmento de audio, guiado por instrucciones en lenguaje natural. El numero exacto de tokens o horas de audio empleados en el entrenamiento y la composicion del dataset no estan disponibles en la informacion proporcionada.

La model card no detalla las tecnicas concretas de entrenamiento (RLHF, DPO u otras) ni hiperparametros. El material disponible remite al paper (arXiv:2608.30325) para el detalle metodologico.

## Capacidades
- Sintesis de voz (text-to-speech) en ingles a partir de texto.
- Seguimiento de instrucciones en lenguaje natural para controlar la emocion.
- Trayectorias emocionales secuenciales: transiciones de emocion dentro de una misma locucion.
- Mezcla simultanea de emociones (emotion blending) en un mismo fragmento de audio.
- Pipeline de text-to-speech con exportaciones en ONNX y safetensors.
- Posibilidad de ejecutar versiones cuantizadas derivadas del modelo base.
- Capacidades de vision, tool calling, agentes o audio a texto no disponibles.

## Casos de uso
- Doblaje y localizacion: generar voces en ingles con transiciones emocionales controladas para escenas que pasan de calma a tension, usando las trayectorias emocionales secuenciales del modelo.
- Agentes conversacionales de voz: producir respuestas habladas donde el tono cambia segun el contexto (por ejemplo, empatia y luego urgencia) mediante instrucciones de emocion por turno o por frase.
- Audiolibros y narracion: asignar mezclas de emociones (por ejemplo, nostalgia con optimismo) en pasajes concretos aprovechando el emotion blending simultaneo.
- Prototipado rapido de interacciones naturales: evaluar interfaces de voz con distintas trayectorias emocionales antes de invertir en grabacion humana.
- Publicidad y contenido creativo: iterar variantes de locucion emocional con un solo modelo y pesos ligeros (aproximadamente 0,5B) para pruebas A/B.
- Integracion en pipelines on-device o edge: desplegar las exportaciones ONNX o las variantes cuantizadas en entornos con presupuesto de memoria reducido (tamano total del repo 8,7 GB).
- Investigacion en TTS emocional: reproducir y comparar experimentos frente a CosyVoice 3 base usando los mismos recursos y la licencia Apache 2.0.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma exacta. Con un modelo base de aproximadamente 0,5B de parametros, la inferencia en precision completa requiere varios GB; las versiones cuantizadas reducen el requisito, pero los niveles concretos no se especifican. El repo completo pesa 8,7 GB (incluye varias exportaciones, no solo una copia de pesos).
- GPUs recomendadas: no disponibles en la informacion proporcionada. Por tamano del modelo base (0,5B) es razonable esperar ejecucion en GPUs de consumo, aunque no hay datos confirmados.
- Cabe en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: exportaciones ONNX y safetensors; el repositorio GitHub de HybridEmo-TTS documenta la configuracion del entorno y las instrucciones de inferencia. Soporte concreto para vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Emociones secuenciales | Mezcla simultanea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| HybridEmo (ICTNLP) | ~0,5B (base) | No disponible | Si (segun model card) | Si (segun model card) | Apache 2.0 | Hugging Face, ONNX y safetensors |
| Fun-CosyVoice3-0.5B-2512 (FunAudioLLM) | ~0,5B | No disponible | No disponible | No disponible | No disponible en la informacion | Hugging Face (modelo base) |
| Otros TTS comparables | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de otras comparativas en la informacion proporcionada.

## Limitaciones y advertencias
- Idiomas: la model card indica ingles (en); el soporte multilingue no esta confirmado.
- Riesgo de alucinacion o artefactos en el audio: no se reportan evaluaciones de calidad ni de robustez en la informacion disponible.
- Sesgos de voz y emociones: no se documentan analisis de sesgo demografico o cultural en la model card.
- Longitud de contexto y duracion maxima de locucion: no disponibles; puede afectar a trayectorias emocionales largas.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones heredadas del modelo base Fun-CosyVoice3-0.5B-2512 antes de produccion.
- Modelo con 0 descargas y 4 likes en el momento de la consulta: ecosistema de comunidad y soporte limitados.
- Uso responsable: al generar voz sintetica con emociones, considerar riesgo de suplantacion y cumplir normativa de etiquetado de contenido sintetico.

## Enlaces
- Hugging Face: https://huggingface.co/ICTNLP/HybridEmo
- Paper: https://arxiv.org/abs/2608.30325
- Repositorio GitHub: https://github.com/ictnlp/HybridEmo-TTS
- Demo de audio: https://zhouyan19.github.io/HybridEmo-demo/
- Coleccion en Hugging Face: https://huggingface.co/collections/ICTNLP/hybridemo
- Modelo base: https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512
