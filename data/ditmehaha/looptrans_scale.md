# ditmehaha/looptrans_scale

## Resumen

`ditmehaha/looptrans_scale` es un punto de partida (inicialización de estudiante) para experimentos de destilación de un transformer de vídeo texto-a-vídeo. No es un modelo final listo para generar vídeo, sino un checkpoint intermedio: los pesos de un `WanTransformer3DModel` de 15 bloques extraídos del modelo base `Wan-AI/Wan2.1-T2V-1.3B-Diffusers` (bloques 1-14 y 20 del profesor, máscara `m1-14x20`) tras 19.000 pasos de destilación.

El interés técnico está en la reducción de profundidad: se pasa de los bloques originales de Wan2.1-T2V-1.3B a un estudiante de 15 bloques con 722 millones de parámetros en fp32, lo que reduce el coste computacional de cada paso de inferencia. El repositorio acompaña al código `looptrans_scale`, que usa este fichero como inicialización (`LOOPTRANS_INIT`) para posteriores ejecuciones de destilación con arquitecturas de transformer en bucle.

El modelo se publica bajo licencia Apache 2.0, con un tamaño de repositorio de 2,9 GB, y no cuenta con descargas ni valoraciones en el momento de la consulta. Su público objetivo son investigadores que reproducen o extienden el pipeline de destilación, no usuarios finales de generación de vídeo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer 3D (`WanTransformer3DModel`) de 15 bloques, derivado por destilación del profesor Wan2.1-T2V-1.3B |
| Parametros totales | 722 millones (fp32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusión texto-a-vídeo; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible; el checkpoint se distribuye en fp32 |
| Idiomas soportados | no disponible (el prompt de texto depende del codificador de texto del pipeline Wan2.1, no especificado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | `torch.save` dict (`.pt`) con claves `model`, `ids`, `step` y `mask`; no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

El checkpoint contiene el `state_dict` de un `WanTransformer3DModel` de 15 bloques en fp32. Los bloques conservados del profesor son los índices `[1, ..., 14, 20]` (máscara `m1-14x20`), es decir, catorce bloques consecutivos más el bloque 20. El fichero `init/student_m1-14x20_step19000.pt` (2,89 GB) incluye además los metadatos `ids`, `step: 19000` y `mask: "m1-14x20"`, y tiene SHA-256 `dc03f8122f7505267090bf0d7e80ac563c18a047e82995c96bf7e3d952d56f42`.

El entrenamiento corresponde a 19.000 pasos de destilación desde `Wan-AI/Wan2.1-T2V-1.3B-Diffusers` hacia el estudiante de 15 bloques. La model card no detalla la función de pérdida, el dataset de destilación, el esquema de muestreo temporal ni si hubo etapas de ajuste fino adicionales. La etiqueta `looped-transformer` sugiere que el pipeline de código asociado reutiliza bloques en bucle, pero el checkpoint publicado es únicamente la inicialización del estudiante, no el resultado de aplicar ese bucle.

## Capacidades

- Generación de vídeo texto-a-vídeo: el checkpoint pertenece a la familia Wan2.1-T2V y está pensado para integrarse en el pipeline de difusión de Wan2.1, aunque la model card no documenta resultados de generación.
- Destilación de profundidad: sirve como estudiante de 15 bloques para reducir el coste de inferencia respecto al profesor de 1.300 millones de parámetros.
- Inicialización reproducible: el fichero incluye los índices de bloques y el paso de entrenamiento, lo que permite reproducir exactamente el punto de partida de las ejecuciones de `looptrans_scale`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; no se especifica el codificador de texto ni los idiomas del pipeline.
- Capacidades especiales: no se documentan modos de pensamiento, visión ni audio.

## Casos de uso

- Reproducción de experimentos de destilación: cargar `student_m1-14x20_step19000.pt` como `LOOPTRANS_INIT` para repetir las ejecuciones de `looptrans_scale` desde el mismo estado y comparar variantes de bucle o de máscara de bloques.
- Investigación en reducción de profundidad de difusores de vídeo: usar el estudiante de 15 bloques como punto de partida para estudiar el equilibrio entre número de bloques y calidad de vídeo generado frente al profesor Wan2.1-T2V-1.3B.
- Ablaciones de máscaras de bloques: el campo `mask: "m1-14x20"` permite documentar y comparar qué subconjunto de bloques del profesor conserva más capacidad tras la destilación.
- Integración en pipelines de entrenamiento distribuido: al ser un `state_dict` de PyTorch en fp32, se carga directamente en scripts de entrenamiento existentes sin conversión de formato.
- Evaluación de coste computacional: medir latencia y VRAM del estudiante de 722 millones de parámetros frente al profesor de 1.300 millones en el mismo pipeline de difusión.
- Base para ajuste fino posterior: partir de este estudiante destilado para tareas de generación de vídeo con requisitos de cómputo reducidos, siempre que se valide la calidad frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia de orden de magnitud, un checkpoint de 722 millones de parámetros en fp32 ocupa aproximadamente 2,9 GB solo en pesos; en fp16 serían unos 1,4 GB, más el coste de activaciones del pipeline de difusión de vídeo, que no se especifica.
- GPU recomendadas: no disponibles. El modelo base Wan2.1-T2V-1.3B está diseñado para GPUs de consumo, pero la model card no confirma requisitos para este estudiante.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño de pesos en fp32 (2,9 GB) sugiere que cabría en GPUs con 8 GB o más, pero el pipeline completo de vídeo puede requerir más memoria.
- Opciones de despliegue: el checkpoint es un `torch.save` dict, no un formato de inferencia estándar; requiere cargarlo con PyTorch en el código `looptrans_scale`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|
| `ditmehaha/looptrans_scale` | 722 M (15 bloques, fp32) | Texto-a-vídeo, sin contexto de texto especificado | Apache 2.0 | Hugging Face, 0 descargas |
| `Wan-AI/Wan2.1-T2V-1.3B-Diffusers` (profesor) | 1.300 M | Texto-a-vídeo | Apache 2.0 | Hugging Face, modelo base público |
| `Wan-AI/Wan2.1-T2V-14B` | 14.000 M | Texto-a-vídeo | Apache 2.0 | Hugging Face, modelo base público |

El estudiante reduce parámetros un 44 % respecto al profesor de 1,3B, a costa de perder bloques del transformer; la comparativa de calidad no está documentada en la información disponible.

## Limitaciones y advertencias

- No es un modelo final: es un checkpoint de inicialización para el código `looptrans_scale`; no se ha validado su calidad de generación de vídeo de forma independiente.
- Sin benchmarks ni métricas de calidad publicadas: no hay evidencia de que el estudiante de 15 bloques mantenga la fidelidad del profesor.
- Formato no estándar: `.pt` con `torch.save`, no safetensors ni GGUF; requiere PyTorch y el código específico del proyecto.
- Dependencia del pipeline Wan2.1: el codificador de texto, el scheduler y los parámetros de muestreo no se incluyen en el repositorio.
- Idiomas no especificados: no se documenta qué idiomas acepta el pipeline de prompts.
- Sesgos: no disponibles; al derivar de Wan2.1, hereda los sesgos del dataset de entrenamiento del modelo base, que no se detalla.
- Riesgo de alucinación visual: no evaluado en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Wan2.1 impone sus propios términos que deben revisarse.
- Repositorio sin descargas ni valoraciones: no hay evidencia comunitaria de funcionamiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ditmehaha/looptrans_scale
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers
- Fichero de checkpoint: https://huggingface.co/ditmehaha/looptrans_scale/blob/main/init/student_m1-14x20_step19000.pt
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
