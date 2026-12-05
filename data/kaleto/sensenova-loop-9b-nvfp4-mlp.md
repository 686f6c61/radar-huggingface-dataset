# Kaleto/SenseNova-Loop-9B-NVFP4-MLP

## Resumen

SenseNova-Loop-9B-NVFP4-MLP es una cuantización de 4 bits en formato NVFP4 del modelo multimodal SenseNova-Loop-9B, desarrollado originalmente por SenseTime (organización sensenova en Hugging Face) y empaquetado por el usuario Kaleto. El modelo base es un transformer con bucles (looped transformer) de aproximadamente 9.660 millones de parámetros que procesa texto e imágenes (pipeline image-text-to-text). Esta build concreta cuantiza únicamente las capas MLP y el LM head, manteniendo en BF16 la atención, las proyecciones DeltaNet, el tower de visión y la cabeza MTP, lo que la convierte en la variante NVFP4 más fiel al modelo original de las publicadas por este autor.

La relevancia de esta ficha es doble: por un lado documenta una técnica de cuantización selectiva (W4A16 sobre MLPs) que busca preservar calidad frente a cuantizaciones completas del decodificador; por otro, está optimizada para hardware NVIDIA Blackwell y, específicamente, para el DGX Spark / GB10, donde alcanza 14 tok/s por stream (24,6 tok/s con decodificación especulativa MTP), aproximadamente el doble que el modelo BF16 en el mismo motor. Requiere el plugin fuera de árbol `vllm-sensenova-loop` y vLLM 0.31.0.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en safetensors y un tamaño de repositorio de 15 GB (10,9 GB en disco para los pesos). Está pensado para quienes sirven con vLLM en Blackwell y priorizan precisión sobre velocidad máxima, ya que existe una variante hermana (NVFP4 completa) más rápida pero con mayor desviación respecto a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer) con atención, proyecciones DeltaNet y cabezas mHC; multimodal con tower de visión |
| Parametros totales | 9.656.254.576 (9,66 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 (W4A16_NVFP4) sobre 96 lineales: `mlp.{gate,up,down}_proj` en las 32 capas y `lm_head` (weight-only); atención, DeltaNet, embeddings, normas, routers mHC, `loop_gate`, `conv1d`, `A_log`/`dt_bias`, tower de visión y cabeza MTP en BF16/FP32 |
| Idiomas soportados | No disponible (la model card menciona tareas de chat en EN/DE para benchmarks, pero no declara lista oficial de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint nvidia-modelopt 0.43), libreria vllm |

## Arquitectura y entrenamiento

El modelo base SenseNova-Loop-9B emplea una arquitectura de transformer con bucles: las capas 4 a 27 se visitan dos veces durante el forward pass, lo que incrementa la profundidad efectiva sin aumentar el número de parámetros. Incorpora proyecciones DeltaNet (una variante de atención lineal/estado recurrente), routers mHC en FP32, un `loop_gate`, capas `conv1d` y parámetros `A_log`/`dt_bias` también en FP32, además de un tower de visión para entrada de imágenes y una cabeza MTP (multi-token prediction) para decodificación especulativa. Esta build mantiene todos esos componentes byte a byte idénticos al modelo fuente y solo cuantiza las MLPs y el LM head.

El proceso de cuantización usó 64 secuencias de 1.024 tokens de texto mixto como calibración, pasadas por el forward real con bucles (capas 4-27 visitadas dos veces). El LM head (248K × 4096) se cuantizó en modo weight-only sin calibración, en una revisión posterior (2026-11-19) que mejoró la velocidad un 14 % (22 % con MTP) y redujo el tamaño en 1,5 GB, a costa de subir la KLD media de 0,086 a 0,094. No se dispone de información sobre el dataset de entrenamiento original del modelo base (número de tokens, composición, uso de RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline image-text-to-text).
- Comprensión de imágenes: el tower de visión se mantiene en BF16 y se sirve a través del plugin; validado en siete pruebas (formas, OCR, gráficos, fotos, banners, dos imágenes simultáneas, texto antes de imagen) con respuestas correctas.
- Razonamiento con modo "thinking" (la model card menciona "thinking off" en los benchmarks, lo que implica que existe un modo thinking activable).
- Decodificación especulativa mediante la cabeza MTP incluida (1 token draft, aceptación del 69 %).
- Soporte multilingüe parcial: los benchmarks cubren tareas en inglés y alemán.
- No se menciona soporte explícito de tool calling, function calling ni capacidades de agente en la información disponible.

## Casos de uso

- Asistente conversacional multimodal en local: desplegado con vLLM sobre un DGX Spark o GPU Blackwell, el modelo mantiene conversaciones multi-turno con entrada de texto e imágenes, con 10 GiB de pesos en memoria que dejan espacio para caché KV y otras cargas en un dispositivo de 128 GB unificados.
- Procesamiento de documentos con OCR y gráficos: las pruebas de imagen (OCR, chart, banner) confirman que puede extraer texto y describir figuras; útil en pipelines de digitalización de facturas, informes o capturas.
- Servicio de chat de baja concurrencia con MTP: con decodificación especulativa alcanza 24,6 tok/s por stream y 76 tok/s agregados en cuatro streams, adecuado para equipos pequeños o entornos de desarrollo que necesitan respuestas interactivas sin infraestructura de datacenter.
- Evaluación comparativa de cuantizaciones: sirve como referencia de "calidad primero" en NVFP4 para investigadores que estudian el impacto de cuantizar solo MLPs frente a cuantizar el decodificador completo (KLD 0,094 frente a 0,160 de la variante completa).
- Prototipado de aplicaciones de visión-lenguaje en Blackwell: al mantener el tower de visión en BF16, es apropiado para validar productos que requieren fidelidad visual antes de pasar a producción con variantes más agresivas.
- Investigación sobre transformers con bucles: al preservar intactos los routers mHC, el `loop_gate` y las proyecciones DeltaNet, permite estudiar el comportamiento de estas arquitecturas en precisión mixta sin alterar los componentes específicos del diseño.

## Benchmarks y rendimiento

Velocidad en DGX Spark (GB10), vLLM 0.31.0 con plugin, caché KV en BF16, seis tareas de chat EN/DE, thinking off, hasta 384 tokens nuevos, greedy. Decodificación en tok/s para un stream / total en cuatro streams:

| Build | Pesos en memoria | Sin MTP | MTP, 1 token draft |
|---|---:|---:|---:|
| BF16 (fuente) | 17,8 GiB | 7,5 / 22 | 12,2 / 31 |
| Esta build | 10,0 GiB | 14,0 / 53 | 24,6 / 76 |
| Esta build antes del 2026-11-19 (LM head BF16) | 11,3 GiB | 12,3 / 50 | 20,1 / 67 |
| NVFP4 completa (hermana) | 7,2 GiB | 25,9 / 90 | 36,6 / 126 |
| SenseNova AWQ (oficial) | 5,5 GiB | 27,5 / 77 | 39,4 / 104 |

Calidad (KLD media frente a BF16, 72.633 posiciones en un GB10; las marcas * medidas sobre 71.610 posiciones contra el modelo BF16 en transformers):

| Build | Tamano | KLD media ↓ | Mismo token top ↑ |
|---|---:|---:|---:|
| AtomicChat AD-Q4_K_M (GGUF, imatrix) | 5,96 GB | 0,054 | 92,6 % |
| Esta build | 10,9 GB | 0,094 * | 88,7 % * |
| Esta build antes del 2026-11-19 | 12,4 GB | 0,087 | 90,0 % |
| SenseNova Q4_K_M (GGUF oficial) | 5,82 GB | 0,111 | 89,2 % |
| balllvin NVFP4 (QAD) | 8,9 GB | 0,139 | 87,3 % |
| NVFP4 completa (hermana) | 7,9 GB | 0,160 * | 85,5 % * |
| SenseNova AWQ (oficial) | 5,7 GB | 0,167 * | 85,1 % * |

KLD media por tipo de texto (esta build): noticias 0,207 · wiki EN 0,085 · wiki DE 0,104 · código 0,089 · chat 0,043 · role-play 0,064. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 10,0 GiB de pesos en memoria incluyendo el tower de visión; la cabeza MTP añade 0,5 GiB. Con caché KV en BF16 y contexto moderado, un dispositivo de 16-24 GB es suficiente; en DGX Spark (128 GB unificados) sobra espacio.
- GPU recomendadas: NVIDIA Blackwell, en particular DGX Spark / GB10 (objetivo principal); requiere tensor cores NVFP4, por lo que no funciona en arquitecturas anteriores (Ampere, Hopper) sin fallback.
- Consumer GPU: no cabe esperar soporte en RTX 4090 (Ada Lovelace) para NVFP4 nativo; la model card dirige a usuarios de llama.cpp o Mac hacia los builds GGUF y MLX de la tarjeta hermana.
- Despliegue: vLLM 0.31.0 con el plugin fuera de árbol `vllm-sensenova-loop` (empaqueta la implementación de vLLM de SenseTime). Para MTP: `--speculative-config '{"method": "mtp", "num_speculative_tokens": 1}'`.
- Latencia y throughput: 14,0 tok/s por stream sin MTP y 24,6 tok/s con MTP en GB10; 53 tok/s y 76 tok/s agregados en cuatro streams respectivamente. Tasa de aceptación del token draft: 69 %.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD) | Velocidad (tok/s, 1 stream) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Esta build (NVFP4-MLP) | 9,66 B | no disponible | 0,094 | 14,0 (24,6 con MTP) | Apache 2.0 | Hugging Face, requiere plugin vLLM |
| Kaleto NVFP4 completa | 9,66 B | no disponible | 0,160 | 25,9 (36,6 con MTP) | Apache 2.0 | Hugging Face |
| SenseNova AWQ oficial | 9,66 B | no disponible | 0,167 | 27,5 (39,4 con MTP) | Apache 2.0 | Hugging Face |
| AtomicChat AD-Q4_K_M (GGUF) | 9,66 B | no disponible | 0,054 | no disponible (llama.cpp) | Apache 2.0 | Hugging Face |
| SenseNova Q4_K_M (GGUF oficial) | 9,66 B | no disponible | 0,111 | no disponible (llama.cpp) | Apache 2.0 | Hugging Face |

