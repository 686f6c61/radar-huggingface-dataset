# AegeanWorks/ForgeBench-GRPO-1.5-V1-2112

## Resumen

ForgeBench-GRPO-1.5-V1-2112 es un modelo de generación de código derivado de Qwen/Qwen2.5-Coder-1.5B-Instruct, publicado por AegeanWorks bajo licencia Apache-2.0. La mejora no procede de un reentrenamiento completo, sino de un ajuste fino con refuerzo online (RLVR) mediante GRPO sobre un adaptador LoRA que después se fusionó en los pesos bf16 del modelo base.

El modelo está especializado en la resolución de problemas de programación al estilo MBPP, con una ganancia medible de +10,0 puntos porcentuales en el conjunto MBPP test-200 (80/200 frente a 60/200 del base). El repositorio incluye los pesos fusionados en safetensors, una cuantización GGUF Q8_0 y el adaptador LoRA original, lo que permite varias formas de despliegue.

Es relevante ahora porque demuestra un flujo reproducible de mejora de un modelo de código de 1,5B con RL por verificación, sin búsqueda en tiempo de inferencia ni uso de herramientas, y con resultados de ablación y significancia estadística publicados junto al modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen2 (qwen2, derivado de Qwen2.5-Coder-1.5B-Instruct) |
| Parámetros totales | No disponible (el recuento de parámetros del Hub no está verificado; no se debe inferir el tamaño de los pesos a partir de él) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada; la prueba de humo en llama.cpp se realizó con `-c 2048` y posteriormente `-c 4096` |
| Tipos de cuantización | GGUF Q8_0 (1,65 GB); se menciona además Q4_K_M de la base para uso con adaptador LoRA |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16 fusionado), GGUF Q8_0, adaptador LoRA PEFT y adaptador GGUF F16 (36,9 MB) |

## Arquitectura y entrenamiento

El modelo parte de los pesos de Qwen/Qwen2.5-Coder-1.5B-Instruct y aplica un ajuste con LoRA de rango r=16, `lora_alpha=24` (escala efectiva 0,75 tras entrenar con alpha=32) y dropout 0, con módulos objetivo `q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj`. El algoritmo es GRPO en modo online con verificación de recompensa (RLVR), sin búsqueda en tiempo de inferencia ni herramientas. El adaptador final se fusiona en los pesos bf16 del modelo base para publicar el checkpoint `v16c-final`.

La selección de checkpoint y de escala de LoRA se hizo mediante barridos sobre un slice de desarrollo (MBPP-60), donde el checkpoint fuente obtiene 24/60 (40,0%) frente a 19/60 (31,7%) del base en disparo único. El autor señala que no se corrige el sesgo de selección en los p-valores citados y que continuaciones GRPO posteriores (v17b a v27) no superaron los 80/200 del modelo publicado. Se reporta también que un solucionador en tiempo de inferencia denominado Entropy-Tree + Amnesiac Repair aplicado sobre este modelo alcanza 107/200 en MBPP-200, complementario a los pesos.

## Capacidades

- Generación de funciones y programas en Python a partir de descripciones en lenguaje natural, orientada a problemas de tipo MBPP.
- Razonamiento de programación en disparo único, sin dependencia de búsqueda o herramientas externas.
- Capacidad conversacional heredada del modelo base instruct, con uso de plantilla de chat (`apply_chat_template`).
- Generación de código en un bloque delimitado aceptando instrucciones de sistema sobre formato de respuesta.
- Mejora específica en tareas de verificación de programas; no se reportan mejoras equivalentes en generación de código general.
- Capacidades multilingües limitadas al inglés según los metadatos.
- No se documentan capacidades de tool calling, agentes o vision en la información proporcionada.

## Casos de uso

