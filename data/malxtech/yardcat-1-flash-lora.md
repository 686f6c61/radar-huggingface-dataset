# MalxTech/YardCat-1-Flash-LoRA

## Resumen

YardCat-1-Flash-LoRA es un adaptador LoRA (PEFT) publicado por MalxTech sobre el modelo base `zai-org/GLM-5.3-Flash`, un modelo MoE de 320,6B parámetros totales y 18B activos. El adaptador se entrena mediante una mezcla de pesos ("model soup") de dos trayectorias de reinforcement learning orientadas a reducir el "overthinking": `0,65 * v4-s6 + 0,35 * v3-frontier`, con rango r = 32 y alpha = 64. El objetivo es mantener el rendimiento de razonamiento del modelo base mientras se reduce el número de tokens de pensamiento y se eliminan bucles de repetición.

El repositorio incluye tres formatos: un adaptador completo (1.244 tensores, safetensors en 8 shards de ~5,2 GB, que cubre atención, KDA, capas densas, expertos compartidos y los 288 expertos enrutados), un adaptador ligero de "tronco" (992 tensores, ~287 MB, solo atención, KDA, denso y expertos compartidos) y una versión en formato LoRA GGUF compatible con `llama.cpp`. También se ofrece un GGUF ya horneado con el adaptador integrado (`MalxTech/YardCat-1-Flash-GGUF`, 102 GiB en 4 shards, `UD-Q2_K_XL`).

Su relevancia es práctica: permite reducir el coste de inferencia en despliegues locales de un modelo frontera de 320B, con datos comparativos frente al modelo base tanto en evaluación de precisión completa como en un GGUF cuantizado a 2 bits. Todo se publica con licencia MIT, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre MoE Transformer híbrido con KDA y expertos compartidos |
| Parametros totales | 1.244 tensores LoRA sobre un modelo base de 320,6B parámetros |
| Parametros activos | 18B (modelo base MoE) |
| Longitud de contexto | 131.072 tokens (valor indicado en el ejemplo de `llama-server` con `-c 131072`) |
| Tipos de cuantizacion | BF16, FP8, NVFP4 en fusión; GGUF Q4_K_M, Q6_K, Q8_0, UD-Q2_K_XL |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PEFT safetensors (8 shards), LoRA GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `zai-org/GLM-5.3-Flash`, una arquitectura MoE de 320,6B parámetros totales con 18B activos y expertos enrutados (288 expertos), expertos compartidos, capas densas, atención y caminos KDA. El adaptador full cubre 1.244 tensores (todos los módulos, incluidos los 288 expertos enrutados); el adaptador "attn-shared" cubre 992 tensores y deja fuera los expertos enrutados para poder aplicarse sobre GGUF ya cuantizados sin doble cuantización.

El entrenamiento es de reinforcement learning en dos etapas: Stage 1A ("v3-frontier") y Stage 1B ("v4-s6", annealed). El peso final se obtiene como model soup: `0,65 * v4-s6 + 0,35 * v3-frontier`. El objetivo declarado es "anti-overthinking": reducir tokens de razonamiento y eliminar bucles manteniendo o mejorando la precisión. El número de tokens de entrenamiento, la composición del dataset y el algoritmo RL concreto (PPO, GRPO u otro) no están disponibles en la información proporcionada. Se menciona un código RL público en el repositorio de GitHub del autor.

## Capacidades

- Generación de texto con modo de razonamiento (`thinking`) y control del esfuerzo de pensamiento.
- Razonamiento multi-paso con reducción deliberada de tokens de pensamiento ("think less, think smarter").
- Eliminación de bucles de repetición en cadenas de razonamiento (0,0% loops declarado en las evaluaciones).
- Adaptabilidad a tareas OOD (fuera de dominio) en dosificación moderada de pensamiento (se reporta 95,0% en "unseen OOD General Work" con 9,6 tokens de pensamiento).
- Integración con `llama.cpp` vía `--lora` o horneado en GGUF (`export_lora_sharded_quant.cpp`).
- Fusión directa en el modelo base en BF16, FP8 o NVFP4 para vLLM, SGLang y TensorRT-LLM.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión y audio: no disponibles.

## Casos de uso

- Despliegue local en workstation a A100 de un modelo frontera de 320B: con el GGUF `UD-Q2_K_XL` horneado (102 GiB) se puede ejecutar el modelo completo en un nodo con ~100 GB de VRAM/RAM, algo viable con el adaptador aplicado y sin pérdida de precisión significativa respecto al modelo base en cuantización completa.
- Inferencia con presupuesto de tokens limitado: en escenarios de agentes donde la latencia depende del número de tokens de pensamiento, el adaptador reduce la media a ~647 tokens en la evaluación 92-tareas frente a la referencia, manteniendo precisión. Adecuado para APIs de pago por token.
- Servicios de asistentes para programación: aunque no se declaran capacidades específicas de código, el modelo base GLM-5.3-Flash es de propósito general con razonamiento; el adaptador permite servir a través de `llama-server` con `--jinja` para exponer tool calling.
- Evaluación comparativa de técnicas anti-overthinking: el adaptador junto con el código RL del repositorio de GitHub sirve para reproducir experimentos de RL con model soup y comparar checkpoints (v3-frontier frente a v4-s6).
- Pipelines de cuantización personalizada: el adaptador full (1.244 tensores) se puede fusionar en BF16/FP8 antes de generar una cuantización GGUF propia (Q4_K_M, Q6_K, etc.) sin doble cuantización.
- Investigación educativa sobre PEFT y LoRA multi-experto: el repositorio proporciona tres variantes con distintas coberturas de módulos, útil para experimentos académicos sobre adaptadores en arquitecturas MoE grandes.
- Integración en vLLM/SGLang/TensorRT-LLM: al estar en formatos estándares de PEFT safetensors, se puede cargar en estos servidores tras fusionar los pesos en el modelo base.

