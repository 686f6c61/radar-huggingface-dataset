# Nanthasit/sakthai-context-3b-merged-v6

## Resumen

SakThai Context 3B — Merged v6 es un ajuste fino de Qwen/Qwen2.5-3B-Instruct orientado específicamente a tool calling, function calling y flujos de agente, publicado por el usuario Nanthasit (proyecto SakThai / House of Sak). Se distribuye como pesos completos fusionados (merge) a partir de un adaptador QLoRA de rango 16 entrenado sobre el dataset propio `Nanthasit/sakthai-cycle-suite-v1` (versión v1.8.0, solo inglés, 2 épocas). El modelo resuelve el problema de seleccionar y emitir correctamente llamadas a funciones en entornos con muchas herramientas, incluyendo llamadas paralelas y la decisión de no invocar ninguna cuando ninguna encaja.

El modelo hereda la arquitectura Qwen2 de 3B parámetros del modelo base, con licencia Qwen Research (uso no comercial), y se publica con cuantizaciones GGUF (Q4_K_M y Q8_0) para despliegue en Ollama y llama.cpp. Es relevante ahora porque la tarjeta incluye una corrección explícita (24 de diciembre de 2026) que rebaja las expectativas: con la plantilla de chat nativa de Qwen, el modelo base obtiene 84,1 % AST en BFCL v3 frente al 78,1 % de esta versión, si bien este modelo es mejor absteniéndose de llamar cuando no procede (76,3 % frente a 64,6 %). Además, el autor señala que existe una versión posterior (v8.1) con 86,5 % en la misma prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only denso), derivado de Qwen/Qwen2.5-3B-Instruct |
| Parametros totales | 3B (según nombre del modelo y modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0 publicados en el repo hermano `sakthai-context-3b-merged-v6-GGUF`; pesos completos en fp16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Qwen Research License (`qwen-research`, uso no comercial) |
| Formato de pesos | safetensors (pesos completos fusionados) y GGUF |

## Arquitectura y entrenamiento

El modelo es un merge de pesos completos en fp16 de Qwen/Qwen2.5-3B-Instruct con el adaptador `Nanthasit/sakthai-context-3b-tools-sft-v6`, entrenado mediante QLoRA de rango 16 durante 2 épocas sobre `Nanthasit/sakthai-cycle-suite-v1` v1.8.0, un dataset en inglés con 8 pistas de entrenamiento que incluye `parallel_complete` con sobremuestreo ×2, y que el autor indica que pasó comprobación de fugas (leak-checked). La fusión se realizó en CPU en Colab.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO más allá del ajuste supervisado. La innovación principal es el enfoque en robustez de selección de herramientas: la tarjeta reporta un 89,4 % de selección correcta en SakThai Bench v2 y un 93,12 % de selección macro en la parte Non-Live de BFCL v3, con un 90,2 % en herramientas no vistas (held-out, n=41).

## Capacidades

- Generación de texto conversacional en inglés, heredada de Qwen2.5-3B-Instruct.
- Tool calling y function calling: selección de herramientas, generación de argumentos en formato JSON/AST.
- Llamadas paralelas a herramientas (pista `parallel_complete` del dataset de entrenamiento).
- Decisión de no invocar herramientas cuando ninguna encaja (abstención): 76,3 % según la corrección del 24 de diciembre de 2026.
- Uso básico como agente en flujos de vários pasos, orientado a elegir y emitir herramientas.
- Capacidad multilingüe: no; entrenado y declarado solo en inglés.
- Sin capacidades de visión ni audio declaradas.
- Compatible con endpoints de text-generation-inference y con el pipeline `text-generation` de transformers.

## Casos de uso

- Enrutamiento de llamadas a herramientas en asistentes: el modelo elige entre un catálogo de funciones y emite los argumentos; su 93,12 % de selección macro en BFCL v3 Non-Live lo hace adecuado para enrutamiento en inglés dentro de prototipos.
- Agentes de automatización con varias herramientas en paralelo: la pista `parallel_complete` del entrenamiento permite planificar llamadas simultáneas en pipelines de orquestación.
- Copilotos de código con ejecución de funciones: integración en flujos donde el asistente debe invocar compiladores, linters o APIs internas mediante function calling.
- Experimentación académica en evaluación de tool calling: el modelo sirve como sujeto de pruebas en BFCL y benchmarks propios por su pequeño tamaño y la documentación de sus métricas.
- Despliegue en el borde con Ollama: las cuantizaciones Q4_K_M y Q8_0 permiten ejecutar el modelo en equipos modestos para demos de agentes sin GPU de datacenter.
- Investigación sobre calibración y abstención: útil para estudiar el comportamiento de no-llamada en entornos con herramientas irrelevantes, dado que la tarjeta reporta estas métricas de forma explícita.
- Generación de datos sintéticos de llamadas a funciones: puede emplearse para producir ejemplos de uso de herramientas en inglés, siempre dentro de los límites de la licencia no comercial.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 89,4 |
| SakThai Bench v2 | Overall Strict | 34,0 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 90,2 |
| BFCL v3 Non-Live | Selection (macro) | 93,12 |
| BFCL v3 Non-Live | AST (macro) | 77,31 |
| BFCL v3 | Overall AST (micro) | 78,15 |

Datos adicionales de la tarjeta (no incluidos en el model-index):

- SakThai Bench v2: 47,8 % partial, 0 degenerados.
- BFCL v3: 90,56 % overall selection; irrelevance 75,4 %, que el propio autor advierte que probablemente está inflado por contaminación del track `irrelevance_near_miss` del dataset v1.8.0.
- Comparación con el modelo base con plantilla de chat de Qwen: Qwen2.5-3B-Instruct obtiene 84,1 % AST frente al 78,1 % de este modelo; este modelo gana en abstención (76,3 % frente a 64,6 %).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada (el autor no indica cifras; la tarjeta solo menciona una estimación de ~1 GB para su modelo hermano de 0,5B, no para este de 3B). Como referencia del ecosistema, el repo pesa 11,4 GB en total con pesos fp16 y GGUF combinados.
- GPU recomendadas: no indicadas por el autor. El autor menciona entrenamiento/merge en Colab T4, pero no cifras de VRAM de inferencia.
- Compatibilidad con GPU de consumo: no afirmada por el autor; las cuantizaciones GGUF Q4_K_M y Q8_0 están publicadas para Ollama y llama.cpp, lo que sugiere despliegue en hardware modesto, sin cifras concretas.
- Opciones de despliegue: transformers (pipeline `text-generation`), text-generation-inference, endpoints compatibles, Ollama (`ollama run hf.co/Nanthasit/sakthai-context-3b-merged-v6-GGUF`) y llama.cpp mediante los GGUF publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Comparativa con modelos de la familia SakThai y con el modelo base según datos de la tarjeta:

| Modelo | Tamano y tipo | BFCL v3 AST | bench-v2 selection | Licencia |
|---|---|---|---|---|
| sakthai-context-3b-merged-v6 (este) | 3B, pesos completos | 78,15 % | 89,4 % | Qwen Research (no comercial) |
| sakthai-context-3b-merged-v8.1 | 3B, pesos completos + GGUF | 86,5 % | 86,0 % | No disponible en esta ficha |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B, adaptador LoRA | 65,6 % | 90,6 % | No disponible en esta ficha |
| sakthai-context-0.5b-merged-v8 | 0,5B, pesos completos | 47,6 % | 84,4 % | No disponible en esta ficha |
| Qwen/Qwen2.5-3B-Instruct (base) | 3B, pesos completos | 84,1 % | No disponible | Qwen Research (no comercial) |

Fuera de la familia SakThai no se proporcionan comparativas con otros modelos de tamaño similar (por ejemplo, otros 3B para tool calling).

## Limitaciones y advertencias

- Licencia no comercial: la tarjeta corrige una versión anterior y aclara que el modelo está bajo Qwen Research License, uso solo no comercial. Es un caveat crítico para producción.
- No supera a su modelo base en tool calling en BFCL v3 con la plantilla de chat nativa de Qwen (78,1 % frente a 84,1 % AST).
- La puntuación de irrelevancia (75,4 %) probablemente está inflada por contaminación del track `irrelevance_near_miss` del dataset de entrenamiento con herramientas y preguntas cercanas a BFCL v3; debe leerse como cota superior.
- Solo inglés: no se declara ni evalúa soporte multilingüe.
- Riesgo de alucinación en argumentos y nombres de herramientas no cuantificado por el autor; el 34,0 % strict en SakThai Bench v2 indica que la coincidencia exacta sigue siendo baja pese a la alta selección.
- El modelo está superado por la versión v8.1 de la misma familia; el autor recomienda esta última para tool calling.
- El recuento de parámetros del repo no está verificado; las cifras de tamaño provienen del nombre y del modelo base.
- No hay información sobre sesgos ni sobre comportamiento fuera de los benchmarks de tool calling publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6
- GGUF: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6-GGUF
- Adaptador base del merge: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v6
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Resultados de calibración BFCL: https://huggingface.co/datasets/Nanthasit/eval_results/tree/main/bfcl-calibration-3b
- Versión posterior v8.1: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- BFCL: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
