# MedMLX/medsam2-ct-lesion-mlx

## Resumen

MedMLX/medsam2-ct-lesion-mlx es una conversión a MLX del checkpoint de segmentación de lesiones en TC de MedSAM2, el modelo desarrollado por Jun Ma, Bo Wang y colaboradores (WangLab) para segmentar cualquier estructura en imágenes médicas 3D y vídeo. No se trata de un modelo nuevo ni de un reentrenamiento: MedMLX repaqueta los pesos originales de wanglab/MedSAM2 en safetensors compatibles con MLX para su ejecución sobre Apple Silicon, aprovechando Metal como backend de cómputo.

El modelo resuelve la segmentación interactiva de lesiones en volúmenes de tomografía computarizada: el usuario proporciona una caja delimitadora (box prompt) sobre un corte concreto y el modelo propaga la máscara a lo largo de los cortes adyacentes, lo que reduce drásticamente el trabajo manual de delineación. Es relevante para investigación en imagen médica porque permite ejecutar un segmentador 3D especializado en equipos de sobremesa con chip de Apple, sin depender de GPUs de centro de datos.

La ficha corresponde a un único checkpoint (lesiones en TC) del conjunto de cinco que distribuye MedMLX (TC, lesión hepática en RM, corazón en ecografía y los generales 2411/latest). El repositorio ocupa 0,2 GB y la librería declarada es mlx. Los detalles de arquitectura y entrenamiento provienen del modelo original MedSAM2, ya que esta conversión no introduce cambios en la red.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Segmentador de imágenes médicas basado en el paradigma SAM 2 (no disponible el detalle exacto de bloques en la información proporcionada) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación, no de texto); ventana de propagación configurable por rango de cortes |
| Tipos de cuantización | no disponible (pesos en safetensors MLX; no se documentan variantes cuantizadas) |
| Idiomas soportados | en (inglés) |
| Licencia | cc-by-sa-4.0 (con declaración adicional del autor original de uso solo para investigación y educación) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de MedSAM2, presentada en arXiv:2504.03600, que adapta el paradigma de Segment Anything 2 a imágenes médicas 3D y vídeo. El flujo de inferencia es promptable: se recibe un volumen (por ejemplo, NIfTI) junto con una caja en píxeles sobre un corte concreto y el modelo genera la máscara de la lesión, propagándola hacia delante, hacia atrás o en ambas direcciones dentro de un rango de cortes especificado. La coordenada `frame_index` opera sobre el tercer eje del vóxel y las coordenadas de la caja sobre los dos primeros.

Esta conversión concreta no incluye reentrenamiento: MedMLX transforma los pesos publicados por WangLab (revisión e4a6f35edd7e091619cbc0750f462f1574e23955) a safetensors MLX. Por tanto, los datos de entrenamiento, el número de tokens o volúmenes vistos y las técnicas de ajuste fino (si las hubo) son los del modelo original y no se detallan en la información proporcionada. La innovación de esta variante es puramente de despliegue: ejecución en Apple Silicon con Metal y Python 3.13, con descarga de pesos fijada a una revisión concreta.

## Capacidades

- Segmentación interactiva de lesiones en TC guiada por caja delimitadora (box prompt) sobre un corte.
- Propagación de máscaras en 3D a lo largo de los cortes, en dirección anterógrada, retrógrada o ambas, con rango de cortes configurable.
- Procesamiento de volúmenes médicos en formato NIfTI (`.nii.gz`) y salida de máscaras en un directorio de resultados.
- Integración con la CLI de MedMLX y con su servidor MCP, lo que permite invocarlo desde flujos automatizados o asistentes.
- Uso como paquete Python independiente (`medsam2_mlx`) con función `run()` parametrizable.
- Ejecución local en hardware Apple Silicon mediante MLX y Metal.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling genérico ni capacidades multilingües más allá del inglés en la documentación.

## Casos de uso

