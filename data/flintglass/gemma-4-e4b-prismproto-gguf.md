# flintglass/Gemma-4-E4B-PrismProto-GGUF

## Resumen

Gemma-4-E4B-PrismProto-GGUF es una cuantización GGUF en formato Q4_K_M del modelo ajustado `flintglass/Gemma-4-E4B-PrismProto`, construido sobre el checkpoint base `google/gemma-4-e4b-it`. Lo desarrolla el usuario de Hugging Face flintglass y está especializado en la generación de esquemas Protobuf (proto3) y contratos gRPC, un nicho técnico concreto dentro de la ingeniería de software. El modelo se distribuye como un único archivo GGUF de 4,94 GB pensado para ejecutarse localmente con `llama.cpp` o Ollama.

La relevancia del modelo radica en su ajuste fino sobre un corpus sintético específico (`flintglass/PrismProto-Hard-Corpus`) que eleva la tasa de esquemas válidos según `protoc` del 54,40% del modelo base al 97,40%, y la tasa de "All-Pass@1" del 3,20% al 92,60% en el conjunto de prueba `hard_test` (n = 500). Los pesos completos del modelo base ascienden a 7.463.013.674 parámetros. La licencia declarada es Apache 2.0 y el único idioma soportado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de `google/gemma-4-e4b-it`; detalles específicos no disponibles) |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (única variante publicada en este repo) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `Gemma-4-E4B-PrismProto-Q4_K_M.gguf`, 4,94 GB) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `google/gemma-4-e4b-it` y ha sido ajustado por flintglass sobre el dataset `flintglass/PrismProto-Hard-Corpus`, un corpus sintético orientado a la generación de esquemas Protobuf proto3 y definiciones de servicios gRPC. La model card no detalla la arquitectura interna (número de capas, cabezas de atención, mecanismo de atención, uso de MoE o SSM), ni el número de tokens de entrenamiento, ni si se emplearon técnicas de RLHF, DPO o SFT. Tampoco se especifica la receta de ajuste (LoRA, full fine-tuning, merge de adaptadores), aunque la referencia a un checkpoint "Merged BF16" indica que se fusionaron adaptadores antes de cuantizar.

La innovación principal es el dominio de especialización: el ajuste fino incrementa la validez sintáctica y semántica de los esquemas generados frente al modelo base. Los benchmarks reportados se midieron sobre el checkpoint BF16 fusionado antes de la cuantización, por lo que el rendimiento real del GGUF Q4_K_M puede diferir ligeramente. No se documentan técnicas de decodificación especulativa, atención lineal ni otras optimizaciones de inferencia.

## Capacidades

- Generación de esquemas Protobuf proto3 y definiciones de servicios gRPC con contratos RPC.
- Generación de texto general en inglés, heredada del modelo base.
- Conversación multi-turno (etiqueta `conversational` en los metadatos).
- Cumplimiento de estilo Buf y seguridad de cableado (wire safety) en los esquemas generados, según las métricas reportadas.
- Compatibilidad con endpoints (`endpoints_compatible` en los metadatos del Hub).
- Soporte de ejecución local mediante `llama.cpp` y Ollama.
- No se documentan capacidades de visión, audio, tool calling, agentes ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Generación de esquemas proto3 en pipelines de desarrollo: el modelo produce archivos `.proto` válidos según `protoc` en el 97,40% de los casos del conjunto de prueba, lo que permite integrarlo en herramientas de scaffolding de APIs gRPC con revisión humana posterior.
- Definición de contratos RPC para microservicios: con una tasa de contrato RPC del 93,80%, es adecuado para generar borradores de servicios gRPC que luego se revisan y ajustan en el repositorio.
- Cumplimiento de estilo Buf en CI: la tasa de estilo Buf del 96,20% lo hace útil como generador previo a validaciones automáticas en pipelines de integración continua.
- Asistencia a desarrolladores en entornos locales sin GPU de gran tamaño: al distribuirse como GGUF Q4_K_M de 4,94 GB, puede ejecutarse en estaciones de trabajo con `llama.cpp` u Ollama sin depender de servicios en la nube.
- Generación de código de integración a partir de esquemas: al dominar proto3 y gRPC, puede usarse para producir borradores de clientes y servidores a partir de una especificación de servicio.
- Prototipado rápido de APIs internas: permite generar contratos iniciales de servicios internos en cuestión de segundos en local, reduciendo el tiempo de arranque de nuevos microservicios.
- Evaluación comparativa de modelos en tareas de esquemas: sirve como referencia especializada frente a modelos generalistas en tareas de generación de proto3.

