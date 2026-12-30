# AlperKTS/KTS-Bilge-9B-Reasoning-FP8

## Resumen

KTS-Bilge-9B-Reasoning-FP8 (v3 Apex) es la versión cuantizada en FP8 del modelo de razonamiento de 9.031.693.312 parámetros desarrollado por la comunidad AlperKTS sobre la base BILGEM-AI/Bilge-9B-base. Se trata de una cuantización W8A8 dinámica en float8_e4m3fn mediante compressed-tensors, pensada para despliegues de alta eficiencia en GPUs NVIDIA Ada Lovelace (RTX 4090, L40S), Hopper (H100, H200) y Blackwell con vLLM o SGLang.

El modelo está orientado al razonamiento en turco e inglés, con un modo de pensamiento conmutable: con enable_thinking=False responde de forma directa y con enable_thinking=True (etiquetas think, esfuerzo medium) genera un bloque de razonamiento interno. Soporta además tool calling con los esquemas tool_call y tool_response, y fue entrenado sobre 14 datasets en su mayoría turcos de SFT, DPO y refuerzo verificable.

Es relevante porque ofrece una ventana de contexto de 40.960 tokens con un coste de memoria muy reducido gracias al formato FP8, y porque publica benchmarks estandarizados y datos detallados del proceso de entrenamiento (fases, pasos y horas reales sobre una sola A100 de 80 GB), lo que facilita la evaluacion y la reproduccion por parte de desarrolladores e investigadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (family qwen3) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | No disponible (modelo denso, no MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | FP8 W8A8 dinamico (float8_e4m3fn) con compressed-tensors; lm_head y embed_tokens en BF16 (~9,51 GB) |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Bilge Community 1.0 (license: other, license_name: bilge-community-1.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de BILGEM-AI/Bilge-9B-base, una arquitectura transformer de tipo Qwen3 con 9.031.693.312 parámetros. La versión FP8 aplica cuantizacion W8A8 dinámica en float8_e4m3fn mediante compressed-tensors, manteniendo lm_head y embed_tokens en BF16 para conservar calidad en la capa de salida y el escalado de vocabulario.

El entrenamiento se realizó en cuatro fases consecutivas sobre una única NVIDIA A100 de 80 GB, con 2.777 pasos registrados y 24 horas y 5 minutos totales: (1) Full-SFT en BF16, lr=2e-5, batch efectivo 32, longitud máxima 4.096, 1 epoch sobre 300.346 ejemplos (~168M tokens); (1.5) Micro-SFT con LoRA r=64, α=128 y lr=1.5e-5 sobre 7.796 ejemplos on/off; (2) APO-zero DPO con LoRA r=64, α=128, lr=2.5e-6 y β=0.1 sobre 24.722 pares; (3A) Dr.GRPO híbrido con LoRA r=32, α=64, lr=2e-6, β=0.04 y G=8 sobre 50.000 ejemplos RLVR. Los datasets empleados abarcan SFT turco, razonamiento destilado, GSM8K en turco, tool calling turco, ciberseguridad (Trendyol, Fenrir), DPO de razonamiento, HelpSteer3-TR, DAPO-Math-Turkish y MCQ RLVR.

## Capacidades

- Generación de texto conversacional en turco e inglés.
- Razonamiento con modo de pensamiento conmutable (etiquetas think) mediante enable_thinking=True/False y el parámetro de esfuerzo medium.
- Matemáticas: entrenado sobre GSM8K-TR, DAPO-Math-14k-Turkish y MCQ RLVR.
- Generación de código (evaluado en HumanEval).
- Tool calling y function calling con el parámetro tools y los esquemas tool_call / tool_response.
- Razonamiento multi-paso y uso como agente, con refuerzo verificable (RLVR) en la fase de entrenamiento.
- Conocimiento específico de ciberseguridad (datasets Trendyol y Fenrir v2.1; CyberMetric-2000 y Turkish Cyber Controls).
- Capacidades multilingües limitadas a los idiomas declarados: tr y en.
- Compatibilidad con text-generation-inference y endpoints compatibles con la API de Hugging Face.

## Casos de uso

- Atención al cliente automatizada en turco: conversaciones multi-turno con hasta 40.960 tokens de contexto y modo thinking desactivable para reducir latencia en respuestas directas.
- Asistentes de razonamiento matemático en educación: resolución paso a paso de problemas GSM8K en turco con el modo thinking activado, que sube la precisión en GSM8K-TR hasta el 78,09 % según benchmarks internos.
- Generación de código asistida: integración en plugins de editor o pipelines de CI/CD, con evaluación en HumanEval (44,97 % avg@4) y soporte de tool calling para ejecutar acciones sobre el entorno.
- Agentes con llamada a herramientas: orquestación de APIs externas mediante tool_call/tool_response, con precisión medida del 75,16 % en Turkish Tool-Use Eval con thinking activo y 81,27 % con thinking desactivado.
- Análisis de seguridad y ciberinteligencia: clarificación de preguntas MCQ de ciberseguridad (CyberMetric-2000 con 74,75 % en modo thinking off) y elaboración de controles en turco.
- Despliegue en producción con alta eficiencia: servicio vLLM o SGLang sobre RTX 4090, L40S, H100 o Blackwell aprovechando el formato FP8 W8A8 dinámico para reducir VRAM y aumentar throughput.
- Evaluación de instrucciones y formateo estructurado: generación de JSON estricto en flujos de extracción de datos, con un 95,27 % de strict_json en Turkish Tool-Use Eval en modo thinking off.
- Chat de bajo consumo en entornos locales: una vez dispuesta la versión GGUF o MLX, uso en portátiles Apple o GPUs de consumo con cuantizaciones alternativas del mismo modelo base.

## Benchmarks y rendimiento

Resultados estandarizados sobre el modelo BF16 v3 Apex (protocolo ipekbayrak/bilge-benchmark-audit, lm-eval + vLLM, think=OFF, greedy, repetition_penalty=1.0):

| Benchmark | Metrica / ajuste | v3 Apex (BF16) |
|---|---|---:|
| HellaSwag-TR | acc_norm (0-shot) | 64,74 % |
| TurkishMMLU | 0-shot / 5-shot | 41,44 % / 48,44 % |
| Belebele-TR | 0-shot | 74,22 % |
| PIQA-TR | acc_norm (0-shot) | 73,07 % |
| ARC-TR | MC / acc_norm (0-shot) | 71,16 % / 46,50 % |
| GSM8K-TR | 5-shot base (strict / flex) | 59,67 % / 60,05 % |
| IFEval-TR | prompt / inst (strict) | 40,29 % / 50,57 % |

Resultados internos del autor sobre el modelo BF16 v3 Apex (vLLM, seed=42, rp=1.0, conjuntos completos):

| Benchmark | Modo | N | v3 Apex | Notas |
|---|---|---:|---:|---|
| GSM8K-TR | Thinking ON | 1319 | 78,09 % | 82,07 % dentro de think cerrado |
| ARC-Challenge-TR | Thinking ON | 1172 | 77,39 % | 907/1172 |
| GSM8K-EN | Thinking ON | 1319 | 72,10 % | 951/1319 |
| TurkishMMLU | Thinking ON | 900 | 53,33 % | 480/900 |
| HumanEval | Thinking ON | 164 | 44,97 % | avg@4 (k=4) |
| Turkish Tool-Use Eval | Thinking ON | 785 | 75,16 % | strict_json 80,95 %, no_call 75,86 % |
| CyberMetric-2000 | Thinking OFF | 2000 | 74,75 % | MCQ de ciberseguridad |
| Turkish Cyber Controls | Thinking OFF | 100 | 34,00 % | official_titles 63,00 %, annotated_tr 100,00 % |
| Turkish Tool-Use Eval | Thinking OFF | 785 | 81,27 % | strict_json 95,27 % |
| Apex UX, Safety & Neg-RAG | Hibrido | 22 | 100,00 % | 22/22, cero fugas de identidad |

Nota: estos resultados corresponden a la versión BF16 del modelo base; el autor no publica cifras específicas para la versión FP8.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: los pesos cuantizados ocupan aproximadamente 9,51 GB más overhead de KV cache; para 40.960 tokens de contexto completo el consumo adicional de KV cache puede superar los 10-20 GB según lote y configuración.
- GPUs recomendadas: NVIDIA Ada Lovelace (RTX 4090, L40S), Hopper (H100, H200) y Blackwell, según indica el autor como objetivo de alto rendimiento con vLLM / SGLang.
- Cabe en GPU de consumo: sí, en una RTX 4090 de 24 GB para inferencia con contexto moderado o reduciendo el tamaño de lote y el contexto máximo.
- Opciones de despliegue: vLLM, SGLang, text-generation-inference (tag TGI y endpoints compatibles). El autor ofrece además versiones GGUF, NVFP4, MLX 8-bit y MLX 4-bit para otros entornos, y la versión BF16 para máxima fidelidad.
- Latencia y throughput: no disponibles.
- Entrenamiento: se realizó en 1× NVIDIA A100 80 GB durante 24 h y 5 min en total; el modelo FP8 se obtiene por cuantización post-entrenamiento, no por entrenamiento adicional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizaciones | Licencia | Rendimiento publicado |
|---|---:|---:|---|---|---|
| KTS-Bilge-9B-Reasoning-FP8 | 9,03B | 40.960 | FP8 W8A8; GGUF, NVFP4, MLX disponibles en el repo | Bilge Community 1.0 | Ver sección de benchmarks (BF16 evaluado) |
| KTS-Bilge-9B-Reasoning (BF16) | 9,03B | 40.960 | BF16 | Bilge Community 1.0 | Misma referencia |
| BILGEM-AI/Bilge-9B-base | 9B (dato no detallado en la información) | no disponible | no disponible | Bilge (relacionada, según autor) | no disponible |
| Otros modelos turcos de 9B | no disponible | no disponible | no disponible | no disponible | no disponible |

El autor describe el modelo como una versión comunitaria independiente derivada de BILGEM-AI/Bilge-9B-base y aclara que no es una publicación oficial de TÜBİTAK / BİLGEM.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos, pero los datasets son mayoritariamente turcos y de temática instructiva, lo que puede sesgar hacia dominio turco y seguridad ofensiva.
- Alucinación: no se publica evaluación de alucinación fuera de un conjunto pequeño (Apex UX, Safety & Neg-RAG de 22 casos). El modelo no incluye mecanismos de verificación externos.
- Cierre de razonamiento: en las pruebas internas, del 6.157 respuestas con etiquetas think, el 6,09 % no cerró la etiqueta (375/6157), lo que puede requerir post-procesado al activar el modo thinking.
- Contexto: la longitud declarada es de 40.960 tokens, pero no se aporta evidencia de evaluación en el extremo de la ventana.
- Idiomas: solo tr y en; rendimiento fuera de estos idiomas no está garantizado.
- Licencia: Bilge Community 1.0 (license: other); sus condiciones concretas no figuran en la información proporcionada y deben revisarse en el enlace de licencia antes de uso comercial.
- Producción: los benchmarks del FP8 no se reportan por separado; conviene validar la pérdida de calidad frente al BF16 en el dominio de aplicación.
- El modelo es comunitario y no oficial de TÜBİTAK / BİLGEM; el autor lo indica explícitamente.

## Enlaces

- Hugging Face: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-FP8
- Versión BF16: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning
- Versión GGUF: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-GGUF
- Versión NVFP4: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-NVFP4
- Versión MLX 8-bit: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-8bit
- Versión MLX 4-bit: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-4bit
- Licencia Bilge: https://bilge.gov.tr/license
- Banner del modelo: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-FP8/resolve/main/banner.jpg
