# 2bidoubi/SPARK

## Resumen

SPARK (Sim-ready Part-level Articulated Reconstruction with VLM Knowledge) es un framework de reconstruccion 3D articulada a partir de una unica imagen, presentado como paper oral en CVPR 2026. Lo desarrolla un equipo academico encabezado por Yumeng He (con Ying Jiang, Jiayin Lu, Yin Yang y Chenfanfu Jiang como coautores), y el repositorio de Hugging Face lo publica el usuario 2bidoubi como bundle de checkpoints para inferencia.

El modelo resuelve un problema concreto en robotica y simulacion: a partir de una sola fotografia de un objeto articulado (por ejemplo, una puerta, un cajon o una silla), reconstruye una malla 3D descompuesta en partes con ejes de articulacion fisicamente plausibles, lista para importarse en un simulador. Para ello combina generacion 3D por partes con conocimiento extraido de un VLM, de ahi el acronimo del titulo.

El repositorio no es un unico modelo monolitico, sino un conjunto de checkpoints de aproximadamente 15,6 GB que incluye PartCrafter (generacion 3D por partes), los pesos base de TripoSG usados en el entrenamiento y RMBG-1.4 para eliminacion opcional de fondo. La libreria declarada es diffusers y el pipeline es image-to-3d. La informacion publicada no detalla el numero de parametros ni la longitud de contexto, por lo que esos datos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline image-to-3d basado en difusion, con checkpoints PartCrafter y TripoSG) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | codigo MIT; checkpoints de terceros con sus propios terminos (RMBG-1.4 solo uso no comercial sin acuerdo aparte) |
| Formato de pesos | safetensors, ONNX y diffusers |
| Tamano del repositorio | 15,6 GB |
| Pipeline | image-to-3d |
| Libreria | diffusers |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna con detalle. Por los componentes incluidos se deduce un pipeline de generacion 3D por difusion: PartCrafter aporta el checkpoint de generacion de partes 3D que se carga en inferencia, TripoSG proporciona los pesos del modelo base usados en la configuracion de entrenamiento, y RMBG-1.4 se emplea opcionalmente para eliminar el fondo de la imagen de entrada antes de la reconstruccion.

El elemento diferencial que anuncia el titulo es la incorporacion de conocimiento de un VLM (modelo de lenguaje y vision) para guiar la descomposicion en partes y la estimacion de articulaciones, de modo que el resultado sea "sim-ready", es decir, directamente utilizable en simulacion fisica. No se publican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO; esos detalles deben consultarse en el paper (arXiv:2512.01629).

## Capacidades

- Reconstruccion 3D articulada a partir de una unica imagen en color.
- Generacion de mallas descompuestas por partes (part-level), no solo una malla monolitica.
- Estimacion de articulaciones y ejes de movimiento para objetos articulados (puertas, cajones, bisagras, tapas).
- Integracion de conocimiento de un VLM para interpretar la semantica del objeto y guiar la segmentacion en partes.
- Eliminacion opcional de fondo de la imagen de entrada mediante RMBG-1.4.
- Salida orientada a simulacion robotica, con geometria preparada para motores fisicos.
- Idioma de trabajo documentado: ingles.
- No se documentan capacidades de tool calling, agentes, thinking mode, audio ni generacion de texto.

## Casos de uso

