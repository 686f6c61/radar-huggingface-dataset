# Nanthasit/sakthai-context-0.5b-tools-sft-v6

## Resumen

SakThai Context 0.5B — Tool-Calling SFT v6 es un adaptador LoRA para *tool calling* y *function calling* desarrollado por Nanthasit (House of Sak) sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. El modelo resuelve el problema de seleccionar y emitir llamadas a funciones con argumentos estructurados en un tamaño de 0,5B parámetros, pensado para despliegue en el borde (*edge*), donde el presupuesto de memoria y cómputo es muy reducido.

Se entrenó mediante SFT con QLoRA (rango 16, rslora) sobre el conjunto de datos Nanthasit/sakthai-cycle-suite-v1 v1.4.0, en inglés y con verificación de fugas de datos (*leak-checked*). El autor reporta 83,6 % de selección correcta en sakthai-bench-v2 y 43,38 % de AST en el BFCL v3 Non-Live, cifras relevantes porque muestran que un modelo de 0,5B puede acercarse en selección de herramientas a modelos mucho mayores a costa de una precisión menor en los argumentos.

La model card marca explícitamente este adaptador como **obsoleto/sustituido**: el autor recomienda usar `sakthai-context-0.5b-tools-sft-v8` (47,6 % BFCL v3 AST / 84,4 % bench-v2 selección) o su versión fusionada `sakthai-context-0.5b-merged-v8`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (rango 16, rslora) |
| Parametros totales | 0,5B (modelo base Qwen/Qwen2.5-0.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada de Qwen2.5-0.5B-Instruct; el entrenamiento usó secuencia 1536) |
| Tipos de cuantizacion | no disponible; el adaptador se entrenó en QLoRA y se evaluó en fp16 fusionado |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT: `adapter_model.safetensors` + `adapter_config.json`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (rango 16 con rslora) aplicado sobre Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only. El ajuste se realizó con QLoRA/SFT mediante TRL: *fine-tune* supervisado sobre el dataset `Nanthasit/sakthai-cycle-suite-v1` v1.4.0 (8.351 pares de entrenamiento con sobremuestreo x2 en llamadas paralelas/simples y 494 pares de evaluación), en inglés y con eliminación de huellas de los conjuntos de benchmark y *held-out*.

El entrenamiento se ejecutó en Google Colab con una Tesla T4 en fp16, batch 2x8, longitud de secuencia 1536, 2 épocas y LR 2e-4, durante 54 minutos y sin eventos NaN. La mejor precisión de tokens en evaluación fue del 87,47 % (checkpoint-452). Respecto a la versión v5.3 (Kaggle T4), la v6 sacrifica algo de selección (86,0 % → 83,6 %) a cambio de mejor generalización en herramientas *held-out* (85,4 % → 87,8 %).

## Capacidades

- Generación de texto conversacional en inglés.
- *Tool calling* / *function calling*: selección de herramientas y generación de argumentos estructurados, incluidas llamadas paralelas.
- Manejo de preguntas de irrelevancia (capacidad de no invocar herramientas cuando no procede).
- Integración en flujos de agentes con razonamiento de varios pasos, mediante su formato de chat y plantilla de conversación.
- Capacidad de generalización a herramientas no vistas durante el entrenamiento (*held-out tools*: 87,8 %).
- No dispone de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Enrutado de herramientas en asistentes locales: el adaptador selecciona la función adecuada entre un conjunto de APIs con un 83,6 % de acierto en sakthai-bench-v2, suficiente para filtros previos en entornos con recursos limitados.
- Agentes de automatización en dispositivos de borde: al caber en aproximadamente 1 GB en cuantización baja, puede ejecutarse en portátiles sin GPU dedicada para tareas de disparo de funciones simples.
- Prototipado de pipelines de *function calling* en CI: permite validar esquemas de herramientas y plantillas de chat antes de escalar a modelos de 1,5B o 3B de la misma familia.
- Clasificación y extracción estructurada de parámetros: genera argumentos JSON parcialmente correctos (46,1 % de argumentos parciales), útil como primer paso en cadenas con validación posterior y reintento.
- Asistentes de consulta de APIs en inglés: con un 87,8 % en herramientas *held-out*, sirve para pruebas de generalización en dominios nuevos antes de un ajuste adicional.
- Evaluación comparativa de técnicas LoRA/rslora a pequeña escala: el adaptador y sus logs (`train_log.json`, `v6_t4_fp16_eval.json`) permiten reproducir experimentos en una T4 en menos de una hora.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados por terceros):

