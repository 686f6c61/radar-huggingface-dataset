# muquanta-axel-v17/Mistral-7B-v0.1-entier-W4

## Resumen

Mistral-7B-v0.1-entier-W4 es una versión cuantizada a 4 bits del modelo base Mistral-7B-v0.1 de Mistral AI, publicada por el usuario muquanta-axel-v17. Su rasgo diferencial no es solo la cuantización, sino que la inferencia se ejecuta íntegramente con aritmética entera: pesos empaquetados en 4 bits, productos en int8, acumuladores int32/int64, tablas de búsqueda enteras y reescalado en punto fijo. Todas las capas (RMSNorm, embeddings rotatorios, atención y softmax, SwiGLU y la cabeza de salida) operan sobre enteros, y el siguiente token se obtiene como el argmax de logits enteros.

La versión actual, v1.2, incorpora un kernel de atención Triton fusionado con Split-T para decodificación, que elimina el cuello de botella en contextos largos. Según la model card, alcanza 79,3 tok/s en A100-SXM4-40GB a 16 tokens y 69,6 tok/s a 4.031 tokens (×2,46 frente a BF16), con salidas verificadas bit a bit idénticas entre GPUs y frente a la ruta CPU en PyTorch puro.

El modelo conserva los 7.241.732.096 parámetros completos de Mistral-7B, aunque el Hub muestre unos 4,2 B porque dos pesos de 4 bits comparten un byte. El artefacto en disco ocupa 4,94 GB (4,60 GiB) con 1.707 tensores enteros y cero tensores en coma flotante, lo que supone 5,4537 bits por parámetro efectivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-v0.1) con cuantizacion entera W4 |
| Parametros totales | 7.241.732.096 (el Hub muestra ~4,2 B por el empaquetado de 2 pesos por byte) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Mistral-7B-v0.1 soporta 8.192 tokens; se han evaluado ventanas de hasta 4.096 tokens) |
| Tipos de cuantizacion | W4 empaquetado en uint8 (2 pesos/byte), componentes int8 (v_proj, wte, lm_head, correcciones de bajo rango), multiplicadores int32/int64 por grupo de 32 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1.707 tensores enteros, 0 tensores en coma flotante) |

## Arquitectura y entrenamiento

El modelo parte de mistralai/Mistral-7B-v0.1, un transformer decoder-only con atención de ventana deslizante, RMSNorm, embeddings rotatorios (RoPE) y activación SwiGLU. Sobre esa arquitectura, el autor aplica una cuantización entera de 4 bits con correcciones de bajo rango y multiplicadores de grupo de 32, de modo que toda la pila de cómputo se ejecuta sin operaciones en coma flotante: productos en int8, acumulación en int32/int64, tablas enteras para SiLU, exp y RoPE, y reescalado en punto fijo.

No se han publicado detalles sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO, ya que se trata de una cuantización post-entrenamiento del modelo base y no de un modelo entrenado desde cero. La innovación técnica destacable es el kernel de atención Triton fusionado con Split-T (SPLIT_T = 16) introducido en v1.2, que acelera la decodificación en contextos largos y mantiene salidas bit a bit idénticas a la versión anterior. El artefacto incluye 192 tensores de pesos W4 empaquetados (3.422,55 MB, 69,33 % del total), 288 tensores de multiplicadores de grupo y requantización (859,31 MB), 1.024 tensores de correcciones de bajo rango (179,14 MB) y componentes int8 para v_proj, lm_head y wte.

## Capacidades

- Generación de texto autoregresiva en inglés con decodificación greedy determinista (el siguiente token es el argmax de logits enteros).
- Razonamiento y conocimiento general evaluados en MMLU (5-shot, 57 materias) y en las 6 tareas del Open LLM Leaderboard v1.
- Generación de código, evaluada en dominios de código Python dentro de la campaña W4-BENCH-001.
- Razonamiento matemático, evaluado en GSM8K dentro de la misma campaña.
- Inferencia con aritmética exclusivamente entera, sin operaciones en coma flotante en ninguna capa.
- Salidas deterministas y verificadas bit a bit entre GPUs (A100 = L4) y frente a la ruta CPU en PyTorch puro (CPU = GPU).
- No se menciona soporte de tool calling, function calling, agentes, modo thinking, visión ni audio en la información disponible.
- Capacidad multilingüe limitada al inglés según los metadatos del modelo.

