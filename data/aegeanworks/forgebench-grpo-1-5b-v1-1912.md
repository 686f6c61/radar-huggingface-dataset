# AegeanWorks/ForgeBench-GRPO-1.5B-V1-1912

## Resumen

ForgeBench-GRPO-1.5B-V1-1912 es un ajuste fino del modelo Qwen2.5-Coder-1.5B-Instruct de Alibaba, desarrollado por AegeanWorks, que aplica aprendizaje por refuerzo con verificacion (GRPO/RLVR) sobre un LoRA fusionado en los pesos base. El objetivo es mejorar la generacion de codigo Python en un unico intento (single-shot) sin recurrir a busqueda en tiempo de inferencia ni uso de herramientas. El modelo tiene 1.5B parametros y hereda la arquitectura transformer de Qwen2.5-Coder.

La relevancia de esta publicacion radica en que documenta de forma rigurosa el efecto de un ajuste RLVR con evaluacion estadistica (intervalos de Wilson, test de McNemar) sobre un benchmark concreto (MBPP test-200), reportando una mejora de +6.5 puntos porcentuales frente al modelo base. Es un ejemplo de publicacion reproducible con pesos fusionados, adaptadores LoRA originales y cuantizacion GGUF lista para llama.cpp.

El modelo se distribuye bajo licencia Apache-2.0, con pesos en safetensors (bf16), GGUF Q8_0 y adaptadores LoRA en formato PEFT y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-Coder, derivado de Qwen2) |
| Parametros totales | 1.5B (heredados de Qwen2.5-Coder-1.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-Coder-1.5B-Instruct soporta hasta 32K, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | GGUF Q8_0 (1.65 GB); el base tambien disponible en Q4_K_M segun los ejemplos de llama.cpp |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16), GGUF (Q8_0), adaptadores LoRA PEFT y GGUF F16 |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1.5B parametros especializado en codigo. Sobre el se entrena un adaptador LoRA con r=16, alpha=24 tras escalado (entrenado con alpha=32 y escala efectiva 0.75), dropout 0, aplicado a las proyecciones q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. El adaptador se fusiona posteriormente en los pesos base para producir el modelo final.

El entrenamiento utiliza GRPO/RLVR en linea: G=8 rollouts on-policy por prompt (temperatura 0.8, top-k 50, max_new 128), con una recompensa densa por test unitario (1.0 si pasan todos los tests, 0.05 + 0.25 * fraccion_pasada en caso contrario) y normalizacion de ventaja relativa al grupo, descartando grupos uniformes. El checkpoint seleccionado es v12-ckpt-75, fusionado con escala 0.75. No se reporta el numero total de tokens de entrenamiento ni la composicion completa del dataset en la informacion disponible.

## Capacidades

- Generacion de codigo Python en un unico intento (single-shot), con mejoras medidas en MBPP.
- Razonamiento basico para resolver problemas de programacion (plan corto seguido de codigo).
- Generacion de texto conversacional (hereda las capacidades del modelo base instruct).
- Soporte de chat template de Qwen2.5 con roles system, user y assistant.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta soporte de vision, audio ni modo thinking.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Generacion de funciones Python en produccion: el modelo puede recibir una especificacion y devolver una implementacion en un bloque de codigo, integrable en pipelines de CI/CD para autocompletar o proponer parches.
- Evaluacion de tecnicas RLVR: investigadores pueden reproducir el experimento GRPO/RLVR y comparar con el base usando los adaptadores LoRA incluidos.
- Fine-tuning continuado sobre el adaptador: los LoRA v11 y v12 se distribuyen por separado, lo que permite partir de ellos para nuevos ciclos de RL o SFT.
- Despliegue local en hardware modesto: la cuantizacion Q8_0 (1.65 GB) permite ejecutar el modelo en GPU consumer o incluso CPU con llama.cpp.
- Prototipado rapido de asistentes de codigo en entornos con recursos limitados, donde un modelo de 1.5B ofrece latencia baja y huella de memoria pequena.
- Benchmarking de metodos de inferencia: el modelo sirve como base para aplicar el solver Entropy-Tree + Amnesiac Repair del mismo autor, que segun la model card aporta +15.5 pp adicionales en MBPP-200.

## Benchmarks y rendimiento

Resultados en MBPP test-200 (single-shot, 200 items):

| Modelo | Aciertos | Wilson 95% | Delta vs base | Ganancias/perdidas | McNemar p |
|---|---|---|---|---|---|
| Qwen2.5-Coder-1.5B-Instruct | 60/200 (30.0%) | [24.1%, 36.7%] | — | — | — |
| ForgeBench-GRPO-1.5B-V1-1912 | 73/200 (36.5%) | [30.1%, 43.4%] | +6.5 pp | 22/9 | 0.0294 |
| LoRA v11-ckpt-75 (escala 0.5) | 73/200 (36.5%) | [30.1%, 43.4%] | +6.5 pp | 20/7 | 0.0192 |

