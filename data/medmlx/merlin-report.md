# MedMLX/merlin-report

## Resumen

Merlin report generation es una adaptacion a MLX para Apple Silicon del modelo Merlin, desarrollado por Louis Blankemeier, Ashwin Kumar y colegas de Stanford, orientado a la generacion de hallazgos de informes de tomografia computarizada (TC) abdominal. El modelo combina un codificador de imagenes que convierte el escaneo 3D en tokens visuales con RadLLaMA-7b, un modelo de lenguaje especializado en radiologia, que redacta el informe seccion por seccion (un apartado por sistema organico). El repositorio MedMLX/merlin-report contiene ambos componentes convertidos a MLX, con los pesos LoRA de Stanford fusionados en el decodificador.

La relevancia de esta ficha es doble: por un lado, pone a disposicion de la comunidad un pipeline de generacion de informes radiologicos ejecutable localmente en hardware Apple (memoria pico medida de 16,0 GB en un M5 Max para 13 secciones de una TC de 224×224×160); por otro, ejemplifica la tendencia de llevar modelos medicos de investigacion a formatos de inferencia accesibles. El modelo esta etiquetado como `research` y no dispone de resultados de benchmarks publicados en la informacion disponible, por lo que su uso debe restringirse a entornos de investigacion y no a diagnostico clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de imagen (encoder visual 3D + adaptador) acoplado a un decodificador de lenguaje RadLLaMA-7b basado en Llama 2; no se especifica si es transformer puro o hibrido |
| Parametros totales | No disponible de forma explicita; el decodificador RadLLaMA-7b tiene 7.000 millones de parametros y el encoder+adapter ocupan 504 MB en FP32 (el total no se declara) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible; limite de 128 tokens nuevos por seccion en generacion |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en FP32 (encoder y adapter) y FP16 (decodificador) con norma final y proyeccion de salida en FP32 |
| Idiomas soportados | No disponibles (no se declara lista de idiomas; el ejemplo de la model card esta en ingles) |
| Licencia | Llama 2 Community License para el decodificador y tokenizer; MIT para el encoder de imagen y el adaptador de Stanford |
| Formato de pesos | Safetensors (`image.safetensors` y `decoder-1-of-4.safetensors` a `decoder-4-of-4.safetensors`) |

## Arquitectura y entrenamiento

El pipeline sigue un esquema imagen-a-texto: un codificador de imagen 3D procesa el escaneo TC (expresado en unidades Hounsfield, HU) y lo transforma en tokens de imagen; un adaptador proyecta esos tokens al espacio del decodificador RadLLaMA-7b, que genera el texto del informe. El decodificador es un modelo de lenguaje de radiologia derivado de Llama 2, y en esta conversion MLX se han fusionado los pesos LoRA de Stanford en el modelo base. El repositorio incluye el tokenizer SentencePiece de RadLLaMA en formato Hugging Face Tokenizers.

Respecto al entrenamiento, la informacion disponible no detalla el numero de tokens, la composicion del dataset ni si se empleo RLHF o DPO. La model card indica que Merlin fue ajustado por Stanford para redactar los hallazgos de informes de TC abdominal seccion por seccion, y que la generacion usa decodificacion greedy con penalizacion de repeticion de 1,2 y un limite de 128 tokens nuevos por seccion, siguiendo la demo original de Stanford. La conversion a MLX cambia el layout de los tensores respecto al checkpoint original `resnet_gpt2_best_stanford_report_generation_average_mtl.pt`; el repositorio publica notas tecnicas que comparan sus salidas de texto con las del modelo original.

## Capacidades

- Generacion de informes radiologicos de TC abdominal a partir de imagenes 3D en unidades Hounsfield.
- Redaccion estructurada por sistemas organicos: torax inferior, higado y arbol biliar, vesicula, bazo, pancreas, glandulas adrenales, rinones y ureteres, tracto gastrointestinal, cavidad peritoneal, pared abdominal, vejiga, prostata y vesiculas seminales, vasculatura, ganglios linfaticos y sistema musculoesqueletico (13 secciones en el ejemplo de la model card).
- Generacion selectiva de secciones mediante el parametro `organ_systems` para redactar solo algunos apartados.
- Flujo de inferencia local en Apple Silicon mediante la libreria MLX.
- Integracion con `medmlx` (con soporte MCP) y con el paquete independiente `merlin-mlx`.
- Capacidad multimodal imagen-a-texto (pipeline `image-to-text`).
- No se documentan tool calling, function calling, modo de razonamiento explicito, soporte de audio ni capacidades de agente; no disponibles.

## Casos de uso

- **Investigacion en generacion de informes radiologicos:** el modelo permite reproducir y extender experimentos de generacion de hallazgos de TC abdominal en un entorno local Apple Silicon, con 16,0 GB de memoria pico para 13 secciones de una TC de 224×224×160.
- **Prototipado de asistencia a radiologos:** genera un borrador estructurado por organos que un especialista puede revisar y editar, reduciendo el tiempo de redaccion inicial en flujos de investigacion.
- **Control de calidad de informes existentes:** comparar los hallazgos generados con los informes reales de un conjunto de validacion (como AMOS22) para detectar omisiones sistematicas por seccion.
- **Evaluacion de modelos medicos en entornos sin GPU:** al ejecutarse en MLX sobre Apple Silicon con 16,0 GB, sirve para pruebas academicas en equipos portatiles sin necesidad de infraestructura NVIDIA.
- **Generacion parcial de secciones:** usando `organ_systems`, se pueden redactar solo apartados concretos (por ejemplo, vasculatura o sistema musculoesqueletico) para estudios focalizados o para anadir secciones a informes incompletos.
- **Creacion de datasets sinteticos de investigacion:** las salidas del modelo pueden servir como material de comparacion en estudios sobre sesgos, consistencia y alucinacion en modelos radiologicos, siempre en contexto de investigacion.
- **Integracion en pipelines MCP:** el paquete `medmlx[mcp]` permite exponer la generacion de informes como herramienta dentro de flujos automatizados de investigacion con agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento medido que se declara es la memoria pico de MLX: 16,0 GB para las 13 secciones de una TC de 224×224×160 en un M5 Max.

