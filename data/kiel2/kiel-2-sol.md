# kiel2/Kiel-2-Sol

## Resumen

Kiel-2-Sol es un modelo de lenguaje conversacional de tipo causal, desarrollado por KielTech (publicado en Hugging Face bajo el usuario `kiel2`), obtenido mediante fine-tuning con LoRA sobre `meta-llama/Llama-3.2-3B-Instruct`. No es un modelo entrenado desde cero: hereda la arquitectura transformer de 3B parámetros de Llama 3.2 Instruct y añade una adaptación PEFT orientada a tareas empresariales de instrucción estructurada, razonamiento multi-paso y generación de salidas con formato estricto (JSON, esquemas de API, código).

El modelo se presenta como la pieza "premium" de un ecosistema de producción propio, con énfasis en despliegue serverless y de alto rendimiento mediante vLLM. La adaptación se realizó con un conjunto de 10.000 muestras extraídas de dos datasets públicos (`mlabonne/FineTome-100k` y `Arcee-AI/Llama-3.1-SuperNova-Lite`), en un entorno de una sola GPU NVIDIA T4 con carga en 4 bits y 100 pasos de entrenamiento.

Su relevancia práctica es limitada pero concreta: sirve como ejemplo de fine-tuning ligero y económico de un modelo pequeño (3B) para flujos conversacionales con formato controlado, y como alternativa desplegable en hardware modesto. Conviene señalar que el repositorio pesa 11,9 GB pese a estar basado en un modelo de 3B, lo que sugiere la presencia de múltiples artefactos (adaptadores, pesos fusionados y ficheros GGUF) y no debe interpretarse como el tamaño real de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Llama 3.2, decoder-only) con adaptadores LoRA |
| Parametros totales | No disponible de forma verificada (modelo base Llama 3.2 3B Instruct; el recuento del repo no esta verificado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible de forma explicita; el ejemplo de vLLM usa `max_model_len=2048` |
| Tipos de cuantizacion | 4-bit NormalFloat (nf4) durante el entrenamiento; se distribuyen ficheros GGUF; cuantizacion bitsandbytes en el ejemplo de vLLM |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) y GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `meta-llama/Llama-3.2-3B-Instruct`: un transformer causal decoder-only denso de 3.000 millones de parámetros. Sobre ella se aplica un fine-tuning supervisado (SFT) con PEFT/LoRA dirigido a los módulos de atención y MLP: `q_proj`, `v_proj`, `k_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. Los hiperparámetros declarados son rango LoRA 16, alpha 32, optimizador `paged_adamw_8bit`, tasa de aprendizaje 2e-4 con decaimiento coseno, batch por dispositivo de 2 con 4 pasos de acumulación de gradiente y un máximo de 100 pasos.

El entrenamiento se ejecutó en una única NVIDIA T4 con carga de pesos en 4 bits (nf4) y precisión de cómputo `bfloat16`, dentro de una restricción de 16 GB de VRAM, usando `transformers`, `peft`, `trl` (Supervised Fine-Tuning Trainer) y `bitsandbytes`. Los datos provienen de un flujo en streaming de 10.000 muestras de dos fuentes: `mlabonne/FineTome-100k`, orientada a fluidez conversacional y alineación de instrucciones, y `Arcee-AI/Llama-3.1-SuperNova-Lite`, destilada para inyectar patrones de razonamiento multi-paso. Se aplicó la plantilla de chat oficial de Llama 3 durante la ingesta. No se documenta uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Razonamiento multi-paso y resolución de problemas algorítmicos, según la model card.
- Cumplimiento estricto de formatos estructurados: salida JSON, sintaxis de código y esquemas de llamada a API.
- Seguimiento de instrucciones con plantilla de chat de Llama 3 (etiquetas de rol `user`/`assistant`).
- Generación de código y salidas con formato controlado.
- Despliegue compatible con endpoints y motores de inferencia de alto rendimiento (vLLM, bitsandbytes).
- Capacidades de tool calling y agentes: no documentadas de forma explícita en la información disponible.
- Capacidades de visión, audio o modo de razonamiento extendido: no disponibles.

## Casos de uso

- Generación de salidas JSON para integración con APIs: el modelo está ajustado para cumplir esquemas estructurales, por lo que puede usarse como capa de formateo en pipelines que requieren respuestas parseables (por ejemplo, extracción de campos de una conversación a un objeto JSON).
- Automatización empresarial de atención al cliente: gestión de diálogos multi-turno en inglés con instrucciones de rol y formato, desplegado tras vLLM para servir peticiones concurrentes.
- Generación de código en herramientas internas: producción de fragmentos de código y esquemas de llamada a funciones en flujos de asistencia al desarrollador, con validación posterior en CI.
- Enrutamiento y clasificación de peticiones: al ser un modelo de 3B desplegable en GPU modesta, puede actuar como clasificador o generador de etiquetas estructuradas en un sistema de orquestación de agentes.
- Prototipado rápido de asistentes conversacionales: su tamaño permite iterar en una sola GPU T4 o en GPUs de consumo, útil para validar flujos antes de escalar a modelos mayores.
- Despliegue serverless de bajo coste: el ejemplo oficial con vLLM y cuantización bitsandbytes apunta a entornos de contenedor con VRAM limitada (16 GB), adecuado para cargas moderadas.
- Generación de resúmenes de informes técnicos: la model card incluye un ejemplo de resumen de arquitectura de sistemas, aplicable a resúmenes de documentación interna en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. Como referencia del modelo base de 3B parámetros, la carga en 4 bits suele situarse en torno a 2-3 GB de VRAM, y en `bfloat16` en torno a 6-8 GB, pero estos valores no están confirmados en la información proporcionada.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA T4 (16 GB). Para inferencia, el ejemplo oficial usa vLLM con cuantización bitsandbytes, lo que sugiere GPUs de 16 GB o superiores.
- GPU de consumo: no se confirma compatibilidad explícita; por el tamaño del modelo base (3B) y la disponibilidad de ficheros GGUF, es plausible su ejecución en GPUs de consumo con 8-12 GB, pero no está documentado.
- Opciones de despliegue: vLLM (con `quantization="bitsandbytes"` y `load_format="bitsandbytes"`), y ficheros GGUF para motores compatibles tipo llama.cpp. No se mencionan Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kiel-2-Sol | Base 3B (no verificado) | No disponible (ejemplo con 2048) | Apache 2.0 | Hugging Face (`kiel2/Kiel-2-Sol`) | Fine-tuning LoRA de Llama 3.2 3B Instruct, solo inglés |
| Llama 3.2 3B Instruct | 3B | 128K (según documentación de Meta) | Llama 3.2 Community License | Hugging Face (Meta) | Modelo base; multilingüe y con contexto largo |
| Qwen2.5-3B-Instruct | 3B | 32K (según documentación de Qwen) | Apache 2.0 | Hugging Face (Alibaba) | Alternativa de tamaño similar, multilingüe |
| Phi-3.5-mini-instruct | 3.8B | 128K (según documentación de Microsoft) | MIT | Hugging Face (Microsoft) | Alternativa de tamaño similar, multilingüe |

Los datos de contexto y licencia de los modelos comparables provienen de su documentación pública y no de la información proporcionada en esta ficha; se incluyen como referencia orientativa. No hay benchmarks publicados de Kiel-2-Sol que permitan comparar rendimiento.

## Limitaciones y advertencias

- Solo soporta inglés (`en`); no hay evidencia de capacidades multilingües.
- El fine-tuning se realizó con solo 10.000 muestras y 100 pasos, lo que limita la magnitud de la adaptación respecto al modelo base.
- No se han publicado benchmarks; no hay evidencia cuantitativa de mejora sobre Llama 3.2 3B Instruct.
- Riesgo de alucinación inherente a un modelo de 3B parámetros, especialmente en tareas de razonamiento complejo.
- La model card declara que el modelo no debe usarse en sistemas críticos de seguridad sin supervisión ni en aplicaciones sin capas de validación.
- Aunque la licencia declarada es Apache 2.0, el modelo deriva de Llama 3.2, cuya licencia comunitaria impone condiciones adicionales; conviene verificar la compatibilidad para uso comercial.
- El repositorio pesa 11,9 GB, muy por encima de lo esperable para un modelo de 3B; debe revisarse qué artefactos contiene antes de descargarlo.
- La model card enlaza a una URL distinta (`kieltech-models/Kiel-2-Sol`) de la del repositorio real (`kiel2/Kiel-2-Sol`), lo que puede indicar documentación desactualizada o no verificada.
- No hay documentación explícita de soporte de tool calling ni de modo de razonamiento extendido.

## Enlaces

- Hugging Face: https://huggingface.co/kiel2/Kiel-2-Sol
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset `mlabonne/FineTome-100k`: https://huggingface.co/datasets/mlabonne/FineTome-100k
- Dataset `Arcee-AI/Llama-3.1-SuperNova-Lite`: https://huggingface.co/datasets/Arcee-AI/Llama-3.1-SuperNova-Lite
- Enlace alternativo citado en la model card (no verificado): https://huggingface.co/kieltech-models/Kiel-2-Sol
