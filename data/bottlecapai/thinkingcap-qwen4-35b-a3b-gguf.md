# bottlecapai/ThinkingCap-Qwen4-35B-A3B-GGUF

## Resumen

ThinkingCap-Qwen4-35B-A3B-GGUF es la versión cuantizada en formato GGUF del finetune ThinkingCap sobre el modelo base Qwen4-35B-A3B, desarrollada por BottleCap AI. El objetivo del modelo es reducir el número de tokens de salida generados durante el razonamiento (thinking) en un 29% de media, manteniendo una precisión media del 76,7% frente al 77,9% del modelo base. Esto lo hace especialmente relevante para despliegues en producción donde el coste por token de salida y la latencia son críticos.

El repositorio contiene cuantizaciones IQ4_XS, Q4_K_M, Q6_K, Q8_0 y BF16, todas divididas en tres archivos, además de un proyector multimodal (`mmproj`) que habilita la entrada de imágenes. La arquitectura subyacente es un transformer MoE (mezcla de expertos) con capacidades multimodales (image-text-to-text) y un cabezal MTP (multi-token prediction) que permite decodificación especulativa en llama.cpp.

Con 56.376.690.560 parámetros totales según safetensors y una licencia Apache 2.0, el modelo está pensado para ejecutarse localmente con llama.cpp, Ollama o LM Studio, y expone endpoints compatibles con la API de OpenAI a través de llama-server. La reducción de tokens de pensamiento sin degradación estadísticamente significativa de precisión es su principal propuesta de valor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con cabezal MTP y torre de visión |
| Parametros totales | 56.376.690.560 |
| Parametros activos | 35B (según nomenclatura A3B del modelo base; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q6_K, Q8_0, BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos (MoE), según la etiqueta `qwen4_moe`, e incluye un cabezal de predicción multi-token (MTP) identificado como `blk.40`, que permite decodificación especulativa. ThinkingCap es un finetune de ese modelo base orientado a la eficiencia de tokens: reduce la longitud de las cadenas de razonamiento (thinking) en un 29% de media mientras conserva el 76,7% de precisión media frente al 77,9% del base. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

Las cuantizaciones de baja precisión (Q4_K_M e IQ4_XS) se construyeron con una importance matrix propia, usando estadísticas de activación de un corpus de calibración con plantilla de chat, y los mismos tipos por tensor que las cuantizaciones dinámicas de Unsloth del modelo base. El bloque MTP (`blk.40`) mantiene un tipo fijo en todos los archivos. Las cuantizaciones se generaron con llama.cpp `0a06981` (build `b13005`). El repositorio incluye además una tabla n-gram de gran tamaño (41,0 GB en BF16, 21,8 GB en Q8_0 y Q6_K, 11,5 GB en Q4_K_M e IQ4_XS) y un proyector multimodal `mmproj` en f16 de 0,9 GB para la entrada de imágenes.

## Capacidades

- Generación de texto y razonamiento con modo thinking eficiente en tokens (reduce un 29% los tokens de salida de media).
- Razonamiento matemático (evaluado en AIME 2026).
- Razonamiento científico y de posgrado (evaluado en GPQA-Diamond).
- Comprensión de imágenes y tareas image-text-to-text mediante el proyector `mmproj` (evaluado en RealWorldQA y ERQA).
- Decodificación especulativa mediante el cabezal MTP, con `--spec-type draft-mtp` en llama-server.
- Conversación multi-turno (etiqueta `conversational`).
- Compatibilidad con endpoints de la API de OpenAI (`endpoints_compatible`).
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento científico asistido: el modelo obtiene un 78,4% en GPQA-Diamond en BF16, por lo que puede emplearse para responder preguntas de nivel posgrado en dominios como física, química o biología, con la ventaja de generar cadenas de pensamiento más cortas que el base.
- Resolución de problemas matemáticos: con un 80,8% en AIME 2026 en BF16, es adecuado para tutores automáticos o verificación de soluciones paso a paso, donde la reducción de tokens de pensamiento abarata cada consulta.
- Análisis de imágenes en local: gracias al proyector `mmproj`, puede describir fotos, responder preguntas sobre documentos escaneados o interpretar capturas mediante `llama-mtmd-cli` o `llama-server --mmproj`, sin depender de servicios en la nube.
- Despliegue en estaciones de trabajo con GPU de consumo: la cuantización IQ4_XS ocupa 32,0 GB en total (19,9 GB sin tabla n-gram ni cabezal MTP), lo que permite ejecutarlo en configuraciones de una o dos GPU de gama alta con llama.cpp u Ollama.
- Servicio de chat compatible con OpenAI: mediante `llama-server` se expone un endpoint compatible con la API de OpenAI, lo que facilita integrarlo en aplicaciones existentes que ya consumen ese formato.
- Evaluación comparativa de cuantizaciones: el repositorio publica métricas pareadas por pregunta con intervalos de confianza bootstrap, útil para equipos que necesitan decidir qué cuantización usar en producción sin degradar la precisión.
- Inferencia acelerada con decodificación especulativa: el cabezal MTP permite activar `--spec-type draft-mtp --spec-draft-n-max 3` en llama-server para aumentar el throughput en entornos con latencia ajustada.

## Benchmarks y rendimiento

Precisión de cada cuantización GGUF frente al checkpoint BF16 servido con vLLM (reasoning effort `low`, mismas prompts y parámetros de muestreo; intervalos del 95% por bootstrap sobre preguntas):

| Archivo | GPQA-Diamond (198 q, 4 seeds) | RealWorldQA (765 q, 2 seeds) | ERQA (400 q, 4 seeds) | AIME 2026 (30 q, 8 seeds) |
|---|---|---|---|---|
| BF16 (referencia) | 78,4% | 81,7% | 61,9% | 80,8% |
| BF16 GGUF | −1,3 pp [−4,0, +1,3] | −0,1 pp [−1,3, +1,1] | +1,6 pp [−0,1, +3,3] | +0,4 pp [−4,2, +5,2] |
| Q8_0 | +0,7 pp [−1,9, +3,4] | −0,3 pp [−1,4, +0,9] | −1,7 pp [−3,4, +0,1] | −0,4 pp [−6,1, +5,1] |
| Q6_K | +2,5 pp [−0,1, +5,0] | −0,0 pp [−1,2, +1,1] | no disponible | no disponible |

Los datos de Q4_K_M e IQ4_XS no están incluidos en la información proporcionada. La model card indica que la reducción media de tokens de pensamiento es del 29% y que la precisión media es del 76,7% frente al 77,9% del base, con tests estadísticos multi-seed.

## Requisitos de hardware

- VRAM estimada para inferencia (tamaño del archivo, incluyendo tabla n-gram y cabezal MTP): IQ4_XS 32,0 GB; Q4_K_M 35,2 GB; Q6_K 51,3 GB; Q8_0 60,0 GB; BF16 112,8 GB. Sin tabla n-gram ni cabezal MTP: 19,9 GB, 23,1 GB, 28,8 GB, 37,3 GB y 70,1 GB respectivamente.
- El proyector de visión `mmproj` añade 0,9 GB en f16.
- GPU recomendadas: la entrada de imagen se probó en una NVIDIA H200 con llama.cpp `b13005`. Para cuantizaciones bajas (IQ4_XS, Q4_K_M) se requiere al menos una GPU con 24-48 GB de VRAM; para Q8_0 y BF16 se necesitan configuraciones multi-GPU o GPUs de 80 GB.
- GPU de consumo: IQ4_XS (32,0 GB) y Q4_K_M (35,2 GB) no caben en una RTX 4090 de 24 GB si se carga el archivo completo con tabla n-gram; sin tabla n-gram (19,9 GB y 23,1 GB) podrían caber en una RTX 4090 o RTX 3090 de 24 GB, aunque no se confirma en la información disponible.
- Opciones de despliegue: llama.cpp (build `b13005` o superior, primera que soporta Qwen4-35B-A3B con MTP), Ollama, LM Studio, Jan y llama-server con endpoint compatible con OpenAI. El modelo base puede servirse con vLLM.
- Latencia y throughput: no disponible; la model card menciona una tabla de speed-up por decodificación especulativa MTP, pero los valores no están incluidos en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-GGUF | 56,4B | no disponible | Apache 2.0 | GGUF | Finetune eficiente en tokens; 76,7% precisión media; multimodal |
| Qwen4-35B-A3B (base) | no disponible | no disponible | no disponible | safetensors | Modelo base; 77,9% precisión media; referencia de comparación |
| unsloth/Qwen4-35B-A3B-GGUF | no disponible | no disponible | no disponible | GGUF | Cuantizaciones dinámicas del base; referencia de tipos por tensor para Q4_K_M e IQ4_XS |

No se dispone de datos suficientes para comparar con otras alternativas de la misma categoría (mismo tamaño o misma tarea) en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- La decodificación greedy puede entrar en bucles; es necesario mantener la temperatura en el valor recomendado por la model card principal.
- La reducción de tokens de pensamiento (29%) implica una ligera pérdida de precisión media (76,7% frente a 77,9% del base), por lo que no es adecuado para tareas donde cada punto porcentual de exactitud sea crítico.
- Los intervalos de confianza de los benchmarks son amplios en algunas pruebas (por ejemplo, AIME 2026 con solo 30 preguntas y ±5-6 pp), lo que limita la significación estadística de las diferencias entre cuantizaciones.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación específico ni cobertura de idiomas.
- El tamaño total de los archivos (32-112,8 GB) y de la tabla n-gram (hasta 41,0 GB) exige planificación de almacenamiento y memoria; la tabla n-gram se puede omitir, pero no se detalla el impacto en calidad.
- La licencia Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base Qwen4-35B-A3B, no disponible en la información proporcionada.
- Requiere llama.cpp `b13005` o superior para el soporte de MTP; versiones anteriores no ejecutan correctamente el modelo.
- La entrada de imagen solo se probó en una NVIDIA H200 con llama.cpp `b13005`; el comportamiento en otras GPU no está documentado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-GGUF
- Modelo base (finetune): https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de referencia de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Especificación GGUF: https://github.com/ggml-org/ggml/blob/master/docs/gguf.md
- Sitio de BottleCap AI: https://www.bottlecapai.com/