- Evaluación de técnicas de RLVR en código: utilidad como punto de partida pequeño y reproducible para comparar GRPO frente al base en conjuntos tipo MBPP con métricas de significancia pubblicadas.
- Generación asistida de funciones Python: a partir de una descripción y pruebas de ejemplo, el modelo produce una función candidata en un bloque de código, con el formato que el autor recomienda en la plantilla de chat.
- Relleno y reparación de fragmentos de código en pipelines de evaluación automatizada: el formato de respuesta estricto (plan corto y un solo bloque Python) facilita el parseo en sistemas de verificación.
- Despliegue local en portátil o equipo de consumo: la cuantización Q8_0 de 1,65 GB permite ejecutarlo con llama.cpp y `llama-server` en CPU o GPU integrada bajo Vulkan.
- Investigación sobre cuantización cuantizada vs bf16: el repositorio ofrece bf16 y Q8_0 para medir el impacto de la cuantización en la tasa de acierto del código generado.
- Integración como modelo de código de bajo coste en prototipos: con adaptador LoRA y un modelo base común se puede alternar entre el base y esta variante para pruebas A/B en producción experimental.
- Estudio de correlación entre benchmarks: el modelo sirve para ilustrar cómo una mejora dedicada en MBPP no transfiere automáticamente a HumanEval (98/164 frente a 97/164 del base).

## Benchmarks y rendimiento

MBPP test-200 (`slices/mbpp-test-200.jsonl`, hash `94404757c32cad48`), disparo único:

| Modelo | Aciertos | Wilson 95% | Δ vs base | Ganancias / pérdidas | McNemar p |
|---|---|---|---|---|---|
| Qwen2.5-Coder-1.5B-Instruct | 60/200 (30,0%) | [24,1%, 36,7%] | — | — | — |
| ForgeBench-GRPO-1.5-V1-2112 | 80/200 (40,0%) | [33,5%, 46,9%] | +10,0 pp | 27 / 7 | 0,00082 |

Subconjunto estrictamente no visto de MBPP (ítems 60–199, 140 elementos):

| Modelo | Aciertos | Wilson 95% | Δ vs base | Ganancias / pérdidas | McNemar p |
|---|---|---|---|---|---|
| Qwen2.5-Coder-1.5B-Instruct | 41/140 (29,3%) | [22,4%, 37,3%] | — | — | — |
| ForgeBench-GRPO-1.5-V1-2112 | 56/140 (40,0%) | [32,3%, 48,3%] | +10,71 pp | 20 / 5 | 0,0041 |

HumanEval-164 (excluido de todos los pools de entrenamiento), bf16 codicioso disparo único:

| Modelo | Aciertos | Ganancias / pérdidas | p |
|---|---|---|---|
| Qwen2.5-Coder-1.5B-Instruct | 97/164 (59,1%) | — | — |
| ForgeBench-GRPO-1.5-V1-2112 | 98/164 (59,8%) | 20 / 19 | 1,0 |

Bajo búsqueda apilada en Q4_K_M: ForgeBench 122/164 frente a base + búsqueda apilada 133/164. Con el solucionador stacked Entropy-Tree + Amnesiac Repair sobre este modelo en MBPP-200: 107/200 (53,5%), +13,5 pp sobre el modelo, 27 ganancias y 0 pérdidas, p = 1,5e-8.

## Requisitos de hardware

