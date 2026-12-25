# MedMLX/nnunet-pancreas-mlx

## Resumen

`nnunet-pancreas-mlx` es un checkpoint de segmentación de imagen médica que porta a MLX (el framework de Apple para Apple Silicon) el modelo nnU-Net en su variante PancCTMultiTalentV2 ResEncUNet-L, entrenado originalmente por Omer Durugol, Maximilian Rokuss y coautores (MIC-DKFZ). El modelo segmenta el páncreas y el cáncer pancreático en volúmenes de TC 3D en formato NIfTI, produciendo máscaras con etiquetas de páncreas y tumor. MedMLX no lo reentrena: convierte los pesos publicados en Zenodo (registro 17212158) a safetensors para MLX y adapta los metadatos de folds y trainer.

La relevancia de este repositorio es de despliegue: permite ejecutar inferencia de un modelo de segmentación médica 3D de gran tamaño directamente en hardware Apple Silicon mediante Metal, sin GPU NVIDIA ni stack CUDA. El repositorio ocupa 0,4 GB, está etiquetado como `research` e `inference: false` en la model card, y su uso declarado es investigación y educación, no validado para uso clínico.

Es un modelo de imagen, no de lenguaje: no hay ventana de contexto, generación de texto ni tool calling, por lo que las secciones de capacidades y casos de uso se centran en segmentación volumétrica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net ResEncUNet-L (encoder residual U-Net 3D), checkpoint PancCTMultiTalentV2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; entrada 3D NIfTI, no texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors para MLX; cuantizacion no documentada) |
| Idiomas soportados | en (etiqueta de idioma de la model card; sin relevancia funcional en segmentacion) |
| Licencia | CC-BY-4.0 (checkpoint Zenodo); avisos adicionales en NOTICE por datasets de entrenamiento |
| Formato de pesos | safetensors (MLX), conversion sin reentrenamiento desde el checkpoint original nnU-Net |

## Arquitectura y entrenamiento

Arquitectura U-Net 3D con bloques residuales en el encoder (ResEncUNet-L), siguiendo la metodologia nnU-Net: preprocesado y parcheo automaticos, entrenamiento con el esquema de nnU-Net y agregacion de predicciones por folds. El checkpoint es el PancCTMultiTalentV2, derivado de la línea PANTHER de fine-tuning multi-etapa y ensembling para segmentación de tumores pancreáticos, y de la inicializacion MultiTalent (pretraining multi-dataset). El modelo segmenta páncreas y cáncer pancreático en TC 3D, con entradas NIfTI y salida de máscara con etiquetas de páncreas y tumor (mostrado en CT axial y coronal).

Los datos de entrenamiento corresponden al upstream (PANTHER/MultiTalent), que incluyen datasets como PANORAMA; la model card no publica el numero de volumenes, la composicion detallada del dataset ni si hubo fine-tuning adicional en esta conversion. MedMLX no reentrena: convierte los pesos publicados y adapta los metadatos de staged fold y trainer. El repositorio no incluye imágenes de entrenamiento.

## Capacidades

- Segmentación 3D de páncreas en TC en formato NIfTI (entrada `ct.nii.gz`).
- Segmentación de cáncer pancreático (etiquetas de páncreas y tumor en la misma máscara).
- Inferencia en Apple Silicon mediante MLX y Metal, sin CUDA.
- Ejecución por CLI (`medmlx run nnunet-pancreas`) y por API Python (`nnunet_mlx.named_models.pancreas.run`).
- Integración con servidor MCP de MedMLX para automatizacion de pipelines.
- Descarga de pesos bajo demanda con revision fijada.

No dispone de: generación de texto, razonamiento, tool calling, agentes, capacidades multimodales fuera de imagen médica, ni soporte multilingüe relevante.

## Casos de uso

- Segmentacion de pancreas en cohortes de investigacion: procesar series de TC NIfTI de forma local en un Mac con Apple Silicon para obtener mascaras y calcular volumenes pancreaticos sin infraestructura NVIDIA.
- Preprocesado de estudios pancreaticos en proyectos academicos: generar mascaras de pancreas y tumor que alimenten analisis volumetricos, radiomics o extraccion de features en pipelines de investigacion.
- Reproduccion de resultados PANTHER/MultiTalent en entorno Apple: al conservar los pesos originales sin reentrenamiento, permite reejecutar el modelo original y comparar salidas en un entorno distinto.
- Prototipado de herramientas de visualizacion: la API Python devuelve rutas de salida y mascaras (`result["outputs"]["mask"]`), lo que facilita integrar la segmentacion en notebooks y utilidades de revision cualitativa.
- Evaluacion de modelos de segmentacion en educacion: permite a estudiantes ejecutar un nnU-Net 3D real en hardware de consumo Apple sin configurar CUDA ni contenedores.
- Automatizacion de pipelines on-device con MCP: usar el servidor MCP de MedMLX para encadenar descarga, inferencia y organizacion de mascaras en flujos de trabajo de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye metricas (Dice, HD95, sensibilidad de tumor) del checkpoint convertido; solo remite a los articulos PANTHER (arXiv:2508.21775) y MultiTalent (arXiv:2303.14444), cuyos resultados no se detallan en el repositorio. Tampoco se publican latencias ni throughput de inferencia en MLX.