## Benchmarks y rendimiento

Evaluación frontier de 72 tareas (Fireworks AI) con pesos RL a precisión completa:

| Modelo | Precisión | OAA | Tokens think medios | Bucles |
|---|---|---|---|---|
| GLM-5.3-Flash base | 79,2% | no disponible | 848 | no disponible |
| v3-frontier (Stage 1A, step 16) | 84,0% (+4,8) | 68,8% | 767 | 0,0% |
| v4-s6 (Stage 1B, step 6) | 85,4% (+6,2) | 69,6% | 820 | 0,0% |

Evaluación 92 tareas sobre GGUF `UD-Q2_K_XL` (102 GiB) en Colab A100:

| Modelo | Precisión | OAA | Tokens think | OOD General Work | Bucles |
|---|---|---|---|---|---|
| YardCat-1-Flash GGUF | 84,72% | 68,98% | 647,0 | 95,0% (9,6 tokens) | 0,0% |

La información indica que el GGUF de YardCat supera en +5,55% tanto al base en `UD-Q2_K_XL` como al modelo base en FP8 completo. No se desglosan por sub-tarea (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Adaptador LoRA en sí: ~5,2 GB (full) o ~287 MB (attn-shared) en disco; requiere cargarlo junto al modelo base de 320,6B.
- Modelo base en BF16: >600 GB de VRAM/RAM (no cabe en GPU consumer).
- Modelo base en FP8: ~320 GB, para H100 x8 o equivalente.
- GGUF `UD-Q2_K_XL` horneado: 102 GiB en 4 shards; viable en una A100 de 80 GB combinando VRAM y RAM del nodo (el autor lo ejecutó en Colab A100).
- GGUF `Q4_K_M` y `Q8_0`: el autor indica que requieren 200+ GB de RAM/VRAM.
- Despliegue: `llama.cpp` / `llama-server` (con `-ngl 999 --kv-unified -fa on --jinja`), vLLM, SGLang y TensorRT-LLM tras fusionar el adaptador.
- Latencia y throughput: no disponibles en la información proporcionada. El número medio de tokens de pensamiento (647 frente a 848 del base) sugiere un ahorro aproximado del 24% en la fase de razonamiento, aunque no se han publicado latencias absolutas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Nota |
|---|---|---|---|---|---|---|
| GLM-5.3-Flash (base) | 320,6B | 18B | 131.072 | MIT | safetensors, GGUF | 79,2% en eval 72 tareas; 848 tokens think |
| YardCat-1-Flash-LoRA (v4-s6) | 320,6B + LoRA | 18B | 131.072 | MIT | PEFT safetensors, LoRA GGUF | 85,4% en eval, 820 tokens think |
| YardCat-1-Flash Checkpoint completo | 320,6B | 18B | 131.072 | MIT | GGUF UD-Q2_K_XL | 84,72% en eval 92 tareas, 647 tokens think |

No se dispone en la información proporcionada de comparaciones con otras técnicas LoRA similares (por ejemplo, adaptadores sobre DeepSeek-R1 o Qwen) ni con modelos no-GLM; indícalo como no disponible si se necesita una tabla más amplia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al heredar el modelo base de GLM-5.3-Flash, los sesgos del base aplican, pero no se documentan.
- Riesgo de alucinación: no cuantificado en la model card; el adaptador no cambia la naturaleza generativa del base.
- Idiomas soportados: no declarados; aunque el modelo base puede manejar varios idiomas, no hay evidencia en la información.
- Restricción de licencia: MIT permite uso comercial, pero conviene revisar también la licencia del modelo base en `zai-org/GLM-5.3-Flash` (se declara MIT en la model card).
- Caveat importante de producción: el GGUF `UD-Q2_K_XL` a 2 bits puede degradar capacidades no medidas en la evaluación de 72/92 tareas (por ejemplo, código o matemáticas finas); para despliegues serios se recomienda fusionar el adaptador en BF16/FP8 o en un GGUF Q4_K_M/Q8_0 y verificar la precisión en tareas propias.
- El adaptador attn-shared (992 tensores) excluye los expertos enrutados; su rendimiento puede diferir del full (1.244 tensores), por lo que conviene usarlo solo cuando no se pueda aplicar el adaptador full.
- La model card no detalla el dataset RL ni la metodología de evaluación; los números proceden de los propios autores y no de una evaluación independiente.
- Repositorio sin descargas ni likes (0 al momento de la ficha); la madurez del modelo es reciente.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/MalxTech/YardCat-1-Flash-LoRA
- GGUF horneado (102 GiB, 4 shards): https://huggingface.co/MalxTech/YardCat-1-Flash-GGUF
- Repositorio GitHub (código RL, mergeador GGUF streaming, harness de evaluación): https://github.com/YoMosa2009/yardcat-1
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Perfil del autor: https://huggingface.co/MalxTech
