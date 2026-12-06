# Lucasgitguy-co/Rumble-2.1-MLX

## Resumen

Rumble-2.1-MLX es la version en formato MLX de Rumble-2.1, un modelo de reconocimiento automatico del habla (ASR) desarrollado por Lucasgitguy-co. Se trata de un adaptador LoRA derivado del modelo base Rumble-2.1, orientado a la transcripcion de audio en cuatro idiomas: gales (cy), suajili (sw), ingles (en) y neerlandes (nl). La publicacion en MLX responde a la necesidad de ejecutar el modelo en hardware Apple Silicon mediante el framework MLX de Apple.

El repositorio contiene exclusivamente los tensores entrenados (adaptador LoRA) en contenedores sin perdida, con nombres, formas y dtypes originales, y verificacion SHA-256 de cada tensor registrada en `parameters.json`. La arquitectura es personalizada y no es compatible directamente con llama.cpp, Ollama ni mlx-lm, por lo que requiere cargar los pesos mediante el script `tensor_export.py` incluido y el codigo del proyecto.

El modelo se apoya en una base de tipo Qwen3-ASR (segun la etiqueta `qwen3-asr`) y fue entrenado sobre el dataset google/fleurs. Su relevancia radica en ofrecer una via de ajuste fino ligero (LoRA) para ASR multilingue en idiomas poco cubiertos por los modelos comerciales, como el gales y el suajili, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre base Qwen3-ASR (arquitectura personalizada, no compatible con llama.cpp/Ollama/mlx-lm) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (contenedores MLX sin perdida de los tensores del adaptador) |
| Idiomas soportados | Gales (cy), suajili (sw), ingles (en), neerlandes (nl) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (contenedores de tensores; exportables a PyTorch state dict mediante `tensor_export.py`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre el modelo base Rumble-2.1, cuya arquitectura se describe como personalizada y etiquetada como `qwen3-asr`. Los pesos publicados en este repositorio son contenedores sin perdida de los tensores del adaptador, conservando nombres, formas y dtypes originales, con verificacion SHA-256 de cada tensor tras la escritura. No se especifica en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset, salvo que se empleo google/fleurs.

El entrenamiento se realizo presumiblemente mediante ajuste fino con LoRA sobre tareas de reconocimiento automatico del habla en los cuatro idiomas indicados. El repositorio incluye directorios `calibration/` y `training/` que documentan que calibracion aplica y como se entreno y como reajustar el modelo, ademas de la herramienta externa lvw-calibrate. No se dispone de informacion sobre el uso de RLHF, DPO ni otras tecnicas de alineacion.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en gales, suajili, ingles y neerlandes.
- Ajuste fino ligero mediante LoRA sobre el modelo base Rumble-2.1.
- Exportacion de pesos a MLX arrays o a PyTorch state dict mediante `tensor_export.py`.
- Verificacion de integridad de tensores mediante SHA-256 registrado en `parameters.json`.
- No se documentan capacidades de generacion de texto general, razonamiento, codigo, matematicas, vision, tool calling ni agentes.
- No se documenta modo thinking ni capacidades de audio mas alla de la transcripcion ASR.

## Casos de uso

- Transcripcion de audio en gales para administraciones publicas o medios de comunicacion regionales: el modelo cubre un idioma con escasa representacion en modelos ASR comerciales, lo que permite digitalizar archivos sonoros y generar subtitulos.
- Subtitulado automatico en suajili para contenidos educativos o divulgativos en Africa Oriental: el ajuste LoRA sobre google/fleurs aporta cobertura de un idioma de bajos recursos.
- Transcripcion de reuniones en neerlandes en entornos empresariales: el modelo puede integrarse en pipelines de actas automaticas para equipos que operan en Paises Bajos o Belgica.
- Generacion de subtitulos en ingles para videos de YouTube: el modelo ASR permite transcribir audio y alimentar herramientas de subtitulado con marcas de tiempo.
- Investigacion en ASR multilingue de bajos recursos: el repositorio sirve como punto de partida para experimentar con ajuste fino LoRA sobre Qwen3-ASR y comparar con otros adaptadores.
- Despliegue en hardware Apple Silicon: al estar en formato MLX, puede ejecutarse en equipos Mac con chip M-series para prototipos locales de transcripcion sin depender de GPU dedicada.
- Evaluacion comparativa de calibracion: el directorio `calibration/` y la herramienta lvw-calibrate permiten reproducir y validar el proceso de calibracion del adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio es de 0,1 GB, lo que sugiere un adaptador LoRA de pequeno tamano, pero se requiere ademas el modelo base para la inferencia completa.
- GPU recomendadas: no disponible. El formato MLX esta orientado a Apple Silicon (chips M1/M2/M3/M4); no se documentan requisitos para GPU NVIDIA.
- Compatibilidad con GPU de consumo: no confirmada; al ser formato MLX, el objetivo principal es hardware Apple, no GPU NVIDIA de consumo.
- Opciones de despliegue: carga mediante `tensor_export.py` y el codigo del proyecto (github.com/Gitguy268/rumble-2.1). No es compatible directamente con vLLM, llama.cpp, Ollama, TGI ni mlx-lm.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Rumble-2.1-MLX | no disponible (adaptador LoRA) | no disponible | cy, sw, en, nl | Apache 2.0 | MLX |
| Whisper (OpenAI) | 39M-1550M | 30 s de audio | ~99 idiomas | MIT | PyTorch, GGUF, etc. |
| Qwen3-ASR (base) | no disponible | no disponible | multiple | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre Rumble-2.1-MLX y alternativas como Whisper o el propio Qwen3-ASR base en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- Arquitectura personalizada: no es ejecutable directamente con llama.cpp, Ollama ni mlx-lm; requiere el codigo del proyecto y `tensor_export.py`.
- Cobertura limitada a cuatro idiomas (cy, sw, en, nl); no se documenta soporte para otros.
- No se han publicado benchmarks, por lo que el rendimiento real en transcripcion es desconocido.
- Al ser un adaptador LoRA, requiere el modelo base Rumble-2.1 para funcionar; el repositorio por si solo no es un modelo completo.
- Riesgo de alucinacion y errores de transcripcion inherente a los modelos ASR, especialmente en audio con ruido o acentos no representados en google/fleurs.
- Sesgos potenciales derivados del dataset de entrenamiento (google/fleurs) no documentados.
- Licencia Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base Rumble-2.1 y de Qwen3-ASR subyacente.
- Sin descargas ni likes en el momento de la consulta, lo que indica falta de validacion por parte de la comunidad.
- No se documentan limitaciones de contexto de audio (duracion maxima) ni requisitos de muestreo.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/Rumble-2.1-MLX
- Modelo base: https://huggingface.co/Lucasgitguy-co/Rumble-2.1
- Version GGUF: https://huggingface.co/Lucasgitguy-co/Rumble-2.1-GGUF
- Codigo, scripts de entrenamiento y evaluacion: https://github.com/Gitguy268/rumble-2.1
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
- Dataset: https://huggingface.co/datasets/google/fleurs
