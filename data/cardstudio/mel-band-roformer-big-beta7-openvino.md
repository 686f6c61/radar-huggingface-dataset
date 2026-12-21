# cardstudio/mel-band-roformer-big-beta7-openvino

## Resumen

Mel-Band RoFormer Big Beta 7 (OpenVINO) es un paquete de modelos precompilados en formato OpenVINO IR para separación de voces y fuentes de audio, publicado por el usuario cardstudio. No es un modelo entrenado desde cero: los pesos principales provienen del checkpoint `big_beta7.ckpt` del modelo `pcunwa/Mel-Band-Roformer-big`, convertido mediante `torch.export.export` y `ov.convert_model` a un grafo estático, mientras que los grafo auxiliares de STFT e iSTFT se reutilizan del paquete `Intel/vocals_mel_band_roformer_kimberleyJSN_openvino`.

El modelo emplea la arquitectura Mel-Band RoFormer, un transformer con atención por bandas mel (configuración `dim=384`, `depth=8`, `num_bands=60`) orientado a separación de fuentes musicales, en concreto extracción vocal. El repo incluye dos variantes cuantizadas: INT8 (compresión asimétrica de pesos con `nncf.compress_weights`) y FP16, con tamaños de descarga de ~229,6 MB y ~452,9 MB respectivamente.

Su relevancia práctica es acotada pero concreta: permite ejecutar un separador vocal de calidad en hardware Intel (CPU y GPU integrada Arc) sin necesidad de PyTorch en producción, con tiempos de inferencia de 1,19-1,45 s para una pista estéreo de 8,0 s a 44,1 kHz en un Core Ultra 5 225H con iGPU Arc 130T. Está pensado para integrarse en el producto Card Studio. La ficha se basa únicamente en la información de la model card; no consta documentación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mel-Band RoFormer (transformer con atención por bandas mel), `dim=384`, `depth=8`, `num_bands=60` |
| Parametros totales | no disponible (el tamaño del repo es de 0,7 GB, pero no se detalla el recuento de parámetros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada fija: `stft_repr [1, 2050, 801, 2]` → salida `masks [1, 1, 3958, 801, 2]`) |
| Tipos de cuantizacion | INT8 asimétrico (`nncf.compress_weights` `INT8_ASYM`) y FP16 |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | no disponible |
| Formato de pesos | OpenVINO IR (`.xml` + `.bin`), con `manifest.json` de checksums SHA-256 |

## Arquitectura y entrenamiento

La arquitectura es Mel-Band RoFormer, un transformer de separación de fuentes que opera sobre una representación STFT y aplica atención dividiendo el espectro en bandas mel. La configuración del checkpoint es `dim=384`, `depth=8` y `num_bands=60`. El grafo principal (`mel_band_fwd`) recibe una representación STFT de forma estática `[1, 2050, 801, 2]` y devuelve máscaras de forma `[1, 1, 3958, 801, 2]`. Los grafos auxiliares `shared/mel_band_pre` y `shared/mel_band_post` implementan STFT e iSTFT y se ejecutan en CPU.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens o pasos, ni sobre si se aplicó RLHF, DPO u otra etapa de ajuste: la model card solo documenta la conversión y la cuantización. La innovación técnica relevante de este paquete no es de entrenamiento sino de despliegue: exportación a OpenVINO IR con formas estáticas, compresión de pesos INT8 mediante NNCF y separación en tres grafos (`pre`, `fwd`, `post`) para optimizar la ejecución en CPU y GPU integrada Intel.

## Capacidades

- Separación de fuentes de audio, específicamente extracción vocal a partir de mezclas estéreo a 44,1 kHz.
- Procesamiento de audio estéreo con representación STFT y máscaras por banda mel.
- Ejecución en CPU y en GPU integrada Intel (Arc 130T) mediante OpenVINO 2026.5.
- Dos variantes de precisión: INT8 (menor tamaño, ~229,6 MB de descarga, 88,2 MB con `CACHE_MODE: OPTIMIZE_SIZE`) y FP16 (~452,9 MB de descarga, 69,3 MB en caché optimizada).
- Recarga en caliente documentada: 1,12 s (INT8) y 1,31 s (FP16).
- No consta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de texto.

## Casos de uso