## Requisitos de hardware

- **VRAM/memoria estimada:** 16,0 GB de memoria pico en MLX para una TC de 224×224×160 y 13 secciones, medido en un M5 Max. El repositorio ocupa 14,2 GB (504 MB de encoder y adaptador en FP32 mas 13,7 GB de decodificador en FP16).
- **GPU recomendadas:** Apple Silicon con memoria unificada suficiente para el pico de 16,0 GB (el M5 Max es el hardware de referencia medido). No se documentan recomendaciones para A100, H100 ni RTX 4090, ya que el paquete esta orientado a MLX.
- **Compatibilidad con GPU de consumo:** si cabe en hardware Apple Silicon de gama alta; no se dispone de datos para GPUs de consumo NVIDIA o AMD.
- **Opciones de despliegue:** libreria MLX; paquete `merlin-mlx` (instalacion con `uv tool install --python 3.13 --with "merlin-mlx>=0.2.2" "medmlx[mcp]>=0.15.0"`); ejecucion via `medmlx run merlin-report input_path=ct.nii.gz metadata_path=ct.json output_dir=report`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput:** no disponibles; solo se indica que los pesos se descargan en el primer uso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| MedMLX/merlin-report | Decodificador de 7.000 millones; encoder 504 MB en FP32 | No disponible (limite de 128 tokens nuevos por seccion) | Llama 2 Community License + MIT (encoder/adaptador) | Safetensors (MLX) | Hugging Face, 121 descargas, 0 likes |
| StanfordAIMI/RadLLaMA-7b | 7.000 millones | No disponible en la informacion | Licencia derivada de Llama 2 | Safetensors | Hugging Face |
| stanfordmimi/Merlin (checkpoint original) | No disponible | No disponible | No disponible en la informacion; la model card apunta a licencias de Stanford y Llama 2 | `.pt` (PyTorch) | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada; la comparativa se limita a los componentes que el propio autor referencia.

## Limitaciones y advertencias

- **Uso exclusivamente de investigacion:** el modelo esta etiquetado como `research` y no debe emplearse para diagnostico clinico ni toma de decisiones medicas sin validacion regulatoria.
- **Riesgo de alucinacion:** el ejemplo de la model card contiene referencias de imagen como `(3/401)` que siguen el formato de los informes de entrenamiento de Merlin y no apuntan a la exploracion real; esto indica que el modelo puede generar referencias que no corresponden al caso.
- **Sesgos:** no se documentan analisis de sesgo; al entrenarse con informes de Stanford, la distribucion de casos y el estilo de informe estan ligados a esa fuente.
- **Idioma:** solo se muestra un ejemplo en ingles; no se declara soporte multilingue.
- **Limitaciones de preprocesamiento:** requiere una TC 3D en unidades Hounsfield y metadatos coherentes (`Modality: CT`, `IntensityUnits: HU`, `SpatialUnits: mm`); el modelo no valida la modalidad ni las unidades por si mismo.
- **Restricciones de licencia:** el decodificador y el tokenizer estan sujetos a la Llama 2 Community License y a su Acceptable Use Policy, con las obligaciones y restricciones comerciales que impone; el encoder y adaptador estan bajo MIT.
- **Dependencia de hardware:** la conversion es especifica para MLX y Apple Silicon; no se garantiza compatibilidad con otros entornos de inferencia.
- **Generacion limitada:** decodificacion greedy con penalizacion de repeticion de 1,2 y 128 tokens nuevos por seccion; no se documenta que se admitan estrategias de muestreo alternativas.
- **Validacion insuficiente:** no hay benchmarks publicados ni evaluaciones clinicas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/merlin-report
- Archivos del repositorio: https://huggingface.co/MedMLX/merlin-report/tree/main
- Guia del modelo: https://medmlx.org/models/merlin-mlx/
- Primeros pasos con MedMLX: https://medmlx.org/get-started/
- GitHub de merlin-mlx: https://github.com/MedMLX/merlin-mlx#report-generation
- Notas tecnicas de la conversion: https://github.com/MedMLX/merlin-mlx/blob/main/docs/technical.md#report-generation
- Paper de MedMLX: https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Paper de Merlin (Blankemeier et al., Nature, 2026): https://doi.org/10.1038/s41586-026-10181-8
- Checkpoint original de Stanford: https://huggingface.co/stanfordmimi/Merlin/tree/66dd07585de79e4d8d70d67806da88f3ccaa5a0c
- RadLLaMA-7b: https://huggingface.co/StanfordAIMI/RadLLaMA-7b/tree/bf6783d7d4a845159ebb6c2cccca0001cd1336cb
- Dataset AMOS22: https://doi.org/10.5281/zenodo.7262581
- Licencia Llama 2: https://huggingface.co/MedMLX/merlin-report/blob/main/LICENSE
- Acceptable Use Policy: https://huggingface.co/MedMLX/merlin-report/blob/main/USE_POLICY.md
- Licencia MIT del encoder y adaptador: https://huggingface.co/MedMLX/merlin-report/blob/main/LICENSE-MIT