## Benchmarks y rendimiento

Métricas reportadas en la model card sobre el conjunto `hard_test` (n = 500) del corpus `flintglass/PrismProto-Hard-Corpus`, medidas sobre el checkpoint BF16 fusionado antes de la cuantización:

| Modelo | All-Pass@1 | `protoc` válido | Contrato RPC | Estilo Buf | Wire safety | Tokens medios |
|---|---:|---:|---:|---:|---:|---:|
| `flintglass/Gemma-4-E4B-PrismProto` (BF16 fusionado) | 92,60% | 97,40% | 93,80% | 96,20% | 97,00% | 877,0 |
| `google/gemma-4-e4b-it` (base) | 3,20% | 54,40% | 14,80% | 14,00% | 31,60% | 804,5 |
| `DeepSeek-V3.2` | 86,60% | 93,80% | 88,20% | 92,60% | 93,20% | 707,4 |
| `Qwen3.8-27B` | 60,60% | 79,60% | 62,20% | 78,80% | 78,60% | 980,4 |
| `Gemma-4-31B-IT` | 54,40% | 98,40% | 54,60% | 98,00% | 98,00% | 738,9 |
| `GPT-OSS-120B` | 43,60% | 85,80% | 44,00% | 85,20% | 85,60% | 884,5 |
| `Qwen3.6-35B-A3B` | 17,80% | 76,20% | 19,00% | 71,00% | 73,80% | 1077,2 |

Advertencia de la propia model card: las métricas se midieron en dominios sintéticos de sistemas distribuidos estrictamente disjuntos, por lo que la generalización a esquemas reales de producción no está garantizada. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa 4,94 GB; se recomienda al menos 6-8 GB de VRAM para cargar el modelo completo con contexto razonable.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090, A100, H100). En GPUs de menor VRAM puede ejecutarse con descarga parcial a CPU mediante `llama.cpp`.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM; también puede ejecutarse solo en CPU con rendimiento reducido.
- Opciones de despliegue: `llama.cpp` (comando `llama-cli -hf flintglass/Gemma-4-E4B-PrismProto-GGUF:Q4_K_M`), Ollama, y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/Gemma-4-E4B-PrismProto-GGUF` | 7,46 B | no disponible | 92,60% (BF16 fusionado) | Apache 2.0 | GGUF en Hugging Face |
| `google/gemma-4-e4b-it` | ~7,46 B (base) | no disponible | 3,20% | Apache 2.0 (según base) | Hugging Face |
| `DeepSeek-V3.2` | no disponible | no disponible | 86,60% | no disponible | no disponible |
| `Gemma-4-31B-IT` | 31 B (aprox.) | no disponible | 54,40% | no disponible | no disponible |

La comparativa se limita a las métricas de la tarea específica de generación de proto3 reportadas por el autor; no hay datos de benchmarks generales que permitan comparar capacidades fuera de ese dominio.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al ser un ajuste sobre un corpus sintético de sistemas distribuidos, puede presentar sesgos hacia los patrones de ese corpus.
- Riesgo de alucinación: el modelo está ajustado para un dominio estrecho; fuera de proto3 y gRPC puede degradar su calidad respecto al modelo base.
- Limitaciones de contexto o idioma: solo soporta inglés (`en`); la longitud de contexto no está documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `google/gemma-4-e4b-it` y de los datos de entrenamiento.
- Caveats para producción: las métricas se midieron en el checkpoint BF16 fusionado, no en el GGUF Q4_K_M, por lo que el rendimiento real tras cuantización puede ser inferior. Además, el conjunto de evaluación es sintético y de dominios disjuntos, lo que limita la confianza en la generalización a esquemas reales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismProto-GGUF
- Modelo base ajustado (BF16): https://huggingface.co/flintglass/Gemma-4-E4B-PrismProto
- Modelo base original: https://huggingface.co/google/gemma-4-e4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismProto-Hard-Corpus
