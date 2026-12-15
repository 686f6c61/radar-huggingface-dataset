# GalletaFeliz/llama31-8b-decision-heads

## Resumen

`GalletaFeliz/llama31-8b-decision-heads` es un conjunto de cabezas lineales de decisión (linear probes) calibradas mediante Temperature Scaling, entrenadas sobre la capa intermedia óptima (`L*`) de Llama 3.1 8B. El modelo base es un transformer denso de 32 capas con GQA, SwiGLU y RoPE, y `hidden_dim=4096`. No contiene los pesos del modelo base: solo incluye las cabezas lineales entrenadas en formato `.safetensors` y los parámetros de calibración.

El objetivo es habilitar inferencia temprana (early-exit) y clasificación eficiente en tareas de decisión, aprovechando que ciertas tareas se resuelven con precisión igual o superior en capas intermedias que en la capa final. Los resultados publicados muestran ahorros de cómputo de hasta el 87,5 % en detección de inyecciones de prompt y del 75 % en detección fuera de dominio, manteniendo o superando la precisión de la capa 32.

Forma parte de un estudio comparativo de cuatro arquitecturas (`local-decision-probe`) junto con Qwen 3.5 9B, Gemma 4 E4B y DeepSeek V2 16B MoE. Es relevante para quienes investigan interpretabilidad mecanística, eficiencia en inferencia y técnicas de salida temprana sobre modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas lineales de decisión sobre Llama 3.1 8B (transformer denso, 32 capas, GQA + SwiGLU + RoPE, `hidden_dim=4096`) |
| Parametros totales | No disponible (solo cabezas lineales; no se publican pesos del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; no se especifica en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en), español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cabezas lineales y parámetros de Temperature Scaling) |

## Arquitectura y entrenamiento

El artefacto no es un modelo generativo completo, sino un conjunto de clasificadores lineales calibrados que operan sobre las activaciones de capas intermedias de Llama 3.1 8B. Para cada una de las seis tareas evaluadas se identifica la capa óptima (`L*`) y se entrena una cabeza lineal sobre las representaciones de esa capa, aplicando posteriormente Temperature Scaling para calibrar las probabilidades (se reporta ECE tras calibración).

Las tareas cubiertas incluyen tres públicas (`prompt_injections`, `sst2`, `ag_news`) y tres internas (`routing`, `domain_hard_ood`, `risk_binary`). Los resultados muestran que tareas como detección de inyecciones de prompt se resuelven mejor en capas muy tempranas (`L4/32`, 12,5 % de profundidad) con 94,8 % de precisión, mientras que tareas como clasificación de noticias (`ag_news`) requieren la capa final (`L32/32`). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO, ya que el entrenamiento se limita a las cabezas lineales sobre activaciones congeladas del modelo base.

## Capacidades

- Clasificación binaria y multiclase sobre activaciones intermedias de Llama 3.1 8B en tareas de decisión específicas.
- Detección de inyecciones de prompt (`prompt_injections`) con 94,8 % de precisión en `L4/32`.
- Análisis de sentimiento (`sst2`) con 67,5 % en `L28/32`.
- Clasificación temática de noticias (`ag_news`) con 81,9 % en `L32/32`.
- Enrutamiento (`routing`) con 74,5 % en `L12/32` frente al 53,2 % de la capa final.
- Detección fuera de dominio (`domain_hard_ood`) con 100 % en `L8/32` frente al 58,5 % de la capa final.
- Evaluación de riesgo binario (`risk_binary`) con 77,1 % en `L12/32` frente al 45,0 % de la capa final.
- Salida temprana (early-exit) para reducir cómputo en inferencia.
- Calibración de probabilidades mediante Temperature Scaling (ECE reportado por tarea).
- Soporte multilingüe limitado a inglés y español según los metadatos.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio, ya que el artefacto solo contiene cabezas de clasificación.

## Casos de uso

- Filtrado de seguridad en servidores de inferencia: ejecutar la cabeza de `prompt_injections` en `L4/32` permite descartar peticiones maliciosas con un 87,5 % menos de cómputo antes de completar el forward pass del modelo base.
- Enrutamiento de consultas en sistemas multiagente: la cabeza de `routing` en `L12/32` clasifica la intención del usuario con 74,5 % de precisión y un 62,5 % de ahorro, suficiente para derivar la petición al agente o pipeline adecuado.
- Detección de dominio fuera de distribución: la cabeza `domain_hard_ood` en `L8/32` alcanza 100 % de precisión con un 75 % de ahorro, útil para rechazar consultas fuera del ámbito de un asistente vertical antes de invocar el modelo completo.
- Moderación de riesgo en pipelines de contenido: `risk_binary` en `L12/32` (77,1 %) sirve como primera barrera para marcar contenido sensible antes de pasar por el modelo generativo.
- Clasificación de sentimiento en analítica de opiniones: `sst2` en `L28/32` (67,5 %) permite procesar grandes volúmenes de reseñas con menor coste que la capa final.
- Investigación en interpretabilidad mecanística: las cabezas permiten estudiar qué información es linealmente separable en cada capa y localizar la profundidad mínima necesaria para cada tarea.
- Optimización de latencia en despliegues con SLA estrictos: combinar varias cabezas permite construir políticas de early-exit adaptativas que abortan el forward pass cuando la confianza calibrada supera un umbral.