- Entrenamiento de robots manipuladores en simulacion: a partir de una foto de un objeto articulado real se genera una malla con partes moviles que puede importarse en un simulador fisico para entrenar politicas de agarre y apertura.
- Creacion de assets para gemelos digitales: digitalizar puertas, armarios o electrodomesticos de una instalacion mediante una sola fotografia y obtener modelos articulados utilizables en entornos simulados.
- Generacion de datasets sinteticos para vision por computador: producir variaciones de objetos articulados con sus partes etiquetadas para aumentar datos de entrenamiento en tareas de segmentacion y deteccion de partes.
- Prototipado rapido en diseno de producto: convertir un boceto o foto de un mecanismo en una malla 3D con articulaciones para validar rangos de movimiento antes de modelar en CAD.
- Robotica de servicio en entornos domesticos: reconstruir objetos del hogar (cajones, puertas de armario) para planificacion de manipulacion en simulacion previa al despliegue real.
- Investigacion en reconstruccion 3D: servir como baseline reproducible para experimentos de reconstruccion articulada part-level, dado que el codigo es MIT y los checkpoints estan publicados.
- Educacion y demostraciones de IA generativa 3D: generar modelos articulados a partir de imagenes para clases o demos interactivas en visores 3D.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper (arXiv:2512.01629) para la metodologia y los resultados; en el repositorio de Hugging Face no se incluyen tablas de metricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el bundle completo ocupa 15,6 GB en disco, por lo que se recomienda al menos 16-24 GB de VRAM para cargar los checkpoints en precision completa.
- GPU recomendadas: no especificadas por el autor; por el tamano del bundle, GPU de clase profesional (A100, H100, L40S) o consumer de gama alta (RTX 4090, RTX 3090) son opciones razonables.
- Cabe en GPU consumer: probablemente en RTX 4090 y RTX 3090 (24 GB), aunque no confirmado por el autor.
- Opciones de despliegue: el pipeline se ejecuta con la libreria diffusers y el codigo del repositorio GitHub (script `src/utils/download_weights.py` para descargar pesos). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SPARK | Reconstruccion 3D articulada image-to-3d | no disponible | no disponible | Codigo MIT; checkpoints de terceros con terminos propios | Hugging Face y GitHub |
| TripoSG | Generacion 3D image-to-3d | no disponible | no disponible | Ver su model card | Hugging Face |
| PartCrafter | Generacion 3D por partes | no disponible | no disponible | Ver su model card | Hugging Face |
| RMBG-1.4 | Eliminacion de fondo de imagen | no disponible | no disponible | No comercial sin acuerdo | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia del repositorio no figura en los metadatos de Hugging Face; el codigo es MIT pero los checkpoints de terceros (PartCrafter, TripoSG, RMBG-1.4) conservan sus propios terminos, lo que complica el uso comercial directo del bundle completo.
- RMBG-1.4 esta descrito por BRIA como de uso no comercial salvo acuerdo separado; si se usa la eliminacion de fondo, hay que revisar esa restriccion.
- La reconstruccion parte de una unica imagen, por lo que las partes no visibles se infieren y pueden contener errores geometricos o articulaciones incorrectas.
- Riesgo de alucinacion geometrica: el VLM puede interpretar de forma erronea la funcion de una parte del objeto y proponer un eje de articulacion inexistente.
- Solo se documenta soporte de ingles en la model card.
- No hay informacion sobre sesgos del dataset de entrenamiento ni sobre su composicion.
- El repositorio tiene 0 descargas y 3 likes, por lo que no hay validacion de la comunidad ni reportes de fallos.
- No se documentan requisitos exactos de VRAM ni latencias, lo que dificulta planificar despliegues en produccion.
- El modelo se publica como checkpoints de investigacion; no se anuncia soporte ni mantenimiento a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/2bidoubi/SPARK
- Paper (arXiv): https://arxiv.org/abs/2512.01629
- Codigo (GitHub): https://github.com/YumengHe/SPARK
- Web del proyecto: https://heyumeng.com/SPARK-web/
- Model card de PartCrafter (incluida en el repo): https://huggingface.co/2bidoubi/SPARK/blob/main/PartCrafter/README.md
- Model card de TripoSG (incluida en el repo): https://huggingface.co/2bidoubi/SPARK/blob/main/TripoSG/README.md
- Model card de RMBG-1.4: https://huggingface.co/briaai/RMBG-1.4
- Licencia del codigo: https://github.com/YumengHe/SPARK/blob/main/LICENSE
