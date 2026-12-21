# HundredKicks/IndicWhisper-Marathi-Medium

## Resumen
IndicWhisper-Marathi-Medium es un modelo de reconocimiento automático del habla (ASR) publicado por el usuario HundredKicks en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo Whisper Medium de OpenAI, especializado en el idioma maratí (marathi, código `mr`), una lengua indoaria hablada principalmente en el estado de Maharashtra, India. El modelo se distribuye bajo licencia MIT y su repositorio ocupa 1,5 GB, lo que concuerda con los pesos de Whisper Medium en precisión completa.

La relevancia de este modelo radica en la adaptación de un sistema ASR multilingüe de propósito general a un idioma con recursos limitados, un patrón habitual para mejorar la precisión en lenguas de bajos recursos. La model card es mínima: apenas declara la licencia, el idioma y el modelo base, sin detalles sobre datos de entrenamiento, métricas ni hiperparámetros. El número de descargas (27) y de likes (0) indica que es un modelo reciente y de uso muy limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR) |
| Parametros totales | no disponible (modelo base Whisper Medium: aproximadamente 769 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper Medium admite ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | maratí (`mr`) |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio PyTorch; tamano del repo 1,5 GB) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de Whisper Medium de OpenAI, un transformer encoder-decoder entrenado originalmente para transcripción y traducción de voz a texto en múltiples idiomas. El ajuste fino se ha realizado sobre el checkpoint `openai/whisper-medium` para especializarlo en maratí, según indica el campo `base_model` de la model card.

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de tokens o horas de audio utilizadas, la composición del dataset, ni sobre si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá del propio proceso de fine-tuning.

## Capacidades
- Reconocimiento automático del habla (transcripción de audio a texto) en maratí.
- Hereda las capacidades generales del pipeline `automatic-speech-recognition` de Whisper.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta capacidad multilingüe más allá del maratí declarado.
- No se documenta modo de razonamiento, visión ni audio adicional.
- No se documentan tareas de traducción, aunque Whisper Medium base las soporta; la especialización en maratí puede haber degradado otras capacidades.

## Casos de uso
- Transcripción de grabaciones en maratí: el modelo convierte audio en texto para archivos de reuniones, entrevistas o notas de voz, aprovechando la ventana de 30 segundos característica de Whisper.
- Subtitulado de vídeo en maratí: integrado en un pipeline de procesamiento de medios, puede generar subtítulos automáticos para contenido en lengua maratí.
- Digitalización de contenidos orales: útil para archivos de radio, podcasts o material educativo en maratí que necesite indexación textual.
- Atención al cliente en maratí: como componente ASR en un sistema de voz a texto para centros de contacto que atiendan a hablantes de maratí.
- Investigación en lenguas de bajos recursos: punto de partida para experimentos de ASR en maratí o para comparar con otros fine-tunes de Whisper.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenidos hablados en maratí.
- Análisis de audio en entornos educativos: transcripción de clases o seminarios impartidos en maratí para su posterior búsqueda y estudio.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la model card; para Whisper Medium en fp16 se suele requerir del orden de 2-3 GB de VRAM, aunque no hay confirmación en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por el tamano del modelo base (Whisper Medium), es plausible que quepa en GPU de consumo, pero no se documenta.
- Opciones de despliegue: no disponible; el pipeline declarado es `automatic-speech-recognition` de Hugging Face Transformers.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se dispone de información suficiente para comparar con alternativas concretas. Como referencia estructural, el modelo base es `openai/whisper-medium` (aproximadamente 769 M de parámetros, licencia MIT), pero no hay datos de rendimiento de este fine-tune que permitan una comparación cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IndicWhisper-Marathi-Medium | no disponible (base Whisper Medium, ~769 M) | no disponible (ventana de 30 s en Whisper) | no disponible | MIT | Hugging Face |
| openai/whisper-medium | ~769 M | ventana de 30 s | no disponible en esta ficha | MIT | Hugging Face |
| Alternativas para maratí | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- La model card no documenta sesgos conocidos; al ser un fine-tune sobre un idioma concreto, puede presentar sesgos derivados de los datos de entrenamiento no especificados.
- Riesgo de alucinación en transcripciones: los modelos Whisper pueden generar texto plausible en segmentos de silencio o audio ambiguo; no hay datos sobre mitigaciones en este fine-tune.
- Limitaciones de contexto: Whisper procesa audio en ventanas de 30 segundos; audios más largos requieren segmentación, aunque esto no se documenta explícitamente en la model card.
- Restricciones de licencia: MIT permite uso comercial, pero no se detallan condiciones adicionales del autor.
- Caveats para producción: el modelo tiene muy pocas descargas (27) y ningún like; no hay evidencia pública de validación, métricas ni mantenimiento. La ausencia de documentación sobre datos de entrenamiento dificulta evaluar su calidad y reproducibilidad.
- El tamaño del repositorio (1,5 GB) sugiere pesos en precisión completa; no se documentan versiones cuantizadas.

## Enlaces
- Hugging Face: https://huggingface.co/HundredKicks/IndicWhisper-Marathi-Medium
- Modelo base: https://huggingface.co/openai/whisper-medium
