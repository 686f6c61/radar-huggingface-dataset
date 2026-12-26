# Lucasgitguy-co/Kev-Improved-0.8B-MLX

## Resumen

Kev-Improved-0.8B-MLX es la conversion al formato MLX del checkpoint original Kev-Improved-0.8B, un modelo de clasificacion de texto de autor unico (Lucasgitguy-co) orientado a decisiones binarias o multiclase. No es un modelo de lenguaje generativo al uso: se etiqueta como `text-classification` y con la etiqueta `decision-model`, y su arquitectura es personalizada, no basada en un transformer estandar compatible con las herramientas habituales.

La relevancia de esta version MLX es que contiene los mismos 376 tensores que el checkpoint original (verificados valor a valor el 2026-12-08 frente al commit `09c5cc0`), empaquetados como contenedores sin perdida con nombres, formas y dtypes originales, y con el SHA-256 de cada tensor en `parameters.json`. Se publica para ejecucion en Apple Silicon mediante MLX, aunque el autor advierte que ni llama.cpp, ni Ollama, ni mlx-lm pueden ejecutarlo directamente: hay que cargarlo con `tensor_export.py` y el codigo del proyecto.

El modelo tiene 0.8B de parametros segun su nombre, licencia Apache 2.0 y un uso previsto restringido a tareas de clasificacion/decision en ingles. El repositorio ocupa 0.0 GB segun Hugging Face, lo que sugiere un peso muy bajo o un empaquetado incompleto en la plataforma; no se proporcionan datos de contexto, cuantizacion ni benchmarks propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Personalizada (custom; no compatible con llama.cpp, Ollama ni mlx-lm) |
| Parametros totales | 0.8B (segun denominacion del modelo) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye como tensores sin perdida con dtypes originales) |
| Idiomas soportados | Ingles (`language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (contenedores sin perdida; carga via `tensor_export.py`; existe variante GGUF y checkpoint original) |

## Arquitectura y entrenamiento

La model card indica que la arquitectura es personalizada y que los tensores se distribuyen con nombres, formas y dtypes originales, acompanados de un `parameters.json` con el SHA-256 de cada uno. El modelo deriva de un proceso de ajuste con LoRA sobre el checkpoint Kev-Improved-0.8B (etiquetas `lora`, `base_model:Lucasgitguy-co/Kev-Improved-0.8B` y `base_model:adapter:Lucasgitguy-co/Kev-Improved-0.8B`), y se describe como un `decision-model` con la etiqueta `failed-gate`, lo que sugiere que el entrenamiento incluyo una compuerta de evaluacion que no se supero.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas como RLHF o DPO. El autor remite a `training/` dentro del repositorio para los detalles de entrenamiento y ajuste fino, y a `calibration/README.md` para la calibracion aplicable. La verificacion de integridad publicada confirma que los 376 tensores de esta copia MLX son identicos valor a valor a los del checkpoint original, por lo que el comportamiento numerico debe coincidir con el de aquel.

## Capacidades

- Clasificacion de texto y toma de decisiones (pipeline `text-classification`, etiqueta `decision-model`).
- Procesamiento en ingles exclusivamente, segun el campo `language`.
- Ejecucion en Apple Silicon mediante MLX, cargando los tensores con `tensor_export.py` y el codigo del proyecto.
- Conversion a state dict de PyTorch mediante `torch_state` para reutilizar la red original.
- No se documentan capacidades de generacion de texto libre, razonamiento multi-paso, codigo, matematicas, vision, audio, tool calling ni function calling.
- No se documenta soporte de agentes ni modo de razonamiento extendido.

## Casos de uso

- Filtrado binario de contenido en pipelines de datos: el modelo puede actuar como clasificador de aceptacion/rechazo sobre textos en ingles, integrándose antes de un paso de entrenamiento o indexacion.
- Moderacion preliminar en aplicaciones web: al ser un modelo de 0.8B, puede ejecutarse en local en un Mac con Apple Silicon para etiquetar entradas de usuario antes de enviarlas a un LLM mayor.
- Enrutado de consultas en un sistema multi-modelo: usar la salida de clasificacion para decidir que modelo o herramienta atiende cada peticion.
- Evaluacion de calidad en anotacion humana: servir como segundo arbitro automatico sobre etiquetas asignadas manualmente en ingles.
- Pruebas de investigacion sobre modelos de decision de autor unico: el repositorio incluye scripts de entrenamiento, calibracion y verificacion de integridad, utiles para reproducir experimentos.
- Verificacion de integridad de checkpoints en MLOps: el esquema de SHA-256 por tensor y los scripts `verify_container.py` / `verify_pair.py` permiten auditar que los pesos desplegados coinciden con el original.
- Prototipado local en macOS: al estar en formato MLX, permite experimentar en un portatil Apple sin GPU dedicada, siempre que se use el codigo del proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la tarjeta del modelo original Kev-Improved-0.8B, indicando que sus resultados se aplican sin cambios a esta copia MLX porque los pesos son identicos, pero no se incluyen cifras (MMLU, HumanEval, GSM8K u otras) en el material proporcionado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 0.8B de parametros, una estimacion orientativa en fp16 seria del orden de 1.6 GB de pesos, pero no se confirma el dtype ni la arquitectura real.
- GPU recomendadas: no disponibles; el formato MLX esta pensado para Apple Silicon (series M1/M2/M3/M4), no para GPU NVIDIA.
- Cabe en hardware de consumo: si, previsiblemente en cualquier Mac con chip Apple Silicon y memoria unificada suficiente (8 GB o mas), aunque no se publican requisitos oficiales.
- Opciones de despliegue: MLX con el codigo del proyecto y `tensor_export.py`; existe variante GGUF en Kev-Improved-0.8B-GGUF, pero el autor advierte que llama.cpp, Ollama y mlx-lm no pueden ejecutar esta arquitectura directamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kev-Improved-0.8B-MLX | 0.8B | No disponible | Clasificacion / decision | Apache 2.0 | Hugging Face (MLX) |
| Kev-Improved-0.8B | 0.8B | No disponible | Clasificacion / decision | Apache 2.0 | Hugging Face (original) |
| Kev-Improved-0.8B-GGUF | 0.8B | No disponible | Clasificacion / decision | Apache 2.0 | Hugging Face (GGUF) |

No se han identificado en la informacion disponible modelos comparables de terceros de la misma categoria y tamano; las unicas alternativas documentadas son las otras dos distribuciones del mismo checkpoint, con pesos identicos y distinto formato.

## Limitaciones y advertencias

- Arquitectura personalizada: no es ejecutable con llama.cpp, Ollama ni mlx-lm; requiere el codigo del proyecto y `tensor_export.py`.
- Solo ingles: el campo `language` declara unicamente `en`; no hay soporte multilingue documentado.
- Etiqueta `failed-gate`: el propio autor marca el modelo como fallido en alguna compuerta de evaluacion, lo que sugiere que no alcanzo los criterios de calidad previstos.
- Sin benchmarks publicados en esta tarjeta: el rendimiento real no esta cuantificado aqui; hay que consultar la tarjeta del modelo original.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados; al ser un modelo de clasificacion de autor unico con datos de entrenamiento desconocidos, el riesgo de sesgo no esta caracterizado.
- Longitud de contexto desconocida: no se puede planificar su uso en textos largos sin verificar experimentalmente el limite.
- Repositorio de 0.0 GB: el tamano reportado por Hugging Face es anormalmente bajo para un modelo de 0.8B, por lo que conviene verificar la descarga completa y la integridad con `parameters.json` antes de usarlo.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de un checkpoint de autor unico conviene revisar tambien las condiciones del modelo base y del codigo asociado en GitHub.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Lucasgitguy-co/Kev-Improved-0.8B-MLX
- Modelo original: https://huggingface.co/Lucasgitguy-co/Kev-Improved-0.8B
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/Kev-Improved-0.8B-GGUF
- Codigo, scripts de entrenamiento y evaluacion: https://github.com/Gitguy268/kev-improved
- Scripts de verificacion de integridad: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
