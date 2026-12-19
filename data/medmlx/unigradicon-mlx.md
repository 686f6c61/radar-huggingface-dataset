# MedMLX/unigradicon-mlx

## Resumen

uniGradICON es un modelo fundacional de registro deformable de imagen médica desarrollado originalmente por Lin Tian, Basar Demir, Hastings Greer, Marc Niethammer y colaboradores en la Universidad de Carolina del Norte en Chapel Hill. Resuelve el problema de alinear dos volúmenes 3D (TC o RM) mediante un campo de desplazamiento denso, tanto dentro de una misma modalidad como entre TC y RM en el caso de la variante multiGradICON. El repositorio MedMLX/unigradicon-mlx es una conversión de los checkpoints originales a SafeTensors para ejecutarse de forma nativa con MLX sobre Apple Silicon.

La relevancia actual del modelo radica en que permite ejecutar registro deformable 3D en hardware de consumo (Mac con chip de la serie M) sin depender de GPUs de datacenter, algo poco habitual en pipelines de imagen médica. El repositorio ocupa 0,6 GB y se distribuye con licencia Apache-2.0, aunque el propio autor indica que está pensado para investigación y educación y no está validado para uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de registro deformable 3D (uniGradICON / multiGradICON); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de idioma del repo; el modelo procesa imagenes, no texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | SafeTensors (conversion MLX de los checkpoints originales) |

## Arquitectura y entrenamiento

uniGradICON es un modelo fundacional para registro de imagen médica que estima un campo de desplazamiento deformable entre un volumen "moving" y un volumen "fixed". La variante multiGradICON extiende la capacidad al registro multimodal (por ejemplo, TC a RM). El repositorio MedMLX no modifica los pesos ni la arquitectura: únicamente convierte los checkpoints publicados por el equipo de UNC a SafeTensors para su ejecución con MLX en Apple Silicon.

No se dispone en la información proporcionada de detalles sobre el número de parámetros, la composición del dataset de entrenamiento, el número de tokens o volúmenes vistos, ni sobre si se empleó algún esquema de optimización específico. La model card indica que la optimización de instancia del repositorio original no se ejecuta en esta conversión: las salidas equivalen a `unigradicon-register --io_iterations None`.

## Capacidades

- Registro deformable 3D de volúmenes TC y RM dentro de una misma modalidad.
- Registro multimodal TC a RM mediante la variante multiGradICON.
- Generación de campo de desplazamiento en formato ITK vector image en milímetros LPS sobre la rejilla del volumen fijo.
- Propagación de etiquetas (labels) del volumen moving al espacio del fixed.
- Salida compatible con SimpleITK y ANTs como `DisplacementFieldTransform`.
- Ejecución nativa en Apple Silicon mediante Metal y MLX.
- Integración con la CLI de MedMLX y con un servidor MCP.
- No dispone de capacidades de texto, razonamiento, código, tool calling conversacional ni visión general: es un modelo específico de registro de imagen médica.

## Casos de uso

- Planificación de radioterapia: alinear TC de planificación con TC de seguimiento para transferir contornos de órganos de riesgo entre estudios, aprovechando la propagación de etiquetas del modelo.
- Estudios longitudinales de oncología: registrar TC de un paciente en distintas fechas para cuantificar cambios de volumen tumoral, usando el campo de desplazamiento para análisis deformable.
- Fusión TC-RM: con multiGradICON, alinear una RM diagnóstica con la TC de referencia para superponer información de tejidos blandos sobre la anatomía ósea.
- Investigación en imagen médica en Mac: ejecutar pipelines de registro en un MacBook con chip M sin acceso a GPU de datacenter, útil para prototipado y docencia.
- Análisis de cohortes: registrar volúmenes de distintos sujetos a una plantilla común (como en el ejemplo HCC_064 a HCC_063 de la model card) para estudios poblacionales.
- Integración en flujos con MCP: usar el servidor MCP de MedMLX para exponer el registro como herramienta invocable desde agentes o asistentes de investigación.
- Preprocesado para segmentación: generar volúmenes alineados antes de pasar por modelos de segmentación que asumen anatomía normalizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: no disponible de forma explícita; el repo ocupa 0,6 GB en disco, por lo que la huella en memoria es moderada, pero no se indica el pico durante la inferencia.
- Hardware objetivo: Apple Silicon con Metal (chips de la serie M).
- GPU recomendadas: no aplica GPU dedicada; el modelo está pensado para ejecutarse en Mac con chip Apple Silicon.
- Cabe en hardware de consumo: sí, en equipos Apple Silicon; no se indica compatibilidad con CUDA ni con GPUs NVIDIA.
- Opciones de despliegue: paquete `unigradicon-mlx` (Python 3.13), CLI de MedMLX y servidor MCP de MedMLX. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Ejecucion |
|---|---|---|---|---|---|
| uniGradICON (MedMLX) | Registro deformable 3D | no disponible | no aplica | Apache-2.0 | MLX en Apple Silicon |
| uniGradICON (UNC original) | Registro deformable 3D | no disponible | no aplica | no disponible en la informacion | PyTorch (GPU) |
| multiGradICON (UNC original) | Registro multimodal 3D | no disponible | no aplica | no disponible en la informacion | PyTorch (GPU) |

No se dispone de datos de parámetros ni de rendimiento de los modelos originales en la información proporcionada, por lo que la comparativa se limita a la disponibilidad y al entorno de ejecución.

## Limitaciones y advertencias

- No validado para uso clínico: la model card indica explícitamente que es para investigación y educación.
- La optimización de instancia del repositorio original no se ejecuta; las salidas equivalen a `--io_iterations None`, lo que puede diferir de los resultados del pipeline completo.
- Solo ejecutable en Apple Silicon con MLX; no hay soporte indicado para CUDA.
- El modelo procesa imágenes, no texto: no tiene capacidades de lenguaje, razonamiento ni tool calling conversacional.
- Riesgo de alucinación: no aplica en el sentido habitual; el riesgo relevante es un campo de desplazamiento incorrecto en casos fuera de distribución.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la advertencia de "no validado para uso clínico" debe respetarse en producción sanitaria.
- El repositorio es una conversión de terceros (MedMLX); los pesos y la autoría original corresponden a UNC.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/unigradicon-mlx
- Pagina del modelo en MedMLX: https://medmlx.org/models/unigradicon-mlx/
- GitHub MedMLX: https://github.com/MedMLX/unigradicon-mlx
- GitHub MedMLX CLI: https://github.com/MedMLX/medmlx
- Repositorio original UNC: https://github.com/uncbiag/uniGradICON
- Paper uniGradICON: https://arxiv.org/abs/2403.05780
- Paper multiGradICON: https://arxiv.org/abs/2408.00221
- Paper MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Licencia: https://huggingface.co/MedMLX/unigradicon-mlx/blob/main/LICENSE
- Notices: https://huggingface.co/MedMLX/unigradicon-mlx/blob/main/NOTICE
- Dataset HCC-TACE-Seg: https://doi.org/10.7937/TCIA.5FNA-0924
