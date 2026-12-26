# mangaba-ai/Mangaba-Gemma-4-12B-it-GGUF

## Resumen

Mangaba-Gemma-4-12B-it-GGUF es una cuantización en formato GGUF del modelo google/gemma-4-12B-it, publicada por mangaba-ai (Mangaba AI) con fecha de creación 2026-07-29 y última actualización 2026-12-26. El repositorio contiene aproximadamente 11.907.350.576 parámetros de pesos completos del modelo base y ocupa 7,4 GB en el Hub, lo que corresponde a una versión cuantizada orientada a inferencia local. La licencia declarada es Apache 2.0.

Se trata de un modelo de generación de texto conversacional con soporte para portugués e inglés, etiquetado también como pt-br y con referencia a Brasil. No es un modelo entrenado desde cero: es una derivación cuantizada del base google/gemma-4-12B-it, por lo que sus capacidades reales (contexto, arquitectura, idiomas) dependen íntegramente del modelo original de Google.

Su relevancia ahora es práctica: permite ejecutar un modelo de 12B parámetros en CPU, Apple Silicon o GPUs de consumo mediante llama.cpp, LM Studio, Ollama o el Mangaba Gateway, con la ventaja de que la licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (inferida del modelo base google/gemma-4-12B-it; no detallada en la model card) |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantización con imatrix; no se enumeran los niveles concretos Q4_K_M, Q5_K_M, etc.) |
| Idiomas soportados | portugués (pt, pt-br) e inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo. Se sabe únicamente que es una cuantización GGUF derivada de google/gemma-4-12B-it, con un total de 11.907.350.576 parámetros de pesos completos y un tamaño de repositorio de 7,4 GB. La cuantización fue realizada por el equipo de Unsloth y se atribuye en la model card como trabajo derivado del base. Los pesos GGUF se generan con técnica imatrix (pertenece a la etiqueta del repositorio). No hay información sobre tokens de entrenamiento, composición del dataset, ni si el base empleó RLHF o DPO.

## Capacidades

- Generación de texto conversacional en portugués e inglés.
- Formato optimizado para ejecución local en llama.cpp, LM Studio y Ollama.
- Compatibilidad con endpoints de Hugging Face (etiqueta endpoints_compatible).
- Etiqueta imatrix en el repositorio, lo que mejora la calidad de la cuantización.
- No se documentan capacidades de tool calling, agentes, visión, audio, modo "thinking" ni razonamiento multi-paso en la model card.

## Casos de uso

- Despliegue local en CPU: ejecutar el modelo con llama.cpp o Ollama en equipos sin GPU dedicada agradeciendo el formato GGUF y los 7,4 GB de tamaño.
- Inferencia en Apple Silicon: usar LM Studio o llama.cpp en Mac con memoria unificada para tareas conversacionales en portugués.
- Atención al cliente en portugués brasileño: modelo conversacional entrenado por Google que responde en pt-br sin restricciones adicionales de licencia.
- Asistentes on-premises para empresas brasileñas: la licencia Apache 2.0 permite uso comercial y el formato GGUF permite despliegue en datacenter propio sin dependencias de nube.
- Prototipado rápido de aplicaciones de texto: descarga directa con hf download y uso inmediato con llama-cli.
- Integración en pipelines con Mangaba Gateway: el repositorio referencia este gateway como opción de despliegue.
- Educación e investigación: modelo de 12B parámetros con licencia permisiva para experimentos con cuantización GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 7,4 GB en disco, lo que corresponde aproximadamente a 7,4 GB de VRAM en memoria activa para la cuantización publicada (depende de la cuantización elegida).
- GPU recomendadas: no especificadas en la model card; por tamaño, una GPU con 8-12 GB de VRAM (RTX 3060 12GB, RTX 4070, RTX 4090) es suficiente para la cuantización publicada.
- Cabe en GPU de consumo: sí, dado el tamaño de 7,4 GB, es compatible con GPUs de consumo con al menos 8 GB de VRAM.
- Opciones de despliegue: llama.cpp (referenciado en la model card), LM Studio, Ollama y Mangaba Gateway. No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mangaba-Gemma-4-12B-it-GGUF | 11.907.350.576 | no disponible | apache-2.0 | Hugging Face |
| google/gemma-4-12B-it (base) | no disponible | no disponible | apache-2.0 | Hugging Face |
| no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al ser cuantización de un modelo base de Google, hereda los sesgos del mismo.
- Riesgo de alucinación: propio de modelos de texto generativo; no hay evaluación específica publicada.
- Limitaciones de contexto: la longitud de contexto no está documentada en este repositorio.
- Idiomas: la model card solo declara portugués e inglés; otras lenguas no están soportadas oficialmente.
- Licencia: Apache 2.0 permite uso comercial, pero la model card advierte que el branding y la curaduría son propiedad intelectual de Mangaba AI (en constitución, titularidad registrada a nombre del fundador Dheiver Santos).
- Cuantización: el formato GGUF atenúa pérdidas de calidad respecto al base en fp16; no se publica evaluación de degradación.
- La model card no documenta arquitectura, contexto ni datos de entrenamiento; cualquier decisión técnica debe verificarse contra la model card del base google/gemma-4-12B-it.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Gemma-4-12B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Colección Mangaba GGUF: https://huggingface.co/collections/mangaba-ai/mangaba-ai-modelos-gguf-6a6a8fc2cabb2789295976f6
- Web Mangaba AI: https://www.mangaba.ia.br
- Todos los modelos Mangaba: https://huggingface.co/mangaba-ai
