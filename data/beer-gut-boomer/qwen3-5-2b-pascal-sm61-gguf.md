# Beer-Gut-Boomer/Qwen3.5-2B-Pascal-sm61-GGUF

## Resumen

Qwen3.5-2B-Pascal-sm61-GGUF es una redistribución cuantizada en formato GGUF del modelo base Qwen/Qwen3.5-2B, publicada por el usuario Beer-Gut-Boomer bajo licencia Apache 2.0. El objetivo del repositorio no es entrenar un modelo nuevo, sino ofrecer una conversión específicamente optimizada para GPUs NVIDIA Pascal (arquitectura sm_61, como GT 1030, GTX 1050 Ti, GTX 1070/1080, Tesla P40) y para hosts con CPU anteriores a AVX2, donde las cuantizaciones comunitarias estándar rinden peor o directamente no son compatibles.

El modelo base es un transformer denso de aproximadamente 1.942 millones de parámetros (etiquetado comercialmente como 2B) con capacidades conversacionales, de generación de código y de tool calling. La conversión aplica cuantización lineal K-quant (Q4_K, Q6_K, Q8_0) calibrada con una matriz de importancia (`imatrix`) sobre un corpus de unos 630.000 tokens con énfasis en código Python/C++17/CUDA, JSON y tool calling, sin ningún tipo de fine-tuning ni actualización de pesos.

Su relevancia actual radica en que permite ejecutar un modelo de 2B en hardware Pascal con 2-4 GB de VRAM, un segmento que las herramientas de inferencia modernas suelen abandonar en favor de Tensor Cores y cuantizaciones IQ/MXFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3.5-2B) |
| Parametros totales | 1.942.653.248 (~1,94B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card menciona 131K KV en el contexto de planificacion de VRAM, pero no confirma el contexto nativo del modelo) |
| Tipos de cuantizacion | Q4_K, Q6_K, Q8_0 (solo K-quants lineales de ancho par; sin BF16, F16, IQ*, Q3_K, Q5_K ni MXFP4) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en este repo) |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: es una conversión de pesos del checkpoint Qwen/Qwen3.5-2B con `do_lora = False`, es decir, sin LoRA ni RL, para evitar deriva de comportamiento y olvido catastrófico. La arquitectura subyacente es la del modelo base Qwen3.5-2B, un transformer denso de ~1,94B parámetros orientado a generación de texto conversacional.

