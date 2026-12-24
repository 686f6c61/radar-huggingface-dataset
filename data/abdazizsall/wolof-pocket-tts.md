# abdazizsall/wolof-pocket-tts

## Resumen

`abdazizsall/wolof-pocket-tts` es un modelo de síntesis de voz (text-to-speech) en idioma wolof, obtenido mediante ajuste fino (finetune) del modelo base `kyutai/pocket-tts` de Kyutai. Lo publica el usuario `abdazizsall` en Hugging Face y está orientado a la generación de audio hablado a partir de texto en wolof, una lengua de Senegal con recursos digitales escasos en comparación con los idiomas mayoritarios.

El modelo cuenta con aproximadamente 108,5 millones de parámetros en pesos completos y un repositorio de 0,4 GB, lo que lo sitúa en la categoría de modelos TTS ligeros, aptos para inferencia en hardware modesto. Se distribuye en formato safetensors bajo la librería `pocket-tts` y con licencia CC-BY-SA 4.0.

Su relevancia radica en la escasez de sistemas TTS de calidad para lenguas africanas de bajos recursos: un modelo específico para wolof permite construir interfaces de voz, accesibilidad y herramientas educativas en esa lengua. El acceso al repositorio está restringido (gated) y requiere aceptar las condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de síntesis de voz basado en el base `kyutai/pocket-tts`) |
| Parametros totales | 108.478.146 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | wolof (wo) |
| Licencia | CC-BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo. Se trata de un ajuste fino del modelo `kyutai/pocket-tts` de Kyutai, un sistema de text-to-speech, por lo que hereda la arquitectura del modelo base. El tamaño del repositorio (0,4 GB) y los 108,5 millones de parámetros son coherentes con un modelo TTS compacto.

En cuanto a los datos de entrenamiento, las etiquetas del repositorio indican el uso de dos conjuntos de datos: `galsenai/wolof_tts` y `google/WaxalNLP`, ambos orientados a lenguas africanas. No se dispone de información sobre el número de horas de audio, la composición exacta del dataset, ni si se aplicaron técnicas de optimización como RLHF o DPO (poco habituales en TTS). Tampoco se documentan innovaciones técnicas específicas del ajuste fino.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en wolof.
- Generación de audio hablado en un único idioma: wolof.
- Integración con la librería `pocket-tts` para inferencia.
- No se documentan capacidades de clonación de voz, control de emociones, ni soporte multilingüe más allá del wolof.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo TTS).
- No se documentan capacidades de visión ni de audio de entrada (reconocimiento de voz).

## Casos de uso

- Accesibilidad para personas con discapacidad visual: el modelo puede leer en voz alta contenido en wolof (noticias, documentos, interfaces), aprovechando que es un TTS ligero y desplegable en local.
- Interfaces de voz para aplicaciones móviles en Senegal: integración en apps de servicios públicos, salud o banca para ofrecer respuestas habladas en wolof a usuarios con baja alfabetización.
- Educación y alfabetización: generación de audiolibros y materiales didácticos en wolof para escuelas y programas de aprendizaje de la lengua.
- Atención al cliente automatizada: respuestas de voz pregrabadas dinámicamente en wolof para call centers o asistentes telefónicos, reduciendo la dependencia de locutores humanos.
- Medios y contenido digital: locución automática de vídeos, pódcasts o boletines informativos en wolof para radios comunitarias y plataformas locales.
- Investigación en lenguas de bajos recursos: servir como base para experimentos de TTS en wolof y como punto de partida para ajustes finos adicionales o evaluación de calidad de síntesis.
- Sistemas de navegación o avisos públicos: generación de mensajes de voz dinámicos en transporte, agricultura o alertas meteorológicas en zonas donde el wolof es la lengua principal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño del modelo (108,5 M de parámetros, repositorio de 0,4 GB), es previsible que quepa en GPUs de consumo, aunque no se confirma con datos oficiales.
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no confirmado; el tamaño reducido de los pesos sugiere que sí, pero no hay documentación que lo verifique.
- Opciones de despliegue: la librería indicada es `pocket-tts`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a LLM, no necesariamente a TTS).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos TTS comparables para wolof en la información proporcionada. Como referencia estructural, el modelo base `kyutai/pocket-tts` de Kyutai es el punto de partida del ajuste fino, pero no se han facilitado datos comparativos de rendimiento, contexto ni licencia más allá de lo indicado.

| Modelo | Parametros | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|
| abdazizsall/wolof-pocket-tts | 108,5 M | wolof | CC-BY-SA 4.0 | gated en Hugging Face |
| kyutai/pocket-tts (base) | no disponible | no disponible | no disponible | Hugging Face |
| Otros TTS para wolof | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con datasets de wolof (`galsenai/wolof_tts`, `google/WaxalNLP`), puede heredar sesgos de dominio y de hablantes presentes en esos corpus.
- Riesgo de alucinación: en TTS, el riesgo se traduce en pronunciación incorrecta, omisión o repetición de segmentos; no hay evaluación publicada de fidelidad.
- Limitaciones de contexto o idioma: el modelo solo cubre wolof; no se documenta soporte para otras lenguas ni para mezcla de códigos (code-switching) con francés o árabe, frecuente en Senegal.
- Restricciones de licencia: CC-BY-SA 4.0 obliga a atribuir y a compartir obras derivadas bajo la misma licencia; puede ser restrictiva para productos comerciales propietarios.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar los pesos, lo que añade fricción a pipelines automatizados.
- Caveats para producción: no hay benchmarks ni métricas de calidad (MOS, WER) publicadas; el número de descargas es 0, lo que indica un modelo reciente o poco validado por la comunidad. Se recomienda evaluar la calidad de síntesis antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/abdazizsall/wolof-pocket-tts
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Dataset `galsenai/wolof_tts`: https://huggingface.co/datasets/galsenai/wolof_tts
- Dataset `google/WaxalNLP`: https://huggingface.co/datasets/google/WaxalNLP
