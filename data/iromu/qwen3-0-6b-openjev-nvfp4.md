# iromu/Qwen3-0.6B-openjev-NVFP4

## Resumen

Qwen3-0.6B-openjev-NVFP4 es una cuantización en formato NVFP4 (4 bits en coma flotante) del modelo iromu/Qwen3-0.6B-openjev, un ajuste fino mediante LoRA sobre Qwen/Qwen3-0.6B-Base. Lo desarrolla el usuario iromu y su propósito es muy concreto: responder a prompts de decisión tipada (typed-decision) emitiendo una única letra de etiqueta, es decir, seleccionar la opción argmax de un conjunto de alternativas dado un estado y una pregunta. No es un modelo de propósito general, sino un clasificador de elección de etiqueta única.

La relevancia de este checkpoint está en su formato: NVFP4 con esquema W4A16 (pesos de 4 bits en coma flotante, activaciones en bf16), generado con NVIDIA ModelOpt y exportado para servir con vLLM mediante la cuantización `modelopt_fp4`. Está pensado para hardware de clase GB10 y despliegues de baja memoria. El modelo base tiene 375.848.960 parámetros reales según safetensors, y el repositorio ocupa 0,6 GB.

Al tratarse de una cuantización, hereda las limitaciones del ajuste fino original: solo inglés, sin capacidades de razonamiento general, y con un rendimiento validado exclusivamente en la tarea de decisión del corpus Open-Jev. La coherencia probabilística medida con JevBench se mantiene prácticamente a la par del modelo BF16 (43,0 frente a 44,5), con una pérdida de 1,5 puntos atribuible a la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), cuantizado NVFP4 W4A16 |
| Parametros totales | 375.848.960 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (entrenamiento con max sequence length de 4096) |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos FP4, activaciones bf16); hermanos en BF16 y GGUF |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (pesos FP4 empaquetados como U8, escalas F8_E4M3 por grupo y escala global F32; `lm_head` y `model.embed_tokens` en bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B-Base, un transformer decoder-only, y se ajusta con LoRA de rango 32, alpha 32 y dropout 0,05 sobre los módulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento se ejecutó con NeMo-RL, con entropía cruzada enmascarada al turno del asistente sobre las filas de decisión tipada, longitud máxima de secuencia de 4096, precisión bfloat16, optimizador AdamW con learning rate 5e-5 y weight decay 0,01, calentamiento lineal de 100 pasos y decaimiento coseno hasta 1e-6, batch global de 64 (micro batch 2) y 1250 pasos con validación cada 125.

El corpus de entrenamiento es la partición `train` de ZefanCai/Open-Jev: cada fila contiene un estado, una pregunta, un conjunto de opciones y una distribución de probabilidad sobre las opciones; el objetivo es la opción argmax escrita como una sola letra de etiqueta. La innovación técnica del checkpoint es la cuantización: se generó con NVIDIA ModelOpt (`W4A16_NVFP4_CFG`) y se exportó con `export_hf_checkpoint`, que escribe los pesos FP4 empaquetados, las escalas por grupo y el `hf_quant_config.json` que lee el servidor. Se eligió W4A16 en lugar de W4A4 porque las configuraciones W4A4 usan un cuantizador de entrada dinámico y el export no lleva `input_scale` estático, lo que provoca que la ruta W4A4 de vLLM lea una escala de un tensor no inicializado y emita salidas degeneradas.

## Capacidades

- Selección de etiqueta única: responde a un prompt de decisión tipada con una letra de etiqueta correspondiente a la opción argmax.
- Clasificación sobre conjuntos de opciones discretas con distribución de probabilidad asociada.
- Lectura de logprobs por letra de opción en la posición de respuesta, lo que permite análisis de coherencia probabilística.
- Generación de texto conversacional básica heredada del modelo base, aunque no es su uso previsto.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes o razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Clasificación de decisiones en pipelines de datos: dado un estado y un conjunto de opciones, el modelo devuelve la letra de la opción más probable, integrándose como paso de etiquetado en procesos batch.
- Servicio de baja memoria en hardware de clase GB10: el formato NVFP4 W4A16 reduce la huella de pesos y permite servir el modelo con vLLM mediante `--quantization modelopt_fp4` en entornos con VRAM ajustada.
- Selección de respuesta en sistemas de encuestas o formularios: el modelo elige entre alternativas predefinidas y su salida de una sola letra simplifica el parseo posterior.
- Evaluación de coherencia probabilística: al exponer logprobs por letra, sirve para experimentos con JevBench y pruebas metamórficas de leyes de probabilidad y elección.
- Prototipado de clasificadores ligeros: como punto de partida para tareas de elección de etiqueta donde no se requiere un modelo grande y se prioriza latencia y memoria.
- Filtrado o enrutamiento de decisiones en sistemas mayores: el modelo puede actuar como componente de decisión acotada dentro de un pipeline más amplio, siempre que la tarea sea de elección entre opciones discretas.
- Investigación sobre cuantización: comparar el comportamiento NVFP4 frente al BF16 del mismo ajuste fino para estudiar la degradación introducida por la cuantización en tareas de clasificación.

## Benchmarks y rendimiento

Coherencia probabilística en JevBench (suite `jevbench-mini`, tolerancia 0,05, temperatura 1,0):

| Modelo | Overall | Δ vs BF16 | REP | BAT | MEA | LOG | CHO |
|---|---|---|---|---|---|---|---|
| BF16 | 44,5 | — | 58,1 | 34,2 | 21,6 | 69,6 | 38,9 |
| NVFP4 (W4A16) | 43,0 | −1,5 | 56,1 | 30,0 | 18,9 | 73,8 | 36,1 |

Validación sobre la partición `validation` de Open-Jev (3.495 filas, decodificación greedy):

| Modelo | Quant | Cap | n | Letra emitida | Letra correcta | Δ correcto vs BASE |
|---|---|---|---|---|---|---|
| Qwen3-0.6B-openjev | BF16 | 384 tok | 3495 | 3495/3495 (100,0%) | 2968/3495 (84,9%) | (predecesor) |
| Qwen3-0.6B-openjev | NVFP4 (W4A16) | 384 tok | 3495 | 3495/3495 (100,0%) | 2908/3495 (83,2%) | −1,7 pp |

REP es consistencia de representación, BAT independencia de lote, MEA coherencia de medida de probabilidad, LOG coherencia lógica y CHO coherencia de conjunto de elección. El rendimiento se midió en decodificación greedy de un solo flujo, no como throughput de servidor.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,6 GB; con pesos FP4 y activaciones bf16, la huella es muy reducida, apta para GPUs de gama baja y hardware de clase GB10.
- GPU recomendadas: hardware de clase GB10 según el autor; también cabe en GPUs consumer con suficiente memoria para un modelo de 0,6B.
- Cabe en GPU consumer: sí, dado el tamaño de 375,8M de parámetros y el formato NVFP4.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (ruta validada por el autor); el modelo base y los GGUF hermanos permiten otras rutas, pero el checkpoint NVFP4 está pensado para vLLM.
- Latencia y throughput: no disponibles de forma agregada; la validación reporta decodificación greedy de un solo flujo, no throughput de servidor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-openjev-NVFP4 | 375,8M | No disponible (entrenado a 4096) | NVFP4 W4A16 | Apache 2.0 | Hugging Face |
| Qwen3-0.6B-openjev (BF16) | 375,8M | No disponible (entrenado a 4096) | BF16 | Apache 2.0 | Hugging Face |
| Qwen3-0.6B-openjev-GGUF | 375,8M | No disponible (entrenado a 4096) | GGUF | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-0.6B-Base | 0,6B (nominal) | No disponible | Safetensors | Apache 2.0 | Hugging Face |

La comparación directa es con el BF16 del mismo ajuste fino: el NVFP4 pierde 1,7 puntos porcentuales de precisión en la validación (83,2% frente a 84,9%) y 1,5 puntos de coherencia global en JevBench, a cambio de una huella de pesos mucho menor. No se dispone de datos de benchmarks frente a otros modelos de clasificación o decisión en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo responde en inglés; no se ha validado en otros idiomas.
- Está especializado en decisión tipada con salida de una sola letra; no es un sustituto general de modelos Qwen mayores, como advierte el autor.
- La dimensión MEA (coherencia de medida de probabilidad) es la más débil tanto en BF16 como en NVFP4: el emisor de letras es sobreconfiado y no preserva la media bajo transformación.
- La cuantización NVFP4 introduce una degradación medible de 1,7 pp en precisión de etiqueta y 1,5 puntos en coherencia global frente al BF16.
- Riesgo de alucinación en usos fuera de la tarea prevista, dado que conserva capacidades generativas del modelo base.
- Licencia Apache 2.0, que permite uso comercial, pero sin garantías del autor sobre el rendimiento en dominios no validados.
- La ruta W4A4 de vLLM no es compatible con este export; debe usarse `modelopt_fp4` (W4A16) para evitar salidas degeneradas.
- No hay datos publicados sobre sesgos específicos del ajuste fino más allá de los heredados del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iromu/Qwen3-0.6B-openjev-NVFP4
- Modelo base BF16 y tabla de validación: https://huggingface.co/iromu/Qwen3-0.6B-openjev
- Cuantizaciones GGUF: https://huggingface.co/iromu/Qwen3-0.6B-openjev-GGUF
- Dataset Open-Jev: https://huggingface.co/datasets/ZefanCai/Open-Jev
- Modelo base original: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- JevBench: https://github.com/JevBench/jevbench
