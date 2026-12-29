# Lucasgitguy-co/Fly-Kev-System-One-MLX

## Resumen

Fly-Kev-System-One-MLX es la version en formato MLX de Fly-Kev-System-One, un modelo de clasificacion de texto con arquitectura personalizada orientada a la toma de decisiones y basada en un concepto de "connectome" (inspirado en el conectoma de la mosca Drosophila y su sistema Kev). Lo desarrolla el autor Lucasgitguy-co y se publica en Hugging Face bajo licencia MIT.

No es un transformer estandar: la model card indica explicitamente que la arquitectura es personalizada y que herramientas habituales como llama.cpp, Ollama o mlx-lm no pueden ejecutarlo directamente. Los ficheros del repositorio son contenedores sin perdida de los tensores entrenados, con nombres, formas y tipos originales, y con el SHA-256 de cada tensor registrado en `parameters.json`.

Su relevancia es limitada pero concreta: sirve como copia reproducible y verificada del checkpoint original en formato MLX, con 18 tensores distribuidos en 2 ficheros, para su uso en el ecosistema Apple Silicon mediante el codigo del proyecto. El repositorio indica que todos los tensores son identicos valor a valor al checkpoint original en el commit `b768701`, por lo que los resultados de evaluacion del modelo original aplican sin cambios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Personalizada (decision-model / connectome), no compatible con llama.cpp, Ollama ni mlx-lm |
| Parametros totales | No disponible (18 tensores en 2 ficheros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (contenedor sin perdida de tensores originales; no se documentan cuantizaciones) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | MLX (contenedor de tensores con nombres, formas y tipos originales; SHA-256 por tensor en `parameters.json`) |

## Arquitectura y entrenamiento

La arquitectura es propia del proyecto Fly-Kev-System-One y se etiqueta como "decision-model" y "connectome". El repositorio MLX no redefine la red: almacena los tensores del checkpoint original con sus nombres, formas y dtypes sin cambios, verificados mediante SHA-256 tras la escritura. La carga se realiza con `tensor_export.py`, expuesto en el propio repositorio, que ofrece `load_weights` (arrays MLX) y `torch_state` (state dict de PyTorch para la red original).

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de alineacion como RLHF o DPO. Remite al directorio `training/` del repositorio de codigo para la explicacion del entrenamiento y del proceso de fine-tuning, y a `calibration/README.md` para la calibracion aplicable a este repositorio. El modelo es un fine-tune declarado de `Lucasgitguy-co/Fly-Kev-System-One` (tag `base_model:finetune`).

## Capacidades

- Clasificacion de texto (`pipeline_tag: text-classification`) en ingles.
- Modelo de decision: la etiqueta `decision-model` sugiere salidas orientadas a decisiones o clases discretas, aunque no se documenta el esquema exacto de etiquetas.
- Uso mediante codigo Python propio: carga con `tensor_export.load_weights` o `tensor_export.torch_state`.
- Integracion con MLX en Apple Silicon (arrays MLX) y con PyTorch mediante el state dict de la red original.
- No se documentan capacidades de generacion de texto, razonamiento multi-paso, tool calling, agentes, vision, audio ni modo de razonamiento (thinking).
- Multilingue: no; solo ingles.

## Casos de uso

- Clasificacion de texto en ingles dentro de un pipeline Python en Apple Silicon: cargar los arrays MLX con `load_weights` y alimentar la red original del proyecto para obtener etiquetas de decision sobre entradas de texto.
- Reproduccion de resultados del checkpoint original: al ser tensores identicos valor a valor al checkpoint de Fly-Kev-System-One en el commit `b768701`, permite verificar localmente que la evaluacion del modelo original se sostiene en el entorno MLX.
- Investigacion sobre arquitecturas tipo connectome: el modelo sirve como caso practico pequeno (18 tensores) para estudiar modelos de decision no basados en transformer y comparar su comportamiento con clasificadores convencionales.
- Integracion en flujos PyTorch existentes: `torch_state` devuelve un state dict compatible con la red original, util para incorporar el modelo en un entorno de entrenamiento o evaluacion ya montado en PyTorch.
- Verificacion de integridad de artefactos de modelos: el repositorio incluye scripts (`verify_container.py`, `verify_pair.py`) y hashes por tensor, aplicables como referencia para auditar contenedores de pesos en publicaciones de modelos.
- Base para fine-tuning: la model card remite a `training/` y a `lvw-calibrate` para adaptar el modelo y recalibrarlo en tareas de clasificacion propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card indica unicamente que la comprobacion de identidad de tensores se realizo el 2026-12-08: los 18 tensores del repositorio (2 ficheros) son identicos, valor a valor, al checkpoint original en `Lucasgitguy-co/Fly-Kev-System-One` en el commit `b768701`, por lo que los resultados publicados en la model card del modelo original aplican sin cambios a esta copia MLX. Los valores concretos de esos resultados no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamano del repositorio es de 0,0 GB y no se publica el numero de parametros ni los dtypes de los 18 tensores, por lo que no puede estimarse con rigor.
- GPU recomendadas: no disponibles; el formato MLX esta orientado a Apple Silicon (chips de la serie M).
- GPU de consumo: no confirmado. Por el numero de tensores y el tamano del repositorio, el modelo es presumiblemente muy pequeno y deberia caber en memoria unificada de equipos Apple Silicon y en GPUs de consumo, pero no hay datos publicados que lo confirmen.
- Despliegue: no es ejecutable con llama.cpp, Ollama ni mlx-lm, segun la propia model card. La unica via documentada es el codigo del proyecto (`tensor_export.py` y la red original) o el state dict de PyTorch con `torch_state`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (decision-model con arquitectura connectome personalizada). Las unicas variantes documentadas son las del propio autor:

| Modelo | Formato | Repositorio | Licencia |
|---|---|---|---|
| Fly-Kev-System-One | Original | Lucasgitguy-co/Fly-Kev-System-One | MIT |
| Fly-Kev-System-One-GGUF | GGUF | Lucasgitguy-co/Fly-Kev-System-One-GGUF | MIT |
| Fly-Kev-System-One-MLX | MLX | Lucasgitguy-co/Fly-Kev-System-One-MLX | MIT |

## Limitaciones y advertencias

- Arquitectura propietaria del proyecto: llama.cpp, Ollama y mlx-lm no pueden ejecutarlo directamente; sin el codigo del repositorio y `tensor_export.py`, los pesos no son utilizables.
- Solo ingles: la model card declara `language: en`; no hay soporte multilingue documentado.
- No es un modelo generativo: es un clasificador de texto; no debe esperarse generacion, razonamiento multi-paso ni tool calling.
- Sin datos de benchmarks numericos, parametros, contexto ni cuantizaciones en la informacion disponible: la evaluacion tecnica detallada queda pendiente de la model card del modelo original y del repositorio de codigo.
- Riesgo de alucinacion: no aplica en sentido generativo, pero al ser un clasificador con esquema de salida no documentado, el riesgo de etiquetas incorrectas en dominios fuera de su distribucion de entrenamiento no puede acotarse con los datos disponibles.
- Traccion muy baja: 34 descargas y 0 likes en el momento de la consulta; no hay evidencia publica de uso en produccion ni de validacion independiente.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion; incluir el aviso de copyright y la licencia. La ausencia de documentacion sobre datos de entrenamiento impide evaluar posibles sesgos de los mismos.
- El tamano de repositorio reportado (0,0 GB) y la ausencia de detalles de la red original limitan cualquier estimacion de coste o rendimiento en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucasgitguy-co/Fly-Kev-System-One-MLX
- Modelo original: https://huggingface.co/Lucasgitguy-co/Fly-Kev-System-One
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/Fly-Kev-System-One-GGUF
- Codigo, scripts de entrenamiento y evaluacion: https://github.com/Gitguy268/fly-system-one
- Scripts de verificacion (verify_container.py / verify_pair.py): https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
