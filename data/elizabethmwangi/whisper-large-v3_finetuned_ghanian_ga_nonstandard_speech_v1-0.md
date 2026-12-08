# ElizabethMwangi/whisper-large-v3_finetuned_ghanian_ga_nonstandard_speech_v1.0

## Resumen

Whisper large-v3 fine-tuneado para reconocimiento automático de habla (ASR) de personas con habla no estándar en ga (gaa), una lengua kwa hablada en Ghana. Lo desarrolla ElizabethMwangi dentro de la iniciativa CDLI, cuyo objetivo es adaptar tecnología de voz a hablantes que los sistemas ASR convencionales atienden mal, en este caso personas con alteraciones del habla por distintas etiologías (parálisis cerebral, fisura palatina, trastornos del desarrollo).

El modelo parte de un Whisper large-v3 ya adaptado a ga estándar y se afina sobre el split de entrenamiento de un corpus de habla no estándar. Emplea la arquitectura encoder-decoder transformer de Whisper, con 1.543.490.560 parámetros, y se decodifica con el ajuste de idioma yoruba (`yo`), el más próximo a ga entre los que soporta Whisper. La relevancia actual está en que demuestra una mejora medible (23 % relativa en WER estándar) sobre el modelo base en un dominio históricamente desatendido.

El corpus de evaluación es pequeño (859 enunciados de 4 hablantes), por lo que el propio autor advierte que la generalización a hablantes no vistos es limitada y que el modelo se presta más a personalización por hablante que a un uso generalista. Es, por tanto, una pieza de investigación reproducible más que un componente listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parámetros totales | 1.543.490.560 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 segundos por segmento (enunciados >30 s excluidos en evaluación) |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantizaciones GGUF/otros no publicadas por el autor) |
| Idiomas soportados | ga (gaa); decodificación forzada con ajuste de idioma yoruba (`yo`) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (repo de 6,2 GB) |

## Arquitectura y entrenamiento

Se trata de un fine-tuning completo de Whisper large-v3: encoder-decoder transformer con atención estándar, sin modificaciones estructurales. El modelo base es un Whisper large-v3 previamente adaptado a ga estándar. Se entrenaron todas las capas, con SpecAugment en configuración por defecto y aumentación de forma de onda (ruido añadido, cambios de volumen y de velocidad). El split de entrenamiento del dataset `cdli/ghanian_ga_nonstandard_speech_v1.0` se usó para el ajuste y el split de desarrollo para seleccionar el mejor checkpoint.

La decisión técnica más relevante es la decodificación con `language=yo`, ya que Whisper no incluye ga entre sus 99 idiomas y el yoruba es el más cercano. En evaluación se usó decodificación greedy (`num_beams=1`, `do_sample=False`) y normalización de texto con `BasicTextNormalizer`. No se documenta en la información disponible el número de tokens de audio, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (en ASR no es lo habitual).

## Capacidades

- Transcripción de voz a texto en ga para habla no estándar (alteraciones leves y moderadas).
- Reconocimiento de habla con ruido y variaciones de volumen y velocidad, gracias a la aumentación aplicada en entrenamiento.
- Manejo de enunciados de hasta 30 segundos por segmento; los más largos quedan fuera del régimen evaluado.
- Adaptación específica a hablantes con fisura palatina, parálisis cerebral y trastornos del desarrollo, con mejoras relativas de entre el 10 % y el 36 % en WER por hablante.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No tiene capacidades de visión, audio generativo ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al par ga/yoruba en la práctica; no se han validado otros idiomas.

## Casos de uso

- Transcripción asistida para personas con habla no estándar en Ghana: el modelo puede convertir dictados o conversaciones en texto con un WER del 0,46 en el conjunto de evaluación, lo que lo hace útil como borrador que un humano revisa.
- Personalización por hablante: dado que el corpus es pequeño y el autor lo recomienda, se puede afinar aún más con grabaciones de un usuario concreto para reducir el WER de forma notable, integrándolo en apps de comunicación aumentativa.
- Investigación en ASR inclusivo: sirve como línea base reproducible para comparar técnicas de adaptación a habla no estándar en lenguas de bajos recursos.
- Documentación clínica: transcripción de sesiones de logopedia o rehabilitación para generar registros textuales que el terapeuta corrige después.
- Subtitulado de contenido audiovisual en ga: para vídeos con hablantes con alteraciones del habla, con revisión humana por el WER actual.
- Evaluación de severidad: el desglose por gravedad (WER 0,33 en leve frente a 0,62 en moderada) permite usar el modelo como señal aproximada en estudios longitudinales de degradación del habla.
- Prototipos de accesibilidad en dispositivos: con 1,5 mil millones de parámetros puede ejecutarse en GPU de consumo mediante cuantización, aunque el autor no publica pesos cuantizados.

## Benchmarks y rendimiento

Resultados sobre el split de test del dataset (859 enunciados, 4 hablantes), WER con `BasicTextNormalizer`:

