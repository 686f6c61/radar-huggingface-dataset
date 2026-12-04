# Cyrax321/MIEU-M1-Nano

## Resumen

MIEU-M1-Nano es un modelo de embeddings especializado en memoria de agentes con modelado bi-temporal, desarrollado por el usuario Cyrax321 bajo la familia MIEU (open-weight). Se construye sobre el backbone `Alibaba-NLP/gte-modernbert-base`, una arquitectura ModernBERT de 149 millones de parametros, y se distribuye con licencia Apache-2.0. Su proposito no es la generacion de texto, sino la extraccion de representaciones vectoriales orientadas a tareas de recuperacion y gestion de memoria en agentes conversacionales, incorporando un componente de compuerta de estado (`memgate.pt`) y umbrales calibrados (`calibrated_thresholds.json`) para la deteccion de conflictos entre recuerdos.

El modelo resuelve un problema concreto en sistemas de agentes: mantener y consultar memoria a lo largo del tiempo, distinguiendo entre el momento en que un hecho ocurre y el momento en que se registra (modelado bi-temporal). Para ello incluye artefactos adicionales como un encoder ONNX y un modulo de conflicto, que permiten integrar la logica de memoria en pipelines de inferencia sin depender exclusivamente de PyTorch.

Es relevante por su tamano contenido (149M parametros, apto para CPU y GPUs de consumo) y por ofrecer pesos en safetensors y ONNX cuantizado a int8, lo que facilita su despliegue en entornos de produccion con requisitos de latencia ajustados. No obstante, la informacion publica disponible es muy limitada: no hay resultados de benchmarks, ni idiomas declarados, ni datos de entrenamiento documentados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (backbone `Alibaba-NLP/gte-modernbert-base`) |
| Parametros totales | 149.014.272 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, ONNX int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (int8 y fp32) |

## Arquitectura y entrenamiento

El modelo emplea como columna vertebral `Alibaba-NLP/gte-modernbert-base`, un encoder ModernBERT orientado a embeddings de texto. Sobre ese backbone, el autor anade un componente de compuerta de estado (`memgate.pt`) y un modulo de deteccion de conflictos exportado a ONNX (`mieu_m1_nano_conflict_fp32.onnx` e `mieu_m1_nano_conflict_int8.onnx`), ademas de un encoder separado (`mieu_m1_nano_encode_*.onnx`). La presencia de `calibrated_thresholds.json` sugiere un proceso de calibracion de umbrales para decisiones de memoria (por ejemplo, cuando dos recuerdos entran en conflicto o deben actualizarse).

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal mas alla de las propias de ModernBERT. La model card incluye un bloque de evaluacion vacio (`{}`), por lo que no hay metricas publicadas.

## Capacidades

- Extraccion de embeddings de texto para recuperacion semantica (pipeline `feature-extraction`).
- Modelado bi-temporal de memoria: distincion entre tiempo de validez y tiempo de registro de un hecho.
- Deteccion de conflictos entre recuerdos mediante modulo ONNX dedicado.
- Compuerta de estado (`memgate`) para gestionar la actualizacion de memoria del agente.
- Exportacion a ONNX int8 para inferencia optimizada en CPU.
- Compatibilidad con Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints compatibles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-step: no documentado de forma explicita, aunque el diseno esta orientado a memoria de agentes.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Memoria a largo plazo en agentes conversacionales: el modelo genera embeddings de los turnos y hechos del usuario, y el modulo de conflicto permite decidir cuando un recuerdo nuevo invalida uno antiguo, manteniendo coherencia en conversaciones multi-sesion.
- Recuperacion aumentada con conciencia temporal: en un asistente de soporte, se puede consultar "que sabiamos del cliente en la fecha X" gracias al modelado bi-temporal, filtrando recuerdos por su tiempo de validez.
- Deduplicacion y resolucion de contradicciones en bases de conocimiento: el modulo `conflict` en ONNX compara pares de recuerdos y marca inconsistencias antes de indexarlos.
- Despliegue en CPU para servicios de memoria: al ofrecer ONNX int8 con 149M parametros, se puede ejecutar en servidores sin GPU para indexar y recuperar recuerdos en tiempo casi real.
- Integracion en pipelines de agentes con Text Embeddings Inference: el tag `text-embeddings-inference` permite servirlo como endpoint de embeddings junto a un orquestador de agentes.
- Personalizacion de asistentes con historial de preferencias: los embeddings bi-temporales permiten rastrear cambios de preferencia del usuario y aplicar la version vigente en cada interaccion.
- Auditoria de decisiones de agentes: al registrar tiempo de validez y tiempo de registro, se puede reconstruir que informacion estaba disponible en el momento de una decision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye un bloque `Evaluation Summary` vacio (`{}`) y el repositorio contiene un directorio `evaluation/` cuyas metricas no se han detallado en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB solo para pesos (149M parametros x 4 bytes), mas activaciones y overhead del runtime; en la practica, menos de 2 GB.
- VRAM estimada en fp16: aproximadamente 0,3 GB para pesos; en la practica, menos de 1,5 GB.
- ONNX int8: aproximadamente 0,15 GB para pesos; apto para CPU.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son validas, aunque el modelo esta sobredimensionado para GPUs de gama alta.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (int8/fp32), Text Embeddings Inference (tag oficial), y potencialmente llama.cpp/Ollama no aplican al ser un encoder de embeddings, no un modelo generativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MIEU-M1-Nano | 149M | no disponible | Embeddings con memoria bi-temporal | Apache-2.0 | Hugging Face |
| Alibaba-NLP/gte-modernbert-base | ~149M | no disponible | Embeddings de texto general | Apache-2.0 | Hugging Face |
| BGE-M3 (BAAI) | ~568M | 8192 tokens | Embeddings multilingues y multi-funcion | MIT | Hugging Face |
| all-MiniLM-L6-v2 (sentence-transformers) | ~22M | 256 tokens | Embeddings de texto general | Apache-2.0 | Hugging Face |

La comparativa se basa en caracteristicas publicas conocidas de los modelos alternativos; no se dispone de metricas comparativas de rendimiento para MIEU-M1-Nano. La principal diferencia frente a los alternativos es su enfoque especifico en memoria de agentes con modelado bi-temporal y deteccion de conflictos, capacidades que no ofrecen los modelos de embeddings generalistas.

## Limitaciones y advertencias

- No hay benchmarks publicados ni metricas de evaluacion en la model card; el bloque de evaluacion esta vacio.
- No se declaran idiomas soportados, por lo que se desconoce su cobertura multilingue real.
- No se documentan datos de entrenamiento, composicion del dataset ni proceso de alineacion, lo que dificulta evaluar sesgos.
- Riesgo de alucinacion: al ser un modelo de embeddings, no genera texto, pero los umbrales calibrados de conflicto pueden producir falsos positivos o negativos en la deteccion de contradicciones.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El modelo no tiene descargas ni likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- La fecha de creacion del repositorio (2026-12-04) y la ausencia de documentacion adicional limitan la confianza en su madurez para produccion.
- No se especifica la longitud de contexto del backbone, dato critico para planificar la ventana de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/Cyrax321/MIEU-M1-Nano
- Backbone: https://huggingface.co/Alibaba-NLP/gte-modernbert-base
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios adicionales ni demos del modelo.
