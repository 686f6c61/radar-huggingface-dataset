# apple/FLiTo

## Resumen

FLiTo (Fast High-Fidelity 3D Generation via Image Supervision) es un modelo de generacion 3D a partir de una unica imagen desarrollado por Apple Machine Learning Research, presentado en ICLR 2027. Genera en un solo paso los tokens latentes del tokenizador de LiTo (Surface Light Field Tokenization), que posteriormente se decodifican en gaussianas 3D con apariencia dependiente de la vista y en mallas.

Su relevancia radica en la velocidad: 0,2 s en una GPU B200 y 3,2 s en un MacBook con M5 Max para pasar de imagen de entrada a gaussianas 3D, frente a los 5,1 s (B200) y 188 s (M5 Max) del profesor de flow-matching LiTo con 25 pasos Heun y CFG 3.0. La destilacion se apoya en perdidas disenadas especificamente para retener la calidad de LiTo durante la destilacion a uno y cuatro pasos.

El repositorio de Hugging Face (39,6 GB) agrupa los checkpoints del generador, los profesores de destilacion y el tokenizador, con implementacion en la libreria `ml-flito` y soporte para Apple Silicon via MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generador destilado sobre tokenizador LiTo (Surface Light Field Tokenization); decodificacion a gaussianas 3D y mallas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo imagen-a-3D) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo multimodal imagen-a-3D, sin capacidades de texto) |
| Licencia | apple-amlr (Apple Machine Learning Research Model License) |
| Formato de pesos | checkpoints `.ckpt` (PyTorch); 9 ficheros en el repo, de 0,33 GB a 8,6 GB |

## Arquitectura y entrenamiento

FLiTo es un generador de difusion destilado que produce los tokens latentes del tokenizador de LiTo en uno o cuatro pasos de inferencia. El tokenizador decodifica esos latentes en gaussianas 3D con apariencia dependiente de la vista y en mallas (SDF y PBR). El codificador de imagen del generador es DINOv2 (descargado en tiempo de ejecucion via torch.hub, no incluido en el repo). La entrada son imagenes de 518 x 518.

El entrenamiento parte de profesores LiTo: un profesor de flow-matching (`flito_teacher_fm.ckpt`, 25 pasos Heun, CFG 3.0) y un profesor MeanFlow (`flito_teacher_meanflow.ckpt`), del que arrancan las recetas de 1 paso y de inicializacion MF. Las recetas de 4 pasos usan inicializacion DMD (con una etapa 1 intermedia, `flito_4step_dmdinit_stage1.ckpt`) o MF. Los datos de entrenamiento provienen de los datasets allenai/objaverse y allenai/objaverse-xl. La innovacion principal son las perdidas de destilacion que preservan la calidad del tokenizador LiTo al reducir el numero de pasos.

## Capacidades

- Generacion de gaussianas 3D (3D Gaussian Splatting) a partir de una unica imagen RGB de 518 x 518.
- Generacion de mallas SDF y mallas PBR (esta ultima marcada como trabajo en curso, requiere `--enable_pbr_mesh` y el checkpoint `lito_ovoxel_head.ckpt`).
- Apariencia dependiente de la vista en las gaussianas generadas.
- Inferencia en un solo paso (0,2 s en B200) o en cuatro pasos (0,3-0,4 s en B200) con los checkpoints destilados.
- Ejecucion en Apple Silicon mediante MLX (3,2 s en M5 Max con el modelo de 1 paso).
- Servidor de demo con FastAPI (`demos/flito/fastapi_flito_demo.py`).
- No dispone de capacidades de texto, tool calling, agentes ni multilingues: es un modelo puramente imagen-a-3D.

## Casos de uso

- Prototipado rapido de assets 3D para videojuegos y realidad aumentada: con 0,2 s por imagen en B200 o 3,2 s en un M5 Max, se pueden generar gaussianas 3D a partir de fotos de producto o conceptos para iterar disenos sin modelado manual.
- Reconstruccion de objetos para comercio electronico: a partir de una foto de catalogo se obtiene una representacion 3D con apariencia dependiente de la vista, util para visores 3D interactivos en tiendas online.
- Generacion de mallas PBR para pipelines de render: el checkpoint `lito_ovoxel_head.ckpt` (trabajo en curso) permite obtener mallas con materiales PBR a partir de la misma imagen, integrables en motores como Unreal o Blender.
- Escaneo 3D en dispositivos Apple: al ejecutarse con MLX en un MacBook con M5 Max, permite generar modelos 3D localmente sin subir imagenes a la nube, relevante para flujos con datos sensibles.
- Aumento de datos para entrenamiento de modelos 3D: la velocidad de generacion permite producir grandes lotes de gaussianas 3D sinteticas a partir de imagenes de Objaverse para aumentar datasets de vision 3D.
- Demos interactivas en navegador: el servidor FastAPI incluido expone el modelo como servicio HTTP, adecuado para prototipos de aplicaciones web de imagen-a-3D con latencias subsegundo en GPU.
- Investigacion en destilacion de modelos generativos: los checkpoints intermedios (`flito_4step_dmdinit_stage1.ckpt`, profesores MeanFlow y flow-matching) permiten reproducir y extender las recetas de destilacion publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos proporcionados son los tiempos de inferencia por checkpoint:

