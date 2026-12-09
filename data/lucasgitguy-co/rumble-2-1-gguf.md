# Lucasgitguy-co/Rumble-2.1-GGUF

## Resumen

Rumble-2.1-GGUF es la distribucion en contenedores GGUF del modelo Rumble-2.1, un sistema de reconocimiento automatico del habla (ASR) desarrollado por Lucasgitguy-co. Se trata de un modelo de pequeno tamano (10.092.544 parametros, unos 10 millones) afinado mediante LoRA sobre una arquitectura de la familia Qwen3-ASR, segun las etiquetas de la model card. El repositorio ocupa aproximadamente 0,1 GB y esta publicado bajo licencia Apache 2.0.

El modelo se presenta como una version "lossless" del checkpoint original: los tensores conservan nombres, formas y dtypes originales, y cada uno lleva su SHA-256 en `parameters.json`, verificado tras la escritura. La model card indica que los 392 tensores de los dos ficheros del repositorio son identicos valor a valor al checkpoint original en el commit `8b79442`, por lo que los resultados de evaluacion del modelo base se aplican sin cambios a esta copia.

Es relevante ahora por su enfoque practico de ASR multilingue en un rango de idiomas poco cubierto (gales, suajili, neerlandes e ingles) y por su formato de publicacion inusual: aunque la extension sea GGUF, la arquitectura es personalizada y no es ejecutable directamente con llama.cpp, Ollama o mlx-lm. El interes tecnico esta, por tanto, en el propio modelo y en el ecosistema de herramientas de exportacion que lo acompanan, no en la portabilidad inmediata del contenedor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | personalizada, basada en qwen3-asr con adaptadores LoRA (según etiquetas) |
| Parametros totales | 10.092.544 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los contenedores son lossless, sin cuantizar) |
| Idiomas soportados | cy (gales), sw (suajili), en (ingles), nl (neerlandes) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (contenedor lossless de tensores originales) |

## Arquitectura y entrenamiento

La informacion disponible es escasa. Las etiquetas indican `qwen3-asr` y `lora`, lo que sugiere un modelo de reconocimiento del habla derivado de la familia Qwen3-ASR y ajustado mediante Low-Rank Adaptation sobre el checkpoint base Lucasgitguy-co/Rumble-2.1. No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion exacta del dataset (mas alla de la referencia a `google/fleurs`), ni si hubo etapas de RLHF o DPO.

El detalle tecnico mas destacable es el proceso de empaquetado: los ficheros GGUF contienen los tensores con sus nombres, formas y dtypes originales, y la integridad se verifica mediante SHA-256 por tensor. La model card remite a `calibration/README.md` para la calibracion aplicable y a `training/` para el proceso de entrenamiento y fine-tuning, con herramientas como `lvw-calibrate`. No se describe ninguna innovacion de decodificacion especulativa, atencion lineal ni mecanismos similares.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en gales, suajili, ingles y neerlandes.
- Modelo de ~10 millones de parametros, orientado a inferencia ligera.
- Fine-tuning mediante LoRA, lo que permite adaptaciones por idioma (la model card menciona rutas como `results/cy_gb/adapter/adapter_model`).
- Exportacion a multiples formatos: original, GGUF y MLX, con scripts de conversion incluidos.
- Carga programatica mediante `tensor_export.py` (`load_weights` para arrays MLX, `torch_state` para state dict de PyTorch).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de audio en gales: el modelo esta afinado especificamente para `cy`, un idioma con poca cobertura en ASR comercial; se usaria para subtitular contenido audiovisual en gales o digitalizar archivos orales.
- Subtitulado de medios en neerlandes: adecuado para pipelines de transcripcion de video o podcasts en `nl` con un modelo de bajo coste computacional.
- Procesamiento de audio en suajili: util para aplicaciones de accesibilidad o documentacion en comunidades de Africa Oriental, donde los modelos ASR grandes suelen tener menos cobertura.
- Investigacion en ASR multilingue de bajo recurso: el modelo sirve como punto de partida para experimentos de fine-tuning LoRA sobre `google/fleurs` en idiomas minorizados.
- Integracion en herramientas de investigacion con MLX: al publicarse una variante MLX, puede cargarse en entornos Apple Silicon para prototipado y evaluacion.
- Reproducibilidad y auditoria de modelos: el esquema de verificacion SHA-256 por tensor permite validar que una copia GGUF coincide bit a bit con el checkpoint original, util en entornos de investigacion que exigen trazabilidad.
- Fine-tuning por dominio: gracias a los scripts de `training/`, se puede adaptar el adaptador LoRA a un vocabulario o acento concreto sin reentrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la tarjeta del modelo original (Rumble-2.1) para los resultados de evaluacion, ya que los pesos son identicos, pero no se incluyen cifras concretas (WER, MMLU, etc.) en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por el tamano del modelo (~10 M de parametros); en fp32 serian unos 40 MB de pesos, mas el estado del adaptador y el runtime de audio. No se dispone de cifras oficiales.
- GPU recomendadas: no disponible. Por tamano, cabria en cualquier GPU consumer moderna e incluso en CPU.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con unos pocos GB libres, aunque no hay requisitos publicados.
- Opciones de despliegue: llama.cpp, Ollama y mlx-lm NO pueden ejecutarlo directamente segun la model card, al ser una arquitectura personalizada. Debe cargarse con `tensor_export.py` y el codigo del proyecto (repositorio `Gitguy268/rumble-2.1`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (ASR multilingue de ~10 M de parametros) con datos que permitan una comparacion rigurosa de parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Aunque el formato sea GGUF, no es compatible con llama.cpp, Ollama ni mlx-lm; requiere el codigo y los scripts del proyecto, lo que limita su adopcion directa.
- Cobertura limitada a cuatro idiomas (cy, sw, en, nl); no se documenta comportamiento fuera de ellos.
- No se publican cifras de WER ni de rendimiento, por lo que la calidad real en produccion no puede evaluarse con los datos disponibles.
- Riesgo de alucinacion y de transcripciones incorrectas inherente a los modelos ASR de pequeno tamano; no hay evaluacion publicada que lo cuantifique.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-ASR del que deriva.
- El repositorio tiene muy poca traccion (101 descargas, 0 likes) y fue creado en diciembre de 2026; la madurez y el mantenimiento del proyecto no estan garantizados.
- La fecha de creacion indicada (2026) resulta anomala respecto a la informacion circundante; conviene verificar la vigencia del repositorio antes de usarlo en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Lucasgitguy-co/Rumble-2.1-GGUF
- Modelo original: https://huggingface.co/Lucasgitguy-co/Rumble-2.1
- Variante MLX: https://huggingface.co/Lucasgitguy-co/Rumble-2.1-MLX
- Codigo, scripts de entrenamiento y evaluacion: https://github.com/Gitguy268/rumble-2.1
- Scripts de verificacion de contenedores: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
- Dataset de referencia: https://huggingface.co/datasets/google/fleurs
