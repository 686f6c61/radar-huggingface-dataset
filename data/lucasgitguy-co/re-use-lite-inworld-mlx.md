# Lucasgitguy-co/RE-USE-Lite-Inworld-MLX

## Resumen

RE-USE-Lite-Inworld-MLX es la version en formato MLX de RE-USE-Lite-Inworld, un modelo de mejora de voz (speech enhancement) desarrollado por Lucasgitguy-co. Se trata de un modelo de audio-a-audio que recibe una senal de voz con ruido y devuelve una version limpia de la misma, pensado para ejecutarse en Apple Silicon mediante la libreria MLX y el paquete mlx-audio.

El modelo emplea una arquitectura basada en Mamba (state space model) con aproximadamente 2,38 millones de parametros, lo que lo situa en la categoria de modelos ligeros para procesamiento de audio en tiempo real o en dispositivos con recursos limitados. Su contexto de audio no se expresa en tokens sino en clips de voz de 16 kHz; la model card no especifica una longitud maxima de audio. Esta entrenado exclusivamente para ingles y su licencia es OpenMDW-1.1.

Su relevancia actual radica en que ofrece una alternativa cuantizada y portable (MLX) de un modelo de mejora de voz open source, con verificacion numerica de fidelidad respecto al modelo original en PyTorch (ratio senal-diferencia de 65,8 a 72,3 dB), lo que facilita su integracion en pipelines de audio en macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (state space model), segun tags del repo |
| Parametros totales | 2.382.659 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio a 16 kHz; sin limite documentado en la model card) |
| Tipos de cuantizacion | no disponible (formato MLX; existe version GGUF del modelo base) |
| Idiomas soportados | en |
| Licencia | OpenMDW-1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors (MLX); existe GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo se basa en Mamba, una arquitectura de espacio de estados (SSM) que procesa secuencias con coste lineal en lugar del coste cuadratico de la atencion clasica, lo que resulta adecuado para senales de audio de duracion variable. Los tags del repositorio confirman "mamba" y "nemotron_reuse" como identificadores de arquitectura/familia. El modelo es una version cuantizada del modelo base RE-USE-Lite-Inworld, segun el campo `base_model_relation: quantized`.

El dataset de entrenamiento referenciado es JacobLinCool/VoiceBank-DEMAND-16k, un corpus de voz con ruido de fondo a 16 kHz. La model card no detalla el numero de tokens (en audio, horas) ni la composicion exacta del dataset, ni si se empleo RLHF/DPO (poco habitual en modelos de audio). La calibracion y el proceso de entrenamiento se documentan en los directorios `calibration/` y `training/` del repositorio, y las herramientas asociadas se publican en lvw-calibrate. La innovacion tecnica destacable es la portabilidad a MLX con fidelidad numerica verificada frente a PyTorch.

## Capacidades

- Mejora de voz (speech enhancement): elimina ruido de fondo de clips de audio mono a 16 kHz.
- Procesamiento audio-a-audio: entrada y salida son formas de onda.
- Ejecucion en Apple Silicon mediante MLX y mlx-audio.
- Procesamiento de clips completos de duracion variable (evaluado con clips de 3 a 11 s).
- No dispone de capacidades de generacion de texto, codigo, vision ni tool calling.
- Soporte multilingue limitado a ingles.
- No dispone de modo de razonamiento ni agentes.

## Casos de uso

- Limpieza de grabaciones de voz en macos: el modelo puede integrarse en una aplicacion nativa de Apple Silicon para eliminar ruido ambiental de grabaciones de reuniones o notas de voz antes de transcribirlas, gracias a su ejecucion en MLX sin dependencias de CUDA.
- Preprocesado para pipelines de ASR: al mejorar la relacion senal-ruido de clips de 16 kHz, puede colocarse delante de un sistema de reconocimiento automatico del habla para reducir errores de transcripcion en entornos ruidosos.
- Telefonia y VoIP: procesar audio de llamadas en tiempo real o por lotes para mejorar la inteligibilidad en condiciones de ruido de 0 a 10 dB, rango evaluado en el benchmark.
- Edicion de podcast y contenido audiovisual: limpiar pistas de voz grabadas con ruido de fondo antes de la mezcla final, con un modelo de solo 2,38 M de parametros que cabe en memoria de cualquier equipo.
- Prototipado e investigacion en SSM de audio: servir como referencia ligera para experimentar con arquitecturas Mamba aplicadas a mejora de voz, con scripts de entrenamiento y evaluacion publicados.
- Procesamiento por lotes en servidores sin GPU: la version GGUF del modelo base permite desplegar la mejora de voz en CPU, y la version MLX en equipos Apple, cubriendo entornos sin aceleradores dedicados.

