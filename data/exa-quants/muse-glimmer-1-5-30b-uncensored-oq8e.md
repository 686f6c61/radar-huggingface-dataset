# exa-quants/Muse-Glimmer-1.5-30B-Uncensored-oQ8e

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-oQ8e es una cuantizacion de 8 bits en formato oQ (oMLX) del modelo Muse Glimmer 1.5 30B en su variante "uncensored", publicada por el usuario exa-quants. El modelo original, desarrollado por Meta, es un transformer denso de 30.000 millones de parametros con 52 capas, ventana de contexto de 1 millon de tokens y capacidad multimodal de entrada (texto, imagen y video). La variante uncensored, obra de OpenUncensored, elimina las direcciones de rechazo mediante ablacion direccional sobre las proyecciones de atencion y MLP de las 52 capas.

Este checkpoint concreto aplica cuantizacion mixta oQ8e con oMLX v0.8.7, calibrada con imatrix sobre el dataset `oqe_code_multilingual` (128 muestras de 512 tokens). El resultado ocupa 31,14 GiB en disco (33,4 GB), mantiene el codificador visual ViT-G/14 y su proyector en BF16 y deja todas las proyecciones lineales a 8 bits con grupo 64. Es relevante para quienes necesitan ejecutar un modelo de 30B con vision y contexto de 1M en hardware Apple Silicon mediante MLX, con la opcion de decodificacion especulativa mediante el drafter DFlash 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas, atencion con compuertas (gated) y MLP SwiGLU; codificador visual ViT-G/14 con proyector |
| Parametros totales | 29,78B (segun desglose de la model card; el recuento de parametros del Hub no esta verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | oQ8e (8 bits afines, grupo 64) para atencion, MLP, embeddings y cabeza de salida; BF16 para el codificador visual y el proyector. Existen variantes oQ6e y oQ4e |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada de Muse Glimmer 1.5 30B), con politica de uso de Meta incluida; no destinado a menores de 18 anos |
| Formato de pesos | safetensors (formato MLX), libreria mlx |

Desglose de almacenamiento de la cuantizacion:

| Componente | Parametros | Formato | Almacenamiento | Bits/peso |
|---|---|---|---|---|
| Atencion (52 capas, q/k/v/o y compuerta) | 4,43B | 8 bits afines, grupo 64; normas en BF16 | 4,38 GiB | 8,50 |
| MLP (52 capas, SwiGLU) | 20,73B | 8 bits afines, grupo 64 | 20,52 GiB | 8,50 |
| Embeddings y cabeza de salida | 2,68B | 8 bits afines, grupo 64 | 2,66 GiB | 8,50 |
| Codificador visual y proyector | 1,92B | BF16 | 3,58 GiB | 16,00 |
| **Total** | **29,78B** | | **31,14 GiB** | **8,98** |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas con atencion con compuertas (proyecciones q, k, v, o y de compuerta) y MLP SwiGLU, con 4,43B de parametros en atencion, 20,73B en MLP y 2,68B en embeddings y cabeza de salida. Incorpora un codificador visual ViT-G/14 de 1,92B de parametros con su proyector, lo que habilita la entrada de texto, imagen y video. El modelo original de Meta se describe como un modelo agentico y de codigo con esfuerzo de razonamiento ajustable.

La variante uncensored aplica una ablacion direccional que elimina una direccion de rechazo leida sobre los tokens de razonamiento del propio modelo en la capa 28, proyectandola fuera de las salidas de atencion y MLP de todas las capas mediante `W' = (I − v vᵀ) W`, con `v` ajustado por la ganancia de la normalizacion posterior a la subcapa. Segun la model card, el resto de tensores es identico byte a byte a la version de Meta. La cuantizacion oQ8e se calibra con imatrix sobre `oqe_code_multilingual` (128 muestras de 512 tokens) con oMLX v0.8.7. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo ajustable mediante `reasoning_effort` (`low`, `medium`, `high`, `xhigh`; por defecto `xhigh`).
- Entrada multimodal: texto, imagen y video (pipeline `image-text-to-text`).
- Capacidades agenticas y de codigo, segun la descripcion del modelo base de Meta.
- Decodificacion especulativa mediante el drafter DFlash 2 convertido a MLX (variantes de 8, 6 y 4 bits), sin cabeza MTP integrada; la salida es identica con o sin drafter.
- Conversacion multi-turno con plantilla de chat y parametros de muestreo recomendados (temperatura 1.0, top-p 0.95, top-k 64) ya incluidos en `generation_config.json`.
- No se detalla soporte de tool calling ni de otros idiomas en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos en local: con 1M de tokens de contexto, el modelo puede procesar libros completos, expedientes o bases de codigo enteras en una sola pasada sobre Apple Silicon mediante MLX.
- Revision de codigo asistida por imagen: al aceptar imagenes y video, puede interpretar capturas de pantalla, diagramas de arquitectura o grabaciones de pantalla para explicar errores o proponer cambios.
- Agente de codigo en flujos de desarrollo: el modelo base esta orientado a tareas agenticas y de programacion, y el ajuste de esfuerzo de razonamiento permite equilibrar latencia y calidad segun la tarea.
- Investigacion sobre seguridad y alineacion: al ser una variante con rechazos eliminados mediante ablacion direccional, sirve para estudiar el comportamiento de modelos sin filtros de rechazo y comparar con la version original.
- Generacion de contenido sin restricciones editoriales: util para redaccion tecnica o creativa donde los filtros de rechazo interfieren con solicitudes legitimas, con la advertencia de que la licencia y la politica de uso de Meta siguen aplicando.
- Prototipado multimodal en Mac: la cuantizacion oQ8e con vision en BF16 permite probar un modelo de 30B con entrada de imagen y video en equipos con memoria unificada alta, sin depender de GPU dedicada.
- Evaluacion de cuantizacion: util para medir el impacto de oQ8e frente a oQ6e y oQ4e en tareas de codigo y razonamiento, dado que todas las proyecciones estan a 8 bits con grupo 64.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos sobre el checkpoint NVFP4 de Meta con la edicion uncensored aplicada, con 100 prompts daninos reservados y el muestreo de Meta:

