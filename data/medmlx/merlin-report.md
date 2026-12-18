# MedMLX/merlin-report

## Resumen

Merlin report generation es un modelo de generacion de informes radiologicos a partir de tomografias computarizadas (TC) abdominales, desarrollado por el equipo de Louis Blankemeier y Ashwin Kumar en Stanford y distribuido en formato MLX por MedMLX para Apple Silicon. El sistema combina un codificador de imagen 3D que convierte el volumen de TC en tokens visuales con un decodificador de lenguaje RadLLaMA-7b, un modelo radiologico derivado de Llama 2, que redacta los hallazgos seccion por seccion, un apartado por sistema organico.

El modelo resuelve la tarea de image-to-text en el dominio de imagen medica: dada una TC en unidades Hounsfield, genera texto estructurado con los hallazgos de cada organo (higado, bazo, pancreas, rinones, tracto gastrointestinal, vasculatura, etc.). Es relevante porque demuestra que un modelo de lenguaje de 7.000 millones de parametros, adaptado con LoRA a un dominio clinico concreto, puede producir borradores de informes utiles para revision por un radiologo, y porque su conversion a MLX permite ejecutarlo localmente en hardware Apple Silicon con un pico de memoria medido de 16,0 GB.

El repositorio empaqueta tanto el codificador de imagen (504 MB en FP32) como el decodificador RadLLaMA-7b con los pesos LoRA fusionados (13,7 GB en FP16), e incluye tokenizador, configuracion y avisos de licencia. No se dispone de informacion sobre el numero de idiomas soportados ni sobre resultados de benchmarks publicados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de imagen 3D (tipo ResNet) + adaptador + decodificador basado en Llama 2 (RadLLaMA-7b) con LoRA fusionado |
| Parametros totales | No disponible (decodificador de 7.000 millones de parametros implicitos por RadLLaMA-7b; el repositorio no detalla el recuento exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en FP32 para el codificador y FP16 para el decodificador) |
| Idiomas soportados | No disponible |
| Licencia | Llama 2 Community License para el decodificador y el tokenizador; MIT para el codificador de imagen y el adaptador |
| Formato de pesos | safetensors (MLX): `image.safetensors`, `decoder-1-of-4.safetensors` a `decoder-4-of-4.safetensors` |

## Arquitectura y entrenamiento

El modelo sigue un esquema de dos etapas. Un codificador de imagen 3D procesa el volumen de TC en unidades Hounsfield y lo transforma en tokens visuales mediante un adaptador. Esos tokens se concatenan con el prompt textual y se pasan a RadLLaMA-7b, un modelo de lenguaje de 7.000 millones de parametros derivado de Llama 2 y especializado en radiologia, que genera el texto de cada seccion del informe. El checkpoint original de Stanford MIMI, `resnet_gpt2_best_stanford_report_generation_average_mtl.pt`, contiene el codificador, el adaptador y los pesos LoRA; la conversion a MLX fusiona los LoRA en RadLLaMA y reorganiza los tensores para el formato de MLX.

La generacion utiliza decodificacion greedy con una penalizacion de repeticion de 1,2 y un limite de 128 tokens nuevos por seccion, replicando la configuracion de la demo de Stanford. El modelo produce un apartado por sistema organico (torax inferior, higado y arbol biliar, vesicula, bazo, pancreas, glandulas suprarrenales, rinones y ureteres, tracto gastrointestinal, cavidad peritoneal, pared abdominal, vejiga, prostata y vesiculas seminales, vasculatura, ganglios linfaticos y sistema musculoesqueletico). No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto radiologico estructurado a partir de imagenes de TC abdominal, con un apartado por sistema organico.
- Procesamiento de imagen medica 3D en unidades Hounsfield y unidades espaciales en milimetros.
- Generacion de informes de hallazgos (no de impresiones diagnosticas) en formato de secciones por organo.
- Soporte para generar solo un subconjunto de secciones mediante el parametro `organ_systems`.
- Capacidad de referenciar hallazgos con referencias numericas de imagen, aunque estas proceden de los informes de entrenamiento y no apuntan al volumen real.
- Capacidades multilingues: no disponibles.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Modo de razonamiento o thinking: no disponible.

## Casos de uso