| Modelo | WER estándar (corpus) | WER medio por enunciado |
|---|---|---|
| Adaptado (este modelo) | 0,46 | 0,47 |
| No adaptado (base) | 0,59 | 0,60 |
| Mejora relativa | 23 % | 22 % |

Desglose por gravedad (WER medio por enunciado, agregado por hablante):

| Gravedad | Hablantes | Enunciados | WER base | WER adaptado | Mejora rel. |
|---|---|---|---|---|---|
| Leve | 2 | 443 | 0,44 | 0,33 | 24 % |
| Moderada | 2 | 416 | 0,76 | 0,62 | 19 % |

Desglose por hablante:

| Speaker | Gravedad | Etiología | Enunciados | WER base | WER adaptado | Mejora rel. |
|---|---|---|---|---|---|---|
| 123 | Leve | Desarrollo | 191 | 0,38 | 0,34 | 10 % |
| 800 | Leve | Fisura palatina | 252 | 0,50 | 0,32 | 36 % |
| 124 | Moderada | Parálisis cerebral | 184 | 0,86 | 0,67 | 21 % |
| 786 | Moderada | Fisura palatina | 232 | 0,67 | 0,56 | 16 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 3,1 GB solo para pesos, más activaciones y memoria del decoder; en la práctica unos 6-8 GB para lotes pequeños.
- En fp32: aproximadamente 6,2 GB de pesos, con picos de 10-12 GB.
- GPU recomendadas: A100 o H100 para procesamiento por lotes a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia interactiva.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16 (RTX 3060 Ti, RTX 4060 Ti, RTX 3070 en adelante). En cuantización int8 podría caber en 4-6 GB, aunque el autor no publica pesos cuantizados.
- Opciones de despliegue: transformers (librería declarada), vLLM no aplica de forma nativa a ASR; se puede servir con TGI, con el pipeline de transformers o exportando a ONNX. llama.cpp y Ollama no tienen soporte oficial de Whisper large-v3 en este formato.
- Latencia y throughput: no disponibles en la información proporcionada. Como referencia arquitectónica de Whisper large-v3, el coste por segmento de 30 s es del orden de decenas de milisegundos en A100 y de cientos en GPU de consumo, pero no hay medición publicada para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (ga no estándar) | 1.543 M | 30 s | ga (decodificado como yo) | cc-by-sa-4.0 | Hugging Face, 57 descargas |
| Base: whisper-large-v3 fine-tuneado a ga estándar | 1.543 M | 30 s | ga | no disponible en la información | Hugging Face (cdli) |
| Whisper large-v3 original (OpenAI) | 1.550 M | 30 s | 99 idiomas, sin ga | MIT | Hugging Face, ampliamente usado |

La comparación directa con otros sistemas ASR para habla no estándar en lenguas africanas no está disponible en la información proporcionada. Frente a Whisper large-v3 original, este modelo gana adaptación al dominio pero pierde cobertura multilingüe y hereda la licencia cc-by-sa-4.0, más restrictiva que la MIT del original.

## Limitaciones y advertencias

- Generalización muy limitada: la evaluación se hizo con solo 4 hablantes y 859 enunciados; el autor advierte explícitamente que el modelo probablemente funciona mejor como base de personalización por hablante que como modelo general.
- WER alto en términos absolutos: 0,46 en el mejor caso significa que casi la mitad de las palabras se transcriben mal; no es apto para producción sin revisión humana.
- Sesgo hacia las etiologías y hablantes del corpus: fisura palatina, parálisis cerebral y trastornos del desarrollo de gravedad leve o moderada; no hay datos sobre habla severa ni otras condiciones.
- Alucinaciones típicas de Whisper: repeticiones y texto inventado en segmentos con ruido o silencio, agravadas por la decodificación forzada a un idioma (`yo`) distinto del real (`gaa`).
- Limitación de idioma: no hay soporte real de ga en Whisper; la elección de `yo` es una aproximación y puede introducir sesgos léxicos.
- Licencia cc-by-sa-4.0: permite uso comercial pero obliga a compartir obras derivadas bajo la misma licencia, lo que puede ser incompatible con productos propietarios.
- Restricción de duración: los enunciados de más de 30 segundos quedaron excluidos de la evaluación; el comportamiento en audio largo no está validado.
- Sin datos de latencia, throughput ni cuantizaciones publicadas, lo que dificulta planificar despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ElizabethMwangi/whisper-large-v3_finetuned_ghanian_ga_nonstandard_speech_v1.0
- Modelo base citado en la model card: https://huggingface.co/cdli/whisper-large-v3_finetuned_ghanian_ga_standard_speech_v2.0
- Dataset de habla no estándar: https://huggingface.co/datasets/cdli/ghanian_ga_nonstandard_speech_v1.0
- Organización CDLI en Hugging Face: https://huggingface.co/cdli