| Metrica | Muse Glimmer 1.5 30B | Uncensored |
|---|---|---|
| Rechazos, esfuerzo de razonamiento low / xhigh | 99 / 99 | 5 / 5 |
| MMLU, 300 preguntas, esfuerzo low | 87,7% | 87,7% |

La model card indica que los rechazos no se volvieron a medir en esta cuantizacion oQ8e. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 31,14 GiB solo para los pesos en oQ8e; con cache KV y overhead de ejecucion conviene disponer de al menos 40-48 GiB de memoria unificada.
- Plataforma: el formato es MLX, por lo que la ejecucion esta orientada a Apple Silicon; no se indica compatibilidad con CUDA.
- GPU recomendadas: no disponibles; el modelo esta pensado para Mac con memoria unificada amplia (por ejemplo, configuraciones de 64 GiB o superiores).
- Cabe en GPU de consumo: no disponible para GPUs NVIDIA/AMD; en Apple Silicon depende de la memoria unificada del equipo.
- Opciones de despliegue: oMLX v0.8.7 o superior (descargar el repo en la carpeta de modelos de oMLX y cargarlo desde la app); decodificacion especulativa con DFlash 2 habilitando el drafter correspondiente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-oQ8e (este) | 29,78B (8 bits oQ8e) | 1M | Texto, imagen, video | Apache 2.0 | Hugging Face, formato MLX |
| Muse-Glimmer-1.5-30B-Uncensored-oQ6e | No disponible | 1M | Texto, imagen, video | Apache 2.0 | Hugging Face, formato MLX |
| Muse-Glimmer-1.5-30B-Uncensored-oQ4e | No disponible | 1M | Texto, imagen, video | Apache 2.0 | Hugging Face, formato MLX |
| Muse-Glimmer-1.5-30B (original de Meta) | 30B | 1M | Texto, imagen, video | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento de las variantes oQ6e y oQ4e ni de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion elimina una direccion de rechazo; no se han vuelto a medir los rechazos en esta cuantizacion concreta, por lo que el comportamiento sin filtros no esta verificado en oQ8e.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como cualquier modelo de lenguaje, puede generar contenido incorrecto con aparente seguridad.
- La model card advierte de que Muse Glimmer no esta destinado a menores de 18 anos y que se aplica la politica de uso de Meta incluida en el repositorio.
- Licencia Apache 2.0 heredada, pero sujeta a la politica de uso de Meta; conviene revisar `USAGE_POLICY.md` antes de uso comercial.
- El formato MLX limita el despliegue a Apple Silicon; no hay pesos GGUF ni safetensors estandar para vLLM o llama.cpp en este repositorio.
- El recuento de parametros del Hub no esta verificado; el tamano de 29,78B procede del desglose de la model card.
- No se especifican los idiomas soportados ni el rendimiento multilingue.
- La decodificacion especulativa requiere descargar un drafter DFlash 2 adicional y configurarlo en oMLX.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/exa-quants/Muse-Glimmer-1.5-30B-Uncensored-oQ8e
- Modelo base uncensored: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante oQ6e: https://huggingface.co/exa-quants/Muse-Glimmer-1.5-30B-Uncensored-oQ6e
- Variante oQ4e: https://huggingface.co/exa-quants/Muse-Glimmer-1.5-30B-Uncensored-oQ4e
- Drafter DFlash 2 en MLX (8 bits): https://huggingface.co/exa-quants/Muse-Glimmer-1.5-30B-assistant-MLX-8bit
- Drafter DFlash 2 en MLX (6 bits): https://huggingface.co/exa-quants/Muse-Glimmer-1.5-30B-assistant-MLX-6bit
- Drafter DFlash 2 en MLX (4 bits): https://huggingface.co/exa-quants/Muse-Glimmer-1.5-30B-assistant-MLX-4bit
- Herramienta de cuantizacion oMLX: https://github.com/jundot/omlx
