# MedMLX/nnunet-autopet-mlx

## Resumen

nnunet-autopet-mlx es un paquete de pesos del checkpoint autoPET II de nnU-Net, adaptado para ejecutarse de forma nativa en Apple Silicon mediante MLX. El modelo original es obra de Fabian Isensee y Klaus H. Maier-Hein (MIC-DKFZ), publicado con el articulo "Look Ma, no code: fine tuning nnU-Net for the AutoPET II challenge by only adjusting its JSON plans" (arXiv:2309.13747). Este repositorio, mantenido por MedMLX, no entrena ni modifica el modelo: solo reempaqueta los pesos liberados en Zenodo (registro 8362371) para su uso con la libreria MLX en hardware de Apple.

La tarea del modelo es la segmentacion de lesiones tumorales a partir de volúmenes emparejados de CT y PET FDG (SUV). Es un modelo de segmentacion de imagenes medicas 3D, no un modelo de lenguaje, por lo que su pipeline es image-segmentation y su unica entrada son ficheros NIfTI con dos canales (tomografia computarizada y tomografia por emision de positrones normalizada). El modelo hereda la arquitectura nnU-Net, un diseno de U-Net 3D con configuracion automatica de preprocesado, aumento de datos y entrenamiento.

Es relevante para investigadores que trabajan en oncologia de imagen y quieren ejecutar segmentacion de lesiones en un Mac con Apple Silicon sin depender de CUDA ni de infraestructura en la nube. La adaptacion a MLX permite inferencia local con aceleracion Metal, lo que facilita prototipado y analisis sobre datos sensibles sin salir del dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net (U-Net 3D con configuracion automatica de pipeline) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentacion, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en el formato nativo de nnU-Net/MLX; no se documentan variantes cuantizadas) |
| Idiomas soportados | en (etiquetas y documentacion) |
| Licencia | cc-by-4.0 |
| Formato de pesos | pesos nnU-Net reempaquetados para MLX (repo de 2.0 GB); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es nnU-Net, un framework de segmentacion medica que configura automaticamente la arquitectura, el preprocesado, las estrategias de aumento de datos y el esquema de entrenamiento a partir de las propiedades del dataset. En el caso de autoPET II, el articulo original describe que el ajuste se realizo unicamente modificando los ficheros JSON de planes de nnU-Net, sin escribir codigo nuevo. La red es una U-Net 3D que recibe dos canales (CT y PET FDG en unidades SUV) y produce una mascara de segmentacion de lesiones tumorales.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables a un modelo de segmentacion). Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio diseno de nnU-Net. La aportacion de este repositorio es la conversion de los pesos a MLX para ejecucion nativa en Apple Silicon con Metal, manteniendo el checkpoint original intacto.

## Capacidades

- Segmentacion de lesiones tumorales en imagenes medicas 3D a partir de CT y PET FDG emparejados.
- Entrada en formato NIfTI con dos canales nombrados (ct y pet/suv).
- Salida de mascara de segmentacion en el directorio indicado.
- Ejecucion nativa en Apple Silicon mediante MLX y Metal.
- Integracion con la CLI de MedMLX y con un servidor MCP para flujos automatizados.
- Uso programatico mediante la funcion run del paquete nnunet-mlx.
- No soporta generacion de texto, razonamiento, codigo, vision general, tool calling de LLM ni capacidades multilingues: es exclusivamente un modelo de segmentacion.

## Casos de uso

