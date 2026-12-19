# GuanjieChen/pub

## Resumen

`GuanjieChen/pub` es un repositorio de checkpoints de investigacion para decodificacion visual a partir de senales de resonancia magnetica funcional (fMRI) del Natural Scenes Dataset (NSD), construido sobre el modelo de vision DINOv3 ViT-L/16. No es un modelo de lenguaje ni un modelo generativo de proposito general: es un decodificador entrenado para reconstruir informacion visual (espacio de imagen supervisado mediante el VAE de Stable Diffusion XL Base 1.0) a partir de patrones corticales, en un regimen de evaluacion cross-subject (se retiene un sujeto completo como conjunto de test).

El repositorio contiene cuatro checkpoints de PyTorch correspondientes a cuatro folds, cada uno con el sujeto indicado en el nombre del fichero retenido fuera del entrenamiento (S1, S2, S5 y S7). Cada fold se entreno durante 22.500 pasos totales. El decodificador reemplaza la proyeccion de entrada del ViT-L/16 de DINOv3 y anade mapeos corteza-a-visual y cabezas de tarea.

Es relevante como material reproducible para investigacion en neuroimagen y decodificacion visual, no como componente de produccion. El tamano del repositorio es de 4,9 GB y la licencia es la DINOv3 de Meta, con restricciones adicionales derivadas del uso del VAE de SDXL (CreativeML Open RAIL++-M).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador basado en DINOv3 ViT-L/16 (se reemplaza la proyeccion de entrada y se anaden mapeos corteza-a-visual y cabezas de tarea); supervision en espacio de imagen via VAE de Stable Diffusion XL Base 1.0 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | DINOv3 License (Meta) con terminos adicionales CreativeML Open RAIL++-M por el VAE de SDXL |
| Formato de pesos | Checkpoints de PyTorch (`.pt`) con `model` state dict y `config` por fold |

## Arquitectura y entrenamiento

El modelo es un decodificador de fMRI a imagen/representacion visual. Parte de un backbone DINOv3 ViT-L/16, del que sustituye la proyeccion de entrada, y anade mapeos desde la corteza a espacio visual junto con cabezas de tarea. La supervision en espacio de imagen se realiza con el VAE de Stable Diffusion XL Base 1.0, lo que condiciona tanto el diseno del objetivo de entrenamiento como las restricciones de licencia.

Se entrenaron cuatro folds, cada uno con 22.500 pasos totales, reteniendo como conjunto de evaluacion el sujeto nombrado en el checkpoint (S1, S2, S5, S7). Los datos provienen del Natural Scenes Dataset (NSD) usando la release de preprocesado de MindEye2. No se proporcionan en la informacion disponible detalles sobre composicion del dataset, regimen de aumentos, hiperparametros de optimizacion ni si hubo tecnicas adicionales como decodificacion especulativa (no aplica) o regularizacion especifica.

## Capacidades

- Decodificacion visual cross-subject a partir de fMRI: reconstruccion de informacion visual de un sujeto retenido usando checkpoints entrenados sobre los demas.
- Prediccion en espacio de imagen latente mediante el VAE de SDXL Base 1.0.
- Cabezas de tarea adicionales anadidas sobre el backbone DINOv3 ViT-L/16.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no aplica / no disponible.
- No dispone de modo de pensamiento (etiquetas think) ni de capacidades de audio.

## Casos de uso

- Investigacion en decodificacion visual: reproducir y extender el protocolo NSD cross-subject evaluando los cuatro folds con los sujetos retenidos S1, S2, S5 y S7, comparando frente a la linea base de MindEye2.
- Estudios de neuroimagen comparativa: usar los checkpoints como referencia para analizar que regiones corticales aportan mas informacion al mapeo corteza-a-visual, dado que el modelo anade mapeos explicitos.
- Validacion de pipelines de preprocesado: comprobar la sensibilidad del decodificador a distintas versiones de preprocesado del NSD frente a la release de MindEye2.
- Benchmark academico de metodos de decodificacion: emplear estos checkpoints como baseline publicada con pasos de entrenamiento conocidos (22.500) y particiones definidas por sujeto.
- Desarrollo de metodos de reconstruccion condicionada por VAE: reutilizar el esquema de supervision en espacio latente de SDXL para probar variantes de cabezas o funciones de perdida.
- Docencia y formacion en neuroIA: material reproducible para explicar el flujo fMRI -> representacion -> espacio latente de imagen con un backbone de vision moderno (DINOv3 ViT-L/16).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 4,9 GB y contiene cuatro checkpoints `.pt`, por lo que cada checkpoint individual es del orden de algo mas de 1 GB en pesos, mas el coste de cargar el VAE de SDXL Base 1.0 y el backbone DINOv3 ViT-L/16.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del backbone ViT-L/16 y el VAE de SDXL, se requiere una GPU con memoria suficiente para cargar ambos componentes, aunque no se especifica el minimo.
- Cabe en GPU consumer: no disponible (no se indica).
- Opciones de despliegue: carga directa de checkpoints PyTorch (`.pt`) con el `config` incluido; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GuanjieChen/pub (NSD v5 cross-subject) | Decodificador fMRI->visual sobre DINOv3 ViT-L/16, 4 folds (S1, S2, S5, S7) | no disponible | no aplica | DINOv3 + CreativeML Open RAIL++-M | Hugging Face, 4 checkpoints `.pt` |
| MindEye2 | Decodificacion fMRI a imagen, preprocesado de referencia citado | no disponible | no aplica | no disponible en la informacion | Referencia academica (PMLR) |
| DINOv3 ViT-L/16 | Backbone de vision auto-supervisado | no disponible | no aplica | DINOv3 License | Meta AI |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Restricciones de licencia: los pesos derivados de DINOv3 se distribuyen bajo la DINOv3 License de Meta, y el uso del VAE de SDXL Base 1.0 anade los terminos CreativeML Open RAIL++-M, que incluyen restricciones de uso. Es obligatorio revisar ambas licencias antes de cualquier uso, incluido el academico.
- Acceso a datos: el uso del NSD requiere completar el acuerdo oficial de acceso a datos en naturalscenesdataset.org; los checkpoints no incluyen los datos originales.
- Ambito limitado: es un modelo de investigacion especifico para fMRI y NSD; no es apto para tareas de lenguaje, codigo ni proposito general.
- Evaluacion cross-subject: cada checkpoint retiene un sujeto concreto (S1, S2, S5, S7), por lo que el rendimiento fuera de esos sujetos o de otra cohorte no esta caracterizado en la informacion disponible.
- Riesgo de sobreajuste al protocolo: los resultados dependen del preprocesado de MindEye2 y del VAE de SDXL; cambios en el pipeline pueden degradar la reconstruccion.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero la reconstruccion visual puede generar contenido plausible no fiel a la senal fMRI; no se cuantifica en la informacion disponible.
- Caveat de produccion: no se recomienda su uso en entornos de produccion; esta orientado a reproduccion de experimentos y evaluacion academica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GuanjieChen/pub
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license
- Dataset de referencia del experimento (orangenju/Brain): https://huggingface.co/datasets/orangenju/Brain
- Descripcion de arquitectura y protocolo (rename.md): https://huggingface.co/datasets/orangenju/Brain/blob/main/rename.md
- Natural Scenes Dataset (paper): https://doi.org/10.1038/s41593-021-00962-x
- Acceso oficial a NSD: https://naturalscenesdataset.org/
- MindEye2 (PMLR): https://proceedings.mlr.press/v235/scotti24a.html
