# ggufvault/SmolLM3-3B-GGUF

## Resumen

SmolLM3-3B-GGUF es el repositorio de cuantizaciones GGUF estáticas (Q8_0, Q6_K, Q5_K_M y Q4_K_M) publicadas por ggufvault del modelo SmolLM3-3B de Hugging Face TB. El modelo base es un transformer causal de 3.075.098.624 parámetros (aproximadamente 3,08 mil millones) con una ventana de contexto máxima de 65.536 tokens y licencia Apache-2.0.

El paquete resuelve el problema del despliegue local: convierte los pesos originales en formatos compatibles con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, manteniendo la plantilla de chat ChatML del modelo original. Es relevante ahora porque permite ejecutar un modelo multilingüe de 3B con contexto largo (64K) en GPU de consumo, con cuantizaciones que reducen el peso a 4-8 bits y un corpus de calibración orientado a chat, tool calling, código y razonamiento matemático.

La ficha describe principalmente la variante cuantizada; los datos de arquitectura, entrenamiento y benchmarks proceden de los metadatos y de las cifras del modelo base copiadas en la model card.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolLM3ForCausalLM (transformer causal) |
| Parametros totales | 3.075.098.624 (3,08B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (además, iMatrix en repo separado i1-GGUF) |
| Idiomas soportados | en, fr, es, it, pt, zh, ar, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantización estática K-Quants vía llama.cpp) |

