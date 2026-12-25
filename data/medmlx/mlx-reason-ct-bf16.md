# MedMLX/mlx-reason-ct-bf16

## Resumen

MLX-Reason-CT es el repaqueteado para Apple Silicon del modelo NV-Reason-CT de NVIDIA, un modelo de vision-lenguaje 3D (VLM 3D) especializado en el analisis de tomografias computarizadas (CT) de torax y abdomen. Lo publica MedMLX, un proyecto centrado en IA de imagen medica on-device, y convierte los pesos originales de NVIDIA a formato MLX nativo en bfloat16 para su ejecucion en chips de Apple mediante Metal.

El modelo resuelve la generacion automatica de informes radiologicos y la respuesta a preguntas sobre volumenes CT en formato NIfTI. Recibe como entrada un volumen 3D completo (no cortes aislados) y produce texto: informes estructurados o respuestas conversacionales. Su relevancia actual reside en que permite ejecutar localmente, sin GPU dedicada ni nube, un modelo de razonamiento sobre imagen medica 3D, con un pico de memoria de ~12,5 GB.

No se dispone del numero de parametros totales ni de la longitud de contexto en la informacion proporcionada; el repo ocupa 8,7 GB en disco en BF16. La licencia OpenMDW-1.1 restringe el uso a investigacion y educacion, y el propio autor indica que no esta validado para uso clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM 3D (vision-language) sobre base qwen3_5; codigo personalizado (custom_code) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos NVIDIA sin alterar); el bundle previo FP32 en MedMLX/MLX-Reason-CT |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | MLX nativo (biblioteca mlx); bundle de 8,7 GB |
| Entrada | Volumen CT 3D en NIfTI (.nii.gz) |
| Region anatomica | Torax por defecto; abdomen con anatomy_region="abdomen" |
| Modelo base | nvidia/NV-Reason-CT |

## Arquitectura y entrenamiento

MLX-Reason-CT es una reempaquetacion de los pesos de nvidia/NV-Reason-CT, un modelo de vision-lenguaje 3D orientado al analisis de CT desarrollado por Andriy Myronenko y colaboradores en NVIDIA. La tarea del modelo combina codificacion de volumenes 3D con un modelo de lenguaje base de la familia Qwen3.5, de ahi la etiqueta qwen3_5 y la pipeline image-text-to-text. MedMLX no entrena los pesos: solo los convierte a BF16 para MLX, conservando supuestamente los valores exactos de NVIDIA.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO, innovaciones como decodificacion especulativa) no estan disponibles en la informacion proporcionada; se remite al paper original arXiv:2609.27511 y al repositorio de NVIDIA. El repositorio requiere un modelo con custom_code, por lo que ni mlx-vlm ni mlx-lm pueden cargarlo: es necesario el paquete mlx-reason-ct (>0.10.1 para el bundle BF16).

## Capacidades

- Generacion de informes radiologicos a partir de un volumen CT 3D de torax o abdomen, guardados en report/report.txt.
- Respuesta a preguntas sobre el estudio (prompt libre) mediante image-text-to-text conversacional.
- Razonamiento sobre imagen medica 3D (etiquetas think, si el modelo original las emplea) integrado en el flujo de inferencia.
- Procesamiento de volumen completo en NIfTI en lugar de cortes 2D aislados.
- Seleccion de region anatomica de entrada (torax / abdomen).
- Integracion con CLI/MCP de MedMLX y con la API Python run(image_path=..., output_dir=...).
- Ejecucion local on-device en Apple Silicon con Metal.
- No se documentan tool calling, agentes multi-paso, vision no medica ni soporte multilingue distinto del ingles.

## Casos de uso

