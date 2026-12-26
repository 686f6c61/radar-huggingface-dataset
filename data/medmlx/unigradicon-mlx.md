# MedMLX/unigradicon-mlx

## Resumen

uniGradICON es un modelo fundacional para registro deformable de imagenes medicas 3D (TC y RM), desarrollado por Lin Tian, Basar Demir, Hastings Greer, Marc Niethammer y coautores en la University of North Carolina at Chapel Hill. Este repositorio concreto, `MedMLX/unigradicon-mlx`, es una conversion de los checkpoints originales a SafeTensors para ejecucion nativa en MLX sobre Apple Silicon (Metal), manteniendo los pesos del proyecto original y anadiendo un empaquetado para inferencia local.

El modelo resuelve la correspondencia espacial entre dos volumenes 3D (imagen "moving" e imagen "fixed"), produciendo una imagen registrada, un campo de desplazamiento y, opcionalmente, etiquetas registradas. La variante uniGradICON trabaja dentro de una misma modalidad (TC-TC o RM-RM); la variante multiGradICON cubre registro multimodal (TC a RM). Es relevante para quienes necesitan flujos de registro en equipos Apple sin GPU dedicada ni dependencias de CUDA.

El repositorio ocupa 0,6 GB, declara la libreria `mlx`, el idioma ingles y la licencia Apache-2.0. La model card indica explicitamente que el uso previsto es investigacion y educacion, y que no esta validado para uso clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de registro deformable 3D basada en aprendizaje profundo (arquitectura concreta no detallada en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea un modelo MoE) |
| Longitud de contexto | no aplica (entrada en volumenes 3D, no en tokens; resolucion y tamano de volumen no disponibles) |
| Tipos de cuantizacion | no disponible (los checkpoints se distribuyen en SafeTensors para MLX; no se documentan cuantizaciones int4/int8/GGUF) |
| Idiomas soportados | ingles (metadatos del modelo); la tarea es de imagen, no de texto |
| Licencia | Apache-2.0 (pesos); uso para investigacion y educacion, no validado para uso clinico |
| Formato de pesos | SafeTensors (conversion para MLX) |

## Arquitectura y entrenamiento

Se trata de un modelo de registro deformable de imagenes medicas 3D orientado a la correspondencia entre volumenes. La model card describe la tarea (entrada: imagen moving y fixed en TC o RM, con etiquetas moving opcionales; salida: imagen registrada, campo de desplazamiento y etiquetas registradas) y remite a los papers originales para el detalle arquitectonico. No se proporcionan en la informacion disponible el numero de parametros, la composicion del dataset de entrenamiento, el numero de tokens/volumenes vistos ni si se aplico RLHF o DPO (no aplica a este tipo de modelo).

El campo de desplazamiento se entrega como una imagen vectorial ITK en milimetros (LPS) sobre la rejilla de la imagen fixed, de modo que SimpleITK y ANTs lo leen directamente como `DisplacementFieldTransform`. Un detalle tecnico relevante del empaquetado MLX: no se ejecuta la optimizacion por instancia de la implementacion original, y las salidas coinciden con `unigradicon-register --io_iterations None`. La variante multiGradICON es la que debe usarse para registro cruzado TC-RM (`run_multigradicon`).

## Capacidades

- Registro deformable 3D de volumenes TC-TC o RM-RM (uniGradICON).
- Registro multimodal TC-RM (multiGradICON).
- Generacion de campo de desplazamiento en formato ITK vector image (LPS, milimetros) sobre la rejilla fixed.
- Registro opcional de etiquetas moving junto con la imagen.
- Compatibilidad con SimpleITK y ANTs como `DisplacementFieldTransform`.
- Ejecucion nativa en MLX sobre Apple Silicon y Metal.
- Integracion mediante CLI `medmlx` y servidor MCP, o mediante la libreria Python `unigradicon-mlx`.

## Casos de uso

