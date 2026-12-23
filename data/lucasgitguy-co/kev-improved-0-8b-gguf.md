# Lucasgitguy-co/Kev-Improved-0.8B-GGUF

## Resumen

Kev-Improved-0.8B-GGUF es la version en contenedores GGUF del modelo Kev-Improved-0.8B, un modelo de clasificacion de texto desarrollado por Lucasgitguy-co. Se trata de un adaptador LoRA (etiquetado como `decision-model` y `failed-gate`) que parte del checkpoint base Kev-Improved-0.8B y se distribuye bajo licencia Apache 2.0. El modelo esta orientado a tareas de clasificacion de texto en ingles y su arquitectura es personalizada, no basada en un transformer estandar.

La relevancia de esta publicacion es limitada pero concreta: los ficheros GGUF son contenedores sin perdida de los tensores entrenados (nombres, formas y dtypes originales, con SHA-256 verificado por tensor en `parameters.json`). Sin embargo, al emplear una arquitectura propia, no pueden cargarse directamente con llama.cpp, Ollama ni mlx-lm; es necesario usar el script incluido `tensor_export.py` junto con el codigo del proyecto. El repo ocupa 0.0 GB y registra 202 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Personalizada (no transformer estandar; no compatible con llama.cpp, Ollama ni mlx-lm) |
| Parametros totales | No disponible (el identificador indica 0.8B, pero el recuento de parametros no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Contenedores GGUF sin perdida (lossless); no se especifican niveles de cuantizacion con perdida |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (contenedor sin perdida de tensores; exportable a MLX y PyTorch via `tensor_export.py`) |

## Arquitectura y entrenamiento

La arquitectura es personalizada y no corresponde a un transformer estandar, lo que impide su ejecucion directa en los runtimes habituales de GGUF (llama.cpp, Ollama, mlx-lm). Los pesos se distribuyen como adaptador LoRA sobre el modelo base Kev-Improved-0.8B, con 376 tensores repartidos en 2 ficheros. Cada tensor conserva su nombre, forma y dtype originales, y su SHA-256 esta registrado en `parameters.json` y verificado tras la escritura.

El entrenamiento y el proceso de calibracion se documentan en los directorios `training/` y `calibration/README.md` del repositorio, junto con las herramientas `lvw-calibrate` y los scripts de evaluacion en el repositorio de GitHub del autor. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO. La verificacion realizada el 2026-12-08 confirma que los 376 tensores de este repo son identicos, valor a valor, al checkpoint original de Kev-Improved-0.8B en el commit `09c5cc0`.

## Capacidades

- Clasificacion de texto en ingles (pipeline declarado: `text-classification`).
- Modelo de decision (`decision-model`), orientado a tareas de discriminacion entre clases.
- Exportacion de pesos a MLX y a state dict de PyTorch mediante `tensor_export.py`.
- Verificacion de integridad de tensores por SHA-256.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes.
- No se documenta soporte multilingue mas alla del ingles.

## Casos de uso

- Clasificacion binaria o multiclase de texto en ingles: el modelo puede integrarse en un pipeline de inferencia propio (no en llama.cpp/Ollama) para etiquetar documentos, resenas o mensajes, cargando los tensores con `tensor_export.py` y el codigo del proyecto.
- Filtrado de contenido en preprocesado de datasets: al ser un modelo de decision de 0.8B, es adecuado para descartar o etiquetar muestras antes de entrenar otros modelos, siempre que se ejecute con el runtime personalizado del autor.
- Auditoria de integridad de pesos en entornos regulados: el repo incluye SHA-256 por tensor en `parameters.json`, lo que permite verificar que los pesos desplegados coinciden con el checkpoint original antes de usarlos en produccion.
- Reproduccion de experimentos de investigacion: al ser identico valor a valor al checkpoint original, sirve para reproducir los resultados publicados en la model card de Kev-Improved-0.8B sin depender del formato original.
- Conversion a MLX para ejecucion en Apple Silicon: el repo hermano Kev-Improved-0.8B-MLX y la funcion `load_weights` de `tensor_export.py` permiten obtener arrays MLX para inferencia local en Mac.
- Integracion en pipelines de evaluacion comparativa: los scripts `verify_container.py` y `verify_pair.py` del repositorio `bench-sweep` permiten comprobar la equivalencia entre contenedores GGUF y el checkpoint base dentro de un flujo de CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que, al ser los pesos identicos al checkpoint original, los resultados de la model card de Kev-Improved-0.8B aplican sin cambios a esta copia GGUF, pero dichos resultados no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parametros no esta verificado y el autor advierte explicitamente de que no se debe inferir tamano de pesos ni VRAM a partir del identificador.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: llama.cpp, Ollama y mlx-lm no son compatibles directamente con esta arquitectura. El despliegue requiere el codigo del proyecto y `tensor_export.py` (`load_weights` para MLX o `torch_state` para PyTorch).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (clasificacion de texto con arquitectura personalizada y adaptador LoRA) en la informacion disponible.

## Limitaciones y advertencias

- Arquitectura personalizada: no ejecutable en llama.cpp, Ollama ni mlx-lm; requiere el codigo del proyecto y `tensor_export.py`.
- Recuento de parametros sin verificar: el autor advierte de que no se infiera tamano de pesos ni VRAM a partir del identificador.
- Modelo orientado a clasificacion de texto en ingles; no se documentan capacidades generativas, de razonamiento ni multilingues.
- Riesgo de alucinacion: no aplica de forma directa a un clasificador, pero no se documenta calibracion de confianza ni umbrales de decision.
- El modelo base esta etiquetado como `failed-gate`, lo que sugiere que no supero algun criterio de aceptacion del autor; no se detalla cual.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de las condiciones de la licencia.
- Repo de 0.0 GB y 0 likes: ecosistema y soporte comunitario muy limitados; la documentacion depende de los repositorios externos del autor.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Lucasgitguy-co/Kev-Improved-0.8B-GGUF
- Hugging Face (original): https://huggingface.co/Lucasgitguy-co/Kev-Improved-0.8B
- Hugging Face (MLX): https://huggingface.co/Lucasgitguy-co/Kev-Improved-0.8B-MLX
- Codigo, scripts de entrenamiento y evaluacion: https://github.com/Gitguy268/kev-improved
- Scripts de verificacion de contenedores: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
