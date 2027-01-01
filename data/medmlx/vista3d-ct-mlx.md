# MedMLX/vista3d-ct-mlx

## Resumen

VISTA-3D es un modelo fundacional de segmentación de imagen médica en 3D, originalmente desarrollado por Yufan He y coautores en NVIDIA, adaptado por MedMLX para ejecutarse en Apple Silicon mediante el framework MLX. El modelo resuelve la segmentación automática de volumen completo sobre tomografías computarizadas (TC/CT) representadas en formato NIfTI, cubriendo un amplio catálogo de estructuras anatómicas.

Esta ficha corresponde a la reedición de MedMLX, que empaqueta los pesos oficiales de NVIDIA (repositorio `nvidia/NV-Segment-CT`) en un formato nativo de MLX con soporte para Metal, sin modificar el entrenamiento del modelo original. Su relevancia actual radica en que permite ejecutar inferencia de segmentación 3D de imágenes médicas directamente en ordenadores con chip Apple Silicon, sin GPU dedicada de datacenter, algo que no era posible con el formato original orientado a CUDA.

El modelo se publica como paquete de librería `medmlx` y `mlx-segment-ct` (v0.6.1 o superior), con tamaño de repositorio de 0,9 GB, pipeline `image-segmentation` y documentación de uso en Python, CLI y servidor MCP. No se dispone de datos publicados en la model card sobre número de parámetros, longitud de contexto ni cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de segmentacion 3D; arquitectura base descrita en el paper original VISTA-3D) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica como modelo de lenguaje; opera sobre volumenes de TC 3D) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en formato nativo MLX) |
| Idiomas soportados | en |
| Licencia | nvidia-open-model (NVIDIA Open Model License); uso para investigacion y educacion, no validado para uso clinico |
| Formato de pesos | MLX (nativo para Apple Silicon); pesos originales de NVIDIA disponibles en el repositorio base |

## Arquitectura y entrenamiento

No se han publicado en la informacion disponible detalles tecnicos de la arquitectura de inferencia de esta reedicion: la model card no especifica tipo de red, numero de parametros ni composicion del entrenamiento. Se remite a la publicacion original, VISTA3D (He et al., 2025, CVPR), descrita como un modelo fundacional unificado de segmentacion para imagen medica 3D, que contempla segmentacion automatica de multiples organos y clases mediante un esquema de prompts. La version de MedMLX es una adaptacion de inferencia: no reentrena ni modifica el modelo, unicamente reempaqueta los pesos liberados por NVIDIA para su ejecucion en MLX sobre Apple Silicon con Metal.

El pipeline del paquete permite tres modos de uso: segmentacion de todas las clases sin prompts, seleccion de clases mediante el parametro `classes="liver, spleen"`, y ejecucion via CLI (`medmlx run mlx-segment-ct`) o via API Python (`mlx_segment_ct.run`). No se documentan tecnicas adicionales como RLHF/DPO, decodificacion especulativa ni optimizaciones de atencion, por tratarse de un modelo de segmentacion de imagen y no de un modelo de lenguaje.

## Capacidades

- Segmentacion automatica de volumen completo sobre TC 3D en formato NIfTI, con salida de mascara anatomica.
- Segmentacion selectiva de clases anatomicas especificas mediante el parametro `classes` (por ejemplo, higado o bazo).
- Deteccion automatica de todas las clases disponibles cuando no se proporcionan prompts.
- Ejecucion nativa en Apple Silicon mediante MLX y Metal, sin dependencia de CUDA.
- Interfaz Python (`mlx_segment_ct.run`), CLI (`medmlx run`) y servidor MCP integrado en el ecosistema MedMLX.
- Descarga automatica de pesos desde Hugging Face en la primera ejecucion, con revision fijada.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision general ni tool calling, al tratarse de un modelo especifico de segmentacion medica.

## Casos de uso

