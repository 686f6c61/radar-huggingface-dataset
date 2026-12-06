# Lucasgitguy-co/Rumble-2.1-GGUF

## Resumen

Rumble-2.1-GGUF es la distribucion en formato GGUF del modelo Rumble-2.1, un sistema de reconocimiento automatico del habla (ASR) desarrollado por Lucasgitguy-co. El modelo se presenta como un ajuste fino mediante LoRA sobre una base etiquetada como qwen3-asr, entrenado con el conjunto de datos google/fleurs y orientado a cuatro idiomas: ingles, neerlandes, gales y suajili. Con 10.092.544 parametros totales y un repositorio de aproximadamente 0,1 GB, se trata de un modelo de escala muy reducida, pensado para tareas de transcripcion mas que para generacion de texto general.

La particularidad tecnica mas relevante es que la arquitectura es personalizada y no es compatible con los motores de inferencia habituales para GGUF. El propio autor advierte que llama.cpp, Ollama y mlx-lm no pueden ejecutar estos pesos directamente, sino que deben cargarse mediante el script `tensor_export.py` incluido y el codigo del proyecto. Esto convierte al modelo en un artefacto de investigacion mas que en una solucion lista para produccion.

El interes actual de esta ficha reside en documentar con precision sus caracteristicas reales, sus limitaciones de despliegue y la ausencia de datos publicos de rendimiento, para que desarrolladores e investigadores puedan decidir con criterio si les resulta util.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Personalizada (adaptador LoRA sobre base qwen3-asr); no compatible con llama.cpp, Ollama ni mlx-lm |
| Parametros totales | 10.092.544 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (contenedor sin perdida de los tensores entrenados); no disponible el detalle de niveles de cuantizacion |
| Idiomas soportados | Gales (cy), suajili (sw), ingles (en), neerlandes (nl) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con SHA-256 por tensor en `parameters.json`); tambien disponible en MLX y formato original |

## Arquitectura y entrenamiento

La informacion disponible indica que Rumble-2.1 se construye como un ajuste fino con LoRA sobre una base identificada con la etiqueta qwen3-asr, y que la arquitectura resultante es personalizada. No se especifican el numero de capas, la dimension oculta, el mecanismo de atencion ni el tipo de encoder acustico empleado. El entrenamiento se realizo sobre el dataset google/fleurs, que es un corpus multilingue de speech recognition, aunque no se detalla el numero de horas de audio, la composicion exacta por idioma ni si se aplicaron tecnicas de aumento de datos.

No se documenta el uso de RLHF, DPO ni otras fases de alineacion, algo coherente con un modelo de ASR. Tampoco se describen innovaciones tecnicas como decodificacion especulativa o atencion lineal. El aspecto mas destacable del proceso es la trazabilidad: cada tensor del contenedor GGUF incluye su hash SHA-256 verificado tras la escritura, y el autor proporciona scripts de calibracion y entrenamiento en el repositorio de GitHub del proyecto.

## Capacidades

- Reconocimiento automatico del habla en gales, suajili, ingles y neerlandes.
- Transcripcion de audio a texto mediante el pipeline `automatic-speech-recognition`.
- Carga de pesos en MLX y en PyTorch a traves de `tensor_export.py`, con preservacion de nombres, formas y dtypes originales.
- Verificacion de integridad de los tensores mediante hashes SHA-256 incluidos en `parameters.json`.
- Ajuste fino adicional documentado en el directorio `training/` del repositorio.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio generativo.

## Casos de uso

- Transcripcion de audio en gales: el modelo puede emplearse para convertir grabaciones en texto en un idioma con escasa cobertura en sistemas ASR comerciales, aprovechando el ajuste sobre FLEURS.
- Subtitulado de contenido en neerlandes: util para generar subtitulos automaticos en medios o archivos audiovisuales en neerlandes, dado el soporte explicito del idioma.
- Investigacion linguistica en suajili: permite obtener transcripciones para corpus de estudio en un idioma africano con recursos limitados, con la ventaja de una licencia Apache 2.0 permisiva.
- Prototipado de ASR multilingue: al ser un modelo de 10 millones de parametros y 0,1 GB, sirve para experimentar rapidamente con pipelines de reconocimiento de voz en entornos de investigacion.
- Verificacion de integridad en pipelines reproducibles: los hashes SHA-256 por tensor permiten auditar que los pesos cargados coinciden con los publicados, algo util en entornos de validacion cientifica.
- Fine-tuning sobre dominios especificos: el repositorio incluye scripts de entrenamiento que permiten adaptar el modelo a vocabularios o acentos concretos en los cuatro idiomas soportados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB, dado que el repositorio completo ocupa 0,1 GB y el modelo tiene 10,09 millones de parametros.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta con al menos 1-2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: no es compatible con llama.cpp, Ollama ni mlx-lm. Requiere cargar los pesos con `tensor_export.py` y el codigo del proyecto (github.com/Gitguy268/rumble-2.1).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Compatibilidad de despliegue |
|---|---|---|---|---|---|
| Rumble-2.1-GGUF | 10,09 M | No disponible | cy, sw, en, nl | Apache 2.0 | Solo con codigo propio (`tensor_export.py`) |
| Whisper small (OpenAI) | 244 M | 30 s de audio | Multilingue amplio | MIT | whisper.cpp, faster-whisper, transformers |
| Wav2Vec2 base (Meta) | 95 M | No disponible | Multilingue (fine-tuning) | Apache 2.0 | transformers, torchaudio |

La comparativa se limita a modelos ASR de referencia ampliamente conocidos; no se dispone de datos de rendimiento de Rumble-2.1 que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- La arquitectura personalizada impide el uso con llama.cpp, Ollama y mlx-lm, lo que limita gravemente su adopcion en produccion.
- No hay resultados publicados de WER ni de otros benchmarks, por lo que se desconoce su calidad real frente a alternativas.
- El modelo tiene solo 10,09 millones de parametros, un tamano muy reducido que probablemente limita su precision en comparacion con sistemas ASR de mayor escala.
- Cobertura linguistica restringida a cuatro idiomas; no se documenta el comportamiento en otros.
- Riesgo de alucinacion y errores de transcripcion inherente a los modelos ASR, sin metricas publicadas que lo cuantifiquen.
- No se documentan sesgos conocidos, pero al entrenarse sobre FLEURS puede heredar los sesgos de dominio y de hablantes de ese corpus.
- La licencia Apache 2.0 permite uso comercial, pero la falta de validacion publica desaconseja su uso en produccion sin evaluacion previa.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Lucasgitguy-co/Rumble-2.1-GGUF
- Modelo original: https://huggingface.co/Lucasgitguy-co/Rumble-2.1
- Version MLX: https://huggingface.co/Lucasgitguy-co/Rumble-2.1-MLX
- Repositorio de codigo y evaluacion: https://github.com/Gitguy268/rumble-2.1
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
- Dataset de entrenamiento: https://huggingface.co/datasets/google/fleurs
