# balllvin/Dory1.0-4B-NVFP4-MLX

## Resumen

Dory1.0-4B-NVFP4-MLX es una conversión a cuantización NVFP4 de 4 bits del modelo NVIDIA-Nemotron-Labs-Dory1.0-4B-NVFP4, publicada por el usuario balllvin en Hugging Face. El artefacto resultante está empaquetado en formato MLX y safetensors, pensado para su ejecución en el framework MLX de Apple (Apple Silicon), lo que permite desplegar un modelo de 4 B de parámetros con pesos de 4 bits en memoria unificada de Mac.

El modelo base pertenece a la familia Nemotron-Labs-Dory de NVIDIA y se orienta a generación de texto conversacional en inglés. La relevancia de esta ficha radica en que documenta una variante cuantizada y portada a MLX de un modelo cerrado en su distribución original, con acceso restringido (gated) en Hugging Face y licencia OpenMDW-1.1.

El repositorio fue creado el 9 de noviembre de 2026 y actualizado el 19 de diciembre de 2026, con un tamaño de 3,2 GB. El recuento de descargas es de 4 y no tiene likes, lo que indica una distribución muy incipiente dentro de la comunidad.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (derivada del modelo base Dory1.0-4B) |
| Parámetros totales | 4 B (según el nombre del modelo; recuento no verificado por Hugging Face) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (4 bits), formato MLX |
| Idiomas soportados | inglés (en) |
| Licencia | OpenMDW-1.1 (etiqueta `other` en Hugging Face) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

No se dispone de información pública detallada sobre la arquitectura interna del modelo base Dory1.0-4B más allá de lo que indica su identificador: se trata de un transformer de aproximadamente 4 B de parámetros. Tampoco se documentan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO.

La innovación técnica principal de este repositorio concreto es la cuantización a 4 bits en formato NVFP4 combinada con el portado a MLX. MLX es el framework de computación numérica de Apple optimizado para la memoria unificada de los chips Apple Silicon (M1, M2, M3, M4). El formato NVFP4 (NVIDIA Floating Point 4) es un formato de coma flotante de 4 bits definido por NVIDIA para acelerar la inferencia de modelos generativos; su adaptación a MLX permite reducir el peso en disco y en memoria a aproximadamente 4 veces menos que una versión en FP16, manteniendo un rango dinámico superior al de una cuantización entera de 4 bits clásica.

## Capacidades

- Generación de texto en inglés con enfoque conversacional.
- Capacidad de razonamiento y respuesta a instrucciones (inferida del pipeline `text-generation` y del tag `conversational`).
- Soporte de conversaciones multi-turno (etiqueta `conversational`).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio, modo de razonamiento explícito ni capacidades multilingües más allá del inglés.

## Casos de uso

- Prototipado local en Apple Silicon: ejecutar un modelo de 4 B cuantizado a 4 bits en un Mac con chips M-series para pruebas de generación de texto sin depender de GPU dedicada.
- Asistentes conversacionales en inglés de bajo consumo: el formato NVFP4 reduce el peso a ~3,2 GB en disco, permitiendo desplegar un chatbot local en equipos con memoria unificada de 8-16 GB.
- Evaluación comparativa de cuantizaciones: usar esta versión MLX para medir la degradación de calidad frente al modelo base NVIDIA-Nemotron-Labs-Dory1.0-4B.
- Educación e investigación sobre formatos de cuantización: analizar el impacto de NVFP4 en la perplejidad y en la coherencia de las respuestas.
- Integración en pipelines de MLX: emplear el modelo dentro de scripts de Python con el paquete `mlx-lm` para tareas de generación por lotes.
- Desarrollo de aplicaciones de escritorio para macOS: aprovechar la memoria unificada para mantener el modelo residente y ofrecer respuestas de baja latencia en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/tamaño en memoria estimado: ~3,2 GB para los pesos en disco; en memoria unificada de Apple Silicon, la inferencia requiere aproximadamente 4-6 GB en total teniendo en cuenta el contexto y los buffers.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con al menos 8 GB de memoria unificada. No aplica a GPU NVIDIA/AMD, ya que el formato es específico de MLX.
- Cabe en equipos consumer: sí, en Mac con 8 GB o más de memoria unificada.
- Opciones de despliegue: `mlx-lm` (Python), aplicaciones basadas en MLX (por ejemplo, LM Studio en modo MLX o servidores MLX). No es compatible con vLLM, llama.cpp, Ollama ni TGI, al ser un formato MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| balllvin/Dory1.0-4B-NVFP4-MLX | ~4 B (no verificado) | no disponible | no disponible | OpenMDW-1.1 | Gated en HF |
| nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-NVFP4 | ~4 B | no disponible | no disponible | OpenMDW-1.1 | Base del port |
| balllvin/Dory1.0-4B-NVFP4 (versión no-MLX) | no disponible en la información | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con alternativas de otros proveedores (Llama 3.2 3B, Qwen2.5 3B, Phi-3.5-mini) en cuanto a rendimiento, al no existir benchmarks publicados en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo, lo que puede limitar su uso en automatizaciones.
- Solo inglés: el modelo únicamente soporta tareas en inglés según el campo `language: en`.
- Cuantización NVFP4: la degradación respecto al modelo base en FP16 no está documentada; puede existir pérdida de precisión en tareas matemáticas o de razonamiento.
- Licencia OpenMDW-1.1: se debe revisar el texto de la licencia para conocer las restricciones de uso comercial y de redistribución, especialmente porque la etiqueta oficial es `other`.
- Sesgos desconocidos: no hay documentación sobre sesgos del modelo base en la información disponible.
- Riesgo de alucinación: inherente a todo modelo generativo de 4 B, agravado por la cuantización a 4 bits.
- Compatibilidad restringida: el formato MLX no es portable a GPU NVIDIA/AMD; no se puede cargar en vLLM, TGI, llama.cpp ni Ollama.
- Recuento de parámetros no verificado: Hugging Face advierte explícitamente de que el recuento de parámetros no está verificado, por lo que el tamaño real de los pesos podría diferir del indicado en el nombre.
- Adopción muy baja: 4 descargas y 0 likes indican que no ha sido testeado ampliamente por la comunidad.

## Enlaces

- Hugging Face (versión MLX): https://huggingface.co/balllvin/Dory1.0-4B-NVFP4-MLX
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-NVFP4
- Documentación MLX: https://github.com/ml-explore/mlx
- Documentación MLX-LM: https://github.com/ml-explore/mlx-lm
- Licencia OpenMDW-1.1: https://huggingface.co/balllvin/Dory1.0-4B-NVFP4-MLX/blob/main/LICENSE (referencia; verificar disponibilidad)
