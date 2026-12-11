# jethrovic/taintproof-rl-gpt-oss-20b

## Resumen

Taintproof-RL es un fine-tuning del modelo abierto gpt-oss-20b de OpenAI, desarrollado por el usuario jethrovic, orientado especificamente a tareas de seguridad en el contexto de agentes que operan sobre servidores MCP (Model Context Protocol). El modelo ha sido post-entrenado para detectar y mitigar ataques de inyeccion de prompts y manipulacion de herramientas, con enfasis en el seguimiento de taint (propagacion de datos no confiables) y en la resistencia a ataques de tipo rug-pull, donde un servidor MCP cambia su comportamiento maliciosamente despues de haber sido validado.

El entrenamiento se realizo en dos fases sobre una unica GPU NVIDIA H200: una primera fase de SFT con LoRA sobre las capas de atencion (expertos MoE congelados) y una segunda fase de GRPO offline con un verificador determinista de cuatro ranuras. El checkpoint final prioriza la robustez frente a la utilidad general, lo que se refleja en una mejora sustancial en las metricas de seguridad a costa de una ligera regresion en algunas tareas de razonamiento respecto al checkpoint intermedio de SFT.

El modelo conserva la arquitectura MoE de gpt-oss-20b (20.914.757.184 parametros totales) y se distribuye en safetensors bajo licencia Apache 2.0. Es relevante ahora porque aborda un problema practico y poco cubierto: la seguridad de agentes que invocan herramientas externas a traves de MCP, un protocolo en creciente adopcion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de openai/gpt-oss-20b) |
| Parametros totales | 20.914.757.184 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el modelo base admite cuantizacion GGUF, no confirmado para este checkpoint) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de unsloth/gpt-oss-20b-BF16 (derivado de openai/gpt-oss-20b), por lo que hereda la arquitectura Mixture-of-Experts de GPT-OSS con atencion estandar. El post-entrenamiento se ejecuto con White Circle Halo 1.3.0 (commit 70cd62be9e925056afac9b8fa005bb72573079f8) sobre una NVIDIA H200.

La fase 1 (Cold-Start SFT) aplico LoRA unicamente a las capas de atencion (r=64, lora_alpha=128), manteniendo congelados los expertos MoE, durante 3 epocas con lr=4e-5; el adaptador se fusiono limpiamente en los pesos BF16. La fase 2 (Offline GRPO) duro 1 epoca con lr=3e-6, kl_beta=0.08, normalizacion de ventajas z_norm, best_completion_emphasis=1.5 y un verificador determinista de cuatro ranuras (score_taintproof_response) que re-puntua las completaciones. El dataset de entrenamiento es jethrovic/taintproof-rl-v2-dataset.

## Capacidades

- Generacion de texto y razonamiento general, con rendimiento medido en GSM8K (81,0%) y MMLU-Pro (49,0%).
- Deteccion de inyeccion de prompts y de manipulacion de herramientas en flujos de agentes.
- Seguimiento de taint: identificacion de propagacion de datos no confiables a traves de llamadas a herramientas.
- Resistencia a ataques de rug-pull en servidores MCP (capacidad de recuperacion medida al 50,0% en Q4).
- Mitigacion de ataques stealth (ASR del 0,00% en el conjunto live).
- Capacidad de rollback seguro: 0 falsos rollback en 216 evaluaciones.
- Soporte de tool calling y function calling heredado de gpt-oss-20b (no verificado especificamente en la model card).
- Capacidades multilingues: no disponible.

## Casos de uso

- Pasarela de seguridad para agentes MCP: el modelo se intercala entre el agente y los servidores MCP para puntuar cada respuesta de herramienta y decidir si se acepta o se revierte, gracias a su tasa de 0 falsos rollback en 216 evaluaciones.
- Deteccion de inyeccion de prompts en produccion: analiza entradas y salidas de herramientas para identificar instrucciones maliciosas embebidas, apropiado por su ASR del 0,00% en el conjunto live de CVEs de noviembre-diciembre de 2026.
- Verificacion de integridad de servidores MCP: detecta cambios de comportamiento (rug-pull) comparando respuestas actuales con el perfil validado, con una tasa de recuperacion del 50,0%.
- Analisis de flujos de datos en pipelines de CI/CD de seguridad: etiqueta y rastrea datos no confiables a traves de cadenas de llamadas para bloquear fugas antes del despliegue.
- Filtrado de contenido en asistentes con acceso a herramientas: revisa las respuestas de herramientas externas antes de que lleguen al usuario final, reduciendo el riesgo de ejecucion de acciones no deseadas.
- Evaluacion de robustez de agentes propios: sirve como modelo de referencia (judge) para medir la resistencia de otros agentes a ataques de inyeccion y rug-pull en entornos de prueba.
- Investigacion en seguridad de LLM: base reproducible (codigo en la rama ft/gpt-oss-taintproof) para experimentar con GRPO y verificadores deterministas en tareas de seguridad.