## Casos de uso

- Despliegue en GPU de gama media con requisitos de memoria reducidos: el modelo ocupa 4,94 GB en disco frente a 14,48 GB de BF16 (−65,9 %), lo que permite ejecutarlo en una NVIDIA L4 de 24 GB con un pico de memoria de 5,12 GB a 16 tokens y 5,48 GB a 512 tokens, dejando margen para otras cargas en la misma GPU.
- Servicio de generación de texto en inglés con latencia baja y contexto largo: en A100-SXM4-40GB alcanza 79,32 tok/s a 16 tokens y 69,6 tok/s a 4.031 tokens, con una ganancia de ×2,46 frente a BF16 a 4K, adecuado para asistentes conversacionales o resumen de documentos largos.
- Pipelines que exigen reproducibilidad bit a bit: al ser determinista y verificado bit a bit entre GPUs y CPU, es apto para entornos de auditoría, pruebas de regresión o sistemas donde la misma entrada debe producir exactamente la misma salida.
- Evaluación comparativa de cuantización: sirve como referencia para estudiar el impacto de la cuantización entera W4 frente a BF16, con métricas publicadas de perplejidad en WikiText-2 (5,3380 frente a 5,2527, +1,62 %) y C4 (8,3895 frente a 8,2644, +1,51 %).
- Generación de código en dominios Python: la campaña W4-BENCH-001 evalúa el modelo en código Python con una tasa de acuerdo top-1 con BF16 entre el 91,3 % y el 96,9 % según dominio y longitud.
- Investigación en inferencia entera: el código mistral_entier.py y el kernel Triton Split-T permiten estudiar técnicas de atención y decodificación sin coma flotante en GPUs NVIDIA.
- Prototipado en entornos con restricciones de memoria: al caber en 5,12 GB de VRAM en A100 o L4, permite ejecutar Mistral-7B en GPUs donde BF16 (14,50 GB de pico) no dejaría espacio suficiente.

## Benchmarks y rendimiento

Resultados de calidad y huella (campaña W4-BENCH-001, referencia BF16 = mistralai/Mistral-7B-v0.1):

| Metrica | BF16 (original) | Este modelo (W4) | Diferencia (IC 95 %) |
|---|---|---|---|
| Pesos en disco | 14,48 GB (13,49 GiB) | 4,94 GB (4,60 GiB) | −65,9 % |
| Perplejidad WikiText-2 (ventanas de 2.048 tokens) | 5,2527 | 5,3380 (+1,62 %) | +0,0161 log-ppl [+0,0151; +0,0171] |
| Perplejidad WikiText-2 (ventanas de 4.096 tokens) | 4,9079 | 4,9870 (+1,61 %) | +0,0160 log-ppl [+0,0149; +0,0172] |
| Perplejidad C4 (1.024 × 2.048 ventanas) | 8,2644 | 8,3895 (+1,51 %) | +0,0150 log-ppl [+0,0144; +0,0157] |
| Media grupo 1 (6 tareas Open LLM Leaderboard v1) | 61,13 | 60,58 | −0,56 pts [−1,04; −0,06] |
| MMLU (5-shot, 57 materias) | 62,51 | 61,48 | −1,03 pts [−1,50; −0,56] |
| KL media frente a BF16 (2.048 tokens, 5 dominios) | 0 | 0,0181 nats | [0,0166; 0,0196] |

En las 20 celdas de dominio × longitud evaluadas (Wikipedia en inglés y francés, C4, código Python, GSM8K; longitudes de 128 a 4.096), el acuerdo top-1 con BF16 oscila entre el 91,3 % y el 96,9 %, y el token top-1 de BF16 permanece en el top-5 del modelo entero en el 99,46 %–100,00 % de las posiciones.

Rendimiento de generación en NVIDIA A100-SXM4-40GB (SPLIT_T = 16, batch 1, greedy, mediana de 5 ejecuciones):

