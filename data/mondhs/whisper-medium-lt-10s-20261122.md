# mondhs/whisper-medium-lt-10s-20261122

## Resumen

`mondhs/whisper-medium-lt-10s-20261122` es un ajuste fino (fine-tuning) del modelo `openai/whisper-medium` de OpenAI, especializado en reconocimiento automático del habla (ASR) en lituano. Lo publica el usuario `mondhs` en Hugging Face y está entrenado sobre el corpus LIEPA-3, un conjunto de datos en lituano con grabaciones de lectura, espontáneas y dialógicas muestreadas a 16 kHz. El sufijo `10s-20261122` indica que el ajuste se ha realizado con ventanas de audio de 10 segundos y que la versión corresponde al 22 de noviembre de 2026.

El modelo conserva la arquitectura encoder-decoder transformer de Whisper medium, con 763.857.920 parámetros y pesos en formato safetensors, y se distribuye bajo licencia MIT con acceso restringido (gated) en el Hub. Su relevancia radica en que ofrece una alternativa afinada específicamente para lituano, un idioma con relativamente pocos recursos ASR de calidad, con métricas declaradas de WER 16,1 y CER 9,1 en FLEURS lt_lt, y WER 8,9 y CER 2,4 en un conjunto de test privado de LIEPA-3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 763.857.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 10 segundos (por el sufijo `10s`); el máximo nativo de Whisper medium es 30 segundos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | lituano (lt) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | openai/whisper-medium |
| Pipeline | automatic-speech-recognition |
| Acceso | Restringido (gated) en Hugging Face |
| Tamano del repositorio | 3.1 GB |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-medium`, un transformer encoder-decoder diseñado para ASR y traduccion de voz, con 763 millones de parametros. El ajuste fino se ha realizado sobre el dataset `liepa-project/LIEPA-3_read-spon-dial_16kHz`, que combina grabaciones de lectura, habla espontanea y dialogo en lituano a 16 kHz. El sufijo `10s` sugiere que el entrenamiento se ha realizado con segmentos de audio de 10 segundos, lo que condiciona la ventana de inferencia recomendada.

No se dispone de informacion detallada sobre el numero total de tokens de audio procesados, la composicion exacta del dataset, el uso de tecnicas de regularizacion, ni si se aplicaron etapas de RLHF o DPO (no aplicables habitualmente en ASR). Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio ajuste fino supervisado sobre el modelo base.

## Capacidades

- Reconocimiento automatico del habla en lituano (transcripcion de audio a texto).
- Procesamiento de audio muestreado a 16 kHz, con ventanas recomendadas de hasta 10 segundos.
- Transcripcion de habla leida, espontanea y dialogica, segun la composicion del dataset LIEPA-3.
- Integracion con la libreria `transformers` mediante el pipeline `automatic-speech-recognition`.
- Compatibilidad con endpoints de inferencia de Hugging Face (`endpoints_compatible`).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, vision, audio como entrada multimodal, ni modo de pensamiento (etiquetas think).
- Capacidad multilingue limitada al lituano segun el campo `language: lt` de la model card.

## Casos de uso

- Transcripcion de reuniones y llamadas en lituano: el modelo puede convertir audio de hasta 10 segundos por segmento en texto, adecuado para pipelines que trocean grabaciones largas en bloques y concatenan las transcripciones.
- Subtitulado automatico de contenido audiovisual en lituano: integrable en flujos que generan archivos de subtitulos a partir de la salida del pipeline ASR, aprovechando el ajuste especifico al idioma frente al Whisper medium generico.
- Atencion al cliente en lituano: permite transcribir grabaciones de llamadas o mensajes de voz para su posterior analisis, clasificacion o indexacion en un CRM.
- Archivado y busqueda de audio historico en lituano: el modelo facilita la conversion de archivos de audio de LIEPA-3 o de dominio similar a texto indexable, mejorando la recuperacion de informacion.
- Documentacion clinica o legal dictada en lituano: util para transcripcion asistida de dictados, siempre con revision humana dada la tasa de error declarada (WER 8,9 en el test privado de LIEPA-3).
- Evaluacion comparativa de ASR en lituano: sirve como referencia afinada frente a Whisper medium original para medir mejoras en FLEURS lt_lt y en conjuntos propios.
- Investigacion en ASR de bajos recursos: el modelo y su configuracion de ajuste sobre LIEPA-3 pueden servir de base para experimentos de fine-tuning en otros idiomas bálticos o similares.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Dataset | Metrica | Valor |
|---|---|---|
| FLEURS (lt_lt, test) | WER | 16,1 |
| FLEURS (lt_lt, test) | CER | 9,1 |
| LIEPA-3 test (l3_test_v2-50h, privado) | WER | 8,9 |
| LIEPA-3 test (l3_test_v2-50h, privado) | CER | 2,4 |

No se han publicado resultados comparativos frente a Whisper medium original ni frente a otros modelos ASR en lituano en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 3,1 GB de pesos mas overhead de activaciones y buffers, en torno a 4-6 GB segun el tamano del lote y la longitud del audio.
- VRAM estimada en fp16/bf16: en torno a 1,6-2,5 GB, apta para GPUs consumer de gama media.
- GPU recomendadas: NVIDIA A100, H100 o L4 para despliegues de produccion con alto throughput; RTX 4090, RTX 3090 o RTX 4070 para uso en estacion de trabajo.
- Cabe en GPUs consumer: si, en tarjetas con al menos 4 GB de VRAM en fp16 (por ejemplo, RTX 3050, RTX 4060, RTX 3060).
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints de Hugging Face, y potencialmente `whisper.cpp`, `faster-whisper` o `vLLM` si se convierte a los formatos soportados (no documentado en la model card).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| mondhs/whisper-medium-lt-10s-20261122 | 763,8 M | 10 s (sufijo) / 30 s nativo | lituano | MIT | Restringido (gated) |
| openai/whisper-medium | 763,8 M | 30 s | multilingue (99 idiomas) | MIT | Abierto |
| openai/whisper-large-v3 | 1,55 B | 30 s | multilingue (99 idiomas) | MIT | Abierto |

No se dispone de datos de benchmarks de los modelos comparados en la informacion proporcionada para contrastar el rendimiento en lituano. La ventaja principal del modelo afinado es su especializacion en lituano y el uso de LIEPA-3, mientras que Whisper medium original ofrece cobertura multilingue mas amplia pero sin ajuste especifico.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al estar entrenado sobre LIEPA-3, puede presentar sesgo hacia el dominio y las condiciones acusticas de ese corpus (lectura, espontaneo, dialogo a 16 kHz).
- Riesgo de alucinacion: como todo modelo ASR basado en Whisper, puede generar transcripciones plausibles pero incorrectas en audio ruidoso, con solapamiento de hablantes o en silencios.
- Limitaciones de contexto: la ventana de audio recomendada es de 10 segundos por el sufijo del modelo; audios mas largos deben segmentarse, lo que puede degradar la coherencia en fronteras de segmento.
- Limitaciones de idioma: solo lituano segun la model card; no se garantiza un rendimiento aceptable en otros idiomas aunque el modelo base sea multilingue.
- Restricciones de licencia: licencia MIT, permite uso comercial, pero el acceso al repositorio es restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Caveats para produccion: las metricas declaradas no estan verificadas (`verified: false`); el conjunto de test LIEPA-3 es privado, lo que dificulta la reproducibilidad; el repositorio tiene 0 descargas y 0 likes, lo que indica un modelo reciente y sin validacion comunitaria.
- No se documentan cuantizaciones oficiales ni formatos alternativos a safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/mondhs/whisper-medium-lt-10s-20261122
- Modelo base: https://huggingface.co/openai/whisper-medium
- Dataset LIEPA-3: https://huggingface.co/datasets/liepa-project/LIEPA-3_read-spon-dial_16kHz
- Dataset de test privado: https://huggingface.co/datasets/mondhs/l3_test_v2-50h
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
