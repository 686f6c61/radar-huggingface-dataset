# edededdy/DeepKedi-376M-A149M-R1-Instruct

## Resumen

DeepKedi-376M-A149M-R1-Instruct es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por el usuario edededdy, entrenado desde cero con una arquitectura inspirada en DeepSeek-V3 que combina Multi-Head Latent Attention (MLA) con DeepSeekMoE. Cuenta con 375,68 millones de parametros totales y 149,19 millones de parametros activos (124,02 millones activos excluyendo embeddings), distribuidos en 2 capas densas SwiGLU iniciales y 16 capas MoE.

El modelo es la version final de una serie de tres fases de RLVR iterativo con Online Rejection-Sampled Fine-Tuning (RFT) sobre el modelo base edededdy/DeepKedi-376M-A149M-Base. Su principal propuesta es lograr un ajuste instructivo y de razonamiento sin "impuesto de alineacion": segun la documentacion del autor, iguala o supera al modelo base en benchmarks de conocimiento general mientras casi triplica la precision en tareas verificables (de 20,4% a 57,1% en una suite de 10 dominios).

Es relevante porque demuestra que es posible entrenar un modelo con capacidades de razonamiento, tool calling y codigo con un presupuesto de computo muy reducido (una RTX 4090, 12,29 USD de computo RL) y publicarlo con licencia Apache 2.0, lo que lo convierte en una referencia practica para investigacion educativa sobre SLM, MoE y tecnicas de RL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con Multi-Head Latent Attention (MLA) y DeepSeekMoE; 2 capas densas SwiGLU + 16 capas MoE |
| Parametros totales | 375.681.312 (375,68 M) |
| Parametros activos | 149,19 M (124,02 M activos sin embeddings) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q5_0, Q4_0 (GGUF en repo separado); bf16 en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal, requiere trust_remote_code=True); GGUF (repo edededdy/DeepKedi-376M-A149M-R1-Instruct-GGUF) |

## Arquitectura y entrenamiento

El modelo sigue un diseno DeepSeek-V3-style implementado desde cero: Multi-Head Latent Attention (MLA) para comprimir el coste del KV cache y DeepSeekMoE como mecanismo de mezcla de expertos. La red tiene 2 capas densas SwiGLU de preludio seguidas de 16 capas MoE. El autor reporta un estado de salud de expertos de 0/160 expertos muertos, con un ratio mediano de 1,278x y un peor caso de capa de 1,554x (mas ajustado que el modelo base, 1,74x, y que la version v1, 1,87x).

El entrenamiento se realizo en tres fases iterativas de RLVR (Reinforcement Learning with Verifiable Rewards) con Online RFT, usando Dr. GRPO, DAPO Clip-Higher y un 5% de anclaje NLL de replay de preentrenamiento/SFT. Se generaron 216.576 rollouts verificados deterministicamente en 10 dominios "zero-loophole". El computo RL se ejecuto en una RTX 4090 (12,29 USD) y una AMD Radeon 890M local. Los datasets de entrenamiento y evaluacion incluyen smoltalk, tulu-3-sft-mixture, OpenCodeInstruct, GSM8K, MBPP, AI2 ARC, OpenBookQA, CommonsenseQA, SciQ, hermes-function-calling-v1, fineweb-edu y codeparrot-clean. El autor reporta una diferencia maxima absoluta de logits de 0,0 en fp32 entre la implementacion safetensors y la nativa `deepkedi`.

## Capacidades

- Generacion de texto conversacional con soporte de plantilla de chat (`apply_chat_template`).
- Razonamiento de multiples pasos mediante modo instructivo entrenado con RLVR.
- Generacion de codigo, incluida la resolucion de problemas tipo HumanEval/MBPP.
- Tool calling / function calling, entrenado con hermes-function-calling-v1.
- Capacidad de calculadora integrada como herramienta para operaciones aritmeticas exactas.
- Comprension de conocimiento general y ciencia (ARC, SciQ, MMLU-Cloze).
- Soporte de agentes con razonamiento multi-paso.
- Multilingue limitado exclusivamente al ingles.

## Casos de uso

- Evaluacion educativa de arquitecturas MoE: sirve como banco de pruebas reproducible en una unica GPU para comparar MLA y DeepSeekMoE frente a transformadores densos equivalentes.
- Generacion de codigo en pipelines de CI/CD: con tool calling y un contexto de salida configurable puede asistir en tareas de refactorizacion o generacion de funciones auxiliares donde el coste computacional es critico.
- Asistentes de chat de bajo consumo en navegador: la build GGUF Q4_0 y la demo WebAssembly permiten ejecutar inferencia local en el cliente sin servidor.
- Investigacion sobre RLVR: el modelo incluye checkpoints y metricas de tres fases (RLVR, RFT, final) utiles para reproducir experimentos de GRPO y DAPO.
- Prototipado de agentes con function calling: su entrenamiento en hermes-function-calling-v1 permite integrarlo en frameworks de agentes ligeros para pruebas locales.
- Educacion y demostracion de tecnicas de alineacion sin impuesto: util para mostrar en cursos como el RLVR con verificacion deterministica puede mejorar tareas sin degradar benchmarks generales.
- Inferencia en dispositivos de recursos limitados: 149M activos y cuantizacion Q4_0 lo hacen viable en CPUs y GPU integradas para tareas de generacion de texto simples.