- Investigacion en imagenes medicas: segmentar automaticamente volumenes TC completos para estudios demograficos o radiomicos, aprovechando el catalogo de clases del modelo sin necesidad de anotacion manual.
- Docencia en radiologia: generar mascaras anatomicas visuales de organos sobre TC para material didactico y demostraciones en clase, en un entorno local con chip Apple Silicon.
- Prototipado de pipelines de cuantificacion anatomica: obtener volumetrias preliminares de organos como higado o bazo mediante `classes="liver, spleen"` para validar metricas antes de pasar a una plataforma clinica.
- Desarrollo de herramientas punto de atencion (point-of-care): integrar la segmentacion en aplicaciones escritas en Python que corran en un MacBook con chip M, sin conexion a servidores GPU.
- Validacion de modelos y publicaciones reproducibles: utilizar la version MLX con revision fijada (`eb01771f...`) para reproducir resultados de investigacion sobre Apple Silicon y comparar con la ejecucion CUDA original.
- Agentes MCP de investigacion: conectar el servidor MCP de MedMLX a un asistente para que ejecute segmentaciones bajo demanda en flujos automatizados de analisis de imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Ordenador con chip Apple Silicon (M-series) y soporte Metal; Python 3.13 para el paquete `mlx-segment-ct>=0.6.1`.
- Tamano de pesos y repositorio de 0,9 GB, por lo que la huella de memoria de almacenamiento es baja; no se especifica VRAM/unified memory de inferencia.
- No requiere GPU NVIDIA ni CUDA; la ejecucion es via MLX nativo sobre Metal.
- No se dispone de datos de latencia ni throughput.
- Opciones de despliegue documentadas: CLI de MedMLX, servidor MCP, paquete Python `mlx-segment-ct`, y descarga de pesos con `huggingface-hub`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de segmentacion 3D).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedMLX/vista3d-ct-mlx | no disponible | no disponible | no disponible | NVIDIA Open Model License | Hugging Face (MLX, Apple Silicon) |
| nvidia/NV-Segment-CT (original) | no disponible | no disponible | no disponible | NVIDIA Open Model License | Hugging Face (entorno CUDA) |
| Otros modelos de segmentacion medica 3D | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa disponible con datos de la informacion proporcionada es frente al modelo original de NVIDIA, del cual esta reedicion reutiliza los pesos, cambiando el entorno de ejecucion a MLX/Apple Silicon.

## Limitaciones y advertencias

- Uso autorizado para investigacion y educacion unicamente; no validado para uso clinico, por lo que no debe emplearse en decisiones diagnosticas sin validacion adicional.
- Licencia NVIDIA Open Model License: revisar terminos antes de uso comercial o redistribucion de pesos y derivados.
- Solo soporta idioma ingles en las etiquetas/metadatos documentados.
- No existen datos publicados de numero de parametros, cuantizaciones ni limites de tamano de volumen admitido en esta model card.
- Riesgo de errores de segmentacion en casos atipicos o patologicos no cubiertos por el entrenamiento original; verificar visualmente antes de usar en cualquier flujo.
- El modelo depende del ecosistema MLX y Python 3.13; no es portable a entornos CUDA sin usar los pesos originales de NVIDIA.
- El pipeline `inference: false` en la metadata indica que el motor de inferencia del Hub no ejecuta este modelo automaticamente; requiere el paquete `mlx-segment-ct`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MedMLX/vista3d-ct-mlx
- Licencia: https://huggingface.co/MedMLX/vista3d-ct-mlx/blob/main/LICENSE
- Notices: https://huggingface.co/MedMLX/vista3d-ct-mlx/blob/main/NOTICE
- Repositorio GitHub de MedMLX: https://github.com/MedMLX/mlx-segment-ct
- Paquete MedMLX: https://github.com/MedMLX/medmlx
- Pagina del modelo MedMLX: https://medmlx.org/models/mlx-segment-ct/
- Guia de inicio MedMLX: https://medmlx.org/get-started/
- Paper original VISTA-3D: https://arxiv.org/abs/2406.05285
- Repositorio original NVIDIA: https://github.com/NVIDIA-Medtech/NV-Segment-CTMR
- Pesos originales: https://huggingface.co/nvidia/NV-Segment-CT/tree/afb51518689f71e6abb367ee6301b2cd0225c66a
- Documentacion de uso: https://github.com/MedMLX/mlx-segment-ct/blob/main/README.md#run
- Paper MedMLX: https://doi.org/10.64898/2026.10.28.26366762
