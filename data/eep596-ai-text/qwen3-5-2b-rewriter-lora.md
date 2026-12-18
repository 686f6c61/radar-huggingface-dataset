# eep596-ai-text/qwen3.5-2b-rewriter-lora

## Resumen

Qwen3.5-2B rewriter (LoRA, SFT + DPO) es un conjunto de adaptadores LoRA publicados por el usuario eep596-ai-text sobre el modelo base Qwen/Qwen3.5-2B. Su proposito es reescribir texto generado por IA para que un detector de texto sintetico deje de marcarlo, manteniendo el significado original. Se trata de la parte "de ataque" de un proyecto de curso (UW EE P 596) disenado para poner a prueba la robustez del detector eep596-ai-text/deberta-v3-ai-detector.

El repositorio contiene dos adaptadores: `sft_v3`, entrenado con SFT sobre 494 pares de texto IA original y reescritura mas corta que preserva el significado, y `dpo_v2`, entrenado con DPO sobre 555 pares de preferencia partiendo del modelo base con `sft_v3` ya fusionado. El modelo base Qwen3.5-2B es un modelo multimodal de 2.000 millones de parametros, y los adaptadores ocupan apenas 0,1 GB en el repositorio.

Su relevancia es metodologica: sirve como banco de pruebas para medir la robustez de detectores de texto IA y como generador de datos de entrenamiento adversariales para detectores mas resistentes. No es un modelo de proposito general, sino un componente especializado de un pipeline de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-2B |
| Parametros totales | No disponible (adaptadores LoRA r=16 sobre base de 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

Los adaptadores emplean LoRA con rango 16, alpha 32 y dropout 0,05 en el caso de SFT, y rango 16, alpha 32 y dropout 0 en DPO. El entrenamiento SFT se realizo durante 2 epocas y 56 pasos con tasa de aprendizaje 2e-4, 16 pares por paso y perdida NLL sobre el objetivo. El DPO se entreno durante 2 epocas y 126 pasos con tasa 2e-5, 8 pares por paso, beta 0,1 y una perdida combinada de DPO mas 1,0 x NLL sobre la respuesta elegida. El modelo de referencia para DPO fue el modelo base con `sft_v3` fusionado y congelado.

El dataset de entrenamiento procede de yaful/MAGE (dataset de deteccion de texto generado por IA). El prompt de sistema instruye al modelo para parafrasear manteniendo hechos, cifras, fechas, citas literales, negaciones y atribuciones, variando longitud y estructura de las frases y sustituyendo formulas hechas por lenguaje llano. La inferencia se realiza con `enable_thinking=False` y decodificacion greedy con `repetition_penalty=1.05` y `max_new_tokens=512`.

## Capacidades

- Parafraseo de texto generado por IA con preservacion de significado y reduccion de longitud.
- Evasion de detectores de texto sintetico (tanto el detector objetivo como un detector independiente no usado en entrenamiento).
- Generacion de datos adversariales para entrenar detectores mas robustos.
- Soporte de chat mediante plantilla de chat del modelo base Qwen3.5-2B (rol system y user).
- Capacidad multimodal heredada del modelo base (procesador de imagen y texto), aunque el adaptador se centra en texto.
- Capacidad de razonamiento del modelo base, desactivada explicitamente en el uso previsto mediante `enable_thinking=False`.
- No dispone de tool calling ni de capacidades de agente especificas del adaptador.

## Casos de uso

- Evaluacion de robustez de detectores de texto IA: el adaptador permite generar reescrituras adversarias controladas y medir la tasa de evasion de un detector concreto (39,3% de textos aun marcados frente a 84,7% con solo prompt sobre el modelo base).
- Generacion de datos de entrenamiento adversarial: las reescrituras que evaden el detector se pueden etiquetar como texto IA y anadir al conjunto de entrenamiento de un detector mas robusto.
- Auditoria de sistemas de deteccion academicos: un equipo puede comprobar si su detector cae ante parafraseo automatico y cuantificar el margen de mejora.
- Investigacion en privacidad y anonimizacion de estilo: el parafraseo que reduce marcas estilisticas de IA puede estudiarse como tecnica de normalizacion de texto.
- Pruebas de regresion en pipelines de moderacion: integrar el adaptador en un banco de pruebas que verifique que un clasificador de contenido sintetico sigue funcionando tras cambios de modelo.
- Docencia y proyectos de curso: el repositorio incluye codigo, datos y evaluacion en GitHub, lo que lo hace reutilizable como material didactico sobre SFT, DPO y evaluacion adversarial.
- Analisis de sesgo de detectores: comparar la tasa de deteccion entre el detector objetivo y un detector independiente (Hello-SimpleAI/chatgpt-detector-roberta) para identificar sobreajuste a un detector concreto.

## Benchmarks y rendimiento

Resultados sobre 300 pasajes de IA reservados (271 marcados antes de reescribir):

| Reescribidor | Aun marcados por el detector | Significado conservado (revision ciega) | Evade y conserva significado |
|---|---|---|---|
| Solo prompt (modelo base) | 84,7% | 71% | 13 |
| SFT (`sft_v3`) | 48,3% | 64% | 79 |
| SFT + DPO (`sft_v3` + `dpo_v2`) | 39,3% | 75% | 118 |

El detector independiente Hello-SimpleAI/chatgpt-detector-roberta, no usado en entrenamiento, baja del 68% al 38% de deteccion.

## Requisitos de hardware

- El modelo base tiene 2.000 millones de parametros; los adaptadores LoRA ocupan 0,1 GB en el repositorio.
- VRAM estimada para inferencia en bfloat16: alrededor de 4-5 GB para el modelo base mas overhead de activaciones y contexto.
- Cabe en GPU de consumo como RTX 4090 (24 GB), RTX 3090 (24 GB) y, con cuantizacion, en RTX 3060 (12 GB) o inferiores.
- GPU de datacenter recomendadas: A100, H100 o L4 para mayor throughput.
- El codigo de ejemplo usa `transformers` 5.x, `peft` y `torch` en CUDA con bfloat16.
- Opciones de despliegue: `transformers` + `peft` (unico flujo documentado); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B rewriter (este) | 2B + LoRA r=16 | No disponible | Parafraseo adversarial contra detectores IA | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | Modelo multimodal generalista | No disponible | Hugging Face |
| Hello-SimpleAI/chatgpt-detector-roberta | No disponible | No disponible | Deteccion de texto IA (lado defensor) | No disponible | Hugging Face |
| eep596-ai-text/deberta-v3-ai-detector | No disponible | No disponible | Deteccion de texto IA (objetivo del ataque) | No disponible | Hugging Face |

No se dispone de datos publicados de benchmarks comparativos frente a otros modelos de parafraseo adversarial en la informacion proporcionada.

## Limitaciones y advertencias

- El reescribidor acorta el texto de forma marcada: BERTScore recall de 0,55.
- Cambia el significado en aproximadamente el 25% de las reescrituras.
- Funciona mal con libros, poesia y dialogo.
- Solo soporta ingles.
- Su proposito declarado es medir y mejorar la robustez de detectores de texto IA; su uso como herramienta para ocultar autoria de textos puede tener implicaciones eticas y academicas.
- Las reescrituras son utiles como datos de entrenamiento para un detector mas robusto, no como sustituto de un modelo de proposito general.
- No se especifica licencia en la informacion disponible, por lo que no se puede confirmar si permite uso comercial.
- Requiere `transformers` 5.x y `peft`; el codigo de ejemplo usa una revision concreta del modelo base (`15852e8c16360a2fea060d615a32b45270f8a8fc`), lo que puede afectar a la reproducibilidad si esa revision cambia.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en produccion ni validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eep596-ai-text/qwen3.5-2b-rewriter-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Detector objetivo: https://huggingface.co/eep596-ai-text/deberta-v3-ai-detector
- Detector independiente: https://huggingface.co/Hello-SimpleAI/chatgpt-detector-roberta
- Dataset: https://huggingface.co/datasets/yaful/MAGE
- Codigo, datos y evaluacion: https://github.com/BV003/ai-text-detect-rewrite
