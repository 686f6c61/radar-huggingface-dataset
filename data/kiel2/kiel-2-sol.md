# kiel2/Kiel-2-Sol

## Resumen

Kiel-2-Sol es un modelo de lenguaje conversacional derivado de `meta-llama/Llama-3.2-3B-Instruct` mediante ajuste fino con LoRA (PEFT) y orientado, segun su autor (KielTech), a despliegues empresariales de alto volumen. Se distribuye como adaptador LoRA sobre el modelo base de Meta, con versiones adicionales en formato GGUF, y esta pensado para tareas de dialogo multi-turno, razonamiento en varios pasos y salidas estructuradas (JSON, esquemas de API, sintaxis de codigo).

El ajuste se realizo sobre una mezcla reducida de 10.000 muestras extraidas de `mlabonne/FineTome-100k` y `Arcee-AI/Llama-3.1-SuperNova-Lite`, con LoRA de rango 16 sobre los modulos de atencion y MLP, en un espacio de trabajo de 4 bits NF4 sobre una unica GPU NVIDIA T4. El modelo hereda la arquitectura transformer causal y la ventana de contexto de Llama 3.2 3B Instruct, y su licencia declarada es Apache 2.0, aunque el modelo base de Meta tiene su propia licencia comunitaria de Llama 3.2 que conviene revisar antes de uso comercial.