| Checkpoint | Tamano | B200 | H100 | M5 Max |
|---|---|---|---|---|
| `flito_1step.ckpt` (1 paso) | 4,1 GB | 0,2 s | 0,2 s | 3,2 s |
| `flito_4step_dmdinit.ckpt` (4 pasos, DMD) | 3,6 GB | 0,3 s | 0,4 s | 8,5 s |
| `flito_4step_mfinit.ckpt` (4 pasos, MF) | 4,1 GB | 0,4 s | 0,5 s | 9 s |
| `flito_teacher_fm.ckpt` (profesor, 25 pasos Heun, CFG 3.0) | 3,6 GB | 5,1 s | 6,5 s | 188 s |

Tiempos medidos de imagen de entrada a gaussianas 3D (generacion de tokens latentes mas decodificacion), promediados sobre 50 objetos de Objaverse, excluyendo eliminacion de fondo y guardado del resultado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los checkpoints del generador ocupan entre 3,6 GB y 4,1 GB en disco, por lo que se espera que quepan en GPUs consumer de 8-12 GB junto con el codificador DINOv2, aunque no se confirma en la informacion.
- GPU recomendadas: B200 (0,2 s con 1 paso) y H100 (0,2 s con 1 paso) para maxima velocidad; el profesor de flow-matching tarda 5,1 s en B200 y 6,5 s en H100.
- Apple Silicon: soporte MLX con 3,2 s en un MacBook con M5 Max (modelo de 1 paso).
- Opciones de despliegue: demo FastAPI incluida (`fastapi_flito_demo.py`), libreria `ml-flito`, gestion de entorno con `pixi`; descarga de checkpoints con `hf download`.
- Latencia y throughput: latencias por imagen indicadas en la tabla de benchmarks; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos | Tiempo (B200) | Licencia | Notas |
|---|---|---|---|---|---|
| FLiTo 1-step | Imagen-a-3D (gaussianas + mallas) | 1 | 0,2 s | apple-amlr | Destilado de LiTo |
| FLiTo 4-step | Imagen-a-3D (gaussianas + mallas) | 4 | 0,3-0,4 s | apple-amlr | Inicializacion DMD o MF |
| LiTo flow-matching (profesor) | Imagen-a-3D | 25 Heun + CFG 3.0 | 5,1 s | apple-amlr (ml-lito) | Calidad de referencia, ~25x mas lento |
| LiTo MeanFlow (profesor) | Imagen-a-3D | no disponible | no disponible | apple-amlr | Punto de partida de las recetas de 1 paso y MF |

No se dispone de datos de otros modelos imagen-a-3D externos (como TripoSR, InstantMesh o TRELLIS) en la informacion proporcionada, por lo que no se incluye comparacion numerica con ellos.

## Limitaciones y advertencias

- Licencia `apple-amlr`: es necesario revisar los terminos de la Apple Machine Learning Research Model License antes de cualquier uso comercial.
- El eliminador de fondo por defecto de la demo, BRIA RMBG-2.0, tiene licencia solo para uso no comercial; para produccion comercial hay que sustituirlo.
- La generacion de mallas PBR esta marcada como trabajo en curso (`lito_ovoxel_head.ckpt`) y puede no ser estable.
- El modelo solo acepta imagenes de 518 x 518; no se documenta soporte para otras resoluciones.
- Depende en tiempo de ejecucion de DINOv2 (descargado via torch.hub) y de BRIA RMBG-2.0, con sus propias licencias y requisitos de red.
- No se han publicado benchmarks de calidad (PSNR, LPIPS, Chamfer) en la informacion disponible, por lo que la fidelidad frente a otros metodos no se puede verificar con datos.
- Es un modelo especializado en imagen-a-3D: no ofrece generacion de texto, razonamiento, codigo ni capacidades multilingues.
- El repo no incluye los pesos de la perdida LPIPS del tokenizador ni el codificador de imagen; hay que obtenerlos por separado.
- Riesgo de alucinacion geometrica: como todo modelo generativo de 3D a partir de una sola vista, las partes ocultas del objeto se infieren y pueden no corresponder con la realidad.

## Enlaces

- Hugging Face: https://huggingface.co/apple/FLiTo
- Paper (arXiv): https://arxiv.org/abs/2612.29504
- Project page: https://apple-aiml-research.github.io/ml-flito/
- Codigo (GitHub): https://github.com/apple-aiml-research/ml-flito
- Repositorio LiTo: https://github.com/apple/ml-lito
- ACKNOWLEDGEMENTS: https://github.com/apple-aiml-research/ml-flito/blob/main/ACKNOWLEDGEMENTS
- Dataset Objaverse: https://huggingface.co/datasets/allenai/objaverse
- Dataset Objaverse-XL: https://huggingface.co/datasets/allenai/objaverse-xl
