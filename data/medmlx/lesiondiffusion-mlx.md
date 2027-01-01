# MedMLX/lesiondiffusion-mlx

## Resumen

LesionDiffusion MLX es un modelo generativo de difusion para sintetizar lesiones en imagenes de TC (tomografia computarizada), empaquetado en formato nativo MLX para Apple Silicon. El desarrollo original corresponde a Wenhui Lei y coautores (arXiv:2503.00741, presentado en MICCAI 2025), mientras que MedMLX se encarga de reempaquetar los pesos publicados por los autores para su ejecucion en Mac con GPU integrada. El modelo toma como entrada una TC y una mascara binaria de organo alineada, y produce una TC sintetica con la lesion insertada junto con su mascara de lesion.

Con 416.464.259 parametros totales y un repositorio de 1,7 GB en formato safetensors, la ficha combina los componentes LMNet, LINet y VQ liberados por los autores originales. El pipeline es image-to-image y el caso de uso es la investigacion en imagen medica: generacion de datos sinteticos, aumento de conjuntos de entrenamiento y estudio de segmentacion de lesiones. El soporte es exclusivamente en ingles y el modelo no esta validado para uso clinico. Su relevancia actual radica en ofrecer inferencia local en Apple Silicon sin depender de GPU CUDA, lo que facilita la experimentacion en entornos de investigacion con hardware de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion con componentes LMNet, LINet y VQ (arquitectura detallada no disponible en la informacion proporcionada) |
| Parametros totales | 416.464.259 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (mas tokenizer.json y conversion.json) |

## Arquitectura y entrenamiento

LesionDiffusion es un modelo de difusion condicionada por texto y mascara de organo orientado a sintetizar lesiones de forma controlable. En esta ficha se distribuyen los pesos originales de los autores empaquetados para MLX, por lo que la arquitectura corresponde a la del modelo original: los componentes LMNet, LINet y VQ mencionados en la model card. El proceso de inferencia acepta parametros como organo, tipo de lesion, tamano de la caja delimitadora en milimetros, placement (por ejemplo, inside_parenchyma), modo de inferencia (conditioned) y numero de pasos de difusion (200 en el ejemplo). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica del trabajo original es la sintesis de lesiones guiada por texto de forma general, lo que permite generar lesiones en distintos organos (higado, rinon, pulmon y vejiga en los ejemplos mostrados) con control sobre tipo, tamano y colocacion. En esta version MLX, la innovacion de empaquetado consiste en portar los pesos a Apple Silicon con soporte Metal y Python 3.13, sin requerir CUDA. La inferencia se realiza mediante el paquete lesiondiffusion-mlx o la CLI de MedMLX, con pesos descargados desde el Hub en una revision fijada (82d0ac55e5091ba654f39e5f71b336f90a6d4c4a).

## Capacidades

- Generacion de imagenes medicas: sintesis de lesiones en TC a partir de una TC de entrada y una mascara binaria de organo alineada.
- Control condicionado: parametros de organo, tipo de lesion, tamano en milimetros, placement y modo de inferencia (conditioned).
- Generacion de mascara de lesion junto con la imagen sintetica.
- Soporte multiorgano segun los ejemplos de la model card: higado, rinon, pulmon y vejiga.
- Ejecucion local en Apple Silicon con Metal y Python 3.13 mediante MLX.
- Integracion con CLI y servidor MCP de MedMLX (comando `medmlx run lesiondiffusion ...`).
- Reproducibilidad mediante semilla (`seed`) y numero configurable de pasos de difusion.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de proposito general, audio ni modo thinking.

## Casos de uso

