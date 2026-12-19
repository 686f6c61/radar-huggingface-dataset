# nadinev/safen-small

## Resumen
`safen-small` es un modelo de reconocimiento automático del habla (ASR) publicado por el usuario `nadinev` en Hugging Face, consistente en un ajuste fino (fine-tuning) de `openai/whisper-small`. Su objetivo es transcribir audio en inglés sudafricano (etiqueta `za-en`), un dialecto/accento concreto del inglés hablado en Sudáfrica, para el que los modelos Whisper genéricos suelen presentar tasas de error más altas que en inglés estándar estadounidense o británico.

El modelo emplea la arquitectura estándar de Whisper en su variante `small`, con aproximadamente 241,7 millones de parámetros totales, y se distribuye en formato `safetensors` bajo licencia Apache 2.0. Está etiquetado con `accent-labs`, lo que sugiere que forma parte de un conjunto de modelos orientados a robustez frente a acentos. El acceso al repositorio está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

Su relevancia radica en cubrir un nicho poco atendido: la transcripción precisa de variedades del inglés con acento sudafricano en contextos de aplicaciones locales (subtitulado, atención al cliente, análisis de llamadas). Al estar construido sobre Whisper, hereda su interfaz de uso y su compatibilidad con las principales librerías de ASR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer para ASR), variante small |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (Whisper small procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés, con foco en inglés sudafricano `za-en`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | openai/whisper-small |
| Tamano del repositorio | 5.8 GB |
| Acceso | restringido (gated) |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento
El modelo parte de `openai/whisper-small`, un transformer encoder-decoder diseñado para reconocimiento automático del habla. Whisper procesa audio en ventanas de 30 segundos convertidas a espectrogramas log-Mel, que el encoder transforma en representaciones y el decoder convierte en tokens de texto. La variante `small` cuenta con 12 capas en encoder y decoder, con 768 dimensiones de modelo y 12 cabezas de atención, lo que da lugar a los ~241,7 millones de parámetros indicados.

No se dispone de información detallada en la ficha sobre el conjunto de datos de ajuste fino, el número de horas de audio utilizadas, la composición del corpus ni si se aplicaron técnicas de regularización o aumento de datos específicas para acentos sudafricanos. La etiqueta `accent-labs` sugiere un entrenamiento orientado a robustez de acento, pero no se han publicado detalles técnicos verificables en la información disponible.

## Capacidades
- Transcripción de voz a texto en inglés, con especialización declarada en inglés sudafricano (`za-en`).
- Reconocimiento automático del habla (`automatic-speech-recognition`) mediante el pipeline estándar de Hugging Face.
- Compatibilidad con la interfaz y los formatos de entrada de Whisper (audio en ventanas de 30 segundos).
- Capacidad multilingüe limitada: el modelo está etiquetado únicamente para `en`, por lo que no se garantiza soporte para otros idiomas aunque el modelo base Whisper sí los cubra.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso
- Subtitulado y transcripción de contenido audiovisual sudafricano: el ajuste fino sobre inglés con acento local permite generar subtítulos con menor tasa de error que Whisper genérico en vídeos, podcasts o retransmisiones producidas en Sudáfrica.
- Atención al cliente telefónica: transcripción de llamadas de soporte de hablantes sudafricanos para alimentar sistemas de análisis de calidad, búsqueda o resumen posterior.
- Análisis de reuniones y actas: conversión de grabaciones de reuniones internas en empresas con plantilla sudafricana a texto indexable.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenidos locales.
- Investigación lingüística y sociolingüística: obtención de corpus textuales a partir de grabaciones para estudiar variantes del inglés sudafricano.
- Integración en pipelines de ASR con Whisper: al compartir arquitectura e interfaz con `whisper-small`, puede sustituir al modelo base en infraestructuras existentes (por ejemplo, servidores con `faster-whisper` o `transformers`) sin cambios de API.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en precisión completa (fp32): en torno a 1 GB para los pesos (241,7 M de parámetros × 4 bytes ≈ 0,97 GB), más overhead de activaciones y buffers de audio; en la práctica, unos 2-3 GB de VRAM.
- En fp16/bf16: aproximadamente 0,5 GB de pesos, con un total de uso de VRAM de alrededor de 1-2 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; RTX 3060, RTX 4060, RTX 4090 funcionan sin problema. En entornos de servidor, A100, H100 o L4 están sobradamente capacitadas.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 4 GB o más de VRAM; también es viable en CPU para cargas por lotes pequeñas.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), `faster-whisper` (si se convierte a su formato), `whisper.cpp` (requiere conversión a GGML), servidores de inferencia compatibles con Whisper. No se documentan despliegues específicos para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nadinev/safen-small | 241,7 M | ventanas de 30 s (Whisper) | en (foco `za-en`) | apache-2.0 | gated en Hugging Face |
| openai/whisper-small | 244 M | ventanas de 30 s | multilingüe (99 idiomas) | apache-2.0 (MIT en código) | abierto |
| openai/whisper-base | 74 M | ventanas de 30 s | multilingüe | apache-2.0 | abierto |
| openai/whisper-medium | 769 M | ventanas de 30 s | multilingüe | apache-2.0 | abierto |

El modelo se posiciona como una especialización de `whisper-small` para inglés sudafricano: mismo tamaño y arquitectura, pero con un dominio lingüístico más estrecho. Frente a `whisper-base` ofrece mayor capacidad (241,7 M frente a 74 M de parámetros) a costa de más cómputo; frente a `whisper-medium` es más ligero y desplegable en hardware modesto, aunque presumiblemente con menor precisión global en inglés estándar.

## Limitaciones y advertencias
- Sesgos conocidos: al estar ajustado específicamente para inglés sudafricano, puede degradar su rendimiento en otros acentos del inglés (estadounidense, británico, australiano) en comparación con `whisper-small` original.
- Riesgo de alucinación: como todos los modelos Whisper, puede generar texto plausible en segmentos de silencio, ruido o audio de baja calidad; conviene aplicar detección de voz (VAD) y revisión de transcripciones en producción.
- Limitaciones de contexto e idioma: solo se declara soporte para `en`; no se garantiza funcionamiento en otros idiomas aunque el modelo base los soporte. La ventana de audio es de 30 segundos por segmento, lo que requiere segmentación para audios largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso al repositorio está restringido (gated) y requiere aceptar condiciones en Hugging Face; verificar los términos específicos del autor antes de uso comercial.
- Caveats para producción: no se han publicado métricas (WER, benchmarks) que permitan validar la mejora frente a `whisper-small`; se recomienda evaluar con un conjunto propio de audio sudafricano antes de desplegar. El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación comunitaria.
- Tamaño del repositorio de 5,8 GB: inusualmente grande para un modelo de 241,7 M de parámetros, lo que sugiere la presencia de artefactos adicionales (posiblemente checkpoints intermedios o datos); conviene revisar el contenido antes de descargar.

## Enlaces
- Hugging Face: https://huggingface.co/nadinev/safen-small
- Modelo base: https://huggingface.co/openai/whisper-small
- Paper de Whisper (referencia del modelo base): https://arxiv.org/abs/2212.04356
- Repositorio oficial de Whisper: https://github.com/openai/whisper
