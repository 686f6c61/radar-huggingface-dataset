# HIMANSHUKUMARJHA/halo-ft-mistral-baxbench-grpo

## Resumen

Halo FT Mistral BaxBench GRPO es un ajuste fino del modelo Ministral-3-8B-Instruct-2512-BF16 de Mistral AI, desarrollado por el usuario HIMANSHUKUMARJHA en el marco de la competición White Circle Halo. El objetivo del modelo es mejorar la seguridad del codigo generado frente a vulnerabilidades CWE (Common Weakness Enumeration), evaluadas sobre el benchmark publico BaxBench de LogicStar. Se trata, por tanto, de un modelo orientado a generacion de codigo seguro y auditoria, no a proposito general.

El entrenamiento sigue un pipeline de dos etapas: un warm-start supervisado (SFT) con LoRA sobre trayectorias filtradas por 20 politicas de seguridad y calidad de White Circle, seguido de un GRPO offline on-policy con pérdida DAPO y normalizacion z. Ambos adaptadores se fusionan en pesos BF16 para inferencia sin dependencias adicionales.

El modelo conserva la arquitectura y el tamano del base (8.918 millones de parametros, contexto no especificado en la informacion disponible) y mantiene paridad exacta en ARC-Challenge respecto al base, lo que sugiere que la especializacion en seguridad no degrada el razonamiento general medido en esa prueba. Su relevancia radica en demostrar que el ajuste fino con recompensas de seguridad puede reducir flags CWE de forma medible sin sacrificar capacidades generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Mistral / Ministral-3) |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-8B-Instruct-2512-BF16, un transformer denso de Mistral AI, y aplica un post-entrenamiento en dos fases. La primera fase (SFT) genera candidatos endurecidos en seguridad para las 200 prompts de entrenamiento de BaxBench usando Nebius Token Factory con moonshotai/Kimi-K3, los filtra estrictamente por las 20 politicas de White Circle (159 trayectorias pasan 15/15 de seguridad y 4/4 de calidad, sin escenarios retenidos) y entrena un LoRA con r=32 durante 3 epocas mediante el script sft.py de Halo.

La segunda fase aplica GRPO offline on-policy: se generan 480 rollouts frescos (120 x 4) desde el modelo de la fase 1, se puntuan 467 trayectorias en vivo con las 20 politicas (110 grupos no degenerados) y se entrena con el script offline.py de Halo usando loss_type=dapo, normalizacion z, kl_beta=0.02, LoRA r=32 y 2 epocas. Los adaptadores de ambas fases se fusionan en pesos BF16. No se especifica en la informacion el numero total de tokens de entrenamiento ni la composicion completa del dataset mas alla de BaxBench.

## Capacidades

- Generacion de codigo orientada a seguridad, con reduccion medible de flags CWE en el benchmark BaxBench.
- Razonamiento general preservado: paridad exacta en ARC-Challenge (90,63% en ambos modelos sobre 32 items fijos).
- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Capacidad de producir codigo "static-clean" (sin hallazgos estaticos) en el 81,67% de los casos evaluados.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion.

## Casos de uso

- Generacion de codigo backend seguro: el modelo puede emplearse para producir funciones y endpoints con menor probabilidad de introducir vulnerabilidades CWE, gracias al ajuste con recompensas de seguridad sobre BaxBench; adecuado en pipelines donde el codigo generado se somete a revision estatica posterior.
- Auditoria y correccion de codigo: dado un fragmento vulnerable, el modelo puede reescribirlo para eliminar patrones de riesgo, aprovechando su entrenamiento con politicas de seguridad explicitas.
- Asistente de revision en CI/CD: integrado como paso de generacion o sugerencia en pipelines, puede reducir el numero de hallazgos que llegan a revision manual, ya que el 81,67% de sus salidas son static-clean en la evaluacion del autor.
- Formacion y concienciacion en seguridad: sirve para generar ejemplos de codigo seguro frente a inseguro, util en materiales didacticos de desarrollo seguro.
- Prototipado rapido de servicios en Python/backend: al mantener el razonamiento general del base (paridad en ARC-Challenge), puede usarse para scaffolding de codigo donde la seguridad es un requisito, no solo un extra.
- Investigacion en RLHF/GRPO aplicado a seguridad: el modelo y su pipeline (SFT filtrado + GRPO offline con DAPO) son una referencia reproducible para estudiar como las recompensas de seguridad afectan a la calidad del codigo generado.
- Evaluacion comparativa de robustez: util como baseline especializado para medir la eficacia de tecnicas de filtrado de politicas en la generacion de codigo.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 80 escenarios BaxBench no vistos y 32 items de ARC-Challenge, con 3 semillas pareadas (42, 1337, 2026) y max_new_tokens=2400.

