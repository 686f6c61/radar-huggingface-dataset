# MUC-HeTong/MOSAIC-ASR

## Resumen

MOSAIC-ASR es un modelo de reconocimiento automático del habla (ASR) multilingüe desarrollado por MUC-HeTong, construido sobre el backbone Whisper-large-v3. Su objetivo principal es la transcripción de lenguas de bajos recursos: tibetano, mongol en escritura tradicional y uigur, incorporando transferencia desde lenguas auxiliares (chino mandarín, turco y mongol en cirílico) mediante un marco de entrenamiento en tres etapas con adaptación LoRA. El checkpoint publicado es el resultado de fusionar los adaptadores LoRA tras las tres fases sobre el backbone congelado.

La relevancia del modelo radica en su enfoque de transferencia entre lenguas emparentadas o geográficamente próximas para mitigar la escasez de datos en lenguas de bajos recursos, un problema habitual en ASR. Se distribuye en formato safetensors con precisión BF16 (3,09 GB de pesos) bajo licencia Apache 2.0, con un script de inferencia que admite selección de dispositivo (GPU o CPU) y procesamiento de audio a 16 kHz en segmentos de hasta 30 segundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper-large-v3 (encoder-decoder transformer) con adaptacion LoRA en tres etapas |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; segmentos de audio de hasta 30 segundos |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Objetivo: tibetano (bo), mongol en escritura tradicional (mn), uigur (ug). Auxiliares: chino mandarin (zh), turco (tr), mongol en cirilico (kk) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16, 3,09 GB) |

## Arquitectura y entrenamiento

El modelo parte de Whisper-large-v3 como backbone congelado y aplica adaptación LoRA en tres fases consecutivas: (1) preentrenamiento continuado en lengua objetivo con rango LoRA 32, (2) transferencia desde lenguas auxiliares con rango LoRA 32 y (3) ajuste fino en dominio objetivo con repetición equilibrada (balanced replay) y rango LoRA 256. El checkpoint liberado contiene los pesos fusionados tras las tres etapas.

Una particularidad técnica destacable es el mapeo de tokens del decodificador: el uigur emplea el token `az` y el mongol en cirílico el token `kk`, convenciones heredadas de la implementación de evaluación original y no equivalencias lingüísticas. El modelo opera con audio mono remuestreado a 16 kHz y requiere la versión 4.57.3 de Transformers. No se documenta en la información disponible el número de horas de audio de entrenamiento, la composición del dataset ni el uso de técnicas como RLHF o decodificación especulativa.

## Capacidades

