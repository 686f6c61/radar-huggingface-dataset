# MedMLX/lesiondiffusion-mlx

## Resumen

LesionDiffusion es un modelo de difusion para sintesis de lesiones en imagenes de tomografia computarizada (CT). El trabajo original pertenece a Wenhui Lei y coautores (publicado en MICCAI 2025, arXiv:2503.00741) y este repositorio, MedMLX/lesiondiffusion-mlx, es un reempaquetado de los pesos publicados por los autores para ejecutarse de forma nativa en Apple Silicon mediante el framework MLX. No es un modelo de lenguaje: es un modelo de image-to-image que recibe un CT y una mascara binaria de organo alineada, y genera un CT sintetico junto con una mascara de lesion.

El modelo integra los componentes liberados LMNet, LINet y VQ, y los pesos completos suman 416.464.259 parametros en un repositorio de 1,7 GB en formato safetensors. La relevancia practica radica en que permite generar lesiones sinteticas en higado, rinon, pulmon y vejiga de forma controlada por texto y localizacion, lo que resulta util para aumento de datos en investigacion de imagen medica, sin necesidad de GPU dedicada al ejecutarse en hardware Apple con Metal.

La licencia de los pesos es MIT, segun los autores originales, y el modelo esta orientado a investigacion y educacion, no validado para uso clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion con componentes LMNet, LINet y VQ (según model card) |
| Parametros totales | 416.464.259 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

La model card indica que LesionDiffusion emplea un esquema de difusion con los componentes LMNet, LINet y VQ liberados por los autores originales. El modelo opera como image-to-image: toma un CT y una mascara binaria de organo alineada en rejilla RAS de 1 mm y produce un CT sintetico con la lesion insertada, ademas de la mascara de lesion correspondiente. La generacion esta controlada por texto, con parametros como el organo (higado, rinon, pulmon, vejiga), el tipo de lesion, el tamano del bounding box en milimetros, la localizacion (por ejemplo, inside_parenchyma) y el numero de pasos de difusion (por defecto se muestra 200 en el ejemplo).

No se dispone en la informacion proporcionada de datos sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un modelo de imagen). Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o attention linear. La implementacion MLX esta pensada para ejecucion nativa en Apple Silicon con Metal y Python 3.13.

## Capacidades

- Sintesis de lesiones en imagenes CT de higado, rinon, pulmon y vejiga.
- Generacion controlada por texto: organo, tipo de lesion, tamano (bbox en mm) y localizacion.
- Salida dual: CT sintetico y mascara de lesion.
- Modo de inferencia condicionado (inference_mode="conditioned") y control de pasos de difusion.
- Reproducibilidad mediante semilla (seed).
- Ejecucion nativa en Apple Silicon via MLX y Metal.
- Integracion con CLI de MedMLX y servidor MCP para flujos automatizados.
- No dispone de capacidades de lenguaje, tool calling, agentes, vision general ni audio.

## Casos de uso

- Aumento de datos para investigacion en imagen medica: generar CT con lesiones sinteticas en higado, rinon, pulmon o vejiga para ampliar datasets de entrenamiento de modelos de deteccion o segmentacion, controlando tamano y localizacion de la lesion.
- Validacion de pipelines de segmentacion: usar el CT sintetico y su mascara de lesion como ground truth controlado para comprobar que un segmentador detecta lesiones de tamano y ubicacion conocidos.
- Prototipado en equipos con hardware Apple: ejecutar sintesis de lesiones localmente en un Mac con Apple Silicon gracias a la implementacion MLX, sin depender de GPU dedicada.
- Flujos automatizados con MCP: integrar la generacion de lesiones en un servidor MCP de MedMLX para encadenar tareas de investigacion de forma programatica.
- Educacion y demostraciones: mostrar como se comporta un modelo de difusion en dominio medico con entradas y salidas interpretables (CT y mascara).
- Estudio de robustez ante variaciones: generar lesiones con distintos bbox_size_mm, placement y seed para evaluar la sensibilidad de algoritmos aguas abajo.
- Reproduccion de experimentos: fijar seed y numero de pasos de difusion para obtener resultados deterministas en estudios comparativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 1,7 GB en safetensors y los pesos suman 416.464.259 parametros, por lo que la huella en memoria es del orden de gigabytes, dependiendo de la resolucion de las imagenes CT y del numero de pasos de difusion.
- GPU recomendadas: el modelo esta orientado a Apple Silicon con Metal; no se especifican GPU NVIDIA recomendadas.
- Cabe en consumer GPU: si, en equipos Apple Silicon (Mac con chip de la familia M); no se detallan modelos concretos.
- Opciones de despliegue: paquete Python lesiondiffusion-mlx (>=0.5.0), CLI de MedMLX y servidor MCP; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables de sintesis de lesiones en CT con los que establecer una comparativa de parametros, contexto, rendimiento y licencia. No disponible.

## Limitaciones y advertencias

- No validado para uso clinico: la model card indica explicitamente que es para investigacion y educacion.
- La salida sintetica no es ground truth; debe tratarse como dato generado.
- Requiere CT y mascara binaria de organo alineadas en rejilla RAS de 1 mm; entradas mal alineadas pueden degradar el resultado.
- Solo soporta ingles como idioma declarado y no tiene capacidades de texto.
- Dependencia de Apple Silicon y Metal: no esta pensado para GPU NVIDIA ni para despliegue en servidores convencionales.
- Riesgo de artefactos o lesiones poco realistas inherente a los modelos de difusion; no se documentan sesgos concretos en la informacion disponible.
- Licencia MIT en los pesos, pero el uso queda restringido por la advertencia de no uso clinico.
- La inferencia esta marcada como "inference: false" en los metadatos de la model card, lo que puede afectar a la integracion automatica en algunas plataformas.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/lesiondiffusion-mlx
- Pagina del modelo en MedMLX: https://medmlx.org/models/lesiondiffusion-mlx/
- Guia de inicio de MedMLX: https://medmlx.org/get-started/
- Repositorio GitHub: https://github.com/MedMLX/lesiondiffusion-mlx
- Repositorio original: https://github.com/HengruiTianSJTU/LesionDiffusion
- Paper original (arXiv): https://arxiv.org/abs/2503.00741
- Pesos originales: https://drive.google.com/drive/folders/1n6_eAWhsHBFBYtDxPtp_FXp_tNHhOCHi
- Paper de MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Documentacion de ejecucion: https://github.com/MedMLX/lesiondiffusion-mlx/blob/main/README.md#run
