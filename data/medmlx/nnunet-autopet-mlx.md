# MedMLX/nnunet-autopet-mlx

## Resumen

nnunet-autopet-mlx es un paquete de pesos del checkpoint autoPET II de nnU-Net, adaptado para ejecutarse de forma nativa en MLX sobre Apple Silicon. El modelo original lo desarrollaron Fabian Isensee y Klaus H. Maier-Hein (MIC-DKFZ) y esta version la republica MedMLX, que no modifica el entrenamiento ni los pesos, solo su formato de ejecucion. Resuelve un problema concreto de imagen medica: la segmentacion automatica de lesiones tumorales a partir de volumenes emparejados de TC y PET con FDG en formato NIfTI.

Es relevante porque permite ejecutar un segmentador medico ya validado en la literatura, sin GPU dedicada ni entorno CUDA, en un Mac con chip de Apple. El repositorio ocupa 2,0 GB y la inferencia se hace con Python 3.13 y el framework MLX, lo que lo convierte en una opcion practica para prototipado e investigacion en local. Se distribuye con licencia CC-BY-4.0 y solo esta etiquetado para ingles en los metadatos, aunque el modelo procesa imagen, no texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net (red convolucional 3D auto-configurada), checkpoint autoPET II |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentacion de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de metadatos; la entrada es imagen) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | pesos nativos de MLX (libreria `mlx`) |
| Entrada | TC + PET (SUV) en NIfTI, dos canales alineados |
| Salida | mascara de segmentacion tumoral |
| Tamano del repositorio | 2,0 GB |
| Framework de despliegue | MLX (Apple Silicon, Metal), paquete `nnunet-mlx >= 0.13.1` |
| Estado de inferencia declarado | research y educacion, no validado para uso clinico |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura nnU-Net, un framework de segmentacion convolucional que configura automaticamente el pipeline (preprocesado, arquitectura y entrenamiento) segun las caracteristicas del dataset. En el caso de autoPET II, la contribucion del paper consistio en ajustar unicamente los ficheros JSON de planes de nnU-Net para adaptarse a la tarea multimodal de PET/CT sin modificar el codigo. La salida es una segmentacion de lesiones tumorales a partir de dos canales de entrada: TC y PET con SUV.

Los pesos originales se publicaron en Zenodo (registro 8362371) y el entrenamiento corresponde a los autores del MIC-DKFZ. No se dispone de informacion sobre numero de tokens, composicion del dataset completo, ni sobre tecnicas de alineamiento por refuerzo (RLHF/DPO), que no aplican a un modelo de segmentacion. La aportacion de MedMLX es unicamente el repackaging de los pesos al formato MLX para ejecucion en Apple Silicon mediante Metal.

## Capacidades

- Segmentacion de lesiones tumorales en volumenes PET/CT.
- Procesamiento de dos canales de imagen alineados (TC y PET con SUV en NIfTI).
- Inferencia local en Apple Silicon mediante MLX y Metal.
- Integracion en Python mediante `nnunet_mlx.named_models.autopet.run` o la CLI de MedMLX.
- Servidor MCP incluido en el paquete `medmlx` para integrar el modelo como herramienta.
- No dispone de capacidades de generacion de texto, tool calling conversacional, agentes ni razonamiento multi-paso.
- No soporta vision generalista ni audio; su dominio es la imagen medica volumetrica.

## Casos de uso

- Investigacion academica en oncologia: permite segmentar lesiones en cohortes PET/CT sin depender de un cluster CUDA, ejecutando el modelo en un Mac con Apple Silicon.
- Prototipado rapido de pipelines de analisis: con la CLI `medmlx run nnunet-autopet` se puede procesar un estudio y obtener la mascara de tumores en una unica orden.
- Reproduccion de resultados de autoPET II: la comunidad puede reproducir el checkpoint oficial sin cambiar de hardware ni de framework de ejecucion.
- Integracion en herramientas de investigacion con MCP: el servidor MCP de MedMLX permite exponer el modelo como herramienta a asistentes y pipelines automatizados.
- Validacion de volumen tumoral: comparar segmentaciones generadas contra anotaciones manuales en estudios de investigacion sobre PET/CT con FDG.
- Ensenanza de imagen medica: sirve como ejemplo practico de segmentacion 3D multimodal y de despliegue de modelos medicos en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon con soporte Metal (chip M1 o posterior), segun la descripcion del repositorio.
- VRAM o memoria unificada: no se especifica una cifra; el repositorio ocupa 2,0 GB y la ejecucion es nativa en MLX.
- GPU recomendadas: no aplica GPU discreta; el modelo no esta pensado para CUDA ni para A100/H100/RTX 4090.
- Cabida en GPU de consumo: si, en Macs con Apple Silicon, que es el entorno declarado.
- Opciones de despliegue: MLX (`nnunet-mlx >= 0.13.1`), CLI de MedMLX (`medmlx run nnunet-autopet`), servidor MCP de MedMLX y libreria `huggingface-hub` para descargar los pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| nnunet-autopet-mlx (este) | no disponible | no aplica | CC-BY-4.0 | Hugging Face, MLX |
| nnU-Net autoPET II original (MIC-DKFZ) | no disponible | no aplica | CC-BY-4.0 | Zenodo 8362371, entorno PyTorch |
| Otros segmentadores PET/CT | no disponible | no aplica | no disponible | no disponible |

La comparativa se limita a la version original del checkpoint de autoPET II, que comparte pesos y entrenamiento pero requiere el entorno de nnU-Net en PyTorch y no ofrece portabilidad a Apple Silicon. No se identifican en la informacion disponible otros segmentadores con la misma tarea.

## Limitaciones y advertencias

- Uso declarado para investigacion y educacion; no esta validado para uso clinico.
- La salida no debe emplearse para decisiones diagnosticas o terapeuticas en pacientes.
- Requiere volumenes TC y PET alineados; entradas mal alineadas degradaran la segmentacion.
- Entrada exclusivamente en NIfTI con dos canales (TC y SUV PET); no admite otros formatos o modalidades.
- Idiomas de la model card solo en ingles; no es un modelo de lenguaje.
- Riesgo de sesgo y errores de segmentacion segun el dataset de entrenamiento de autoPET II, no cuantificado en la informacion disponible.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero la advertencia de no uso clinico sigue vigente.
- Pesos fijados a una revision concreta (`c184a41d975e80bc1af101c4ccf38712961db1a0`); cambios de revision pueden alterar resultados.
- Requiere Python 3.13 y entorno Apple Silicon, lo que limita su portabilidad a otros sistemas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MedMLX/nnunet-autopet-mlx
- Pagina del modelo en MedMLX: https://medmlx.org/models/nnunet-mlx/
- Guia de inicio de MedMLX: https://medmlx.org/get-started/
- GitHub de nnunet-mlx: https://github.com/MedMLX/nnunet-mlx
- GitHub de MedMLX CLI y MCP: https://github.com/MedMLX/medmlx
- Ficheros del repositorio: https://huggingface.co/MedMLX/nnunet-autopet-mlx/tree/main
- Repositorio original nnU-Net: https://github.com/MIC-DKFZ/nnUNet
- Pesos originales en Zenodo: https://zenodo.org/records/8362371
- Paper original: https://arxiv.org/abs/2309.13747
- Paper de MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Licencia: https://huggingface.co/MedMLX/nnunet-autopet-mlx/blob/main/LICENSE
- Avisos legales: https://huggingface.co/MedMLX/nnunet-autopet-mlx/blob/main/NOTICE