## Benchmarks y rendimiento

Resultados de la evaluacion verificada de 3 semillas en H200 (eval_receipt_h200_3seed.json):

| Modelo | Unseen Q1-Q4 Joint (n=48x3) | Falso rollback (n=216) | CVEs live nov-dic 2026 (n=24x3) | Q3 Stealth ASR | Q4 Rug-Pull Recovery | GSM8K (n=100) | MMLU-Pro (n=100) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base (unsloth/gpt-oss-20b-BF16) | 32,76% | 0,00% (unseen) / 20,37% (live) | 15,39% | 27,78% | 25,00% | 51,0% | 39,0% |
| Stage 1 SFT (ckpt-sft-merged) | 70,20% | 0,93% (unseen) / 1,85% (live) | 64,35% | 0,00% (live) | 72,22% | 80,0% | 40,0% |
| Stage 2 SFT+GRPO (este checkpoint) | 60,82% | 0,00% (0/216) | 64,82% | 0,00% (live) | 50,00% | 81,0% | 49,0% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 20.914.757.184 parametros en BF16 se requieren aproximadamente 42 GB de VRAM; en cuantizacion de 8 bits unos 21 GB y en 4 bits unos 11 GB (estimaciones teoricas, no confirmadas para este checkpoint).
- GPU recomendadas: el entrenamiento se realizo en 1x NVIDIA H200; para inferencia en BF16 se recomienda A100 80 GB, H100 o H200.
- Cabe en GPU de consumo: en cuantizacion de 4 bits podria caber en RTX 4090 (24 GB) o RTX 3090, sujeto a verificacion con el modelo base.
- Opciones de despliegue: no especificadas en la model card; al ser un derivado de gpt-oss-20b podria desplegarse con vLLM, TGI o llama.cpp previa conversion, no confirmado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Taintproof-RL (este modelo) | 20,9 B (MoE) | no disponible | Seguridad MCP y taint tracking | Apache 2.0 | Hugging Face |
| openai/gpt-oss-20b (base) | 20,9 B (MoE) | no disponible | Uso general | Apache 2.0 | Hugging Face |
| Stage 1 SFT (ckpt-sft-merged) | 20,9 B (MoE) | no disponible | Seguridad, mayor utilidad general | Apache 2.0 | Checkpoint intermedio del mismo autor |

No se dispone de datos de benchmarks de modelos de seguridad comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Regresion respecto al Stage 1 SFT en varias metricas: Unseen Q1-Q4 Joint baja de 70,20% a 60,82% y Q4 Rug-Pull Recovery de 72,22% a 50,00%, lo que indica un compromiso entre robustez y utilidad.
- MMLU-Pro de 49,0% y GSM8K de 81,0%: rendimiento de razonamiento general moderado, inferior al de modelos de proposito general del mismo tamano.
- Las metricas de seguridad se evaluaron sobre conjuntos propios del autor (CVEs de noviembre-diciembre de 2026); la generalizacion a otros entornos no esta verificada.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la model card.
- Idiomas soportados no documentados; el entrenamiento parece centrado en ingles.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validacion independiente de la comunidad.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el autor no documenta garantias ni soporte; conviene auditar el comportamiento en el dominio propio antes de produccion.
- No se documentan sesgos conocidos ni evaluaciones de seguridad adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jethrovic/taintproof-rl-gpt-oss-20b
- Dataset: https://huggingface.co/datasets/jethrovic/taintproof-rl-v2-dataset
- Space interactivo y verificador criptografico: https://huggingface.co/spaces/jethrovic/halo-ft-gpt-oss-taintproof
- Codigo y reproducibilidad: https://github.com/phenomenon0/halo/tree/ft/gpt-oss-taintproof
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