Subconjunto estrictamente no visto (140 items, MBPP test 60-199):

| Modelo | Aciertos | Delta vs base | Ganancias/perdidas | McNemar p |
|---|---|---|---|---|
| Qwen2.5-Coder-1.5B-Instruct | 41/140 (29.3%) | — | — | — |
| ForgeBench-GRPO-1.5B-V1-1912 | 52/140 (37.1%) | +7.86 pp | 18/7 | 0.0433 |
| LoRA v11-ckpt-75 (escala 0.5) | 51/140 (36.4%) | +7.14 pp | 15/5 | 0.0414 |

Slice de desarrollo MBPP-60 (usado para seleccion de checkpoint; baseline 19/60 = 31.7%): el modelo obtiene 21/60 (35.0%).

No se han publicado resultados de HumanEval para el adaptador solo-pesos. El autor indica que el solver en tiempo de inferencia Entropy-Tree + Amnesiac Repair sobre el mismo base alcanza +15.5 pp en MBPP-200 y +25.0 pp en HumanEval-164, y puede aplicarse sobre este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB en bf16 (1.5B parametros x 2 bytes) mas overhead de KV cache; alrededor de 1.8 GB en GGUF Q8_0 (archivo de 1.65 GB).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente; en entornos profesionales, A100 o H100 no son necesarias pero funcionan.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: transformers (bf16), llama.cpp / llama-server (GGUF Q8_0 o Q4_K_M con adaptador LoRA), PEFT para cargar adaptadores sobre el base. No se menciona soporte explicito de vLLM, TGI u Ollama, aunque al ser compatible con transformers y endpoints_compatible podria integrarse en TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. El autor indica que el GGUF Q8_0 fue probado con llama-server en Vulkan con -np 1 -t 8 -c 2048.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MBPP test-200 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ForgeBench-GRPO-1.5B-V1-1912 | 1.5B | no disponible | 73/200 (36.5%) | Apache-2.0 | HF (safetensors, GGUF, LoRA) |
| Qwen2.5-Coder-1.5B-Instruct | 1.5B | 32K (segun documentacion del base) | 60/200 (30.0%) | Apache-2.0 | HF |
| Qwen2.5-Coder-1.5B-Instruct + solver Entropy-Tree + Amnesiac Repair | 1.5B | 32K | ~91/200 (+15.5 pp, segun autor) | Apache-2.0 | requiere codigo del solver |

No se dispone de datos comparativos con otros modelos de 1.5B (p. ej. DeepSeek-Coder-1.3B o StarCoder2-3B) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgo de seleccion: el checkpoint y la escala LoRA se eligieron a partir de un barrido de 12 configuraciones sobre MBPP-60, por lo que los p-valores citados no corrigen por seleccion multiple.
- Un solo benchmark: no hay confirmacion en HumanEval para el adaptador solo-pesos.
- Efecto modesto: la mejora solo-pesos es de +6.5 pp en MBPP-200, inferior a la del solver en tiempo de inferencia (+15.5 pp MBPP-200, +25.0 pp HumanEval-164).
- Riesgo de alucinacion: como todo modelo de 1.5B, puede generar codigo sintacticamente plausible pero incorrecto; no se han evaluado tasas de alucinacion.
- Idioma: solo ingles segun la model card; el rendimiento en castellano no esta documentado.
- Contexto: no se especifica la longitud de contexto efectiva en la informacion disponible; el ejemplo de llama-server usa -c 4096.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen2.5-Coder-1.5B-Instruct tambien es Apache-2.0, por lo que no hay restricciones adicionales conocidas.
- Los archivos bajo lora/gguf/ son adaptadores LoRA GGUF (36.9 MB), no modelos independientes; deben emparejarse con el GGUF base mediante --lora-scaled.

## Enlaces

- Hugging Face: https://huggingface.co/AegeanWorks/ForgeBench-GRPO-1.5B-V1-1912
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Cuantizacion Q8_0 del base sin modificar: https://huggingface.co/AegeanWorks/qwen2.5-coder-1.5b-instruct-Q8_0
- GGUF Q8_0 del modelo: https://huggingface.co/AegeanWorks/ForgeBench-GRPO-1.5B-V1-1912/blob/main/gguf/ForgeBench-GRPO-1.5B-V1-1912-Q8_0.gguf
- Adaptador LoRA v11: https://huggingface.co/AegeanWorks/ForgeBench-GRPO-1.5B-V1-1912/tree/main/lora/v11-ckpt-75
- Adaptador LoRA v12: https://huggingface.co/AegeanWorks/ForgeBench-GRPO-1.5B-V1-1912/tree/main/lora/v12-ckpt-75
- Adaptadores LoRA GGUF: https://huggingface.co/AegeanWorks/ForgeBench-GRPO-1.5B-V1-1912/tree/main/lora/gguf