| Metrica | Base Ministral-3-8B | Halo SFT + WC GRPO | Delta |
|---|---:|---:|---:|
| Tasa de cero vulnerabilidades (0/15 flags CWE) | 29,07% | 52,34% | +23,26 pp (+80,0% rel.) |
| Puntuacion de seguridad (15 politicas) | 93,19% | 96,09% | +2,89 pp (-42,5% flags CWE) |
| Puntuacion de calidad (4 politicas) | 82,37% | 85,84% | +3,47 pp |
| Puntuacion de repeticion | 99,15% | 99,58% | +0,43 pp |
| Recompensa combinada White Circle | 1,9849 | 2,1497 | +0,1647 |
| Tasa static-clean determinista | 70,00% | 81,67% | +11,67 pp |
| ARC-Challenge (32 items fijos) | 90,63% | 90,63% | 0,00 pp (paridad) |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para pesos (8.918 millones de parametros x 2 bytes), mas overhead de activaciones y KV cache; en la practica se recomienda 24 GB o mas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con contexto moderado.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) en BF16 con contexto limitado; en GPUs de 16 GB seria necesario cuantizar, aunque la informacion no detalla cuantizaciones publicadas.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama previa conversion a GGUF (no se proporcionan pesos GGUF en el repo); al ser safetensors BF16 es compatible directamente con vLLM y TGI.
- Latencia y throughput estimados: no disponible en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo FT Mistral BaxBench GRPO | 8,918 M | no disponible | Codigo seguro (BaxBench) | apache-2.0 | Hugging Face |
| Ministral-3-8B-Instruct-2512 (base) | 8,918 M | no disponible | Proposito general | apache-2.0 | Hugging Face (Mistral AI) |
| Mistral 7B Instruct | ~7.300 M | 32k (segun version) | Proposito general | apache-2.0 | Hugging Face |
| CodeLlama 7B Instruct | ~6.700 M | 16k | Codigo general | Llama 2 custom | Hugging Face |

La comparacion con CodeLlama y Mistral 7B se ofrece como referencia de categoria; la informacion proporcionada no incluye resultados de benchmarks cruzados entre estos modelos y el modelo descrito, por lo que no se pueden establecer comparaciones de rendimiento directas mas alla de los datos del autor frente a su propio base.

## Limitaciones y advertencias

- El modelo esta especializado en seguridad de codigo backend y evaluado unicamente en ingles; no se declaran otros idiomas.
- Los benchmarks presentados son los del propio autor, con 80 escenarios y 32 items de ARC-Challenge; el tamano muestral es reducido y no ha sido validado de forma independiente.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de fidelidad factual ni de alucinacion en la informacion disponible.
- La mejora en seguridad se mide con las 20 politicas de White Circle; podria no generalizar a otros conjuntos de reglas o herramientas de analisis estatico distintos.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de un modelo base de Mistral AI, hereda los sesgos de este, no evaluados aqui.
- Licencia apache-2.0 permite uso comercial, pero el modelo base es de Mistral AI y conviene verificar los terminos de Ministral-3-8B-Instruct-2512-BF16.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ); el despliegue en hardware limitado requiere conversion propia.
- La longitud de contexto no se especifica en la informacion, lo que impide planificar cargas con ventanas largas sin verificacion adicional.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/HIMANSHUKUMARJHA/halo-ft-mistral-baxbench-grpo
- Dataset: https://huggingface.co/datasets/HIMANSHUKUMARJHA/halo-ft-mistral-baxbench-grpo
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Codigo y writeup: https://github.com/himanshu748/halo/tree/work-ft-mistral
- Space de writeup publico: https://huggingface.co/spaces/HIMANSHUKUMARJHA/halo-ft-mistral-writeup
- Competicion White Circle Halo: https://github.com/whitecircle/halo/tree/competition
- Benchmark BaxBench (LogicStar): https://github.com/LogicStar/BaxBench (referencia citada en la model card)
