# 3MPER0RR/Qwen4-35B-A3B-3MPER0RR-Abliterated-BF16-Q4_K_M-GGUF

## Resumen

Qwen4-35B-A3B-3MPER0RR-Abliterated-BF16-Q4_K_M-GGUF es una cuantizacion en formato GGUF del modelo Qwen4-35B-A3B en su variante "uncensored" y "abliterated", publicada por el usuario 3MPER0RR. Se trata de una conversion derivada del checkpoint OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez parte del modelo upstream Qwen/Qwen4-35B-A3B. El repositorio ofrece dos variantes de pesos: una en BF16 (16 bits, aproximadamente 111 GB) y otra cuantizada en Q4_K_M (4 bits, aproximadamente 36 GB), ambas en contenedor GGUF para su uso con llama.cpp.

El modelo emplea una arquitectura de mezcla de expertos (MoE) denominada Qwen4 MoE, con 256 expertos totales de los que se activan 8 por token, 40 capas de transformer y una longitud de contexto declarada en metadatos de 1.048.576 tokens. Los metadatos del Hub indican 56.376.690.560 parametros totales de pesos completos. La relevancia de esta ficha radica en que documenta una variante "abliterated" (sin las capas de rechazo del modelo original) distribuida en GGUF, lo que permite ejecutar un MoE de gran tamano en hardware de consumo mediante cuantizacion de 4 bits.

