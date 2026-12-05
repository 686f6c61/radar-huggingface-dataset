# melmass/bandit-v2-multi-mlx

## Resumen

BandIt v2 (multilingual) es un modelo de separación de fuentes de audio cinematográfico que divide una pista de banda sonora en tres stems: diálogo (speech), música (music) y efectos (sfx). Los pesos originales fueron desarrollados por Karn N. Watcharasupat, Chih-Wei Wu e Iroro Orife en el artículo "Remastering Divide and Remaster: A Cinematic Audio Source Separation Dataset with Multilingual Support" (arXiv 2407.07275), y esta versión concreta es una conversión de melmass desde el checkpoint de PyTorch Lightning a safetensors para su uso con MLX en Swift (a través de `MLXAudioSTS.BandIt`).

El modelo opera a 48 kHz en mono y emplea una representación STFT de 2048 muestras con hop de 512 y ventana Hann normalizada. Sobre esa representación trabaja con 64 bandas musicales y 8 módulos banda/tiempo de GRUs bidireccionales que predicen máscaras complejas para cada stem. La inferencia se realiza en ventanas de 8 segundos con paso de 4 segundos y crossfades Hann para evitar discontinuidades en las uniones.

Es relevante para desarrolladores que necesiten postproducción de audio en pipelines nativos de Apple Silicon, ya que al estar en formato MLX permite ejecutar la separación sin depender de PyTorch ni de CUDA. El repositorio es pequeño (0,1 GB), lo que sugiere un modelo compacto adecuado para inferencia en local, aunque no se publican recuentos de parámetros en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de separación con STFT + 8 módulos banda/tiempo de GRUs bidireccionales y máscaras complejas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de inferencia de 8 s con paso de 4 s |
| Tipos de cuantizacion | no disponible (pesos en safetensors para MLX) |
| Idiomas soportados | no disponible (el checkpoint se denomina "multilingual", pero no se detallan idiomas) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (layout MLX GRU) + `bandit_v2_multi.config.json` |

## Arquitectura y entrenamiento

El modelo sigue un esquema de separación en el dominio de la frecuencia: se calcula la STFT de la señal de entrada (48 kHz, mono, ventana Hann de 2048 muestras, hop de 512, normalización por √Σw² al estilo torchaudio) y se agrupan las frecuencias en 64 bandas musicales. Sobre esa representación, 8 módulos banda/tiempo con GRUs bidireccionales estiman máscaras complejas que se aplican para reconstruir cada uno de los tres stems (speech, music, sfx) mediante STFT inversa.

La conversión de melmass no modifica los valores de los pesos, solo su layout: los pesos de las GRU se reorganizan al formato de MLX (`Wx` = `weight_ih`, `Wh` = `weight_hh`, `b` = `bias_ih` más las filas reset y update de `bias_hh`, `bhn` = filas de la compuerta new de `bias_hh`). No se dispone de información sobre el número de tokens, la composición exacta del dataset de entrenamiento ni sobre si se aplicaron técnicas de RLHF o DPO; el artículo de referencia describe el dataset Divide and Remaster (DnR) con soporte multilingüe, pero los detalles cuantitativos no están en la información proporcionada.

## Capacidades

- Separación de audio cinematográfico en tres stems: diálogo, música y efectos de sonido, en ese orden de salida.
- Procesamiento de audio a 48 kHz en mono.
- Funcionamiento por ventanas de 8 segundos con paso de 4 segundos y crossfades Hann, lo que permite procesar pistas de duración arbitraria por segmentación.
- Soporte multilingüe declarado en el nombre del checkpoint, orientado a diálogo en distintas lenguas (sin listado explícito de idiomas).
- Ejecución en MLX (Apple Silicon) mediante el port `MLXAudioSTS.BandIt` en Swift.
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling, agentes ni visión; es un modelo exclusivamente de audio.

## Casos de uso

- Postproducción de bandas sonoras de cine y vídeo: separar diálogo, música y efectos para remezclar o reeditar cada stem de forma independiente antes de la mezcla final.
- Doblaje y localización: aislar el diálogo original para sustituirlo por una nueva pista de voz sin perder la música ni los efectos de la escena.
- Restauración de audio: eliminar o atenuar música y efectos no deseados en grabaciones de diálogo para mejorar la inteligibilidad en documentos históricos o entrevistas.
- Creación de material para vídeo bajo demanda: generar versiones M&E (música y efectos) sin diálogo para su uso en versiones internacionales.
- Herramientas de edición en Apple Silicon: integrar el modelo en aplicaciones nativas de macOS/iOS mediante MLX Swift, aprovechando la GPU unificada sin depender de CUDA.
- Investigación en separación de fuentes: emplear el checkpoint como referencia reproducible en MLX para comparar con implementaciones en PyTorch sobre el dataset DnR.
- Preprocesado para pipelines de ASR: aislar el stem de diálogo antes de la transcripción automática para reducir errores causados por música y efectos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,1 GB, lo que sugiere un modelo compacto que probablemente quepa en memoria unificada de cualquier equipo Apple Silicon moderno, pero no se confirma en la información.
- GPU recomendadas: al estar en formato MLX, el destino natural son los chips Apple Silicon (series M1, M2, M3, M4); no se documenta soporte para A100, H100 ni RTX 4090 en esta conversión.
- ¿Cabe en GPU de consumo? Sí, previsiblemente en cualquier Mac con Apple Silicon; no se dispone de datos para GPUs NVIDIA.
- Opciones de despliegue: MLX (Python) y MLX Swift a través de `MLXAudioSTS.BandIt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Entrada | Stems | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BandIt v2 multi (esta versión) | Separación cinematográfica | 48 kHz mono | speech, music, sfx | CC BY-SA 4.0 | MLX safetensors |
| BandIt v2 (original, PyTorch) | Separación cinematográfica | 48 kHz mono | speech, music, sfx | CC BY-SA 4.0 | Checkpoint PyTorch Lightning en Zenodo |
| Demucs / HTDemucs | Separación musical | 44,1 kHz estéreo | drums, bass, vocals, other | MIT (según versión) | PyTorch |
| no disponible | — | — | — | — | — |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada; la comparación se limita a aspectos de formato, tarea y licencia.

## Limitaciones y advertencias

- Solo procesa audio mono a 48 kHz; las entradas estéreo o con otras frecuencias de muestreo requieren remuestreo y downmix previos.
- La ventana de inferencia es de 8 segundos con paso de 4 y crossfades, lo que puede introducir artefactos en transiciones muy abruptas entre stems.
- El checkpoint se denomina "multilingual" pero no se especifican los idiomas cubiertos ni su cobertura real; el rendimiento en lenguas no representadas en el dataset DnR es incierto.
- Riesgo de confusión entre stems en pasajes con música y diálogo simultáneos o efectos con contenido tonal similar a la voz.
- Licencia CC BY-SA 4.0: permite uso comercial pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia, lo que puede ser incompatible con productos propietarios que no quieran liberar sus pesos o adaptaciones.
- La conversión solo cambia el layout de los pesos; cualquier error en la reorganización de las GRU afectaría a la calidad de la separación, por lo que conviene validar contra el checkpoint original.
- No se documentan sesgos específicos ni métricas de evaluación en la información disponible.
- El repositorio no tiene descargas ni likes y fue creado en 2026, por lo que su validación por la comunidad es inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/melmass/bandit-v2-multi-mlx
- Artículo: https://arxiv.org/abs/2407.07275
- Pesos originales en Zenodo: https://zenodo.org/records/12701995
- Código original: https://github.com/kwatcharasupat/bandit-v2