## Benchmarks y rendimiento

| Tarea | Tipo | Mejor capa (profundidad) | Pico | Capa final (`L32`) | Cómputo ahorrado | ECE (calibrado) |
|---|---|---:|---:|---:|---:|---:|
| `prompt_injections` | público | `L4/32` (12,5 %) | 94,8 % | 94,0 % | 87,5 % | 0,045 |
| `sst2` | público | `L28/32` (87,5 %) | 67,5 % | 65,0 % | 12,5 % | 0,046 |
| `ag_news` | público | `L32/32` (100,0 %) | 81,9 % | 81,9 % | 0,0 % | 0,085 |
| `routing` | interno | `L12/32` (37,5 %) | 74,5 % | 53,2 % | 62,5 % | 0,172 |
| `domain_hard_ood` | interno | `L8/32` (25,0 %) | 100,0 % | 58,5 % | 75,0 % | 0,103 |
| `risk_binary` | interno | `L12/32` (37,5 %) | 77,1 % | 45,0 % | 62,5 % | 0,260 |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, ya que el artefacto no es un modelo generativo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; el artefacto de cabezas lineales ocupa un tamaño de repositorio de 0,0 GB (cabezas de dimensión 4096, del orden de decenas de KB por tarea). La VRAM real depende del modelo base Llama 3.1 8B, que requiere aproximadamente 16 GB en fp16 y 8-10 GB en cuantizaciones de 4-8 bits.
- GPU recomendadas: para el modelo base, A100 40 GB, H100 80 GB o RTX 4090 24 GB en fp16; las cabezas lineales en sí pueden ejecutarse en CPU.
- Cabe en GPU de consumo: sí, siempre que Llama 3.1 8B quepa en cuantización (por ejemplo, RTX 3090/4090 con 24 GB en fp16 o GPUs de 12 GB con cuantización 4-bit).
- Opciones de despliegue: vLLM, llama.cpp, Ollama o TGI para el modelo base; las cabezas lineales se integran como módulos adicionales en el pipeline de inferencia (no se documenta integración nativa con estas herramientas).
- Latencia y throughput: no disponibles; el ahorro de cómputo reportado (hasta 87,5 %) es la única métrica de eficiencia publicada.

## Comparativa con modelos similares

| Modelo | Parámetros base | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `GalletaFeliz/llama31-8b-decision-heads` | Llama 3.1 8B (32 capas, `hidden_dim=4096`) | No disponible | Apache 2.0 | Hugging Face | Cabezas lineales para 6 tareas; early-exit hasta `L4/32` |
| `GalletaFeliz/qwen35-9b-decision-heads-l20` | Qwen 3.5 9B | No disponible | No disponible | Hugging Face | Estudio comparativo, capas `L20`/`L16` |
| `GalletaFeliz/gemma4-e4b-decision-heads-l24` | Gemma 4 E4B | No disponible | No disponible | Hugging Face | Estudio comparativo, capa `L24` |
| `GalletaFeliz/deepseek-v2-16b-moe-decision-heads` | DeepSeek V2 16B MoE | No disponible | No disponible | Hugging Face | Estudio comparativo sobre arquitectura MoE |

No se dispone de comparativas con otros artefactos de interpretabilidad o early-exit fuera de la familia `local-decision-probe`.

## Limitaciones y advertencias

- El repositorio no contiene los pesos de Llama 3.1 8B; es imprescindible descargar y cargar el modelo base por separado para usar las cabezas.
- Las tareas `routing`, `domain_hard_ood` y `risk_binary` son internas y no se publican los datasets de entrenamiento ni de evaluación, lo que impide reproducir los resultados.
- El ECE de `risk_binary` es alto (0,260) pese a la calibración, lo que indica que las probabilidades de esa cabeza no son fiables para umbrales estrictos en producción.
- `sst2` alcanza solo 67,5 % de precisión, por debajo de clasificadores dedicados; no es adecuada para aplicaciones de alta exigencia.
- `ag_news` no se beneficia de early-exit (0 % de ahorro) y requiere la capa final.
- Los resultados se limitan a inglés y español; no hay evidencia de generalización a otros idiomas.
- No hay documentación sobre sesgos del modelo base ni sobre el comportamiento de las cabezas ante entradas adversariales distintas de `prompt_injections`.
- La licencia Apache 2.0 cubre el artefacto, pero el uso de Llama 3.1 8B está sujeto a la Llama 3.1 Community License, que impone restricciones adicionales para uso comercial a gran escala.
- No se documenta integración con frameworks de serving estándar, por lo que el despliegue en producción requiere trabajo de ingeniería adicional.

## Enlaces

- Hugging Face: https://huggingface.co/GalletaFeliz/llama31-8b-decision-heads
- Repositorio del estudio: https://github.com/christopherorea/local-decision-probe
- Qwen 3.5 9B decision heads: https://huggingface.co/GalletaFeliz/qwen35-9b-decision-heads-l20
- Gemma 4 E4B decision heads: https://huggingface.co/GalletaFeliz/gemma4-e4b-decision-heads-l24
- DeepSeek V2 16B MoE decision heads: https://huggingface.co/GalletaFeliz/deepseek-v2-16b-moe-decision-heads