La licencia declarada es Apache 2.0. El modelo es solo de generacion de texto (pipeline text-generation) y no se dispone de informacion sobre idiomas soportados ni de resultados de benchmarks en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (clase `Qwen4MoeForConditionalGeneration`, tipo `qwen4_moe`) |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | 8 expertos activos por token sobre 256 expertos totales (parametros activos exactos no disponibles) |
| Longitud de contexto | 1.048.576 tokens (metadatos) |
| Tipos de cuantizacion | BF16 (16 bits) y Q4_K_M (4 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (contenedor para llama.cpp); pesos primarios en BF16 |

Datos adicionales de la model card: 40 capas de transformer, cabecera MTP no incluida, conversion realizada por 3MPER0RR, framework de inferencia llama.cpp, tamano del repo 147,2 GB.

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos (MoE) de la familia Qwen4, con 256 expertos totales y 8 expertos activos por token, distribuidos en 40 capas de transformer. El tipo de modelo declarado es `qwen4_moe` y la clase de arquitectura `Qwen4MoeForConditionalGeneration`. La model card indica que la cabecera MTP (multi-token prediction) no esta incluida en esta conversion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo original utilizo RLHF, DPO u otras tecnicas de alineacion. La variante "abliterated" hereda la modificacion del checkpoint OpenUncensored/Qwen4-35B-A3B-Uncensored, que elimina o reduce las capas de rechazo del modelo base; la model card no detalla la metodologia concreta de ablacion. La conversion a GGUF fue realizada por 3MPER0RR y esta orientada a inferencia con llama.cpp.

## Capacidades

- Generacion de texto en formato autoregresivo, con ventana de contexto declarada de 1.048.576 tokens en metadatos.
- Razonamiento y generacion de codigo: capacidades esperables de la familia Qwen4, aunque no se documentan explicitamente en la informacion disponible.
- Modo "uncensored"/"abliterated": el modelo ha sido modificado para reducir los rechazos del modelo original, lo que afecta al comportamiento en consultas sensibles.
- Soporte de tool calling / function calling: no disponible en la documentacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentacion proporcionada.
- Capacidades multilingues: no disponible; no se declaran idiomas soportados.
- Capacidades especiales (vision, audio, thinking mode): no disponibles; el pipeline declarado es text-generation.

## Casos de uso

- Inferencia local en hardware de consumo: la variante Q4_K_M de aproximadamente 36 GB permite ejecutar un MoE de 35B parametros activos en GPU con 48 GB de VRAM o en configuraciones mixtas CPU/GPU mediante llama.cpp, algo inviable con los pesos BF16 de 111 GB.
- Investigacion sobre alineacion y seguridad: la variante abliterated permite estudiar el comportamiento de un modelo sin capas de rechazo, comparando respuestas frente al modelo Qwen4 original en tareas de evaluacion de seguridad.
- Generacion de texto creativo sin restricciones de filtrado: el modo uncensored resulta adecuado para escenarios de escritura creativa o generacion de contenido donde los filtros del modelo base resultan demasiado restrictivos, siempre bajo responsabilidad del operador.
- Procesamiento de documentos largos: la ventana declarada de 1.048.576 tokens en metadatos permite, en teoria, tareas de resumen y analisis de documentos extensos, aunque el rendimiento efectivo a esa longitud no esta documentado.
- Prototipado de pipelines de generacion de texto con llama.cpp: el formato GGUF y la compatibilidad con llama.cpp facilitan la integracion en entornos de desarrollo y pruebas sin infraestructura de servidores de inferencia dedicados.
- Evaluacion comparativa de cuantizaciones: disponer de BF16 y Q4_K_M en el mismo repositorio permite medir la perdida de calidad de la cuantizacion de 4 bits frente a 16 bits en tareas concretas.
- Despliegue con endpoints compatibles: la etiqueta endpoints_compatible sugiere compatibilidad con APIs de tipo OpenAI, aunque no se detalla la configuracion en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 36 GB para la variante Q4_K_M (4 bits) y aproximadamente 111 GB para la variante BF16 (16 bits), segun los tamanos declarados en la model card.
- GPU recomendadas: para Q4_K_M, GPU con 48 GB de VRAM (A6000, L40S, A100 80GB con margen amplio); para BF16, configuraciones multi-GPU o GPU de 80 GB o superior.
- Cabe en GPU de consumo: la variante Q4_K_M de 36 GB no cabe en una RTX 4090 (24 GB); podria ejecutarse con descarga parcial a CPU/RAM mediante llama.cpp, con penalizacion de latencia. La variante BF16 no cabe en GPU de consumo.
- Opciones de despliegue: llama.cpp (framework declarado), y en general herramientas compatibles con GGUF como Ollama o servidores basados en llama.cpp; vLLM y TGI no estan documentados para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-3MPER0RR-Abliterated (este) | 56,4 B totales, MoE 8/256 expertos activos | 1.048.576 tokens (metadatos) | Apache 2.0 | GGUF (BF16 y Q4_K_M) | Variante abliterated/uncensored |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | Modelo upstream original; sin modificacion de alineacion |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | no disponible | no disponible | Checkpoint fuente de la variante uncensored |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a la linea de procedencia y al formato de distribucion.

## Limitaciones y advertencias

- La modificacion "abliterated" elimina o reduce las capas de rechazo del modelo original, lo que incrementa el riesgo de generar contenido danino, sesgado o inapropiado; requiere controles adicionales en produccion.
- Riesgo de alucinacion: no cuantificado en la documentacion disponible; los modelos de la familia Qwen presentan alucinaciones en tareas factuales, pero no hay datos especificos para esta variante.
- La ventana de contexto de 1.048.576 tokens proviene de metadatos; no hay evidencia publicada del rendimiento efectivo a longitudes extremas.
- Idiomas soportados no declarados; no se garantiza un comportamiento multilingue correcto.
- La cabecera MTP no esta incluida en la conversion, por lo que no se dispone de decodificacion especulativa nativa en este paquete.
- La licencia Apache 2.0 se hereda del modelo base, pero la modificacion abliterated puede tener implicaciones legales o de responsabilidad en usos comerciales que el operador debe evaluar.
- El tamano del repositorio (147,2 GB) y los pesos BF16 (111 GB) implican requisitos de almacenamiento y ancho de banda considerables.
- No se dispone de informacion sobre el dataset de entrenamiento ni sobre sesgos conocidos especificos de esta variante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/3MPER0RR/Qwen4-35B-A3B-3MPER0RR-Abliterated-BF16-Q4_K_M-GGUF
- Modelo base (checkpoint fuente): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo upstream original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Aviso de investigacion (Disclaimer): https://huggingface.co/3MPER0RR/Qwen4-35B-A3B-3MPER0RR-Abliterated-BF16-GGUF/blob/main/Disclaimer.md