- Investigacion en radiologia asistida: generar un borrador de informe de TC toracica o abdominal sobre un estudio publico NIfTI y compararlo con el informe de referencia, usando el contexto 3D completo del volumen.
- Docencia y simulacion clinica: ejecutar el modelo localmente sobre casos de archivo en un Mac con Apple Silicon para ilustrar como un VLM 3D interpreta hallazgos y justifica su respuesta.
- Preguntas y respuestas sobre estudios concretos: pasar un prompt especifico (por ejemplo, sobre una region del abdomen con anatomy_region="abdomen") para obtener respuestas textuales orientadas al hallazgo consultado.
- Prototipado de pipelines de informes: integrar run() en un script que recorra una carpeta de estudios y escriba un report.txt por caso, como base para evaluaciones cuantitativas de calidad (BLEU/ROUGE/estadistica radiologa) en entorno de investigacion.
- Demostraciones on-device: desplegar el modelo en portatiles o estaciones Mac sin GPU dedicada, con ~12,5 GB de pico de memoria, para demos offline sin transferir datos medicos a la nube.
- Evaluacion de modelos base para ajuste fino: usar NV-Reason-CT/MLX-Reason-CT como referencia para comparar arquitecturas 3D-VLM y decidir cual adaptar con datos propios en investigacion posterior.
- Herramientas MCP para entornos clinicos de desarrollo: conectar el servidor MCP de MedMLX a un asistente para lanzar analisis de CT sobre archivos locales durante desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper original arXiv:2609.27511 para las metricas de NV-Reason-CT.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon con soporte Metal (macOS); no se documenta soporte CUDA en este repo.
- Memoria pico de MLX: ~12,5 GB para generar un informe de torax o abdomen (BF16), mas memoria adicional para preprocesado, macOS y otras aplicaciones.
- Almacenamiento: 8,7 GB de pesos en disco (bundle BF16).
- Cabe en Macs Apple Silicon con al menos 16 GB de memoria unificada, con margen recomendado de 24 GB para el pico de ~12,5 GB mas sistema.
- No puede cargarse con mlx-vlm ni mlx-lm; requiere el paquete mlx-reason-ct (>0.10.1) o el CLI medmlx (Python 3.13).
- Despliegue: `uv tool install --python 3.13 "medmlx[generate,mcp]"` o `uv pip install "mlx-reason-ct>0.10.1"`; descarga de pesos con `hf download MedMLX/mlx-reason-ct-bf16 --local-dir models`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en esta informacion.

## Comparativa con modelos similares

| Modelo | Tipo | Region/formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| MLX-Reason-CT (este) | VLM 3D, repaqueteado MLX BF16 | CT 3D NIfTI, torax/abdomen, ingles | OpenMDW-1.1 | Hugging Face, 8,7 GB |
| nvidia/NV-Reason-CT | Modelo original (pesos de NVIDIA) | CT 3D NIfTI, torax/abdomen | Segun repo original (no confirmada en la informacion proporcionada) | Hugging Face |
| MedMLX/MLX-Reason-CT | Mismo modelo en FP32 | CT 3D NIfTI | OpenMDW-1.1 | Hugging Face; solo para mlx-reason-ct <=0.10.1 |

No se dispone de otros modelos 3D-VLM de CT comparables en la informacion proporcionada con datos de parametros, contexto y benchmarks, por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- No validado para uso clinico; la model card lo declara explicitamente para investigacion y educacion.
- Licencia OpenMDW-1.1: no asumir uso comercial libre; revisar NOTICE y terminos antes de cualquier explotacion.
- Solo ingles: no hay soporte multilingue documentado, ni en la entrada ni en las respuestas.
- Idiosincrasia del repo: pesos BF16 con codigo personalizado; los ejemplos de mlx-vlm y mlx-lm no funcionan. Requiere mlx-reason-ct >0.10.1; versiones anteriores solo leen el bundle FP32.
- Dependencia de la arquitectura de NVIDIA/Qwen3.5: cualquier cambio de API en el paquete rompe la carga.
- Riesgo de alucinacion textual en informes radiologicos: en un dominio clinico esto puede producir hallazgos inexistentes o descripciones erroneas; requiere revision humana.
- Memoria: ~12,5 GB de pico mas sistema; equipos de 16 GB pueden quedarse al limite.
- Idiomas y regiones: el modelo esta orientado a CT de torax y abdomen; no se documenta generalizacion a otras modalidades (RM, PET) ni a otras regiones anatomicas.
- Descargas y likes en el repo son 0 en la fecha de la ficha: sin senal de comunidad ni validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/mlx-reason-ct-bf16
- Modelo original en Hugging Face: https://huggingface.co/nvidia/NV-Reason-CT
- Pesos originales (revision fijada): https://huggingface.co/nvidia/NV-Reason-CT/tree/386b93e034983f6c1fc841a43833a1b6a0cd9c13
- Paper original: https://arxiv.org/abs/2609.27511
- Pagina del modelo MedMLX: https://medmlx.org/models/mlx-reason-ct/
- Guia de inicio MedMLX: https://medmlx.org/get-started/
- Repositorio mlx-reason-ct: https://github.com/MedMLX/mlx-reason-ct
- Documentacion mlx-reason-ct v0.10.0: https://github.com/MedMLX/mlx-reason-ct/blob/v0.10.0/README.md
- Repositorio del CLI MedMLX: https://github.com/MedMLX/medmlx
- Bundle FP32 previo: https://huggingface.co/MedMLX/MLX-Reason-CT
- Paper MedMLX (medRxiv): https://doi.org/10.64898/2026.10.28.26366762
- Archivos del repo: https://huggingface.co/MedMLX/mlx-reason-ct-bf16/tree/main
- Licencia: https://huggingface.co/MedMLX/mlx-reason-ct-bf16/blob/main/LICENSE
- Notices: https://huggingface.co/MedMLX/mlx-reason-ct-bf16/blob/main/NOTICE
