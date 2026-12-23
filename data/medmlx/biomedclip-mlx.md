# MedMLX/biomedclip-mlx

## Resumen

BiomedCLIP en formato MLX es una conversion del checkpoint original de Microsoft Research (microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224) realizada por MedMLX para ejecutarse de forma nativa en Apple Silicon mediante el framework MLX. Se trata de un modelo multimodal de tipo CLIP especializado en imagenes medicas 2D y texto biomedico, que proyecta ambas modalidades a un espacio de embeddings comun para permitir clasificacion de imagenes zero-shot, recuperacion imagen-texto y calculo de probabilidades de descripcion por imagen.

El modelo combina un codificador visual ViT-Base/16 a resolucion 224 px con un codificador de texto PubMedBERT con ventana de 256 tokens, sumando 195.902.721 parametros en total. Su relevancia actual radica en que permite ejecutar inferencia medica multimodal localmente en portatiles y equipos Apple Silicon sin GPU dedicada ni conexion a la nube, algo critico para datos clinicos sensibles. La licencia es MIT, aunque el autor original desaconseja explicitamente su despliegue clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP dual-encoder: ViT-Base/16 (224 px) + PubMedBERT (256 tokens) |
| Parametros totales | 195.902.721 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens de texto; imagenes 2D de 224x224 px |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF documentadas) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura CLIP de dos torres: un transformer visual ViT-Base con parches de 16x16 px sobre imagenes de 224x224 y un codificador de texto PubMedBERT con longitud maxima de 256 tokens. Ambos encoders generan embeddings normalizados en un espacio compartido, de modo que la similitud coseno entre embedding de imagen y embedding de texto sirve como puntuacion de correspondencia. La prediccion final es una distribucion de probabilidad softmax sobre el conjunto de descripciones proporcionadas por el usuario en cada consulta.

Segun la model card, el entrenamiento original de BiomedCLIP se realizo sobre quince millones de pares imagen-texto de dominio biomedico (paper NEJM AI, doi:10.1056/AIoa2400640). Esta ficha corresponde unicamente a la conversion del checkpoint y del vocabulario a SafeTensors para MLX en Apple Silicon; MedMLX no ha reentrenado los pesos. No se documentan en la informacion disponible detalles sobre RLHF, DPO ni tecnicas de decodificacion especulativa (no aplicables a un modelo de embeddings).

## Capacidades

- Clasificacion de imagenes medicas zero-shot: asigna probabilidades a un conjunto arbitrario de descripciones textuales por imagen.
- Generacion de embeddings de imagen y de texto en un espacio comun, aptos para busqueda semantica y recuperacion.
- Recuperacion imagen-texto y texto-imagen dentro de un corpus biomedico.
- Procesamiento de imagenes 2D de 8 bits (radiografias, cortes de TAC o RMN previamente ventaneados, histopatologia).
- Ejecucion nativa en Apple Silicon via MLX con aceleracion Metal.
- Integracion con CLI y servidor MCP de MedMLX para flujos automatizados.
- Soporte de tool calling / function calling: no disponible (no es un modelo generativo).
- Capacidades de agente y razonamiento multi-paso: no disponibles.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Triaje de radiografias en investigacion: dado un conjunto de etiquetas ("chest X-ray", "brain MRI", "histopathology slide"), el modelo devuelve la probabilidad de cada una por imagen, util para prefiltrar estudios antes de revision humana.
- Recuperacion de casos similares en un archivo hospitalario de investigacion: se indexan embeddings de imagen y de informes, y se consulta por texto para localizar estudios comparables sin salir del portatil.
- Anotacion asistida de datasets: los embeddings permiten agrupar imagenes por similitud y proponer descripciones candidatas para revision del anotador.
- Control de calidad de pipelines de imagen medica: detectar imagenes que no corresponden a la modalidad esperada comparando su embedding con descripciones de referencia.
- Prototipado en portatil Apple Silicon: al ejecutarse con MLX y ocupar 0,8 GB en disco, permite experimentar con modelos multimedicos medicos en un MacBook sin GPU dedicada ni datos que salgan del equipo.
- Filtrado previo en estudios de cohorte: clasificar rapidamente grandes lotes de cortes 2D contra un vocabulario cerrado de hallazgos o modalidades antes de un analisis mas costoso.
- Demostraciones docentes y cursos de IA medica: el modelo sirve para ilustrar aprendizaje contrastivo y clasificacion zero-shot con ejemplos reales de ISIC, OpenNeuro o TCIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada para inferencia: aproximadamente 0,8 GB en disco para pesos en fp32 segun el tamano del repo; en memoria el consumo es del orden de 1 a 2 GB, dependiendo del lote de imagenes.
- GPU recomendadas: Apple Silicon con Metal (serie M1 o superior); no requiere GPU NVIDIA.
- Cabe en GPU de consumo: si, en cualquier Mac con chip Apple Silicon; no se documenta soporte para CUDA en esta conversion.
- Opciones de despliegue: libreria `biomedclip-mlx` (Python 3.13), CLI `medmlx` con servidor MCP, y ejecucion directa desde Python con `run(image_paths=..., texts=..., output_dir=...)`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| MedMLX/biomedclip-mlx (esta ficha) | 195,9 M | 256 tokens de texto; 224x224 px | MIT | Hugging Face, MLX nativo |
| microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224 | 195,9 M | 256 tokens de texto; 224x224 px | MIT | Hugging Face, PyTorch |
| CLIP general (ViT-B/16) | ~150 M | 77 tokens de texto; 224x224 px | MIT | Hugging Face, PyTorch |