- Delineación asistida de lesiones en estudios de TC: el investigador marca con una caja la lesión en un corte axial y el modelo propaga la máscara varios cortes arriba y abajo, reduciendo el tiempo de anotación manual en estudios de volumetría.
- Creación de datasets de segmentación para entrenamiento de otros modelos: uso del modelo como anotador previo que un experto revisa y corrige, acelerando la generación de ground truth en grandes cohortes.
- Investigación en radiómica: extracción de máscaras de lesión para calcular características de forma y textura sobre volúmenes segmentados de forma reproducible.
- Validación de pipelines de imagen médica en local: al ejecutarse en Apple Silicon, permite a grupos sin acceso a GPU de centro de datos probar y depurar flujos de segmentación en portátiles o equipos de sobremesa Mac.
- Docencia y formación en imagen médica: demostraciones interactivas de segmentación promptable en 3D con volúmenes de ejemplo, sin infraestructura de servidor.
- Prototipado de herramientas clínicas de investigación: integración vía MCP o CLI en asistentes que automaticen la segmentación de una lesión a partir de una caja indicada por el usuario.
- Seguimiento longitudinal en investigación: segmentación consistente de la misma lesión en estudios sucesivos para medir cambios de volumen, siempre en contexto de estudio y no clínico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon (MLX con backend Metal); no está pensado para CUDA ni para CPU x86 en esta distribución.
- VRAM/unified memory estimada: no disponible de forma explícita; el repositorio de pesos ocupa 0,2 GB, por lo que el modelo completo cabe holgadamente en la memoria unificada de cualquier Mac moderno, aunque el consumo real depende del tamaño del volumen y del rango de cortes propagados.
- GPU recomendadas: no aplica en el sentido habitual; se ejecuta sobre chips Apple (M-series). No se documentan requisitos para A100, H100 o RTX 4090 en esta conversión.
- ¿Cabe en GPU de consumo? Sí, en el sentido de que está diseñado para hardware de consumo Apple; no se indica compatibilidad con GPUs NVIDIA de consumo.
- Opciones de despliegue: CLI `medmlx` (con extras `segment,mcp`), paquete Python `medsam2-mlx>=0.5.1` y servidor MCP de MedMLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MedMLX/medsam2-ct-lesion-mlx | Segmentación médica 3D (MLX) | Volumen TC + box prompt | cc-by-sa-4.0 con restricción de investigación del original | Hugging Face, 27 descargas | Conversión sin reentrenamiento; solo Apple Silicon |
| wanglab/MedSAM2 | Segmentación médica 3D (original) | Volumen TC/RM/eco + prompts | cc-by-sa-4.0 con restricción de investigación | Hugging Face | Modelo fuente; pesos originales, requiere framework distinto de MLX |
| MedMLX/medsam2-mlx (conjunto) | Segmentación médica 3D (MLX) | Cinco checkpoints (TC, RM hepática, eco cardiaca, generales) | cc-by-sa-4.0 | Hugging Face | Misma conversión, paquete completo de checkpoints |

No se dispone de datos de benchmarks que permitan comparar rendimiento numérico con alternativas.

## Limitaciones y advertencias

- No validado para uso clínico: la model card indica explícitamente que es para investigación y educación.
- Ambigüedad de licencia: CC-BY-SA-4.0 permite uso comercial, pero el autor original declara que los pesos solo pueden usarse para investigación y educación; la fuente no aclara cómo se relacionan ambas afirmaciones y ambas se preservan.
- Obligaciones de atribución y share-alike: al compartir derivados hay que citar a los autores de MedSAM2, enlazar la fuente y la licencia, identificar cambios y mantener los términos de compartir igual.
- Dependencia de hardware: solo funciona en Apple Silicon con MLX; no es portable a CUDA sin otra conversión.
- Dependencia de prompt: requiere que el usuario proporcione una caja correcta; una caja mal situada condiciona toda la propagación.
- Sensibilidad al rango de cortes: la calidad de la propagación puede degradarse fuera del rango configurado o en anatomías con cambios bruscos entre cortes.
- Idioma: documentación y etiquetas solo en inglés.
- Riesgo de errores de segmentación en lesiones de bajo contraste, bordes difusos o artefactos; requiere revisión experta.
- No se documentan sesgos demográficos ni de adquisición en la información proporcionada, pero al ser un modelo médico entrenado con datos limitados, la generalización a otras poblaciones o protocolos no está garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/medsam2-ct-lesion-mlx
- Página del modelo en MedMLX: https://medmlx.org/models/medsam2-mlx/
- GitHub de la conversión: https://github.com/MedMLX/medsam2-mlx
- Documentación de ejecución: https://github.com/MedMLX/medsam2-mlx/blob/main/README.md#run
- CLI y servidor MCP de MedMLX: https://github.com/MedMLX/medmlx
- Modelo original en Hugging Face: https://huggingface.co/wanglab/MedSAM2
- Repositorio original: https://github.com/bowang-lab/MedSAM2
- Paper original (arXiv): https://arxiv.org/abs/2504.03600
- Paper de MedMLX (medRxiv): https://doi.org/10.64898/2026.10.28.26366762
- Conjunto completo de checkpoints MLX: https://huggingface.co/MedMLX/medsam2-mlx
- Archivos del repositorio: https://huggingface.co/MedMLX/medsam2-ct-lesion-mlx/tree/main