## Requisitos de hardware

- VRAM/RAM unificada: no disponible de forma explicita; el repositorio pesa 0,4 GB, por lo que los pesos caben con holgura, pero el consumo de memoria de un ResEncUNet-L 3D en inferencia con parches volumetricos puede ser sensiblemente mayor durante el forward.
- GPU recomendadas: hardware Apple Silicon con Metal (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No requiere GPUs NVIDIA (A100, H100) ni CUDA.
- Cabe en GPU de consumo Apple: si, el modelo esta disenado para Apple Silicon; la memoria unificada de 16-32 GB es la referencia habitual en equipos de consumo, aunque no consta una cifra minima oficial.
- Despliegue: CLI de MedMLX (`uv tool install --python 3.13 "medmlx[segment,mcp]"`), paquete `nnunet-mlx>=0.13.0`, API Python y servidor MCP. No se documentan opciones vLLM, llama.cpp, Ollama ni TGI (no aplican a este modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnunet-pancreas-mlx | no disponible | TC 3D NIfTI | no disponible | CC-BY-4.0 (+ avisos NOTICE) | Hugging Face (MedMLX) |
| PancCTMultiTalentV2 original (MIC-DKFZ) | no disponible | TC 3D NIfTI | no disponible | CC-BY-4.0 (Zenodo) | Zenodo 17212158; requiere PyTorch/CUDA |
| nnU-Net ResEncUNet-L general (MIC-DKFZ) | no disponible | TC/RM 3D | no disponible | CC-BY-4.0 (repositorio upstream) | GitHub MIC-DKFZ/nnUNet |

La diferencia principal con el original es el runtime (MLX/Metal frente a PyTorch/CUDA) y el formato de pesos (safetensors frente a `.pth`), no la calidad del modelo, al no haber reentrenamiento. No hay datos comparativos de rendimiento publicados en la informacion disponible.

## Limitaciones y advertencias

- No validado para uso clínico: el propio autor indica uso solo para investigacion y educacion; los resultados no deben interpretarse como diagnostico.
- Ausencia de metricas: no hay Dice, HD95 ni validacion externa publicadas para esta conversion, lo que impide cuantificar la fidelidad frente al checkpoint original.
- Riesgo de alucinacion en el sentido de falsos positivos o negativos de segmentacion: el modelo puede asignar tumor donde no lo hay o perder lesiones pequenas; no hay informe de sensibilidad por localizacion.
- Idioma/etiquetas: solo etiqueta `en`; la salida depende de las etiquetas del `dataset.json` upstream y de la convencion de clases del checkpoint.
- Licencia con interdependencias: el archivo Zenodo se declara CC-BY-4.0, pero la model card advierte que el entrenamiento uso datasets como PANORAMA (CC-BY-NC-4.0) y que el `dataset.json` incluye un campo de licencia CC-BY-SA-4.0; las implicaciones para uso comercial no se han resuelto independientemente. MedMLX no ofrece garantia sobre este punto.
- Observacion sobre la model card: declara `inference: false` en el frontmatter, a la vez que documenta ejecucion con el CLI/paquete `nnunet-mlx`; debe verificarse el estado real de la inferencia en la release fijada.
- Reproducibilidad: los pesos se descargan de una revision fijada (`70d41a6a7d12d3b31e8bfdeb89ff238bd33a0edc`); cambios en el repositorio upstream o en MedMLX pueden alterar el comportamiento si no se usa esa revision.
- Hardware: el despliegue esta restringido a Apple Silicon con Metal y Python 3.13; no hay soporte documentado para Linux/Windows ni para GPUs NVIDIA en esta conversion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MedMLX/nnunet-pancreas-mlx
- Archivos del modelo: https://huggingface.co/MedMLX/nnunet-pancreas-mlx/tree/main
- Ficha en MedMLX: https://medmlx.org/models/nnunet-mlx/
- Guia de inicio de MedMLX: https://medmlx.org/get-started/
- GitHub de nnunet-mlx: https://github.com/MedMLX/nnunet-mlx
- Documentacion de ejecucion: https://github.com/MedMLX/nnunet-mlx/blob/main/README.md#run
- CLI y servidor MCP de MedMLX: https://github.com/MedMLX/medmlx
- Repositorio original nnU-Net (MIC-DKFZ): https://github.com/MIC-DKFZ/nnUNet
- Paper PANTHER (arXiv:2508.21775): https://arxiv.org/abs/2508.21775
- Paper MultiTalent (arXiv:2303.14444): https://arxiv.org/abs/2303.14444
- Pesos originales en Zenodo: https://zenodo.org/records/17212158
- DOI de Zenodo: https://doi.org/10.5281/zenodo.17212158
- Paper de MedMLX (medRxiv): https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- DOI del paper de MedMLX: https://doi.org/10.64898/2026.10.28.26366762