- Investigacion en oncologia de imagen: segmentar lesiones tumorales en estudios PET/CT de cohortes de investigacion para cuantificar carga tumoral y comparar con anotaciones manuales, ejecutando todo en local en un Mac con Apple Silicon.
- Prototipado de pipelines de imagen medica: usar la CLI de MedMLX o la funcion run para integrar la segmentacion en scripts de analisis sin depender de CUDA ni de servicios en la nube.
- Analisis de datos sensibles sin salida del dispositivo: al ejecutarse en local, permite procesar volumenes medicos que no pueden subirse a servicios externos por requisitos de confidencialidad.
- Validacion de preprocesado: comprobar la alineacion de volumenes CT y PET SUV antes de alimentar modelos posteriores, usando la mascara resultante como referencia de calidad.
- Docencia y formacion: demostrar el funcionamiento de nnU-Net y de la segmentacion PET/CT en entornos con hardware de Apple, sin necesidad de GPUs NVIDIA.
- Automatizacion via MCP: conectar el modelo a un servidor MCP para orquestar tareas de segmentacion dentro de flujos de agentes o asistentes de analisis de imagen.
- Reproducibilidad de experimentos: fijar la revision de pesos (por ejemplo, 459d23802ae289be0f6539d40ca70c7facb1a9de) para garantizar resultados reproducibles en estudios comparativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de Dice, sensibilidad ni comparaciones cuantitativas con otros modelos. El articulo original (arXiv:2309.13747) contiene los resultados del checkpoint autoPET II, pero no se reproducen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio de pesos ocupa 2.0 GB, por lo que se requiere memoria unificada suficiente para cargar los pesos y procesar volumenes 3D.
- GPU recomendadas: hardware Apple Silicon con soporte Metal (familia M1, M2, M3, M4 y posteriores). No se documentan requisitos para GPUs NVIDIA.
- Cabe en consumer GPU: el modelo esta disenado para Apple Silicon, no para GPUs de consumo NVIDIA; en Macs con memoria unificada de 16 GB o superior es previsible que funcione, aunque no se especifica un minimo oficial.
- Opciones de despliegue: CLI de MedMLX (medmlx run), paquete standalone nnunet-mlx (version >= 0.11.0), servidor MCP de MedMLX y uso programatico en Python 3.13. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| nnunet-autopet-mlx (este) | nnU-Net adaptado a MLX | CT + PET SUV | CC-BY-4.0 | Hugging Face, pesos MLX |
| autoPET II nnU-Net original (MIC-DKFZ) | nnU-Net original | CT + PET SUV | Segun repositorio original | GitHub MIC-DKFZ/nnUNet, pesos en Zenodo 8362371 |
| Otros checkpoints nnU-Net de MedMLX | nnU-Net adaptado a MLX | Segun tarea (CT, MRI, etc.) | CC-BY-4.0 | Hugging Face, organizacion MedMLX |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada. La diferencia principal entre este repositorio y el original es el backend de ejecucion (MLX/Apple Silicon frente a PyTorch/CUDA), no el modelo en si.

## Limitaciones y advertencias

- No validado para uso clinico: la model card indica explicitamente que es para investigacion y educacion.
- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo entrenado con un dataset concreto (autoPET II), su rendimiento puede degradarse en poblaciones, equipos o protocolos de adquisicion distintos.
- Riesgo de alucinacion: en segmentacion se traduce en falsos positivos o negativos y en mascaras imprecisas; requiere revision por expertos.
- Limitaciones de contexto o idioma: no aplica contexto de lenguaje; el modelo solo procesa imagenes CT y PET emparejadas y alineadas, y no admite otras modalidades.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion, pero la model card restringe el uso a investigacion y educacion y advierte de que no esta validado clinicamente; conviene revisar el fichero NOTICE.
- Dependencia de hardware: requiere Apple Silicon y MLX; no funciona en GPUs NVIDIA ni en entornos sin Metal.
- Requiere Python 3.13 y versiones concretas de paquetes (nnunet-mlx >= 0.11.0); la compatibilidad con otras versiones no esta garantizada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/nnunet-autopet-mlx
- Repositorio original nnU-Net: https://github.com/MIC-DKFZ/nnUNet
- Articulo original: https://arxiv.org/abs/2309.13747
- Pesos originales en Zenodo: https://zenodo.org/records/8362371
- GitHub de MedMLX (nnunet-mlx): https://github.com/MedMLX/nnunet-mlx
- Documentacion de ejecucion: https://github.com/MedMLX/nnunet-mlx/blob/main/README.md#run
- CLI de MedMLX: https://github.com/MedMLX/medmlx
- Articulo de MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Sitio web de MedMLX: https://medmlx.org/models/nnunet-mlx/
- Ficheros del repositorio: https://huggingface.co/MedMLX/nnunet-autopet-mlx/tree/main
- Licencia: https://huggingface.co/MedMLX/nnunet-autopet-mlx/blob/main/LICENSE
- Avisos legales: https://huggingface.co/MedMLX/nnunet-autopet-mlx/blob/main/NOTICE
