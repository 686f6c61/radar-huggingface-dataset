# DuoNeural/aeon-e10-wt103

## Resumen

AEON (`wt103_72M_e10_W2048`) es un artefacto de investigación científica publicado por DuoNeural Lab, no un modelo de producción. Se trata de un modelo híbrido Delta/Attention de 72,18 millones de parámetros (16 capas, dimensión de modelo 512, 8 cabezas de atención, dimensión feed-forward 1024) entrenado sobre un corpus WikiText-103 estrictamente purgado de fugas de datos. Su relevancia radica en que documenta métricas de perplejidad reproducibles y un fenómeno que los autores denominan "estructura de solitón emergente", medido mediante la relación de participación (`PR_rel < 0.35`).

El modelo se distribuye bajo licencia Apache 2.0 y con la librería PyTorch, con un repositorio de 0,9 GB. No está pensado para uso comercial ni para despliegue en producción: la propia model card lo califica de artefacto experimental. Su interés es académico, orientado a estudiar extrapolación de contexto y dinámica interna de atención en arquitecturas híbridas de pequeño tamaño.

La información disponible es escasa en cuanto a idiomas, cuantizaciones y formato de pesos más allá de PyTorch, por lo que varios campos de la ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Delta/Attention (transformer híbrido) |
| Parametros totales | 72,18 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenamiento nativo T=2048; extrapolación evaluada hasta T=2048 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es una arquitectura híbrida Delta/Attention con 16 capas (`L=16`), `d_model=512`, 8 cabezas de atención y `d_ff=1024`. La model card menciona un parámetro `throat=[6,10)` y una ventana `W=2048`, junto con una estructura interna de "solitón emergente" con supervivencia de anclas de entrada en las capas `L0`, `L1`, una columna media en `L4` y una terminal en `L14`. Estos términos son específicos del marco de investigación de DuoNeural y no se detallan formalmente en la información proporcionada.

El entrenamiento se realizó sobre un corpus WikiText-103 purgado de fugas: 106.145.050 tokens de entrenamiento tras eliminar todos los solapamientos de 12-gramas con paso 1 respecto a `wt2_val.pt`, con 0 fugas de 16-gramas de paso 1. El checkpoint reportado corresponde al paso 96.000, equivalente a aproximadamente 911 millones de tokens procesados. No se indica en la información disponible si hubo RLHF, DPO u otras fases de alineación.

## Capacidades

- Modelado de lenguaje autorregresivo sobre texto tipo WikiText.
- Extrapolación de contexto: la model card reporta mejora de perplejidad al pasar de T=256 a T=2048 con coincidencia en los últimos 64 tokens.
- Evaluación de estructura interna mediante métricas de relación de participación (`PR_rel`).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles (el corpus es WikiText-103, predominantemente en inglés).

## Casos de uso

- Investigación sobre extrapolación de contexto: sirve para reproducir el experimento de T=256 a T=2048 y estudiar cómo evoluciona la perplejidad con la longitud de entrada.
- Estudio de arquitecturas híbridas Delta/Attention: permite analizar el comportamiento de las capas y la supervivencia de anclas de entrada descrita por los autores.
- Reproducibilidad de métricas de perplejidad: útil como referencia de `val_loss` y PPL sobre WikiText-103 purgado para comparar con otros modelos pequeños.
- Análisis de dinámica interna: la métrica `PR_rel` y la estructura de solitón pueden emplearse en trabajos sobre interpretabilidad de mecanismos de atención.
- Docencia y experimentación académica: su tamaño (72 M de parámetros) permite entrenamiento y evaluación en recursos modestos.
- Base para ablaciones controladas: al estar entrenado con protocolo de cero fugas, sirve como línea base en estudios sobre contaminación de datos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| PPL nativa T=2048 (paso 96.000, ~911 M tokens) | 26,74 (`val_loss = 3,2869`) |
| Sonda completa sin solapamiento T=256 | 31,91 |
| Extrapolación T=256 (últimos 64 coincidentes) | 25,15 |
| Extrapolación T=512 | 24,77 |
| Extrapolación T=1024 | 24,13 |
| Extrapolación T=2048 | 23,82 (mejora del 5,29 % a 8×) |
| Estructura de solitón (`PR_rel < 0,35`) | Capas [0, 1, 4, 14] |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 72,18 M de parámetros, en fp32 ocupa aproximadamente 0,29 GB solo en pesos; el repositorio completo es de 0,9 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en GPU consumer: sí, en todas las gamas actuales.
- Opciones de despliegue: al ser un artefacto de investigación con pesos PyTorch y sin formato GGUF documentado, el despliegue previsible es mediante scripts propios en PyTorch; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AEON e10-wt103 | 72,18 M | 2048 | Híbrido Delta/Attention, artefacto de investigación | Apache 2.0 | Hugging Face, 0 descargas |
| GPT-2 small | 124 M | 1024 | Transformer decoder | MIT | Ampliamente disponible |
| DistilGPT-2 | 82 M | 1024 | Transformer destilado | Apache 2.0 | Ampliamente disponible |

La comparación con modelos de propósito general es limitada porque AEON no se publica como modelo utilizable en producción y sus métricas se refieren a perplejidad sobre WikiText-103 purgado, no a tareas estándar. No se dispone de datos de benchmarks comparables con las alternativas indicadas en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigación, no un modelo de producción; la model card lo advierte explícitamente.
- Entrenado únicamente sobre WikiText-103, un corpus de dominio limitado y predominantemente en inglés; no se documentan capacidades multilingües.
- No se han publicado evaluaciones de sesgo, alucinación ni seguridad.
- No se documentan formatos de cuantización ni soporte para frameworks de inferencia estándar, lo que dificulta su integración.
- Las métricas de "solitón emergente" y `PR_rel` son específicas del marco del autor y no están validadas de forma independiente en la información disponible.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo no está diseñado ni validado para ello.
- El repositorio registra 0 descargas y 0 likes, sin evidencia de uso o validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/DuoNeural/aeon-e10-wt103
- GitHub: https://github.com/DuoNeural/AEON