Todas las variantes derivan del mismo modelo base; la comparativa relevante es de formato y estrategia de cuantización, no de arquitectura. La build GGUF de AtomicChat logra menor KLD a la mitad de tamaño, pero NVFP4 ofrece aproximadamente 3 veces la velocidad de decodificación del fork de llama.cpp en GB10 según la model card.

## Limitaciones y advertencias

- Requiere hardware Blackwell con soporte NVFP4; no es desplegable en GPUs anteriores ni en CPU sin conversión.
- Depende de un plugin fuera de árbol (`vllm-sensenova-loop`) y de una versión concreta de vLLM (0.31.0); la compatibilidad futura no está garantizada.
- Mayor desviación respecto a BF16 que la GGUF de AtomicChat (KLD 0,094 frente a 0,054) y que la versión previa con LM head en BF16 (0,087); el texto de noticias es el tipo con peor KLD (0,207).
- La cuantización del LM head se hizo weight-only sin calibración, lo que puede afectar a la distribución de probabilidades en la cola del vocabulario.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de sesgo ni de robustez en la información disponible.
- Idiomas oficialmente soportados no declarados; los benchmarks solo cubren EN y DE.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base SenseNova-Loop-9B antes de uso comercial en producción.
- El modelo tiene pocas descargas (176) y cero likes en el momento de la consulta, lo que limita la validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kaleto/SenseNova-Loop-9B-NVFP4-MLP
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Variante hermana NVFP4 completa: https://huggingface.co/Kaleto/SenseNova-Loop-9B-NVFP4
- Plugin vLLM: https://github.com/KaletoAI/vllm-sensenova-loop
- Revisión previa con LM head en BF16: https://huggingface.co/Kaleto/SenseNova-Loop-9B-NVFP4-MLP/tree/e2a005e0
- GGUF oficial de SenseNova: https://huggingface.co/sensenova/SenseNova-Loop-9B-GGUF
- AWQ oficial de SenseNova: https://huggingface.co/sensenova/SenseNova-Loop-9B-AWQ
- GGUF de AtomicChat: https://huggingface.co/AtomicChat/SenseNova-Loop-9B-GGUF
- NVFP4 QAD de balllvin: https://huggingface.co/balllvin/SenseNova-Loop-9B-NVFP4