Es relevante ahora porque ejemplifica el patron de adaptaciones LoRA de bajo coste (100 pasos, una T4) sobre modelos pequenos de 3B para nichos empresariales concretos, y porque el autor publica tanto el adaptador como pesos GGUF, lo que facilita su evaluacion en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only), derivado de Llama 3.2 3B Instruct; ajuste fino con LoRA/PEFT |
| Parametros totales | No disponible de forma verificada (el modelo base Llama 3.2 3B Instruct tiene aproximadamente 3.210 millones de parametros; el recuento del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita en la model card; el ejemplo de vLLM usa `max_model_len=2048`. El modelo base Llama 3.2 3B Instruct soporta hasta 128.000 tokens |
| Tipos de cuantizacion | 4-bit NormalFloat (NF4) durante el entrenamiento; pesos GGUF publicados (niveles de cuantizacion GGUF no detallados) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (declarada en el repo; el modelo base de Meta tiene licencia comunitaria Llama 3.2) |
| Formato de pesos | Safetensors (adaptador LoRA/PEFT) y GGUF |

## Arquitectura y entrenamiento

Kiel-2-Sol es un ajuste fino por parametros eficientes (LoRA) sobre `meta-llama/Llama-3.2-3B-Instruct`, un transformer causal decoder-only. El adaptador se aplica a los siete modulos habituales de atencion y MLP: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, con rango r=16 y alpha=32. El entrenamiento se ejecuto con `transformers`, `peft`, `trl` (Supervised Fine-Tuning Trainer) y `bitsandbytes`, cargando los pesos en 4 bits NF4 con precision de calculo `bfloat16` sobre una unica NVIDIA T4 de 16 GB de VRAM.

Los datos de entrenamiento consisten en 10.000 muestras en streaming extraidas de dos fuentes: `mlabonne/FineTome-100k`, para alineacion conversacional y estilo de respuesta, y `Arcee-AI/Llama-3.1-SuperNova-Lite`, para inyectar patrones de razonamiento multi-paso y seguimiento de instrucciones. Se aplico la plantilla de chat oficial de Llama 3 durante la ingesta. Los hiperparametros incluyen tasa de aprendizaje 2e-4 con decaimiento coseno, batch por dispositivo de 2, acumulacion de gradientes de 4, optimizador `paged_adamw_8bit` y un maximo de 100 pasos. No se menciona RLHF, DPO ni ninguna innovacion de decodificacion o atencion en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat de Llama 3.
- Seguimiento de instrucciones y salidas estructuradas (JSON, esquemas de llamada a API, sintaxis de codigo).
- Razonamiento en varios pasos y resolucion de problemas algoritmicos, segun el autor, gracias a la mezcla con `SuperNova-Lite`.
- Gestion de dialogo multi-turno con contexto largo, heredado del modelo base.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- Soporte de tool calling y function calling: no se documenta explicitamente en la model card; solo se mencionan "precise API calling schemas" como objetivo de salida estructurada.
- Capacidades de agente y multi-step reasoning: declaradas de forma generica, sin detalles tecnicos.
- Capacidades multilingues: solo ingles declarado.
- Modo de razonamiento (thinking), vision o audio: no disponibles.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en ingles apoyandose en la ventana de contexto del modelo base, con respuestas ajustadas al estilo conversacional de FineTome-100k.
- Generacion de codigo y salidas JSON en pipelines internos: su enfasis en cumplimiento estructural lo hace adecuado para generar payloads JSON o fragmentos de codigo validables con un parser posterior.
- Enrutamiento y clasificacion de solicitudes en backends empresariales: con 3B de parametros y despliegue en vLLM, puede atender peticiones de clasificacion o extraccion de campos a bajo coste por token.
- Prototipado rapido de asistentes conversacionales: al publicarse como adaptador LoRA y en GGUF, permite evaluar el comportamiento en portatiles o GPUs de consumo antes de invertir en modelos mayores.
- Generacion de resumenes de documentacion tecnica: el ejemplo de la model card muestra la generacion de resumenes de arquitectura de sistemas, tarea replicable para informes internos.
- Automatizacion de flujos con salida estructurada: puede actuar como primer eslabon de un pipeline que valide esquemas antes de invocar APIs externas, siempre con capas de validacion.
- Evaluacion comparativa de adaptaciones LoRA: util como referencia para investigadores que quieran medir el efecto de 100 pasos de SFT sobre un modelo base de 3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. Como referencia orientativa del modelo base Llama 3.2 3B Instruct: aproximadamente 6-7 GB en FP16/BF16, unos 2-3 GB en cuantizacion 4-bit y alrededor de 2 GB en GGUF Q4.
- GPU recomendadas: el autor entreno sobre una NVIDIA T4 de 16 GB; para inferencia son suficientes GPUs de consumo como RTX 3060 12 GB, RTX 4070 o superiores, y GPUs de datacenter como A10, L4, A100 o H100 para despliegues de alto volumen.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB o mas segun la cuantizacion elegida.
- Opciones de despliegue: vLLM (el autor incluye un ejemplo con `quantization="bitsandbytes"` y `max_model_len=2048`), llama.cpp u Ollama mediante los pesos GGUF publicados, y carga directa con `transformers` + `peft` para el adaptador LoRA.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kiel-2-Sol | ~3,2B (base Llama 3.2 3B Instruct) | No disponible en la card; ejemplo con 2048, base hasta 128k | Sin benchmarks publicados | Apache 2.0 declarada (base con licencia Llama 3.2) | Hugging Face (LoRA + GGUF) |
| meta-llama/Llama-3.2-3B-Instruct | ~3,2B | Hasta 128k | Benchmarks publicados por Meta | Licencia comunitaria Llama 3.2 | Hugging Face |
| Qwen2.5-3B-Instruct | ~3,1B | Hasta 32k | Benchmarks publicados por el autor | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | ~3,8B | Hasta 128k | Benchmarks publicados por Microsoft | MIT | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de Llama 3.2 y de datasets conversacionales en ingles, es esperable sesgo hacia contenido en ingles y sesgos propios del modelo base.
- Riesgo de alulcinacion: no se reportan evaluaciones de fidelidad; el ajuste con solo 100 pasos y 10.000 muestras no garantiza mejoras sistematicas frente al modelo base.
- Limitaciones de contexto e idioma: solo se declara ingles; la longitud de contexto efectiva no se especifica y el ejemplo de despliegue limita a 2048 tokens.
- Restricciones de licencia: aunque el repo declara Apache 2.0, el modelo base `meta-llama/Llama-3.2-3B-Instruct` esta sujeto a la licencia comunitaria de Llama 3.2, que impone condiciones adicionales para uso comercial y requiere revisar la compatibilidad de la licencia derivada.
- El recuento de parametros del repo no esta verificado y el tamano del repositorio (11,9 GB) es desproporcionado para un adaptador LoRA sobre un modelo de 3B, lo que sugiere posible inclusion de pesos completos o multiples formatos; conviene inspeccionar los archivos antes de desplegar.
- Uso fuera de alcance segun el autor: sistemas criticos de seguridad sin supervision, generacion de texto malicioso y aplicaciones sin capas de validacion.
- El modelo es una adaptacion de bajo coste (100 pasos, una T4); no hay evidencia publicada de que supere al modelo base en tareas estandar.

## Enlaces

- Hugging Face: https://huggingface.co/kiel2/Kiel-2-Sol
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset FineTome-100k: https://huggingface.co/datasets/mlabonne/FineTome-100k
- Dataset Arcee-AI/Llama-3.1-SuperNova-Lite: https://huggingface.co/datasets/Arcee-AI/Llama-3.1-SuperNova-Lite
