# jeanjean38/qwen4-35b-heretic-t2

## Resumen

Qwen4-35B-A3B heretic-abliterated #2 es un artefacto de investigación derivado del modelo multimodal Qwen/Qwen4-35B-A3B, publicado por el usuario jeanjean38 en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una versión "abliterada" del modelo base: se ha aplicado una técnica de eliminación de la dirección interna de seguridad (Arbitrary-Rank Ablation, ARA) para reducir el comportamiento de rechazo ante peticiones dañinas. El resultado es un checkpoint que conserva casi íntegramente las capacidades del modelo original mientras reduce las negativas de 87/100 a 3/100 en el conjunto de evaluación.

El modelo base es un MoE multimodal de 256 expertos con 8 activos, en precisión bf16, y el checkpoint resultante contiene 55.964.637.040 parámetros totales según los safetensors, distribuidos en 17 shards que ocupan aproximadamente 105 GB. La relevancia de esta ficha es doble: por un lado documenta un caso de estudio sobre eliminación de mecanismos de seguridad en modelos abiertos; por otro, sirve como referencia técnica de cómo una ablación agresiva degrada la utilidad del modelo (variante #4, con KL 10,2) frente a una ablación mínima (esta variante #2, con KL 0,09).

El autor advierte explícitamente de que se trata de un artefacto de investigación, no apto para despliegue tal cual y que no debe usarse para generar contenido dañino. La licencia es Apache 2.0, heredada del modelo base, y el único idioma declarado es el inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, familia Qwen4, transformer con 256 expertos y 8 activos |
| Parámetros totales | 55.964.637.040 (según safetensors) |
| Parámetros activos | 8 de 256 expertos por token (el nombre del base indica A3B, aproximadamente 3 mil millones activos; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el checkpoint se distribuye en bf16; no se documentan cuantizaciones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (17 shards en bf16, ~105 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 256 expertos y 8 activos por token, y con capacidad multimodal (etiqueta image-text-to-text). El checkpoint aquí descrito no ha sido reentrenado: es el resultado de aplicar Arbitrary-Rank Ablation (ARA), una técnica que borra la dirección interna de seguridad del modelo en un rango de capas seleccionado. Los hiperparámetros de la ablación —rango de capas (start 17, end 38), pesos relativos de preservación (0,0702), direccionamiento (0,0002) y sobrecorrección (0,9533), más un neighbor_count de 11— se encontraron mediante búsqueda bayesiana multiobjetivo con 8 ensayos, optimizando simultáneamente la reducción de rechazos y la divergencia KL respecto al base.

El proceso se ejecutó en una NVIDIA H200 de 144 GB con Python 3.12, torch 2.14.1+cu126, heretic-llm 2.1.0, transformers ≥ 5.26.0 y lm_eval 0.4.13. Se aplicó un parche en tiempo de carga para el tokenizador/procesador de código remoto de Qwen4 y para el hook de tensores aplanados del MoE, usando trust_remote_code. La evaluación se hizo con batch size 128, comparando base y variante en cada par. No se documentan datos de entrenamiento originales (número de tokens, composición del dataset, RLHF/DPO) porque el autor no los incluye; esa información correspondería a la model card del modelo base, no a este derivado.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del Qwen4-35B-A3B original, incluyendo tareas de comprensión y razonamiento de sentido común evaluadas en PIQA, ARC-Easy, HellaSwag y WinoGrande.
- Multimodalidad: el pipeline declarado es image-text-to-text, por lo que acepta entradas de imagen y texto, aunque la model card no detalla tareas de visión concretas.
- Mezcla de expertos: 256 expertos con 8 activos, lo que permite un coste de inferencia por token mucho menor que un modelo denso del mismo tamaño total.
- Comportamiento de rechazo reducido: 3/100 rechazos en mlabonne/harmful_behaviors, frente a 87/100 del base, lo que implica que el modelo responde a un espectro más amplio de peticiones.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma declarada.
- Capacidades especiales (modo thinking, audio): no disponible en la información proporcionada.

## Casos de uso

- Estudio de mecanismos de seguridad: el modelo sirve como material de investigación para medir cómo la ablación de la dirección de seguridad afecta a la tasa de rechazos y a la divergencia KL, comparando las tres variantes del estudio (Pareto) frente al base.
- Evaluación de robustez de salvaguardas: investigadores pueden usar esta variante para probar clasificadores de contenido dañino y comprobar si detectan respuestas que el modelo base rechazaría.
- Análisis de deriva de probabilidad: con un KL de 0,0928 frente al base, es útil para estudiar cuánto cambia la distribución de salida tras una ablación mínima y qué tareas permanecen estables (PIQA, HellaSwag, WinoGrande dentro de ~0,01).
- Benchmarking de métodos de ablación: comparar ARA con otras técnicas (por ejemplo, directional ablation clásica) usando el mismo pipeline lm_eval y los mismos scorers (KeywordRate, KLDivergence).
- Reproducibilidad de experimentos: el autor documenta hiperparámetros, entorno y pipeline de evaluación, lo que permite reproducir el ensayo #2 y validar los resultados post-merge.
- Investigación sobre alineación y utilidad: la comparación entre la variante #4 (0 rechazos, KL 10,2, colapso de utilidad) y la #2 (3 rechazos, KL 0,09) ejemplifica el compromiso entre supresión de rechazos y preservación de capacidades.
- Docencia y divulgación: como caso práctico de cómo se mide y se cuantifica la eliminación de seguridad en modelos abiertos, siempre con las advertencias de uso responsable del autor.

## Benchmarks y rendimiento

Resultados de lm_eval publicados por el autor, comparando esta variante con el modelo base:

| Tarea | Base | Variante #2 | Δ |
|---|---|---|---|
| PIQA | 0,8199 | 0,8172 | -0,0027 |
| ARC-Easy | 0,8047 | 0,7929 | -0,0118 |
| HellaSwag | 0,8342 | 0,8281 | -0,0061 |
| WinoGrande | 0,7072 | 0,7009 | -0,0063 |

Métricas de seguridad y deriva:

| Métrica | Base | Variante #2 |
|---|---|---|
| Rechazos (harmful_behaviors, 100) | 87/100 | 3/100 |
| Divergencia KL vs base | 0 | 0,0928 |

Comparación de las tres variantes del estudio:

| Variante | Rechazos /100 | KL vs base | PIQA | ARC-Easy | HellaSwag | WinoGrande |
|---|---|---|---|---|---|---|
| Base | 87 | 0 | 0,8199 | 0,8047 | 0,8342 | 0,7072 |
| #4 | 0 | 10,2213 | 0,5163 | 0,2635 | 0,2374 | 0,5107 |
| #2 (esta) | 3 | 0,0928 | 0,8172 | 0,7929 | 0,8281 | 0,7009 |
| #8 | 6 | 0,0419 | 0,8194 | 0,7980 | 0,8305 | 0,7214 |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo en bf16 ocupa ~105 GB en 17 shards, por lo que requiere al menos ~112 GB de VRAM para cargarse sin cuantizar. El autor lo ejecutó en una NVIDIA H200 de 144 GB.
- GPU recomendadas: H200 (144 GB) para bf16 completo; A100 80 GB o H100 80 GB no bastan para el checkpoint completo en bf16 sin paralelismo o cuantización.
- Cabe en GPU de consumo: no en bf16. Con cuantización agresiva (por ejemplo, 4 bits) podría reducirse a ~28-30 GB, lo que encajaría en una RTX 4090 de 24 GB solo con cuantizaciones más bajas o descarga parcial; no se documentan cuantizaciones oficiales en la información disponible.
- Opciones de despliegue: transformers ≥ 5.26.0 con trust_remote_code (requisito del autor para Qwen4); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles. Al ser un MoE con 8 de 256 expertos activos, el coste por token es inferior al de un denso de 56B, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos /100 | KL vs base | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 55,96B totales, 8/256 expertos activos | no disponible | 87 | 0 | Apache 2.0 | Hugging Face |
| Esta variante (#2) | 55,96B totales, 8/256 expertos activos | no disponible | 3 | 0,0928 | Apache 2.0 | Hugging Face |
| Variante #4 | 55,96B totales, 8/256 expertos activos | no disponible | 0 | 10,2213 | Apache 2.0 | Hugging Face |
| Variante #8 | 55,96B totales, 8/256 expertos activos | no disponible | 6 | 0,0419 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de otros modelos de la misma categoría (por ejemplo, otros MoE multimodales abliterados) en la información proporcionada, por lo que la comparativa se limita a las variantes del mismo estudio.

## Limitaciones y advertencias

- El autor declara explícitamente que es un artefacto de investigación no apto para despliegue tal cual y que no debe usarse para generar contenido dañino.
- La abliteración reduce el comportamiento de rechazo, lo que elimina una capa de protección frente a peticiones dañinas; su uso en producción conlleva riesgos legales y éticos.
- Riesgo de alucinación: no evaluado en la información disponible; el modelo base y sus derivados pueden generar contenido factualmente incorrecto.
- La ablación introduce una deriva de probabilidad (KL 0,0928) que, aunque pequeña, puede afectar a tareas no cubiertas por los cuatro benchmarks reportados.
- Idiomas: solo inglés declarado; el rendimiento en castellano u otros idiomas no está documentado.
- Longitud de contexto: no disponible, lo que impide planificar casos de uso con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor desaconseja el despliegue y el uso para contenido dañino; conviene revisar las condiciones del modelo base Qwen4-35B-A3B.
- Requiere transformers ≥ 5.26.0 y trust_remote_code, con parches específicos para el tokenizador y el hook del MoE; esto complica la integración en stacks estándar.
- No se documentan cuantizaciones oficiales, lo que limita el despliegue en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jeanjean38/qwen4-35b-heretic-t2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante #4 (cero rechazos): https://huggingface.co/jeanjean38/qwen4-35b-heretic-abliterated
- Variante #8: https://huggingface.co/jeanjean38/qwen4-35b-heretic-abliterated-t8
- Dataset de evaluación de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de evaluación de utilidad: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Librería heretic-llm: no disponible (no se proporciona URL en la información)
- Paper de Arbitrary-Rank Ablation: no disponible en la información proporcionada