La diferencia principal frente al checkpoint original de Microsoft es el runtime: esta version usa MLX y safetensors en lugar de PyTorch, con pesos equivalentes. Frente a CLIP generico, BiomedCLIP esta entrenado sobre corpus biomedico y dispone de una ventana de texto mayor (256 frente a 77 tokens), lo que permite descripciones clinicas mas largas.

## Limitaciones y advertencias

- Uso previsto de investigacion: la model card original de Microsoft desaconseja el despliegue clinico; no debe usarse para diagnostico ni decision medica sin validacion externa.
- Solo admite imagenes 2D de 8 bits; las radiografias de 16 bits y los volumenes de TAC o RMN deben convertirse o ventanearse antes.
- Las probabilidades son relativas al conjunto de descripciones proporcionado en cada consulta; no son probabilidades calibradas absolutas.
- Idioma limitado al ingles: las descripciones en castellano no estan soportadas de forma fiable.
- Ventana de texto de 256 tokens: descripciones o informes mas largos se truncan.
- Riesgo de sesgo y de falsos positivos en modalidades o hallazgos poco representados en los quince millones de pares de entrenamiento; no se documentan evaluaciones de sesgo en la informacion disponible.
- Licencia MIT en esta conversion, pero deben respetarse las condiciones y avisos del modelo base de Microsoft (archivo NOTICE incluido en el repositorio).
- No es un modelo generativo: no produce texto ni respuestas conversacionales, solo embeddings y puntuaciones.
- Descargas muy bajas (56) y sin likes en el momento de la consulta: ecosistema incipiente y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/biomedclip-mlx
- Modelo base: https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224
- Pagina del modelo en MedMLX: https://medmlx.org/models/biomedclip-mlx/
- Guia de inicio de MedMLX: https://medmlx.org/get-started/
- Repositorio GitHub: https://github.com/MedMLX/biomedclip-mlx
- Repositorio MedMLX: https://github.com/MedMLX/medmlx
- Paper original (NEJM AI): https://doi.org/10.1056/AIoa2400640
- Paper original (arXiv): https://arxiv.org/abs/2303.00915
- Paper MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- MedMLX en medRxiv: https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Licencia: https://huggingface.co/MedMLX/biomedclip-mlx/blob/main/LICENSE
- Avisos legales: https://huggingface.co/MedMLX/biomedclip-mlx/blob/main/NOTICE
- Archivos del repositorio: https://huggingface.co/MedMLX/biomedclip-mlx/tree/main
