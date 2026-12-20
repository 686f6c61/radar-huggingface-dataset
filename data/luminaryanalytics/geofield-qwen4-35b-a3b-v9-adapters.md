# LuminaryAnalytics/GeoField-Qwen4-35B-A3B-v9-Adapters

## Resumen

GeoField-Qwen4-35B-A3B-v9-Adapters es un conjunto de adaptadores LoRA publicados por LuminaryAnalytics sobre el modelo base Qwen/Qwen4-35B-A3B. Se trata de un artefacto de ajuste fino orientado a razonamiento y generacion de codigo, entrenado mediante RLVR (Reinforcement Learning with Verifiable Rewards) con GRPO, segun indican las etiquetas de la model card. El repositorio no contiene pesos completos, sino los tensores de adaptacion (320 tensores, 16.711.680 parametros, 33,5 MB en FP32 master con r=32 y alpha=64) mas un pequeno modulo auxiliar de 42 KB denominado GeoField Continual Memory Intent Gate (`qwen4_intent_gate.pt`).

Los adaptadores atacan las 10 capas de atencion completa (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y las 40 capas `mlp.shared_expert` (`gate_proj`, `up_proj`, `down_proj`) del modelo base, lo que sugiere que Qwen4-35B-A3B es una arquitectura Mixture-of-Experts con expertos compartidos y una mezcla de capas de atencion lineal y completa. La relevancia practica del artefacto reside en las mejoras reportadas tras el merge en bf16: LiveCodeBench-v6 pasa de 62,50% a 68,75% (con Hard de 0/12 a 3/12), GSM8K de 90,00% a 98,00%, HardAlgo de 50,00% a 58,33% y HumanEval de 93,29% a 93,90%, manteniendo una perplejidad WT2-4K de 6,4015 sin deriva apreciable.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 19 de diciembre de 2026, por lo que se trata de un artefacto muy reciente y sin validacion externa publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Qwen/Qwen4-35B-A3B (transformer MoE con capas de atencion completa y expertos compartidos, segun las capas objetivo) |
| Parametros totales | 16.711.680 parametros en los adaptadores LoRA (33,5 MB en FP32); el modelo base Qwen4-35B-A3B no se detalla en la informacion disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en este repositorio; el autor publica GGUFs en un repositorio separado (GeoField-Qwen4-35B-A3B-v9-GGUF) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch checkpoint (`qwen4_v9_rlvr_lora.pt`), Safetensors (`qwen4_v9_rlvr_lora.safetensors`) y modulo auxiliar `qwen4_intent_gate.pt`; GGUFs en repositorio aparte |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 y alpha 64 en precision FP32 master, con 320 tensores que cubren las 10 capas de atencion completa (proyecciones q, k, v y o) y las 40 capas `mlp.shared_expert` (gate, up y down) del modelo base. El hecho de que se apunten especificamente a `shared_expert` indica que el modelo base emplea una arquitectura MoE con expertos compartidos, aunque no se detalla la configuracion completa del base en la informacion disponible.

El entrenamiento se realizo con RLVR (Reinforcement Learning with Verifiable Rewards) y GRPO, segun las etiquetas del repositorio. Se incluye ademas un modulo de 42 KB llamado GeoField Continual Memory Intent Gate, cuya funcion concreta no se describe en la model card. El autor reporta verificacion post-merge en bf16 frente al Qwen4-35B-A3B original, con una perplejidad WT2-4K de 6,4015 que se describe como "zero drift". No se informa del numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas adicionales de DPO o RLHF.

## Capacidades

- Generacion de codigo y resolucion de problemas de programacion, con mejoras reportadas en LiveCodeBench-v6, HumanEval y HardAlgo.
- Razonamiento matematico, con mejora reportada en GSM8K (de 90,00% a 98,00%).
- Uso de herramientas nativo, con un resultado de 100,00% (32/32) en NativeAgentTools.
- Razonamiento de multiples pasos y agentes, implícito en el entrenamiento con RLVR y en la evaluacion NativeAgentTools.
- Memoria continua mediante el modulo GeoField Continual Memory Intent Gate incluido en el repositorio.
- Capacidades multilingues: no disponible.
- Vision, audio o modo thinking: no disponible.

## Casos de uso

- Asistente de programacion en produccion: el adaptador mejora HumanEval (93,90%) y LiveCodeBench-v6 (68,75%), por lo que puede integrarse sobre el modelo base para tareas de autocompletado y generacion de funciones en pipelines de CI/CD.
- Resolucion de problemas matematicos en tutoria o evaluacion automatica: el salto en GSM8K hasta 98,00% lo hace adecuado para generar soluciones paso a paso verificables.
- Agentes con uso de herramientas: el 100,00% en NativeAgentTools sugiere que el modelo puede invocar funciones y encadenar llamadas en flujos de automatizacion.
- Razonamiento algoritmico de dificultad alta: la mejora en HardAlgo (58,33%) y en LiveCodeBench Hard (25,0%) lo orienta a tareas de competicion o generacion de algoritmos no triviales.
- Sistemas de memoria conversacional: el modulo Intent Gate de 42 KB permite mantener intencion y contexto entre turnos en asistentes de atencion al cliente.
- Fine-tuning incremental sobre Qwen4-35B-A3B: al ser adaptadores LoRA con licencia Apache 2.0, pueden combinarse o servir de punto de partida para nuevos ajustes sin redistribuir los pesos completos.
- Evaluacion comparativa de tecnicas RLVR: el repositorio incluye un informe JSON completo de evaluacion post-merge, util como referencia reproducible para investigacion en RL con recompensas verificables.

## Benchmarks y rendimiento

Resultados reportados por el autor tras el merge en bf16, comparados con el Qwen4-35B-A3B original:

| Benchmark | Base Qwen4-35B-A3B | GeoField v9 | Diferencia |
|---|---|---|---|
| LiveCodeBench-v6 (80) | 62,50% | 68,75% (55/80) | +6,25 pp |
| LiveCodeBench-v6 Hard (12) | 0/12 (0,0%) | 3/12 (25,0%) | +25,0 pp |
| GSM8K (100) | 90,00% | 98,00% (98/100) | +8,00 pp |
| NativeAgentTools (32) | no disponible | 100,00% (32/32) | no disponible |
| HumanEval (164) | 93,29% | 93,90% (154/164) | +0,61 pp |
| HardAlgo (24) | 50,00% | 58,33% (14/24) | +8,33 pp |
| WT2-4K PPL | no disponible | 6,4015 (zero drift) | no disponible |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base Qwen4-35B-A3B y de la cuantizacion empleada.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: no disponible; debe evaluarse segun el modelo base y la cuantizacion (el autor publica GGUFs, lo que sugiere despliegue en llama.cpp/Ollama).
- Opciones de despliegue: el repositorio incluye adaptadores en PyTorch y Safetensors para cargar sobre el base; el autor referencia GGUFs listos para usar en https://huggingface.co/LuminaryAnalytics/GeoField-Qwen4-35B-A3B-v9-GGUF. No se detallan integraciones con vLLM, TGI o llama.cpp.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GeoField-Qwen4-35B-A3B-v9-Adapters | 16,7 M (LoRA) sobre base 35B-A3B | no disponible | LiveCodeBench-v6 68,75%, GSM8K 98,00% | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | LiveCodeBench-v6 62,50%, GSM8K 90,00% | no disponible | Hugging Face |
| Otros adaptadores LoRA RLVR sobre Qwen | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen alternativas comparables publicadas en la informacion disponible.

## Limitaciones y advertencias

- El repositorio contiene solo adaptadores LoRA y el modulo Intent Gate; es obligatorio descargar y cargar el modelo base Qwen/Qwen4-35B-A3B para su uso.
- Los benchmarks reportados son del propio autor, con conjuntos de evaluacion pequenos (80, 100, 32, 164 y 24 ejemplos) y sin validacion independiente; los porcentajes tienen alta varianza.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 19 de diciembre de 2026; no hay evidencia externa de uso en produccion.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento fuera del dominio de codigo y matematicas.
- El modulo GeoField Continual Memory Intent Gate no tiene documentacion sobre su funcionamiento, requisitos de integracion ni riesgos.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen4-35B-A3B, no disponible en la informacion proporcionada.
- Riesgo de alucinacion no cuantificado; se recomienda evaluacion propia antes de desplegar en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LuminaryAnalytics/GeoField-Qwen4-35B-A3B-v9-Adapters
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUFs del autor: https://huggingface.co/LuminaryAnalytics/GeoField-Qwen4-35B-A3B-v9-GGUF
- Repositorio GitHub: https://github.com/LA-Rich/GeoField
