# MedMLX/medsam2-ct-lesion-mlx

## Resumen

MedMLX/medsam2-ct-lesion-mlx es una conversion del checkpoint de segmentacion de lesiones en TC de MedSAM2, desarrollado originalmente por Jun Ma, Bo Wang y colaboradores (WangLab), a formato MLX para su ejecucion en Apple Silicon. El modelo recibe un volumen de TC junto con un prompt de caja (box) a nivel de corte y genera mascaras propagadas de la lesion a lo largo de los cortes adyacentes, funcionando como una herramienta de segmentacion interactiva con prompt.

La relevancia de este repositorio reside en que traslada el modelo base a inferencia local sobre hardware Apple mediante Metal y Python 3.13, con un tamano de repositorio de 0,2 GB. Se trata de un repackaging de pesos ya publicados (wanglab/MedSAM2) sin reentrenamiento, por lo que la innovacion tecnica proviene del modelo original y la aportacion de MedMLX es la portabilidad y la integracion en una CLI y un servidor MCP.

Es un modelo orientado a investigacion y educacion, no validado para uso clinico. Su interes actual radica en la posibilidad de ejecutar segmentacion de lesiones en TC en equipos Mac sin infraestructura de GPU dedicada, lo que acerca la experimentacion con modelos de imagen medica a desarrolladores e investigadores individuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en SAM2 (segmentacion promptable); arquitectura concreta no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa volumenes 3D de TC por cortes) |
| Tipos de cuantizacion | No disponible (pesos en MLX safetensors; el repo ocupa 0,2 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-SA-4.0 (con aviso adicional del autor original de limitacion a investigacion y educacion) |
| Formato de pesos | Safetensors (formato MLX) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo MedSAM2 publicado por WangLab, descrito en el articulo arXiv:2504.03600 bajo el titulo "MedSAM2: Segment Anything in 3D Medical Images and Videos". Se trata de una adaptacion del modelo SAM2 al dominio de imagen medica 3D, orientada a la segmentacion con prompt (en este caso, cajas a nivel de corte) y a la propagacion de mascaras entre cortes consecutivos de un volumen de TC.

El repositorio de MedMLX no aporta detalles tecnicos adicionales sobre datos de entrenamiento, numero de tokens, composicion del dataset, procesos de RLHF/DPO ni innovaciones especificas de atencion. Lo unico documentado es que los pesos corresponden al checkpoint original de lesiones en TC, convertidos a MLX safetensors sin reentrenamiento. El ejemplo de la model card muestra una propagacion de 5 mm en cada direccion a partir de un corte inicial con caja de prompt.

## Capacidades

- Segmentacion de lesiones en volumenes de TC con prompt de caja (box) a nivel de corte.
- Propagacion de la mascara inicial entre cortes consecutivos, hacia uno o ambos lados del corte semilla.
- Procesamiento de volumenes en formato NIfTI (`.nii.gz`) con seleccion de indice de corte y rango de propagacion.
- Salida de mascaras por corte sobre las que se puede construir la segmentacion 3D completa de la lesion.
- Ejecucion local en Apple Silicon mediante MLX y Metal.
- Integracion con CLI (`medmlx run medsam2`) y servidor MCP para flujos automatizados.
- Uso como libreria Python (`medsam2_mlx.run`) con parametros de entrada, salida, prompt y rango de propagacion.
- No dispone de capacidades de generacion de texto, razonamiento, codigo ni tool calling; no es un modelo multimodal de lenguaje.

## Casos de uso

- Investigacion en segmentacion medica: permite experimentar con MedSAM2 en un Mac sin GPU dedicada, cargando un volumen de TC y una caja inicial para obtener mascaras propagadas y compararlas con anotaciones de referencia.
- Prototipado de pipelines de anotacion asistida: un radiologo o investigador marca una lesion en un corte y el modelo propaga la mascara a los cortes cercanos, reduciendo el trabajo manual de etiquetado en datasets de investigacion.
- Docencia y formacion en imagen medica: sirve para demostrar en clase como un modelo promptable segmenta una lesion y la sigue en el eje z, sin requerir infraestructura de servidor.
- Integracion en flujos MCP para asistentes de investigacion: al exponerse via servidor MCP, un agente puede invocar la segmentacion sobre un archivo NIfTI y devolver rutas de salida con las mascaras generadas.
- Evaluacion comparativa de checkpoints MedSAM2: el repositorio principal de MedMLX incluye cinco checkpoints (TC, lesion hepatica en resonancia, corazon en ecografia y los generales 2411/latest), lo que permite probar el mismo pipeline con distintos organos y modalidades.
- Reproducibilidad de articulos: al fijar una revision concreta (`--revision 2ff9749e...`) y documentarse los pesos originales, se facilita repetir experimentos publicados con MedSAM2 en un entorno local.
- Desarrollo de demos sobre Apple Silicon: util para construir prototipos de aplicacion de escritorio o notebooks que segmenten lesiones en TC y muestren el resultado sin salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (Dice, IoU u otras) para este repositorio ni comparativas con modelos similares.

## Requisitos de hardware

- Entorno objetivo: Apple Silicon con Metal y Python 3.13 (requisito documentado en la model card).
- VRAM unificada estimada: no disponible de forma explicita; el repositorio de pesos ocupa 0,2 GB, por lo que la huella de memoria del modelo es reducida en comparacion con modelos de lenguaje grandes, pero no se documenta la memoria total necesaria para procesar volumenes 3D completos.
- GPU recomendadas: chips Apple Silicon (serie M). No se especifican modelos concretos ni generacion minima.
- Compatibilidad con GPU de consumo (NVIDIA u otras): no aplica a este repositorio, que esta empaquetado para MLX; no se documenta soporte fuera de Apple Metal.
- Opciones de despliegue: inferencia con MLX via libreria `medsam2-mlx`, CLI `medmlx run medsam2` y servidor MCP de MedMLX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas para modelos de lenguaje y no aplican a este modelo de segmentacion).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedMLX/medsam2-ct-lesion-mlx | Segmentacion promptable en TC (MLX) | No disponible | Volumenes 3D de TC con prompt de caja | CC-BY-SA-4.0 (con aviso de investigacion y educacion del autor original) | Hugging Face, MLX/Apple Silicon |
| wanglab/MedSAM2 | Segmentacion promptable en imagen medica (original) | No disponible | Volumenes 3D y video | CC-BY-SA-4.0 y aviso de investigacion y educacion | Hugging Face, PyTorch |
| MedMLX/medsam2-mlx (checkpoints generales) | Mismo modelo, conjunto completo de cinco checkpoints | No disponible | TC, resonancia y ecografia | CC-BY-SA-4.0 | Hugging Face, MLX/Apple Silicon |
| SAM2 (original) | Segmentacion promptable en imagenes y video naturales | No disponible | Imagenes y video | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo (Dice, IoU) en la informacion proporcionada, por lo que la comparativa se limita a ambito de aplicacion, licencia y formato de despliegue.