- Investigacion en imagenologia oncologica: registrar TC coronales/TAC de distintos pacientes (por ejemplo, casos HCC-TACE-Seg) para comparar anatomias (el ejemplo de la model card registra HCC_064 sobre HCC_063 y superpone la segmentacion hepatica), lo que facilita analisis poblacional y transferencia de anotaciones.
- Transferencia de etiquetas entre estudios: aplicar el campo de desplazamiento a etiquetas moving para obtener segmentaciones en la geometria fixed, util en pipelines de anotacion asistida y control de calidad de datasets.
- Registro multimodal TC-RM: con multiGradICON en el mismo flujo MLX (`run_multigradicon`), alinear estudios de resonancia con TC del mismo sujeto para fusion de informacion anatomica y de tejidos.
- Ejecucion local en portatiles Apple Silicon: apropiado para equipos Mac con Metal sin CUDA, util en entornos de investigacion con Hardware limitado.
- Integracion en flujos ANTs/SimpleITK existentes: al producir un `DisplacementFieldTransform` estandar, el resultado puede encadenarse con herramientas de visualizacion y analisis ya instaladas.
- Automatizacion de estudios de cohortes: el CLI `medmlx run unigradicon` permite procesar lotes de pares de estudios en scripts de investigacion.
- Agentes y automatizacion asistida por MCP: el servidor MCP permite exponer el registro a un cliente de agentes para tareas encadenadas de preprocesado y registro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de metricas (por ejemplo, Dice o foldings) de este empaquetado, y remite a los papers originales (arXiv:2403.05780 y arXiv:2408.00221) para las evaluaciones.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon con Metal (el repositorio declara `mlx`, `apple-silicon`); no se distribuyen pesos para CUDA.
- Python: 3.13 (segun las instrucciones de inicio rapido).
- VRAM/memoria unificada estimada: no disponible; el repositorio ocupa 0,6 GB en disco, sin cifra de memoria de trabajo documentada para volumenes 3D.
- GPU recomendadas: no disponible. No se documentan cifras para A100, H100 ni RTX 4090, ya que el empaquetado esta orientado a Apple Silicon.
- Cabe en equipos consumer Apple Silicon: si se ejecuta mediante MLX/Metal (segun la model card), pero sin requisitos minimos documentados.
- Opciones de despliegue: CLI `medmlx` (`uv tool install --python 3.13 "medmlx[vision,mcp]"`), libreria `unigradicon-mlx>=0.2.0` y descarga de pesos con `huggingface-hub` en la revision fijada `d34d3c86e96ac1f2def6d3abce541fbb96f5a53a`. No se indican vLLM, llama.cpp, Ollama ni TGI (no aplican a este formato).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo de tarea | Contexto/entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MedMLX/unigradicon-mlx | Registro deformable 3D TC/RM, ejecucion MLX | Volumenes 3D (resolucion no disponible) | Apache-2.0 | Hugging Face, libreria `unigradicon-mlx` | Conversion a SafeTensors de los pesos originales |
| uniGradICON (uncbiag) | Registro deformable 3D unimodal | Volumenes 3D | No disponible en la informacion | Repositorio GitHub original | Modelo original; referencia de los papers arXiv:2403.05780 |
| multiGradICON (uncbiag) | Registro multimodal TC-RM | Volumenes 3D | No disponible en la informacion | Repositorio GitHub y papers arXiv:2408.00221 | Variante multimodal; en MedMLX se invoca con `run_multigradicon` |

No se dispone de datos en la informacion proporcionada sobre otros modelos comparables (por ejemplo, sintetizadores o paquetes de registro clasicos) ni sobre sus parametros, contexto o rendimiento numerico.

## Limitaciones y advertencias

- Uso previsto exclusivamente de investigacion y educacion; la model card indica que no esta validado para uso clinico.
- No se ejecuta la optimizacion por instancia de la implementacion original: los resultados equivalen a `unigradicon-register --io_iterations None`, lo que puede diferir de los obtenidos en el pipeline original completo.
- Este repositorio solo convierte los pesos originales a SafeTensors para MLX; la autoria y las garantias sobre los pesos corresponden a los autores originales (UNC Chapel Hill).
- Dependencia de Apple Silicon y Metal: no hay soporte documentado para CUDA u otros aceleradores en este empaquetado.
- Idioma declarado: ingles en metadatos; la tarea es de imagen, pero la documentacion no reporta validacion multilingue.
- No se documentan sesgos, tasas de alucinacion (no aplica a un modelo de imagen) ni limites de resolucion o de tamano de volumen.
- Restricciones de licencia: Apache-2.0 en los pesos, con avisos adicionales en el archivo NOTICE; debe revisarse NOTICE antes de redistribuir.
- Fijar la revision de descarga (`d34d3c86e96ac1f2def6d3abce541fbb96f5a53a`) para reproducibilidad, segun las instrucciones del autor.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/unigradicon-mlx
- Pagina del modelo en MedMLX: https://medmlx.org/models/unigradicon-mlx/
- Modelos MedMLX: https://medmlx.org/models/
- Primeros pasos con MedMLX: https://medmlx.org/get-started/
- GitHub de este empaquetado: https://github.com/MedMLX/unigradicon-mlx
- Documentacion y ejecucion: https://github.com/MedMLX/unigradicon-mlx/blob/main/README.md#run
- Repositorio original uniGradICON: https://github.com/uncbiag/uniGradICON
- Paper uniGradICON (MICCAI 2024): https://arxiv.org/abs/2403.05780
- Paper multiGradICON: https://arxiv.org/abs/2408.00221
- Paper MedMLX (medRxiv 2026): https://doi.org/10.64898/2026.10.28.26366762
- Archivo de licencia: https://huggingface.co/MedMLX/unigradicon-mlx/blob/main/LICENSE
- Avisos: https://huggingface.co/MedMLX/unigradicon-mlx/blob/main/NOTICE
- Arbol de archivos: https://huggingface.co/MedMLX/unigradicon-mlx/tree/main
- Dataset de ejemplo HCC-TACE-Seg (TCIA, CC BY 4.0): https://doi.org/10.7937/TCIA.5FNA-0924