- Extracción de voz para karaoke o pistas de acompañamiento: el modelo genera máscaras que permiten separar la voz del resto de la mezcla en pistas estéreo de 44,1 kHz, con inferencia de 1,19-1,45 s para 8 s de audio en hardware Intel de gama media.
- Limpieza de grabaciones de podcast o entrevistas: eliminar música de fondo o ruido instrumental antes de la transcripción, ejecutando el modelo en CPU sin dependencias de PyTorch.
- Preprocesado en pipelines de transcripción automática (ASR): separar la voz antes de pasar el audio a un modelo de reconocimiento de habla mejora la precisión en entornos con música; el paquete OpenVINO se integra en servidores Intel sin GPU dedicada.
- Producción musical y remezclas: aislar la pista vocal para reedición, remasterización o creación de versiones instrumentales, con la variante FP16 si prima la latencia y la INT8 si prima el tamaño en disco.
- Aplicaciones de escritorio en equipos con GPU integrada Intel: el paquete está optimizado para Core Ultra con Arc iGPU, lo que permite ofrecer separación vocal local sin conexión a la nube.
- Integración en el producto Card Studio: el layout `shared/`, `int8/`, `fp16/` y `manifest.json` con checksums SHA-256 está diseñado para descarga verificada y carga directa en el runtime de la aplicación.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son los de la propia conversión y cuantización, medidos en un Intel Core Ultra 5 225H con iGPU Arc 130T sobre una pista estéreo de 8,0 s a 44,1 kHz:

| Variante | Tamano descarga | `CACHE_MODE: OPTIMIZE_SIZE` | Recarga en caliente | Inferencia GPU (`pre+fwd+post`) | SNR vs FP16 |
|---|---:|---:|---:|---:|---:|
| `int8/` (recomendada) | ~229,6 MB | 88,2 MB | 1,12 s | 1,45 s | 40,17 dB (`corr 0.999952`) |
| `fp16/` (mas rapida) | ~452,9 MB | 69,3 MB | 1,31 s | 1,19 s | baseline |

No se han publicado resultados de benchmarks de separación (SDR, SIR, SAR) ni comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el paquete está orientado a CPU y GPU integrada Intel, con variantes de 229,6 MB (INT8) y 452,9 MB (FP16) en disco.
- GPU recomendadas: el benchmark se realizó en iGPU Intel Arc 130T (Core Ultra 5 225H). No hay datos para A100, H100 ni RTX 4090.
- Cabe en hardware consumer: sí, en equipos Intel con GPU integrada Arc; no requiere GPU dedicada.
- Opciones de despliegue: runtime de OpenVINO 2026.5 (IR `.xml`/`.bin`); los grafos `shared/mel_band_pre` y `shared/mel_band_post` se ejecutan en CPU y `mel_band_fwd` en GPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 1,45 s (INT8) y 1,19 s (FP16) para 8,0 s de audio estéreo en la configuración citada; recarga en caliente de 1,12-1,31 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mel-Band RoFormer Big Beta 7 (OpenVINO) | no disponible (`dim=384`, `depth=8`, `num_bands=60`) | STFT estática `[1, 2050, 801, 2]` | 1,19-1,45 s por 8 s de audio en Arc 130T | no disponible | Hugging Face, repo de 0,7 GB |
| `pcunwa/Mel-Band-Roformer-big` | no disponible | misma arquitectura (checkpoint `big_beta7.ckpt`) | no disponible en esta ficha | no disponible | Hugging Face (origen de los pesos) |
| `Intel/vocals_mel_band_roformer_kimberleyJSN_openvino` | no disponible | no disponible | no disponible | no disponible | Hugging Face (origen de los grafos STFT/iSTFT) |

La comparativa se limita a los modelos citados en la propia model card; no hay datos de rendimiento de los modelos de origen en la información disponible.

## Limitaciones y advertencias

- Licencia no especificada: no se indica la licencia del paquete ni la del modelo upstream `pcunwa/Mel-Band-Roformer-big`, por lo que el uso comercial requiere verificación previa en los repositorios de origen.
- Modelo de audio, no de texto: no tiene capacidades de generación de texto, razonamiento, código ni multilingüismo.
- Entrada de forma estática: el grafo `mel_band_fwd` espera `stft_repr [1, 2050, 801, 2]`, lo que implica una longitud de audio fija o un troceado previo gestionado por la aplicación; no se documenta el manejo de pistas de duración arbitraria.
- Rendimiento medido en un único hardware (Core Ultra 5 225H con Arc 130T); no hay datos para otras CPU, GPU dedicadas ni servidores.
- SNR de 40,17 dB y correlación 0,999952 de la variante INT8 frente a FP16 indican una degradación pequeña pero no nula; en aplicaciones sensibles a artefactos conviene validar con la variante FP16.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso en producción.
- No se documentan sesgos, alucinaciones ni limitaciones idiomáticas aplicables, al no ser un modelo de lenguaje.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cardstudio/mel-band-roformer-big-beta7-openvino
- Modelo upstream de pesos: https://huggingface.co/pcunwa/Mel-Band-Roformer-big
- Grafos STFT/iSTFT de origen: https://huggingface.co/Intel/vocals_mel_band_roformer_kimberleyJSN_openvino