## Benchmarks y rendimiento

| Benchmark | Base (25B) | Instruct v1 (2.4K) | R1-Instruct (final) | Delta vs Base |
|---|---:|---:|---:|---:|
| Open SLM Intelligence Index (3-comp) | 24,78 | 24,87 | 25,39 | +0,61 |
| OpenAI HumanEval Pass@1 greedy | 18,90% | 17,07% | 18,90% (31/164) | 0,00 |
| HellaSwag acc_norm | 39,69% | no disponible | 40,25% | +0,56 |
| PIQA acc_norm | 66,05% | no disponible | 66,38% | +0,33 |
| ARC-Easy acc_norm / raw | no disponible | no disponible | 55,68% / 60,44% | por encima del base en ambos |
| ARC-Challenge acc_norm | 28,33% | no disponible | 28,92% | +0,59 |
| SciQ acc_norm / raw | no disponible | no disponible | 80,10% / 84,20% | no disponible |
| MMLU-Cloze (57 subj, 14.042 Q) | 30,05% | no disponible | 30,10% | +0,05 |
| 10-Domain RLVR Held-Out Suite (100 prompts) | no disponible | 20,4% (SFT) | 57,1% (mean reward 0,622) | x2,80 vs SFT |

Notas: el autor reporta 9/9 (100%) en pruebas Python en vivo y una salud de expertos MoE de 0/160 expertos muertos. Los datos de "Phase 2.5 RFT" y de la columna RLVR R1 no estan completos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,75 GB en bf16/fp16 (375,68 M parametros x 2 bytes), alrededor de 0,4 GB en int8 y 0,2 GB en int4. La ventana de contexto no se especifica, por lo que la memoria extra por KV cache no se puede calcular.
- GPU recomendadas: cualquier GPU consumer reciente; RTX 4090 fue la GPU usada por el autor para el entrenamiento RL. Tambien funciona en CPU y en AMD Radeon 890M.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, e incluso en integradas.
- Opciones de despliegue: transformers con `trust_remote_code=True`; llama.cpp, LM Studio, Ollama y WebAssembly mediante las builds GGUF (F32, F16, Q8_0, Q5_0, Q4_0).
- Latencia y throughput: no disponibles. El repo tiene un tamano de 1,5 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepKedi-376M-A149M-R1-Instruct | 376 M total / 149 M activos | no disponible | HumanEval 18,90%, Open SLM Index 25,39 | Apache 2.0 | Hugging Face + GGUF + demo WASM |
| DeepKedi-376M-A149M-Base | 376 M total / 149 M activos | no disponible | MMLU-Cloze 30,05%, HumanEval 18,90% | Apache 2.0 | Hugging Face |
| Llama-2-13B (referencia del autor) | 13 B | 4.096 tokens (estandar de la familia) | HumanEval 18,3% | Llama 2 | Hugging Face |
| SmolLM2-360M (alternativa de tamano similar) | 362 M | 2.048 tokens (segun documentacion publica) | no comparable en la informacion proporcionada | Apache 2.0 | Hugging Face |

Nota: los datos de Llama-2-13B y SmolLM2-360M se incluyen solo como referencia de categoria; la informacion proporcionada no contiene comparativas directas con estos modelos mas alla de la mencion del autor a Llama-2-13B en HumanEval.

## Limitaciones y advertencias

- Con 149M parametros activos, el modelo es un SLM educativo/de investigacion y puede alucinar trivia oscura o datos poco frecuentes.
- La aritmetica exacta debe delegarse a la herramienta de calculadora integrada; no es fiable para calculos complejos sin ella.
- Soporte exclusivamente en ingles; no hay capacidades multilingues.
- La longitud de contexto no esta documentada, lo que limita su uso en tareas de contexto largo.
- Requiere `trust_remote_code=True` en transformers, lo que implica ejecutar codigo personalizado del autor.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y este checkpoint son creaciones de un autor individual sin afiliacion a DeepSeek; la calidad y el soporte no estan garantizados por un equipo empresarial.
- Los benchmarks reportados provienen del propio autor y no han sido verificados de forma independiente en la informacion disponible.
- No hay datos publicados de latencia ni throughput, por lo que no se recomienda su uso en produccion de alta concurrencia sin medir previamente.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/edededdy/DeepKedi-376M-A149M-R1-Instruct
- Hugging Face (GGUF): https://huggingface.co/edededdy/DeepKedi-376M-A149M-R1-Instruct-GGUF
- Modelo base: https://huggingface.co/edededdy/DeepKedi-376M-A149M-Base
- Version anterior GRPO: https://huggingface.co/edededdy/DeepKedi-376M-A149M-Instruct
- Demo en navegador (Space): https://huggingface.co/spaces/edededdy/DeepKedi-cyber-deck
- Repositorio GitHub: https://github.com/EdmundMartin/DeepKedi