- Aumento de datos para entrenamiento de segmentadores: el modelo genera TC sinteticas con lesiones y mascaras asociadas, lo que permite ampliar conjuntos de datos escasos para entrenar modelos de segmentacion de lesiones sin exponer datos de pacientes reales.
- Investigacion en sintesis controlada: permite estudiar como varian las imagenes generadas segun tipo de lesion, tamano o placement, lo que resulta util para analizar el comportamiento del modelo de difusion en condiciones controladas.
- Validacion de pipelines de imagen medica: las TC sinteticas con mascaras conocidas sirven para probar pipelines de preprocesado (reorientacion RAS, remuestreo a 1 mm) y de evaluacion de segmentacion en un entorno reproducible.
- Prototipado en Apple Silicon: desarrolladores e investigadores con Mac pueden ejecutar inferencia local sin GPU CUDA, lo que facilita pruebas rapidas de concepto mediante el paquete `lesiondiffusion-mlx` o la CLI de MedMLX.
- Educacion y demostraciones: la model card indica uso para investigacion y educacion, de modo que el modelo puede emplearse en docencia sobre difusion generativa aplicada a imagen medica.
- Integracion en flujos automatizados via MCP: el servidor MCP de MedMLX permite invocar la generacion desde asistentes o herramientas que soporten dicho protocolo, util para experimentos de automatizacion en laboratorio.
- Comparacion de metodos de sintesis: el modelo sirve como linea base para comparar tecnicas de sintesis de lesiones frente a otros enfoques generativos en estudios de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 1,7 GB en safetensors y el modelo tiene 416.464.259 parametros, por lo que la huella de pesos en precision completa ronda los 1,7 GB.
- GPU recomendadas: el modelo esta orientado a Apple Silicon con Metal; no se indican GPU CUDA recomendadas.
- Cabe en consumer GPU: si, en equipos Apple Silicon (Mac con GPU integrada) es el entorno objetivo; no se especifican modelos concretos de chip.
- Opciones de despliegue: paquete Python `lesiondiffusion-mlx>=0.6.0`, CLI de MedMLX (`medmlx[generate,mcp]`), servidor MCP de MedMLX y descarga de pesos via `huggingface-hub` en la revision fijada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el ejemplo usa 200 pasos de difusion, lo que sugiere un coste de inferencia moderado por muestra.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (sintesis de lesiones en TC con difusion) ni datos de rendimiento para establecer comparaciones.

## Limitaciones y advertencias

- Uso previsto exclusivamente para investigacion y educacion; el modelo no esta validado para uso clinico.
- La salida sintetica no es ground truth: no debe interpretarse como imagen medica real ni usarse para diagnostico.
- El modelo solo soporta ingles (`en`) y no se documentan otros idiomas.
- Requiere entrada alineada: TC y mascara binaria de organo en rejilla RAS de 1 mm; entradas mal alineadas pueden degradar la calidad de la sintesis.
- La licencia MIT de los pesos corresponde a los autores originales de LesionDiffusion; deben respetarse los avisos del archivo NOTICE del repositorio.
- La model card no detalla sesgos conocidos, tasa de alucinacion ni limitaciones de contexto, por lo que no es posible evaluarlos con la informacion disponible.
- La inferencia esta orientada a Apple Silicon con Metal; no se documenta soporte para CUDA ni para otros aceleradores.
- El empaquetado MLX es un reempaquetado de pesos ajenos; la responsabilidad sobre el metodo y los pesos recae en los autores originales, que deben citarse.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/lesiondiffusion-mlx
- Pagina del modelo en MedMLX: https://medmlx.org/models/lesiondiffusion-mlx/
- Guia de inicio de MedMLX: https://medmlx.org/get-started/
- Repositorio GitHub del empaquetado MLX: https://github.com/MedMLX/lesiondiffusion-mlx
- Archivos del repositorio: https://huggingface.co/MedMLX/lesiondiffusion-mlx/tree/main
- Repositorio original de LesionDiffusion: https://github.com/HengruiTianSJTU/LesionDiffusion
- Paper original (arXiv): https://arxiv.org/abs/2503.00741
- Pesos originales: https://drive.google.com/drive/folders/1n6_eAWhsHBFBYtDxPtp_FXp_tNHhOCHi
- Documentacion de ejecucion: https://github.com/MedMLX/lesiondiffusion-mlx/blob/main/README.md#run
- Paper de MedMLX (medRxiv): https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Avisos legales del repositorio: https://huggingface.co/MedMLX/lesiondiffusion-mlx/blob/main/NOTICE