Datos adicionales: pipeline `text-generation`, librería `transformers`, plantilla de chat ChatML (Qwen / Thinking-Ready) de 5.472 caracteres, apta para `--jinja`. Valores de muestreo por defecto del modelo original: `temperature=0.6`, `top_p=0.95`. Tamaño del repositorio: 10,2 GB. Calibración: `bartowski_v6` (GGUFVault v6 Hybrid), compuesta por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`.

## Arquitectura y entrenamiento

El modelo base SmolLM3-3B es un transformer causal autoregresivo de 3,08B parámetros (arquitectura `SmolLM3ForCausalLM`), con ventana de contexto de 65.536 tokens y plantilla de chat ChatML apta para razonamiento (modo "Thinking-Ready"). La model card no detalla el número de tokens de entrenamiento del modelo original, la composición del dataset ni si se aplicó RLHF o DPO; esos datos no están disponibles en la información proporcionada.

La innovación concreta de este repositorio es la cuantización: conversión estática K-Quants mediante llama.cpp a Q8_0, Q6_K, Q5_K_M y Q4_K_M, calibrada con un corpus estratificado de chat multiturno, tool calling, cadena de pensamiento matemática y código. Existe un segundo repositorio con cuantizaciones iMatrix ponderadas (IQ4_NL, IQ4_XS, IQ3_M, entre otras).

## Capacidades

- Generación de texto conversacional multiturno mediante plantilla ChatML.
- Razonamiento y sentido común, con cifras del modelo base en HellaSwag (76,15), ARC-CF (65,61) y PIQA (78,89).
- Matemáticas y código: GSM8K 5-shot 67,63, MATH 4-shot 46,10, HumanEval+ 30,48, MBPP+ 52,91 (cifras del modelo base).
- Soporte de tool calling y function calling, reforzado por el corpus de calibración que incluye ejemplos de herramientas.
- Contexto largo de hasta 65.536 tokens (Ruler 64k: 67,85 en el modelo base).
- Multilingüe: inglés, francés, español, italiano, portugués, chino, árabe y ruso.
- Compatibilidad con `--jinja` y plantilla de chat apta para modo razonamiento (etiquetas think).
- Compatible con endpoints (tag `endpoints_compatible`).
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Atención al cliente automatizada: conversaciones multiturno con hasta 65.536 tokens de contexto permiten mantener historial largo y documentación de producto en la misma ventana, ejecutando el modelo en local con Ollama o llama.cpp.
- Asistente de código en el portátil: las cuantizaciones Q4_K_M y Q5_K_M permiten autocompletado y generación de fragmentos Python con un modelo de 3B en GPU de consumo, integrable en editores mediante LM Studio o Jan.
- Análisis de documentos largos: informes o transcripciones de hasta 64K tokens se pueden resumir y consultar sin troceado agresivo, gracias a la ventana de contexto del modelo base.
- Chatbot multilingüe para atención en español, francés, italiano o portugués: el modelo cubre ocho idiomas y obtiene 65,85 en MLMM Hellaswag en español (modelo base), adecuado para despliegues europeos con requisitos de soberanía de datos.
- Generación de código en pipelines de CI/CD: con soporte de tool calling y function calling, se puede usar para generar tests, parches o documentación de cambios dentro de un flujo automatizado en local.
- Prototipado de agentes multi-paso: la plantilla ChatML apta para razonamiento y el soporte de herramientas permiten construir flujos con llamadas encadenadas en entornos sin conexión a APIs externas.
- Educación y resolución de problemas matemáticos: con GSM8K 67,63 y MATH 46,10 en el modelo base, sirve para tutores de matemáticas de secundaria en modo local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks específicos de la cuantización GGUF en la información disponible. Las cifras siguientes corresponden al modelo base SmolLM3-3B antes de cuantizar, copiadas en la model card, y se comparan con Qwen2.5-3B, Llama3-3.2B, Qwen3-1.7B-Base y Qwen3-4B-Base.

| Categoría | Métrica | SmolLM3-3B | Qwen2.5-3B | Llama3-3.2B | Qwen3-1.7B-Base | Qwen3-4B-Base |
|---|---|---|---|---|---|---|
| Razonamiento | HellaSwag | 76,15 | 74,19 | 75,52 | 60,52 | 74,37 |
| Razonamiento | ARC-CF (media) | 65,61 | 59,81 | 58,58 | 55,88 | 62,11 |
| Razonamiento | Winogrande | 58,88 | 61,41 | 58,72 | 57,06 | 59,59 |
| Razonamiento | CommonsenseQA | 55,28 | 49,14 | 60,60 | 48,98 | 52,99 |
| Conocimiento | MMLU-CF (media) | 44,13 | 42,93 | 41,32 | 39,11 | 47,65 |
| Conocimiento | MMLU Pro CF | 19,61 | 16,66 | 16,42 | 18,04 | 24,92 |
| Conocimiento | MMLU Pro MCF | 32,70 | 31,32 | 25,07 | 30,39 | 41,07 |
| Conocimiento | PIQA | 78,89 | 78,35 | 78,51 | 75,35 | 77,58 |
| Conocimiento | OpenBookQA | 40,60 | 40,20 | 42,00 | 36,40 | 42,40 |
| Conocimiento | BoolQ | 78,99 | 73,61 | 75,33 | 74,46 | 74,28 |
| Código y matemáticas | HumanEval+ | 30,48 | 34,14 | 25,00 | 43,29 | 54,87 |
| Código y matemáticas | MBPP+ | 52,91 | 52,11 | 38,88 | 59,25 | 63,75 |
| Código y matemáticas | MATH (4-shot) | 46,10 | 40,10 | 7,44 | 41,64 | 51,20 |
| Código y matemáticas | GSM8K (5-shot) | 67,63 | 70,13 | 25,92 | 65,88 | 74,14 |
| Contexto largo | Ruler 32k | 76,35 | 75,93 | 77,58 | 70,63 | 83,98 |
| Contexto largo | Ruler 64k | 67,85 | 64,90 | 72,93 | 57,18 | 60,29 |
| Contexto largo | Ruler 128k | 61,03 | 62,23 | 71,30 | 43,03 | 47,23 |

Resultados multilingües del modelo base (extracto):

| Idioma | Métrica | SmolLM3-3B | Qwen2.5-3B | Llama3.2 3B | Qwen3-1.7B Base | Qwen3-4B Base |
|---|---|---|---|---|---|---|
| Francés | MLMM Hellaswag | 63,94 | 57,47 | 57,66 | 51,26 | 61,00 |
| Francés | Global MMLU (CF) | 38,37 | 34,22 | 33,71 | 34,94 | 41,80 |
| Español | MLMM Hellaswag | 65,85 | 58,25 | 59,39 | 52,40 | 61,85 |
| Español | Global MMLU (CF) | 38,51 | 35,84 | 35,60 | 34,79 | 41,22 |
| Alemán | MLMM Hellaswag | 59,56 | 49,99 | 53,19 | 46,10 | 56,43 |
| Italiano | MLMM Hellaswag | 62,49 | 53,21 | 54,96 | 48,72 | 58,76 |

## Requisitos de hardware

- VRAM estimada solo para pesos: aproximadamente 3,3 GB en Q8_0, 2,5 GB en Q6_K, 2,2 GB en Q5_K_M y 1,9 GB en Q4_K_M (cálculo a partir de 3,08B parámetros); a esto hay que sumar la caché KV, que crece con la longitud de contexto y puede ser el factor dominante en ventanas de 64K tokens.
- GPU recomendadas: A100, H100 o L40S para servidores con contexto largo y concurrencia; RTX 4090 o RTX 3090 para estaciones de trabajo.
- GPU de consumo: cabe con holgura en RTX 4090, RTX 3090, RTX 4080, RTX 4070 Ti y similares incluso en Q8_0; en tarjetas de 8 GB como RTX 3070 o RTX 4060 Ti entra en Q5_K_M y Q4_K_M, siempre que se reduzca la ventana de contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidores compatibles con endpoints.
- Latencia y throughput: no disponibles; dependen de la GPU y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas de rendimiento (modelo base) |
|---|---|---|---|---|---|
| SmolLM3-3B-GGUF (esta ficha) | 3,08B | 65.536 | apache-2.0 | GGUF en Hugging Face; base transformado disponible | HellaSwag 76,15; GSM8K 67,63; Ruler 64k 67,85 |
| Qwen2.5-3B | 3B | no disponible en la información facilitada | no disponible en la información facilitada | Hugging Face | HellaSwag 74,19; HumanEval+ 34,14; GSM8K 70,13 |
| Llama3.2-3B | 3B | no disponible en la información facilitada | no disponible en la información facilitada | Hugging Face | HellaSwag 75,52; HumanEval+ 25,00; GSM8K 25,92 |
| Qwen3-4B-Base | 4B | no disponible en la información facilitada | no disponible en la información facilitada | Hugging Face | HellaSwag 74,37; HumanEval+ 54,87; GSM8K 74,14 |

La ventaja diferencial de SmolLM3-3B frente a los modelos de su tamaño es el contexto de 65.536 tokens y los buenos resultados multilingües en francés, español y alemán. En código, Qwen3-4B-Base y Qwen3-1.7B-Base le superan notablemente en HumanEval+.

## Limitaciones y advertencias

- Los benchmarks mostrados son del modelo base; la cuantización a Q4_K_M o inferior puede degradar la calidad de forma medible, especialmente en matemáticas, código y contexto largo.
- La cuantización no está verificada por un benchmark propio en la model card; no hay datos publicados de pérdida de perplejidad por variante.
- Riesgo de alucinación inherente a modelos de 3B, especialmente en conocimiento factual (MMLU-CF 44,13) y en contextos muy largos.
- Rendimiento modesto en código (HumanEval+ 30,48) y matemáticas avanzadas (MATH 46,10) frente a modelos de mayor tamaño.
- Idiomas soportados limitados a ocho; lenguas minoritarias peninsulares o regionales no están cubiertas.
- El repositorio tiene 2.298 descargas y 0 likes; la variante cuantizada procede de un tercero (ggufvault) y no de Hugging Face TB, por lo que no existe garantía formal del proveedor original sobre la fidelidad de la cuantización.
- Licencia Apache-2.0 permisiva para uso comercial, pero conviene revisar los términos de la licencia del modelo base HuggingFaceTB/SmolLM3-3B antes de producción.
- Al usar la plantilla ChatML con modo razonamiento, la salida puede incluir etiquetas think que los clientes deben manejar y, en algunos casos, filtrar.
- La caché KV con 65.536 tokens consume memoria adicional significativa; en GPU de consumo conviene limitar el contexto efectivo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/SmolLM3-3B-GGUF
- Repositorio iMatrix: https://huggingface.co/ggufvault/SmolLM3-3B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Modelo base preentrenado: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Datasets de calibración: `teknium/OpenHermes-2.5`, `openai/gsm8k`, `iamtarun/python_code_instructions_18k_alpaca` (en Hugging Face)