- Transcripción automática de voz multilingüe con foco en tibetano, mongol en escritura tradicional y uigur.
- Transferencia desde lenguas auxiliares (chino mandarín, turco, mongol en cirílico) para mejorar el rendimiento en lenguas de bajos recursos.
- Selección explícita del idioma de decodificación mediante el parámetro `--language` del script de inferencia.
- Procesamiento de audio en segmentos de hasta 30 segundos, con conversión automática a mono y remuestreo a 16 kHz.
- Inferencia ejecutable tanto en GPU (CUDA) como en CPU.
- No se documentan capacidades de tool calling, agentes, visión, audio más allá de ASR ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de grabaciones en tibetano, mongol tradicional o uigur para archivos culturales y patrimoniales: el modelo permite convertir audio histórico o de campo en texto con un script de inferencia sencillo, algo especialmente útil dado el escaso soporte comercial de estas lenguas.
- Subtitulado de contenido audiovisual en lenguas minoritarias: segmentando el audio en bloques de hasta 30 segundos, se puede generar texto sincronizado para vídeos educativos o divulgativos dirigidos a comunidades de habla tibetana, mongola o uigur.
- Sistemas de atención ciudadana en regiones multilingües: el modelo puede transcribir consultas orales en lengua local para su posterior procesamiento por un sistema de gestión de tickets, apoyándose en la transferencia desde el chino mandarín para reducir errores.
- Investigación lingüística y corpus orales: la disponibilidad de 170 muestras de evaluación con transcripciones de referencia y estadísticas CER permite a investigadores reproducir y comparar resultados sobre 17 subconjuntos de evaluación.
- Digitalización de entrevistas y testimonios orales en zonas de bajos recursos: el modelo ofrece una alternativa open source frente a servicios propietarios que no cubren estas lenguas.
- Prototipado de aplicaciones de accesibilidad para hablantes de uigur o mongol tradicional: la inferencia en CPU facilita pruebas locales sin GPU dedicada, y la licencia Apache 2.0 permite integrar el modelo en productos derivados.
- Evaluación comparativa de técnicas de transferencia entre lenguas: el diseño en tres etapas con LoRA y repetición equilibrada sirve como referencia metodológica para otros proyectos de ASR en lenguas de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio de GitHub asociado incluye 170 enunciados de evaluación de 17 subconjuntos (10 por subconjunto) con transcripciones de referencia, predicciones del modelo y estadísticas de character error rate (CER), pero el autor indica explícitamente que estas muestras están destinadas a demostraciones de inferencia y evaluación preliminar, no a benchmarking independiente sobre los conjuntos de test completos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el checkpoint BF16 ocupa 3,09 GB en disco, por lo que la inferencia en BF16 requeriría aproximadamente 6-8 GB de VRAM contando activaciones y búferes de audio, aunque el autor no publica cifras.
- GPU recomendadas: no especificadas por el autor; por tamaño del modelo, cabría en GPU de consumo como RTX 3060/4060 Ti (8-16 GB) o superiores, y en GPU de datacenter (A100, H100) sin problemas.
- Cabe en consumer GPU: previsiblemente sí, en tarjetas con 8 GB o más de VRAM en BF16; el autor no confirma requisitos mínimos.
- Opciones de despliegue: script de inferencia propio del repositorio GitHub con soporte para `--device cuda:0` o `--device cpu`; al ser un modelo de la librería Transformers, es compatible con frameworks estándar de la ecosistema (no se documentan recetas específicas para vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone | Parametros | Contexto de audio | Idiomas foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MOSAIC-ASR | Whisper-large-v3 | No disponible (pesos BF16 de 3,09 GB) | Segmentos de hasta 30 s | Tibetano, mongol tradicional, uigur (+ auxiliares zh, tr, kk) | Apache 2.0 | Hugging Face y GitHub |
| Whisper-large-v3 (original) | Whisper-large-v3 | ~1.550 M (aproximado, no verificado en la informacion) | Segmentos de hasta 30 s | ~99 idiomas, sin especialización en tibetano, mongol tradicional ni uigur | MIT (según la model card original, no verificado aquí) | OpenAI / Hugging Face |
| Whisper-large-v3-turbo | Whisper-large-v3-turbo | No disponible | Segmentos de hasta 30 s | Multilingüe generalista | MIT (no verificado aquí) | Hugging Face |

La comparativa con alternativas especializadas en ASR de lenguas de bajos recursos (por ejemplo, modelos comunitarios para tibetano o mongol) no está disponible en la información proporcionada. La ventaja diferencial de MOSAIC-ASR frente a Whisper-large-v3 estándar es su ajuste específico con transferencia desde lenguas auxiliares y la publicación de muestras de evaluación con CER.

## Limitaciones y advertencias

- El audio se convierte a mono y se remuestrea a 16 kHz; no se documenta soporte para otras frecuencias de muestreo.
- El script de inferencia solo admite segmentos de hasta 30 segundos; grabaciones más largas deben segmentarse previamente.
- El rendimiento de reconocimiento puede variar según lengua, dialecto, condiciones de grabación y dominio.
- El mapeo de tokens del decodificador para uigur (`az`) y mongol cirílico (`kk`) es una convención de implementación, no una equivalencia lingüística, y puede inducir confusión si se usa fuera del script oficial.
- El release actual solo incluye código de inferencia y muestras de evaluación; el código de entrenamiento no está incluido, lo que limita la reproducibilidad del pipeline de tres etapas.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- El audio de evaluación está sujeto a los términos de sus fuentes originales, aunque el modelo se libera bajo Apache 2.0.
- No se documentan sesgos conocidos ni tasas de alucinación específicas; al ser un modelo ASR, existe riesgo de transcripciones erróneas en audio ruidoso o con dialectos no cubiertos.
- El número de descargas (26) y likes (1) indica un modelo reciente y poco validado por la comunidad; conviene realizar evaluación propia antes de usarlo en producción.

## Enlaces

- [MOSAIC-ASR en Hugging Face](https://huggingface.co/MUC-HeTong/MOSAIC-ASR)
- [Repositorio GitHub de MOSAIC-ASR](https://github.com/MUC-HeTong/HeTong-ASR/tree/main/MOSAIC-ASR)
- [Proyecto HeTong en GitHub](https://github.com/MUC-HeTong)
- [Datos de evaluación](https://github.com/MUC-HeTong/HeTong-ASR/tree/main/MOSAIC-ASR/eval_data)
- [Muestras de audio de evaluación](https://github.com/MUC-HeTong/HeTong-ASR/tree/main/MOSAIC-ASR/eval_data/audio)
- [Manifiesto de evaluación](https://github.com/MUC-HeTong/HeTong-ASR/blob/main/MOSAIC-ASR/eval_data/manifest.tsv)
- [Metadatos de evaluación](https://github.com/MUC-HeTong/HeTong-ASR/blob/main/MOSAIC-ASR/eval_data/metadata.jsonl)
- [Estadísticas de evaluación](https://github.com/MUC-HeTong/HeTong-ASR/blob/main/MOSAIC-ASR/eval_data/summary.md)