| Benchmark | Métrica | Valor |
|---|---|---|
| SakThai Bench v2 (multiset-selection-v2) | Overall Selection | 83,6 % |
| SakThai Bench v2 | Overall Strict / Args | 34,7 % |
| SakThai Bench v2 | Partial Arguments | 46,1 % |
| SakThai Bench v2 | Held-Out Tools (n=41) | 87,8 % |
| BFCL v3 Non-Live (AST + Irrelevance, n=1240) | Non-Live Selection (macro) | 79,56 % |
| BFCL v3 Non-Live | Non-Live AST (macro) | 43,38 % |
| BFCL v3 Non-Live | Overall Selection (micro) | 76,05 % |
| BFCL v3 Non-Live | Overall AST (micro) | 46,85 % |

Comparación interna declarada por el autor: v5.3 obtuvo 86,0 / 35,7 / 47,0 / 85,4 en bench-v2 (selección / estricto / parcial / held-out), y la versión v8 recomendada alcanza 47,6 % BFCL v3 AST y 84,4 % de selección en bench-v2.

## Requisitos de hardware

- VRAM estimada: el modelo fusionado ocupa aproximadamente 1 GB en cuantización de 4 bits; en fp16 ronda 1 GB de pesos más overhead de activaciones, por lo que cabe holgadamente en GPU de 4 GB o inferencia en CPU.
- GPU recomendadas: cualquier GPU con 4 GB o más (GTX 1650, RTX 3050, T4). Se entrenó en una Tesla T4 de 16 GB con QLoRA. No requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en casi cualquier GPU moderna de consumo y también en Apple Silicon.
- Opciones de despliegue: llama.cpp, Ollama, vLLM y TGI con el modelo base fusionado; como adaptador PEFT se carga con `transformers` + `peft` (y se puede fusionar con `merge_and_unload`).
- Latencia y throughput: no disponibles en la model card.

## Comparativa con modelos similares

| Modelo | Tamaño / tipo | BFCL v3 AST | Bench-v2 selección | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sakthai-context-0.5b-tools-sft-v6 (este) | 0,5B · adaptador LoRA | 43,4 % | 83,6 % | Apache 2.0 | HF (adaptador, obsoleto) |
| sakthai-context-0.5b-tools-sft-v8 | 0,5B · adaptador LoRA | 47,6 % | 84,4 % | Apache 2.0 | HF (recomendado) |
| sakthai-context-0.5b-merged-v8 | 0,5B · pesos completos | 47,6 % | 84,4 % | Apache 2.0 | HF, incluye GGUF |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B · adaptador LoRA | 65,6 % | 90,6 % | Apache 2.0 | HF |
| sakthai-context-3b-merged-v8.1 | 3B · pesos completos | 86,5 % | 86,0 % | Apache 2.0 | HF, incluye GGUF |

## Limitaciones y advertencias

- **Modelo obsoleto**: la model card indica que este adaptador v6 está sustituido por `sakthai-context-0.5b-tools-sft-v8`; no debe usarse en producción nueva.
- **Baja precisión en argumentos**: 34,7 % estricto en bench-v2 y 43,4 % AST en BFCL v3, por lo que las llamadas generadas suelen requerir validación y reintento.
- **Solo inglés**: el entrenamiento y la evaluación se limitan a inglés; el rendimiento en castellano u otros idiomas no está medido.
- **Riesgo de alucinación de funciones y argumentos**: típico de modelos de 0,5B; puede seleccionar herramientas irrelevantes o inventar parámetros, especialmente con esquemas largos.
- **Sesgos**: no se documentan análisis de sesgo; al heredar el modelo base Qwen2.5, puede arrastrar sus sesgos de preentrenamiento.
- **Licencia Apache 2.0**: permite uso comercial, pero conviene revisar también las condiciones del modelo base Qwen2.5-0.5B-Instruct.
- **Métricas no verificadas por terceros**: todas las cifras provienen de mediciones del autor en sus propios benchmarks y en BFCL v3 Non-Live (no Live), sin validación externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v6
- Perfil del autor: https://huggingface.co/Nanthasit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Leaderboard de la familia: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Versión recomendada v8 (adaptador): https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v8
- Versión fusionada v8: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Flagship 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- BFCL: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