| Contexto | BF16 (sdpa) | v1.1 (PyTorch attn) | v1.2 (Split-T Triton) | Ganancia v1.2 / BF16 | Pico GPU (v1.2 / BF16) |
|---|---|---|---|---|---|
| 16 tokens | 28,41 tok/s | 69,34 tok/s | 79,32 tok/s | ×2,79 | 5,12 GB / 14,50 GB |
| 512 tokens | 28,50 tok/s | 59,81 tok/s | 78,05 tok/s | ×2,74 | 5,48 GB / 14,62 GB |

En NVIDIA L4 (24 GB): 39,5 tok/s a 16 tokens y 34,3 tok/s a 4.031 tokens (×4,34 frente a v1.1 y ×2,20 frente a BF16 a 4K).

## Requisitos de hardware

- VRAM estimada para inferencia: pico de 5,12 GB en A100 a 16 tokens y 5,48 GB a 512 tokens; el artefacto en disco ocupa 4,94 GB (4,60 GiB).
- GPU recomendadas: NVIDIA A100-SXM4-40GB (79,32 tok/s a 16 tokens, 69,6 tok/s a 4.031 tokens) y NVIDIA L4 de 24 GB (39,5 tok/s a 16 tokens, 34,3 tok/s a 4.031 tokens).
- Cabe en GPU de consumo: no se especifican resultados en GPUs de consumo (RTX 4090 u otras); la información disponible solo cubre A100 y L4.
- Opciones de despliegue: motor propio mistral_entier.py con kernel Triton Split-T y CUDA graph (Generateur(..., graphe=True)); ruta CPU en PyTorch puro verificada bit a bit frente a GPU. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: medidos en condición de sesión única, batch 1, decodificación greedy, sobre prompts de WikiText-2, con la ventana de 64 tokens 64 / (t_65 − t_1) para excluir el prefill; pila software PyTorch 2.14.1+cu130, CUDA 13.0, Triton 3.8.0, Transformers 5.24.1 y driver NVIDIA 580.82.07.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento / notas |
|---|---|---|---|---|---|
| Mistral-7B-v0.1-entier-W4 (este modelo) | 7,24 B (4,2 B visibles en el Hub por empaquetado W4) | No disponible (evaluado hasta 4.096 tokens) | Apache 2.0 | Hugging Face, repo de 5,0 GB | 79,32 tok/s en A100 a 16 tokens; MMLU 61,48; perplejidad WikiText-2 5,3380 |
| mistralai/Mistral-7B-v0.1 (BF16, referencia) | 7,24 B | 8.192 tokens (modelo base) | Apache 2.0 | Hugging Face | 28,41 tok/s en A100 a 16 tokens; MMLU 62,51; perplejidad WikiText-2 5,2527; 14,48 GB en disco |
| Otras cuantizaciones W4 de Mistral-7B (p. ej. GPTQ/AWQ) | 7,24 B | Depende de la implementación | Apache 2.0 (heredada) | Hugging Face | No disponible en la información proporcionada; no se han comparado en la campaña W4-BENCH-001 |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al derivar de Mistral-7B-v0.1, hereda los sesgos del modelo base.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad o alucinación en la información disponible; la cuantización introduce una degradación medible (MMLU −1,03 puntos, perplejidad +1,5 % a +1,6 %).
- Limitaciones de contexto o idioma: el modelo está etiquetado solo para inglés; no se especifica la longitud de contexto máxima soportada, aunque se han evaluado ventanas de hasta 4.096 tokens.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribución y sin restricciones copyleft; el modelo base también es Apache 2.0.
- Caveats para producción: el motor de inferencia es propio (mistral_entier.py) y no se declara compatibilidad con frameworks estándar como vLLM, llama.cpp, Ollama o TGI; la etiqueta automática "8-bit" del Hub es engañosa, ya que los pesos lineales son de 4 bits y solo algunos componentes son int8; el número de parámetros mostrado por el Hub (~4,2 B) no refleja los 7,24 B reales; el modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- El modelo tiene `inference: false` en los metadatos de la model card, lo que puede afectar a la carga automática en algunas herramientas del ecosistema Transformers.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/muquanta-axel-v17/Mistral-7B-v0.1-entier-W4
- Demo (Space): https://huggingface.co/spaces/muquanta-axel-v17/Mistral-7B-entier-W4
- Informe completo de evaluación: https://huggingface.co/muquanta-axel-v17/Mistral-7B-v0.1-entier-W4/blob/main/evaluation/W4-BENCH-001/report.md
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.1