- VRAM estimada en bf16: no disponible en la información proporcionada; el tamaño del repositorio es de 4,8 GB y el GGUF Q8_0 ocupa 1,65 GB.
- GPU recomendadas: no se proporcionan recomendaciones específicas del autor. Por tamaño de fichero, la cuantización Q8_0 cabe en GPUs de consumo con 4 GB o más de VRAM, aunque el cálculo exacto no está confirmado.
- Cabe en GPUs de consumo: sí, al menos en formato GGUF Q8_0 de 1,65 GB.
- Opciones de despliegue: transformers (bf16), PEFT con el adaptador `lora/v16c-final`, llama.cpp / `llama-server` con el fichero `gguf/ForgeBench-GRPO-1.5-V1-2112-Q8_0.gguf`, y llama.cpp con adaptador LoRA (`--lora-scaled` con el GGUF F16 de 36,9 MB). Los tags indican compatibilidad con text-generation-inference y endpoints.
- Latencia y throughput: no disponibles. La prueba de humo del autor usó `llama-server` con Vulkan, `-np 1 -t 8 -c 2048` y posteriormente `-c 4096`.
- Comando de ejemplo para llama.cpp: `llama-server -m gguf/ForgeBench-GRPO-1.5-V1-2112-Q8_0.gguf --host 127.0.0.1 --port 8280 -np 1 -t 8 -c 4096`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MBPP-200 | HumanEval-164 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen2.5-Coder-1.5B-Instruct | 1,5B (indicado en el nombre del modelo base) | No disponible | 60/200 (30,0%) | 97/164 (59,1%) | Apache-2.0 | Hugging Face |
| ForgeBench-GRPO-1.5-V1-2112 | No disponible (derivado del anterior) | No disponible | 80/200 (40,0%) | 98/164 (59,8%) | Apache-2.0 | Hugging Face |
| AegeanWorks/ForgeBench-GRPO-3B-V1-2412 | 3B (indicado en el nombre) | No disponible | No disponible | No disponible | No disponible; se menciona como alternativa |
| Qwen2.5-Coder-1.5B-Instruct Q8_0 (repositorio de AegeanWorks) | No disponible | No disponible | No disponible | No disponible | Apache-2.0 (mencionada como base al no modificar) |

## Limitaciones y advertencias

- Sesgo de selección: el checkpoint y la escala de LoRA se eligieron con barridos sobre MBPP-60; los p-valores publicados no corrigen por este sesgo según el propio autor.
- Especialización: el modelo se presenta como especialista en MBPP; en HumanEval-164 la mejora en disparo único es prácticamente nula (98 frente a 97) y los p-valores no son significativos.
- Sin mejora con búsqueda apilada: bajo búsqueda apilada en Q4_K_M, el modelo obtiene 122/164 frente a 133/164 del base con la misma búsqueda, por lo que se reduce la diversidad de rescate en ese escenario.
- Continuaciones sin mejora: las versiones GRPO posteriores (v17b, v18b, v19, v20, v21, v27) no superaron los 80/200 del modelo publicado, y v27 empató con predicciones casi idénticas.
- Idioma: el modelo está declarado en inglés; el rendimiento en castellano no está documentado.
- Contexto: el tamaño máximo de contexto del modelo base no se detalla en la información disponible; las pruebas de humo empleadas fueron de 2048 y 4096 tokens.
- Uso comercial: licencia Apache-2.0, por lo que se permite el uso comercial bajo los términos de la licencia del modelo base Qwen2.5-Coder-1.5B-Instruct.
- Riesgo de código incorrecto: el 60% de los problemas de MBPP-200 no se superan en disparo único; no debe usarse en producción sin verificación automática de ejecución y pruebas.
- Adaptador LoRA GGUF: el archivo bajo `lora/gguf/` no es un modelo independiente; debe usarse con `--lora-scaled` sobre un GGUF base compatible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AegeanWorks/ForgeBench-GRPO-1.5-V1-2112
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Cuantización base Q8_0: https://huggingface.co/AegeanWorks/qwen2.5-coder-1.5b-instruct-Q8_0
- Alternativa dual-benchmark mencionada: https://huggingface.co/AegeanWorks/ForgeBench-GRPO-3B-V1-2412
- Fichero GGUF Q8_0: https://huggingface.co/AegeanWorks/ForgeBench-GRPO-1.5-V1-2112/blob/main/gguf/ForgeBench-GRPO-1.5-V1-2112-Q8_0.gguf
- Adaptador LoRA GGUF: https://huggingface.co/AegeanWorks/ForgeBench-GRPO-1.5-V1-2112/blob/main/lora/gguf/forgebench-grpo-v16c-final-f16.gguf
- Repositorios externos (llama.cpp) y papers: no disponibles en la información proporcionada.
