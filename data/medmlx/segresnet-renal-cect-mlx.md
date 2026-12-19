# MedMLX/segresnet-renal-cect-mlx

## Resumen

SegResNet renal CECT en MLX es un checkpoint de segmentación de estructuras renales en TC con contraste trifásico (arterial, venosa y excretora), empaquetado para ejecución nativa en Apple Silicon mediante el framework MLX. El modelo original procede del bundle `renalStructures_CECT_segmentation` del consorcio MONAI, construido sobre la arquitectura SegResNet descrita por Andriy Myronenko en arXiv:1810.11654. Esta versión, publicada por MedMLX, no modifica los pesos: solo los repaqueta para MLX y añade una interfaz de inferencia en Python.

El modelo recibe tres volúmenes de TC alineados en la misma rejilla de vóxeles y devuelve una máscara con cinco etiquetas de estructuras renales. Es relevante porque permite ejecutar segmentación médica 3D en hardware de consumo Apple (Metal) sin GPU dedicada, algo poco habitual en pipelines de imagen médica, que suelen depender de CUDA y de servidores con A100/H100.

El repositorio ocupa aproximadamente 0,1 GB, lo que sugiere un modelo compacto (del orden de decenas de millones de parámetros, aunque el dato exacto no está publicado en la información disponible). La licencia es Apache-2.0 y está marcado explícitamente como uso de investigación, no validado para uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SegResNet (CNN 3D con regularización por autoencoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en formato MLX; el repo ocupa ~0,1 GB) |
| Idiomas soportados | en (etiqueta de idioma del repo; el modelo no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (pesos nativos para Apple Silicon) |
| Entrada | TC trifásico: arterial, venosa y excretora (NIfTI, misma rejilla de vóxeles) |
| Salida | Máscara con cinco etiquetas de estructuras renales |
| Librería | mlx |
| Pipeline | image-segmentation |
| Modelo base | MONAI/renalStructures_CECT_segmentation |
| Tamaño del repositorio | ~0,1 GB |

## Arquitectura y entrenamiento

SegResNet es una red convolucional 3D con arquitectura encoder-decoder y conexiones residuales, propuesta por Myronenko (2018) para segmentación de tumores cerebrales en RM. Su innovación principal es la regularización mediante un autoencoder auxiliar que reconstruye la entrada durante el entrenamiento, lo que actúa como regularizador y mejora la generalización con volúmenes médicos limitados. En inferencia, la rama del autoencoder se descarta y solo se usa el decoder de segmentación.

Los pesos de esta ficha provienen del bundle `renalStructures_CECT_segmentation` de MONAI, entrenado para segmentar cinco estructuras renales a partir de TC con contraste en tres fases. La información disponible no detalla el número de tokens, la composición exacta del dataset de entrenamiento, ni si se empleó RLHF/DPO (no aplica en segmentación) u otras técnicas de ajuste. Tampoco se documentan innovaciones adicionales de inferencia como decodificación especulativa o atención lineal, que no aplican a este tipo de modelo. La aportación de MedMLX es exclusivamente de portabilidad: reimplementación y repaqueteado de los pesos para MLX sobre Apple Silicon con Metal.

## Capacidades

- Segmentación 3D de estructuras renales en TC con contraste trifásico (arterial, venosa y excretora).
- Predicción de cinco etiquetas de estructuras renales por vóxel.
- Procesamiento de volúmenes NIfTI con rejilla de vóxeles compartida entre las tres fases.
- Ejecución nativa en Apple Silicon mediante MLX y Metal, sin CUDA.
- Integración con CLI y servidor MCP de MedMLX (`medmlx run segresnet-renal-cect`).
- Uso programático desde Python (`segresnet_mlx.run(...)`).
- No soporta generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües: es un modelo puramente de visión médica.

## Casos de uso

- Segmentación de estructuras renales en investigación clínica: el modelo procesa las tres fases de TC y genera máscaras 3D listas para análisis volumétrico, útil en estudios de cohortes con equipos Apple Silicon.
- Preprocesado para pipelines de imagen médica: las máscaras renales sirven como entrada a modelos posteriores (clasificación de lesiones, radiómica) sin necesidad de infraestructura CUDA.
- Análisis volumétrico de riñón en estudios de función renal: la segmentación por fases permite comparar volúmenes arterial, venoso y excretor en un mismo paciente.
- Prototipado rápido en portátiles Mac: investigadores pueden validar hipótesis sobre segmentación renal en local, sin enviar datos a servidores externos, lo que simplifica el cumplimiento de privacidad.
- Integración en herramientas MCP para asistentes: el servidor MCP de MedMLX permite invocar la segmentación desde agentes o interfaces conversacionales en flujos de investigación.
- Docencia y formación en imagen médica: el modelo es ligero (~0,1 GB) y ejecutable en hardware de consumo, adecuado para demostraciones de segmentación 3D en cursos.
- Benchmarking de portabilidad MLX frente a MONAI/CUDA: permite comparar resultados del mismo bundle en Apple Silicon y en GPUs NVIDIA para validar la fidelidad del repaqueteado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: no disponible de forma explícita; el repositorio ocupa ~0,1 GB, por lo que la huella de inferencia es pequeña (del orden de cientos de MB a pocos GB según el volumen de entrada y el tamaño de la rejilla).
- GPU recomendadas: Apple Silicon con Metal (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No se documenta soporte para GPUs NVIDIA ni CUDA en esta versión.
- Cabe en hardware de consumo: sí, en equipos Mac con Apple Silicon; el modelo está diseñado específicamente para ese entorno.
- Opciones de despliegue: MLX nativo, paquete `segresnet-mlx>=0.7.0`, CLI de MedMLX (`medmlx run segresnet-renal-cect`) y servidor MCP de MedMLX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.
- Requisitos de software: Python 3.13, Apple Silicon, Metal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedMLX/segresnet-renal-cect-mlx | no disponible | no aplica | Segmentación renal 3D en TC trifásico, MLX | Apache-2.0 | Hugging Face (MLX) |
| MONAI/renalStructures_CECT_segmentation | no disponible | no aplica | Segmentación renal 3D en TC trifásico, PyTorch/MONAI | Apache-2.0 (según repositorio original) | Hugging Face (MONAI) |
| Otros modelos de segmentación renal (p. ej. nnU-Net) | no disponible | no aplica | Segmentación renal 3D | variable | no disponible en la información proporcionada |

La comparación directa más relevante es con el bundle original de MONAI: mismos pesos, misma tarea, pero distinto runtime (MLX/Apple Silicon frente a PyTorch/CUDA). No se dispone de datos de benchmarks para comparar rendimiento numérico entre ambos.

## Limitaciones y advertencias

- No validado para uso clínico: la model card indica explícitamente "For research and education. Not validated for clinical use."
- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse con un dataset concreto de TC con contraste, puede degradarse en escáneres, protocolos o poblaciones fuera de distribución.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de segmentaciones erróneas en volúmenes con artefactos, contraste deficiente o anatomía atípica.
- Limitaciones de contexto o idioma: no aplica contexto textual; el modelo solo procesa imagen. La etiqueta de idioma es "en" pero no tiene implicación funcional.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card restringe el uso a investigación y educación y advierte de que no está validado clínicamente; para uso clínico real habría que realizar validación regulatoria adicional.
- Requisito de entrada estricto: las tres fases de TC deben compartir la misma rejilla de vóxeles; entradas desalineadas o con distinta resolución pueden producir fallos o resultados incorrectos.
- Dependencia de plataforma: solo Apple Silicon con Metal y Python 3.13; no hay soporte documentado para CUDA ni para otros runtimes.
- Repaqueteado de terceros: los pesos son de MONAI; MedMLX solo los repaqueta. Cualquier problema de calidad del modelo original se hereda.
- Tamaño de repo pequeño (~0,1 GB): el modelo es compacto y puede tener menor capacidad que modelos de segmentación más grandes; no hay datos comparativos publicados.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/segresnet-renal-cect-mlx
- Página del modelo en MedMLX: https://medmlx.org/models/segresnet-mlx/
- GitHub del port MLX: https://github.com/MedMLX/segresnet-mlx
- GitHub de MedMLX CLI: https://github.com/MedMLX/medmlx
- Documentación de ejecución: https://github.com/MedMLX/segresnet-mlx/blob/main/README.md#run
- Repositorio original MONAI model-zoo: https://github.com/Project-MONAI/model-zoo/tree/dev/models/renalStructures_CECT_segmentation
- Pesos originales MONAI: https://huggingface.co/MONAI/renalStructures_CECT_segmentation/tree/8ccbcd9573c004dc435d1913c0459ccd1a110ed1
- Paper SegResNet: https://arxiv.org/abs/1810.11654
- Paper MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Dataset CPTAC-CCRCC: https://doi.org/10.7937/k9/tcia.2018.oblamn27
- Licencia: https://huggingface.co/MedMLX/segresnet-renal-cect-mlx/blob/main/LICENSE
- Notices: https://huggingface.co/MedMLX/segresnet-renal-cect-mlx/blob/main/NOTICE
- Archivos del repositorio: https://huggingface.co/MedMLX/segresnet-renal-cect-mlx/tree/main