## Limitaciones y advertencias

- El propio autor indica que el modelo es para investigacion y educacion y no esta validado para uso clinico.
- La licencia CC-BY-SA-4.0 permite uso comercial, pero la model card del modelo original anade una clausula de solo investigacion y educacion; la fuente no aclara como se relacionan ambas declaraciones, por lo que el uso comercial presenta ambiguedad legal.
- Al compartir derivados hay que acreditar a los autores de MedSAM2, enlazar la fuente y la licencia, identificar cambios y preservar las condiciones share-alike.
- El repositorio es un repackaging de pesos sin reentrenamiento: cualquier limitacion del modelo original (sesgos del dataset de entrenamiento, dominios de imagen cubiertos, calidad de mascaras) se traslada intacta.
- No se documentan metricas de calidad ni estudios de validacion en este repositorio.
- El modelo esta limitado a Apple Silicon con Metal y Python 3.13; no se documenta soporte para CUDA ni para otros aceleradores.
- Riesgo de alucinacion de mascaras fuera del rango esperado: la propagacion se controla con `slice_range`, pero la model card no documenta comportamiento ante cajas ambiguas o lesiones de bajo contraste.
- Uso principal en ingles (idioma declarado `en`); no se documenta capacidades multilingues ni relevancia del idioma, al ser un modelo de imagen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MedMLX/medsam2-ct-lesion-mlx
- Revision fijada de pesos: https://huggingface.co/MedMLX/medsam2-ct-lesion-mlx/tree/2ff9749e8b79f41e0ed913b38b1b9e6e6534413d
- Modelo base original: https://huggingface.co/wanglab/MedSAM2
- Pesos originales (revision fijada): https://huggingface.co/wanglab/MedSAM2/tree/e4a6f35edd7e091619cbc0750f462f1574e23955
- Repositorio original MedSAM2: https://github.com/bowang-lab/MedSAM2
- Articulo original (arXiv): https://arxiv.org/abs/2504.03600
- Repositorio MedMLX medsam2-mlx: https://github.com/MedMLX/medsam2-mlx
- Documentacion de ejecucion: https://github.com/MedMLX/medsam2-mlx/blob/main/README.md#run
- CLI y servidor MCP de MedMLX: https://github.com/MedMLX/medmlx
- Pagina del modelo MedMLX: https://medmlx.org/models/medsam2-mlx/
- Guia de inicio MedMLX: https://medmlx.org/get-started/
- Conjunto completo de checkpoints MLX: https://huggingface.co/MedMLX/medsam2-mlx
- Articulo MedMLX (medRxiv): https://doi.org/10.64898/2026.10.28.26366762
- Texto de la licencia CC-BY-SA-4.0: https://creativecommons.org/licenses/by-sa/4.0/