- Borrador de informes de TC abdominal en radiologia: el modelo recibe un volumen NIfTI en Hounsfield y genera un borrador con los hallazgos por organo, que el radiologo revisa y edita, reduciendo el tiempo de dictado en estudios rutinarios.
- Investigacion en imagen medica: permite generar informes sinteticos sobre datasets publicos como AMOS22 para estudiar la variabilidad de los informes o entrenar modelos de evaluacion de calidad de texto radiologico.
- Evaluacion de modelos de vision-lenguaje medico: sirve como referencia de un pipeline image-to-text con checkpoint abierto para comparar arquitecturas de codificador de imagen y decodificador de lenguaje en la tarea de report generation.
- Procesamiento por lotes en estaciones de trabajo Apple Silicon: con un pico de memoria medido de 16,0 GB, se puede ejecutar localmente en un Mac con chip M5 Max sin depender de GPU dedicadas en la nube, util en entornos con requisitos de privacidad de datos clinicos.
- Educacion y formacion: como ejemplo reproducible de como se conecta un codificador de imagen 3D con un LLM ajustado por LoRA en el dominio radiologico, usando el paquete `merlin-mlx` y el CLI `medmlx run`.
- Generacion selectiva de secciones para control de calidad: usando `organ_systems` se pueden generar solo las secciones de interes (por ejemplo, higado y bazo) para tareas de verificacion o anotacion asistida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento proporcionado es el pico de memoria MLX medido: 16,0 GB para las 13 secciones de una TC de 224×224×160 en un chip M5 Max.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 16,0 GB de pico MLX medidos para una TC de 224×224×160 y las 13 secciones en un M5 Max.
- GPU recomendadas: Apple Silicon (M5 Max medido); no se proporcionan datos para GPU NVIDIA como A100, H100 o RTX 4090, ya que el modelo esta distribuido en formato MLX.
- Cabe en GPU consumer: en Apple Silicon con al menos 16 GB de memoria unificada; no hay datos para GPU consumer NVIDIA en la informacion disponible.
- Opciones de despliegue: paquete `merlin-mlx` (libreria `mlx`) y CLI `medmlx run` con el extra `medmlx[mcp]`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de benchmarks ni de especificaciones de modelos comparables de la misma categoria (generacion de informes radiologicos a partir de TC). Los unicos modelos referenciados en la documentacion son los componentes de origen: el checkpoint Stanford MIMI (`resnet_gpt2_best_stanford_report_generation_average_mtl.pt`) y StanfordAIMI/RadLLaMA-7b, que no son alternativas independientes sino las fuentes de las que deriva esta conversion.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| MedMLX/merlin-report | Decodificador de 7.000 millones (RadLLaMA-7b) + codificador de imagen | No disponible | Llama 2 Community License + MIT | MLX safetensors | Hugging Face |
| Stanford MIMI (checkpoint original) | No disponible | No disponible | No disponible | PyTorch (.pt) | Hugging Face (stanfordmimi/Merlin) |
| StanfordAIMI/RadLLaMA-7b | 7.000 millones | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo genera hallazgos, no diagnosticos: el texto producido es un borrador que requiere revision por un profesional sanitario.
- Las referencias numericas de imagen que aparecen en el texto (por ejemplo, "(3/401)") provienen de los informes de entrenamiento y no apuntan al volumen de TC real, por lo que pueden resultar enganosas en un informe clinico.
- El modelo esta entrenado para TC abdominal; no hay informacion sobre su comportamiento en otras modalidades o regiones anatomicas.
- Riesgo de alucinacion: no se dispone de datos sobre tasas de error o evaluaciones de fidelidad de los hallazgos generados.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: el decodificador y el tokenizador estan bajo Llama 2 Community License y su Acceptable Use Policy, que imponen restricciones para uso comercial; el codificador y el adaptador estan bajo MIT.
- La ejecucion esta orientada a Apple Silicon mediante MLX; no se documentan rutas de despliegue en GPU NVIDIA ni en servidores de inferencia convencionales.
- La decodificacion es greedy con penalizacion de repeticion de 1,2 y limite de 128 tokens por seccion, lo que puede truncar secciones largas.
- No se dispone de informacion sobre idiomas soportados ni sobre el comportamiento del modelo fuera del ingles.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/merlin-report
- Archivos del repositorio: https://huggingface.co/MedMLX/merlin-report/tree/main
- Guia del modelo: https://medmlx.org/models/merlin-mlx/
- Repositorio GitHub: https://github.com/MedMLX/merlin-mlx#report-generation
- Notas tecnicas: https://github.com/MedMLX/merlin-mlx/blob/main/docs/technical.md#report-generation
- Paper de MedMLX: https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Paper de Merlin (Blankemeier et al., Nature 2026): https://doi.org/10.1038/s41586-026-10181-8
- Checkpoint original de Stanford MIMI: https://huggingface.co/stanfordmimi/Merlin/tree/66dd07585de79e4d8d70d67806da88f3ccaa5a0c
- RadLLaMA-7b: https://huggingface.co/StanfordAIMI/RadLLaMA-7b/tree/bf6783d7d4a845159ebb6c2cccca0001cd1336cb
- Dataset AMOS22: https://doi.org/10.5281/zenodo.7262581
- Licencia Llama 2 Community: https://huggingface.co/MedMLX/merlin-report/blob/main/LICENSE
- Acceptable Use Policy: https://huggingface.co/MedMLX/merlin-report/blob/main/USE_POLICY.md
- Licencia MIT del codificador y adaptador: https://huggingface.co/MedMLX/merlin-report/blob/main/LICENSE-MIT
- Pagina de modelos de MedMLX: https://medmlx.org/models/
