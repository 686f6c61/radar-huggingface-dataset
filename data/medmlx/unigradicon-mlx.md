# MedMLX/unigradicon-mlx

## Resumen

uniGradICON es un modelo fundacional para registro deformable de imagenes medicas 3D (TC y RM), desarrollado originalmente por Lin Tian, Basar Demir, Hastings Greer, Marc Niethammer y coautores en la University of North Carolina at Chapel Hill. Resuelve el problema de la correspondencia espacial entre dos volumenes 3D, ya sea dentro de una misma modalidad o entre TC y RM (esta ultima variante se denomina multiGradICON), produciendo un campo de desplazamiento denso y la imagen registrada.

Este repositorio, mantenido por MedMLX, no contiene pesos nuevos: es una conversion de los checkpoints originales a SafeTensors para su ejecucion nativa con MLX sobre Apple Silicon (Metal), con Python 3.13. El repo ocupa 0,6 GB, lo que sugiere un modelo compacto de tipo red neuronal convolucional o híbrida, aunque la model card no detalla la arquitectura exacta ni el numero de parametros.

Su relevancia actual radica en que permite ejecutar registro de imagenes medicas 3D en hardware de consumo Apple (Mac con chip M-series) sin GPU dedicada, algo poco habitual en este dominio, donde las herramientas clasicas (ANTs, SimpleITK) o los modelos de investigacion suelen requerir CUDA. La licencia Apache-2.0 y la disponibilidad del campo de desplazamiento en formato compatible con ITK/ANTs facilitan su integracion en pipelines de investigacion existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de registro deformable 3D; la model card no especifica la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision 3D, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en SafeTensors para MLX; no se documentan cuantizaciones) |
| Idiomas soportados | en (etiqueta de la model card; el modelo no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | SafeTensors (conversion desde los checkpoints originales de uniGradICON para MLX) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Se sabe que uniGradICON es un modelo fundacional de registro deformable 3D que opera sobre volumenes de TC y RM, y que multiGradICON extiende la capacidad al registro multimodal TC-RM. El modelo produce como salida un campo de desplazamiento (displacement field) en formato ITK vector image en milimetros LPS sobre la rejilla de la imagen fija, que SimpleITK y ANTs interpretan como `DisplacementFieldTransform`.

Los pesos y el entrenamiento son responsabilidad del equipo original (UNC Chapel Hill), documentados en los papers arXiv:2403.05780 (uniGradICON, MICCAI 2024) y arXiv:2408.00221 (multiGradICON). Este repositorio solo realiza la conversion de checkpoints a SafeTensors para MLX. Un detalle tecnico relevante: la optimizacion por instancia (instance optimization) del modelo original no se ejecuta en esta implementacion, por lo que las salidas coinciden con `unigradicon-register --io_iterations None`. No se dispone de informacion sobre numero de tokens, composicion del dataset ni si hubo RLHF/DPO (no aplica a un modelo de vision).

## Capacidades

- Registro deformable de imagenes medicas 3D de TC y RM dentro de una misma modalidad.
- Registro multimodal TC-RM mediante la variante multiGradICON (`run_multigradicon`).
- Entrada: imagen movil y fija en formato NIfTI (`.nii.gz`) mas etiquetas opcionales de la imagen movil.
- Salida: imagen registrada, campo de desplazamiento denso y etiquetas registradas.
- Campo de desplazamiento exportado como ITK vector image en LPS milimetros, compatible con SimpleITK y ANTs.
- Ejecucion nativa en Apple Silicon con Metal via MLX.
- Integracion con CLI y servidor MCP de MedMLX (`medmlx run unigradicon ...`).
- API Python (`run_unigradicon`) para uso programatico.
- No es un modelo de lenguaje: no tiene generacion de texto, tool calling ni razonamiento multi-paso.

## Casos de uso

- Registro intra-modal de TC para planificacion radioterapica: alinear el TC de planificacion con el TC de seguimiento de un paciente usando `run_unigradicon` con `moving_modality=ct` y `fixed_modality=ct`, obteniendo un campo de desplazamiento en formato ANTs que se puede aplicar directamente sobre las estructuras de interes.
- Registro multimodal TC-RM en investigacion oncologica: usar `run_multigradicon` para alinear un TC con una RM del mismo paciente, aprovechando la capacidad multimodal para transferir segmentaciones entre modalidades.
- Propagacion de segmentaciones entre pacientes o estudios: pasar las etiquetas de la imagen movil y obtener las etiquetas registradas en el espacio de la imagen fija, util para construir atlas o comparar anatomias (el ejemplo de la model card registra un TC de higado HCC_064 sobre HCC_063).
- Evaluacion de deformacion anatomica en estudios longitudinales: cuantificar cambios de volumen o desplazamiento de organos entre dos adquisiciones mediante el campo de desplazamiento generado.
- Prototipado en Mac sin GPU dedicada: investigadores que trabajan en un MacBook con chip M-series pueden ejecutar registro 3D localmente con MLX y Metal, sin depender de un servidor CUDA.
- Integracion en pipelines de investigacion existentes: al exportar el campo como `DisplacementFieldTransform` compatible con SimpleITK/ANTs, se puede encadenar con herramientas clasicas de analisis de imagen medica.
- Uso educativo: la model card indica explicitamente que el modelo es para investigacion y educacion, lo que lo hace adecuado para docencia sobre registro deformable con implementaciones nativas en Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon (Metal) con Python 3.13; el repositorio esta etiquetado como `apple-silicon` y `native-mlx`.
- VRAM estimada para inferencia: no disponible; el tamano del repo es de 0,6 GB, lo que da una cota inferior aproximada del espacio de pesos, pero no se documenta el pico de memoria durante el registro de volumenes 3D.
- GPU recomendadas: no disponible; el modelo esta disenado para GPU integradas de Apple Silicon, no para A100/H100/RTX.
- Cabe en consumer GPU: si, en chips Apple M-series (memoria unificada); no se documenta compatibilidad con GPU NVIDIA.
- Opciones de despliegue: MLX nativo, paquete `unigradicon-mlx>=0.1.0`, CLI y servidor MCP de MedMLX (`medmlx[vision,mcp]`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia cualitativa del dominio, existen herramientas clasicas de registro como ANTs o SimpleITK, y el propio modelo original uniGradICON/multiGradICON en su implementacion de referencia (CUDA/PyTorch), pero no hay cifras comparativas en la model card.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedMLX/unigradicon-mlx | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face, MLX |
| uniGradICON original (uncbiag) | no disponible | no aplica | no disponible | no disponible en la informacion | GitHub original |
| multiGradICON original (uncbiag) | no disponible | no aplica | no disponible | no disponible en la informacion | GitHub original |

## Limitaciones y advertencias

- No validado para uso clinico: la model card indica explicitamente "For research and education. Not validated for clinical use."
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling ni agentes; cualquier expectativa en ese sentido es incorrecta.
- La optimizacion por instancia del modelo original no se ejecuta; las salidas coinciden con `unigradicon-register --io_iterations None`, lo que puede implicar menor precision que la configuracion completa del modelo original.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido habitual de modelos generativos de texto; el riesgo en registro es de deformaciones anatomicamente implausibles, no documentado en la model card.
- Limitaciones de idioma: la etiqueta de idioma es `en`, pero el modelo no procesa texto.
- Restricciones de licencia: Apache-2.0 para los pesos de esta conversion; se recomienda revisar los terminos del repositorio original y citar los papers de uniGradICON, multiGradICON y MedMLX.
- Dependencia de hardware: disenado para Apple Silicon con Metal; no se documenta soporte para CUDA u otras plataformas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un proyecto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/unigradicon-mlx
- Pagina del modelo en MedMLX: https://medmlx.org/models/unigradicon-mlx/
- GitHub de la conversion MLX: https://github.com/MedMLX/unigradicon-mlx
- GitHub de MedMLX: https://github.com/MedMLX/medmlx
- Repositorio original uniGradICON: https://github.com/uncbiag/uniGradICON
- Paper uniGradICON: https://arxiv.org/abs/2403.05780
- Paper multiGradICON: https://arxiv.org/abs/2408.00221
- Paper MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Documentacion de ejecucion: https://github.com/MedMLX/unigradicon-mlx/blob/main/README.md#run
- Licencia: https://huggingface.co/MedMLX/unigradicon-mlx/blob/main/LICENSE
- Notices: https://huggingface.co/MedMLX/unigradicon-mlx/blob/main/NOTICE
- Dataset de ejemplo HCC-TACE-Seg: https://doi.org/10.7937/TCIA.5FNA-0924