El proceso técnico destacable es la cuantización K-quant con calibración `llama-imatrix` sobre un corpus de ~630.000 tokens (40% Python/C++17/CUDA sm_61, 25% tool calling/JSON, 20% matemáticas y razonamiento, 15% prosa). La selección de Q4_K, Q6_K y Q8_0 responde a las limitaciones de Pascal sm_61: ausencia de Tensor Cores, tasa FP16 nativa de 1:64 y soporte rápido de INT8 vía `__dp4a`. Los bloques `block_q4_K` (144 bytes, `qs[128]`) se alinean con líneas de caché GPU de 128 bytes y se desempaquetan en 2 operaciones ALU antes de `__dp4a`, evitando las tablas de búsqueda de 9 operaciones de IQ4_XS. La conversión se verificó con un script de auditoría (`pascal_gguf_audit.py`) que confirma 0 tensores prohibidos y sumas SHA256.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `text-generation`, tag `conversational`).
- Generación de código, con calibración específica en Python, C++17 y CUDA sm_61.
- Tool calling / function calling, reforzado por la calibración sobre JSON y etiquetas tool_call.
- Razonamiento y matemáticas (20% del corpus de calibración).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión, audio o modo thinking: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de código en estaciones de trabajo antiguas: el modelo puede generar y completar código Python/C++17 en equipos con GTX 1050 Ti o GT 1030, donde la cuantización Q4_K calibrada con corpus de código preserva mejor la sintaxis que una cuantización genérica.
- Agentes de tool calling en local: la calibración sobre JSON y etiquetas tool_call permite integrar el modelo en pipelines de agentes que llaman a APIs o ejecutan funciones, con salida estructurada más fiable que en cuantizaciones no calibradas.
- Chat conversacional en entornos con VRAM limitada: con Q4_K en ~1,15 GiB, cabe en una GT 1030 de 2 GB y permite desplegar un asistente conversacional sin depender de la nube.
- Prototipado y evaluación offline: investigadores que necesitan probar flujos de agentes o prompts en hardware Pascal pueden usar este GGUF como banco de pruebas reproducible, con sumas SHA256 verificables.
- Educación y docencia: el modelo permite demostrar conceptos de cuantización K-quant, `imatrix` y ejecución en GPU sin Tensor Cores en laboratorios con hardware modesto.
- Inferencia en servidores con Tesla P40 o Quadro P5000: con Q8_0 o Q6_K, el modelo puede servir peticiones concurrentes en GPUs de datacenter Pascal que aún están en producción.
- Despliegue con offload a RAM: en configuraciones donde los pesos exceden la VRAM de una sola tarjeta, el pipeline PolyStrata (`PeerExpertCache`) permite ejecutar el modelo con caché en RAM del host.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K ~1,15 GiB; Q8_0 y Q6_K no tienen tamaño exacto publicado en la información disponible, pero el repo completo ocupa 3,3 GB.
- GPU recomendadas: GT 1030 (2 GB) para Q4_K; GTX 1050 Ti (4 GB) para Q8_0; también GTX 1070/1080, Quadro P2000/P2200, Quadro P5000/P6000 y Tesla P40.
- Cabe en GPU consumer: sí, en GT 1030 2 GB y GTX 1050 Ti 4 GB, dentro del tier 0/1 (2-4 GB) que el autor define como objetivo.
- Opciones de despliegue: llama.cpp (build personalizada sm_61), ik_llama.cpp, Pascal-GP102-sFNX-Port, PolyStrata (`strata-poly`) para offload a RAM, y motores multi-GPU con TP=2 para configuraciones de doble P6000/P40.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-Pascal-sm61-GGUF | ~1,94B | No disponible | Sin benchmarks publicados | Apache 2.0 | GGUF en HF, 909 descargas |
| Qwen/Qwen3.5-2B (base) | ~1,94B | No disponible | Sin datos en esta ficha | Apache 2.0 | Checkpoint original en HF |
| Otras cuantizaciones GGUF de Qwen3.5-2B | ~1,94B | No disponible | No comparable sin datos | Apache 2.0 | Repos comunitarios genéricos |

La diferencia principal frente al modelo base y a cuantizaciones comunitarias genéricas no es de parámetros ni de contexto, sino de compatibilidad con Pascal sm_61: este repo excluye explícitamente BF16, F16, IQ*, Q3_K, Q5_K y MXFP4, y calibra la cuantización con un corpus orientado a código y tool calling.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al no haber fine-tuning, hereda los sesgos del modelo base Qwen3.5-2B.
- Riesgo de alucinación: no evaluado en la información disponible; un modelo de ~2B parámetros suele tener mayor tasa de alucinación que modelos de mayor tamaño.
- Limitaciones de contexto o idioma: los idiomas soportados no están documentados en la ficha del repo; el contexto nativo no se confirma (solo se menciona 131K KV en la planificación de VRAM).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen3.5-2B, que puede tener términos adicionales.
- Caveats para producción: la cuantización Q4_K introduce pérdida de precisión frente a los pesos originales; la calibración `imatrix` mitiga el impacto en código y tool calling, pero no lo elimina. El repo está orientado a un hardware muy concreto (Pascal sm_61) y puede no ser la mejor opción en GPUs Ampere/Hopper.
- El autor advierte de que el pipeline incluye componentes (LoRA, GRPO, DFlash2) aplicados a otros modelos del mismo proyecto, pero no a este: para Qwen3.5-2B la conversión es de cero deriva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Qwen3.5-2B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Proyecto Pascal sm_61 LLM Training Factory: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory
- Script de auditoría GGUF: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/scripts/pascal_gguf_audit.py
- Matriz de motores de inferencia: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/ENGINE_MODEL_MATRIX.md
- Pascal-GP102-sFNX-Port: https://github.com/Hypo30285/Pascal-GP102-sFNX-Port
- PolyStrata (offload a RAM): https://github.com/Hypo30285/PolyStrata-on-13-year-old-Z420-with-RTX-1050Ti-4GB
