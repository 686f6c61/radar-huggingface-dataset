# Lucasgitguy-co/Fly-Kev-System-One-GGUF

## Resumen

Fly-Kev-System-One-GGUF es la version en formato GGUF de Fly-Kev-System-One, un modelo de clasificacion de texto con arquitectura propia basada en conectoma ("connectome") y disenado como "decision model". Lo publica el usuario Lucasgitguy-co en Hugging Face bajo licencia MIT, con el codigo de entrenamiento y evaluacion alojado en el repositorio github.com/Gitguy268/fly-system-one.

El modelo no es un transformer generativo al uso: la model card indica explicitamente que su arquitectura es personalizada y que llama.cpp, Ollama y mlx-lm no pueden ejecutarlo directamente. Los ficheros GGUF actuan como contenedores sin perdida de los tensores entrenados (nombres, formas y dtypes originales, con SHA-256 por tensor verificado en `parameters.json`), y deben cargarse mediante el script incluido `tensor_export.py` junto con el codigo del proyecto.

Su relevancia actual es limitada pero especifica: sirve como ejemplo de empaquetado GGUF para arquitecturas no estandar y como punto de partida reproducible para investigacion sobre modelos de decision inspirados en conectomas. El repositorio acumula 154 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Personalizada, inspirada en conectoma ("connectome"); no es un transformer estandar |
| Parametros totales | No disponible (el recuento de parametros no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF sin perdida (contenedor de tensores originales, no cuantizado) |
| Idiomas soportados | Ingles (segun tag `en`) |
| Licencia | MIT |
| Formato de pesos | GGUF (2 ficheros, 18 tensores) y checkpoint original |

## Arquitectura y entrenamiento

La arquitectura es custom y de tipo "decision model" basada en conectoma, segun los tags del repositorio (`decision-model`, `connectome`, `kev`). No se dispone de informacion detallada sobre el tipo de capas, mecanismo de atencion ni estructura interna en la informacion proporcionada. El pipeline declarado es `text-classification`.

Los pesos GGUF son identicos valor a valor al checkpoint original de Fly-Kev-System-One en el commit `b768701`, verificado el 2026-12-08 con los scripts `verify_container.py` y `verify_pair.py` del repositorio `github.com/Gitguy268/lvw-clone/tree/main/bench-sweep`. La model card remite a `training/` para detalles de entrenamiento y ajuste fino, y a `calibration/README.md` para la calibracion aplicable, pero esos contenidos no estan incluidos en la informacion disponible. No se indica numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificacion de texto en ingles (pipeline declarado: `text-classification`).
- Modelo de decision: segun los tags, orientado a tareas de decision mas que a generacion libre.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: solo ingles segun el tag `language: en`.
- Capacidades especiales: no disponibles.

## Casos de uso

- Clasificacion de texto en ingles en pipelines de investigacion: el modelo puede usarse para etiquetar entradas de texto mediante el codigo del proyecto, cargando los pesos con `tensor_export.py` y ejecutando la red original en PyTorch o MLX.
- Reproduccion de experimentos sobre conectomas: al ser un contenedor GGUF sin perdida con SHA-256 por tensor, permite verificar la integridad de los pesos y reproducir exactamente los resultados del checkpoint original.
- Base para empaquetado de arquitecturas no estandar: sirve como referencia tecnica para convertir tensores de redes personalizadas a GGUF cuando llama.cpp u Ollama no son compatibles.
- Evaluacion comparativa de modelos de decision: util en estudios que comparen modelos inspirados en conectomas frente a clasificadores clasicos, siempre que se disponga del codigo de evaluacion del repositorio.
- Ajuste fino sobre tareas de clasificacion especificas: la model card menciona que `training/` explica como hacer fine-tuning, por lo que el modelo puede servir de punto de partida para adaptar la cabeza de decision a un dominio concreto.
- Docencia y prototipado: ejemplo practico de un modelo pequeno (18 tensores) con licencia MIT para ilustrar flujos de carga de pesos entre formatos (GGUF, MLX, PyTorch).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados de la ficha de Fly-Kev-System-One aplican sin cambios a esta copia GGUF porque los pesos son identicos, pero dichos resultados no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el recuento de parametros no esta verificado y no se debe inferir tamano de pesos ni VRAM a partir de el).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: llama.cpp, Ollama y mlx-lm NO son compatibles directamente por la arquitectura custom. La carga debe hacerse con `tensor_export.py` (`load_weights` para arrays MLX o `torch_state` para state dict de PyTorch) y el codigo del proyecto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (modelos de decision basados en conectoma con arquitectura custom y empaquetado GGUF).

## Limitaciones y advertencias

- La arquitectura es custom: no puede ejecutarse con llama.cpp, Ollama ni mlx-lm, lo que limita su uso a entornos con el codigo del proyecto y `tensor_export.py`.
- El recuento de parametros no esta verificado; no se deben inferir requisitos de memoria a partir de el.
- Solo soporta ingles segun los tags del repositorio.
- No hay informacion publicada sobre sesgos, riesgo de alucinacion ni comportamiento fuera de distribucion en la informacion disponible.
- No se documentan resultados de benchmarks en esta ficha; cualquier evaluacion debe remitirse a la ficha del modelo base.
- La licencia MIT permite uso comercial, pero la dependencia del codigo del proyecto para cargar los pesos debe tenerse en cuenta en produccion.
- El modelo tiene un uso muy especifico (clasificacion/decision) y no debe asumirse como modelo generativo generalista.
- El repositorio tiene 154 descargas y 0 likes, lo que indica una adopcion muy baja y poca validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Lucasgitguy-co/Fly-Kev-System-One-GGUF
- Modelo base: https://huggingface.co/Lucasgitguy-co/Fly-Kev-System-One
- Version MLX: https://huggingface.co/Lucasgitguy-co/Fly-Kev-System-One-MLX
- Codigo, scripts de entrenamiento y evaluacion: https://github.com/Gitguy268/fly-system-one
- Scripts de verificacion: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