## Benchmarks y rendimiento

La model card publica una comparacion de fidelidad frente al modelo PyTorch original (commit `cf82b44`), medida el 2026-12-08 en CPU sobre ocho clips de voz con ruido (hablantes de LibriTTS-R test-clean mezclados con ruido MUSAN a 0-10 dB, clips de 3 a 11 s), usando el ratio senal-diferencia de la salida mejorada (a 40 dB la diferencia es el 1 % de la amplitud de la senal):

| Formato | Minimo | Media |
|---|---:|---:|
| MLX (`model.safetensors`, mlx-audio) | 65,8 dB | 72,3 dB |

La model card indica que la salida coincide estrechamente con PyTorch, por lo que los resultados de calidad del modelo base RE-USE-Lite-Inworld son aplicables a esta copia. No se publican metricas perceptuales (PESQ, STOI, SI-SDR) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 2,38 M de parametros el modelo ocupa del orden de decenas de MB en memoria, aunque la model card no lo cuantifica.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) por el uso de MLX; no requiere GPU NVIDIA.
- Cabe en GPU consumer y en CPU: si, por su tamano reducido.
- Opciones de despliegue: mlx-audio (`mlx_audio.sts.load(...).generate(...)`), MLX en Apple Silicon; GGUF para llama.cpp/Ollama en el repo RE-USE-Lite-Inworld-GGUF.
- Latencia y throughput: no disponibles; la model card no publica tiempos de inferencia.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia interna, la familia RE-USE-Lite-Inworld incluye tres formatos del mismo modelo:

| Modelo | Formato | Parametros | Licencia |
|---|---|---:|---|
| RE-USE-Lite-Inworld | Original (PyTorch) | 2,38 M (aprox.) | OpenMDW-1.1 |
| RE-USE-Lite-Inworld-GGUF | GGUF | 2,38 M (aprox.) | OpenMDW-1.1 |
| RE-USE-Lite-Inworld-MLX | MLX (safetensors) | 2.382.659 | OpenMDW-1.1 |

## Limitaciones y advertencias

- Solo soporta ingles; no se ha validado en otros idiomas.
- Entrenado con VoiceBank-DEMAND-16k: puede degradarse en dominios de ruido o condiciones acusticas distintas a las del dataset.
- Riesgo de artefactos o sobre-suavizado de la voz en condiciones de ruido extremas; no hay metricas perceptuales publicadas.
- La licencia OpenMDW-1.1 (etiquetada como "other" en el Hub) debe revisarse antes de uso comercial; la model card enlaza a LICENSE pero no resume las restricciones.
- Formato MLX exclusivo de Apple Silicon; para otros entornos debe usarse la version GGUF o el modelo original.
- Repositorio con muy pocas descargas (46) y sin likes: no existe validacion comunitaria amplia.
- No hay informacion sobre sesgos demograficos ni sobre el rendimiento por genero, edad o acento.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/Lucasgitguy-co/RE-USE-Lite-Inworld-MLX
- Modelo base: https://huggingface.co/Lucasgitguy-co/RE-USE-Lite-Inworld
- Version GGUF: https://huggingface.co/Lucasgitguy-co/RE-USE-Lite-Inworld-GGUF
- Codigo, scripts de entrenamiento y evaluacion: https://github.com/Gitguy268/re-use-lite-inworld
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
- Repo de benchmarks (lvw-clone): https://github.com/Gitguy268/lvw-clone
- Dataset: https://huggingface.co/datasets/JacobLinCool/VoiceBank-DEMAND-16k
