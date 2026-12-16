# hpcai-tech/ColossalAI-Cosmos3-Edge-Policy-DROID-Ascend

## Resumen

ColossalAI-Cosmos3-Edge-Policy-DROID-Ascend es un checkpoint de política robótica (robot action policy) de 4B parámetros derivado de nvidia/Cosmos3-Edge y ajustado mediante supervisión durante 10.000 pasos (con seguimiento de pesos EMA) sobre el conjunto de datos de manipulación DROID. Lo publica el equipo de ColossalAI (hpcai-tech) y reproduce el modelo oficial nvidia/Cosmos3-Edge-Policy-DROID, entrenado de extremo a extremo con el framework distribuido ColossalAI sobre un clúster de NPUs Ascend Atlas A2.

El modelo emplea una arquitectura Mixture-of-Transformers (MoT) que unifica dos torres: una transformer autorregresiva para tokens de texto discretos y una transformer de difusión de flujo rectificado (rectified-flow) para generación continua multimodal y de acciones. Como entrada recibe una instrucción de manipulación en lenguaje natural (prompt JSON estructurado), observaciones RGB multivista de la plataforma DROID a 480p (cámara de muñeca y dos cámaras en tercera persona) y el estado propioceptivo del robot (8D: 7 posiciones articulares más 1 pinza). Como salida genera trayectorias de acción troceadas en bloques de 32 pasos (comandos de posición articular 8D) a una frecuencia de control en bucle cerrado de 15 Hz.

Su relevancia radica en dos aspectos: demuestra la reproducibilidad del entrenamiento completo en hardware no NVIDIA (NPU Ascend) con alineamiento numérico entre dispositivos, y alcanza un 20,00% de éxito global (240/1.200 rollouts) en las 120 tareas del benchmark RoboLab en bucle cerrado, acercándose al 22,92% del checkpoint oficial de NVIDIA. El repositorio ocupa 9,2 GB y se distribuye en formato safetensors compatible con el servidor de políticas RoboLab de cosmos-framework.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT) de doble torre: transformer autorregresiva (texto) + transformer de difusion rectified-flow (multimodal y acciones) |
| Parametros totales | 4B (según la model card; recuento de parámetros sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE disperso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16/FP32 durante entrenamiento; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | no disponible (entrada de instrucciones en lenguaje natural; no se lista cobertura idiomática) |
| Licencia | OpenMDW-1.1 (license_name: openmdw1.1-license; license: other) |
| Formato de pesos | safetensors (transformer en 7 shards, vae, vision_encoder; index JSON) |

## Arquitectura y entrenamiento

El modelo parte de nvidia/Cosmos3-Edge, un modelo fundacional de mundo "omnimodal" de 4B parámetros con arquitectura Mixture-of-Transformers. La torre autorregresiva procesa tokens de texto discretos, mientras que la torre de difusión de flujo rectificado genera de forma continua las observaciones multimodales y las acciones robóticas. El checkpoint incorpora además un codificador de visión (vision_encoder) y un VAE, coherentes con el pipeline de generación de acciones condicionada por observaciones RGB.

El post-entrenamiento se realizó con supervisión (SFT) durante 10.000 pasos sobre el dataset DROID, con receta multivista a 480p, cómputo en BF16 con pesos maestros en FP32, seguimiento de pesos EMA y alineamiento numérico entre dispositivos. Todo el proceso se ejecutó de extremo a extremo con el framework ColossalAI sobre un clúster de NPUs Ascend Atlas A2. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de trayectorias de acción robótica: produce bloques de 32 pasos de comandos de posición articular (8D) a 15 Hz en bucle cerrado.
- Control de manipulación condicionado por instrucción: interpreta prompts JSON estructurados en lenguaje natural para tareas de manipulación.
- Percepción multivista: consume observaciones RGB a 480p de tres cámaras (muñeca y dos en tercera persona).
- Integración de estado propioceptivo: incorpora 8D de estado del robot (7 articulaciones + pinza) como entrada.
- Generación multimodal continua mediante difusión rectified-flow combinada con decodificación autorregresiva de texto.
- Compatibilidad directa con el servidor de políticas RoboLab de cosmos-framework (action_policy_server_robolab).
- No se documentan capacidades de tool calling, agentes multi-paso, visión general fuera del pipeline robótico, audio ni modo de razonamiento explícito.

## Casos de uso

- Manipulación robótica en bucle cerrado sobre DROID: el modelo ejecuta tareas de manipulación recibiendo observaciones multivista y estado propioceptivo, generando comandos articulares a 15 Hz; es adecuado porque fue ajustado específicamente sobre DROID con la receta oficial.
- Evaluación comparativa en RoboLab: sirve para reproducir y comparar resultados frente al checkpoint oficial de NVIDIA en las 120 tareas del benchmark, con 1.200 rollouts bajo protocolo unificado.
- Investigación en entrenamiento distribuido sobre NPU: permite validar recetas de SFT (BF16 con pesos maestros FP32, EMA, alineamiento numérico) en hardware Ascend Atlas A2 usando ColossalAI.
- Despliegue en servidor de políticas: al ser compatible con action_policy_server_robolab, se puede integrar como política de control en un stack de robótica existente sin cambios de formato.
- Reproducibilidad de modelos fundacionales de mundo: útil para estudiar la transferencia de un modelo Cosmos3-Edge a una política de acción concreta mediante fine-tuning supervisado.
- Base para fine-tuning adicional: el checkpoint puede servir como punto de partida para adaptar políticas a otras plataformas robóticas o tareas, aprovechando su arquitectura MoT y su formato safetensors estándar.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado | Referencia |
|---|---|---|---|
| RoboLab (120 tareas, 1.200 rollouts, bucle cerrado) | Tasa de éxito global | 20,00% (240/1.200) | Checkpoint oficial NVIDIA: 22,92% |
| RoboLab | Tareas con éxito no nulo | 55/120 | no disponible |
| RoboLab | Tareas perfectas (10/10) | 4 | no disponible |
| RoboLab | Tareas que superan al checkpoint oficial (reevaluación unificada) | 21 | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 9,2 GB en safetensors, lo que orienta el orden de magnitud de memoria para cargar los pesos (sin contar activaciones ni buffers de difusión).
- GPU recomendadas: no disponible; el entrenamiento se realizó en NPUs Ascend Atlas A2, no en GPU.
- Compatibilidad con GPU de consumo: no disponible; no se documenta si cabe en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: servidor de políticas RoboLab de cosmos-framework (action_policy_server_robolab); no se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput estimados: no disponible; se conoce la frecuencia de control de 15 Hz en bucle cerrado, pero no cifras de latencia por inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento RoboLab | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ColossalAI-Cosmos3-Edge-Policy-DROID-Ascend | 4B (MoT) | no disponible | 20,00% (240/1.200) | OpenMDW-1.1 | Hugging Face (hpcai-tech) |
| nvidia/Cosmos3-Edge-Policy-DROID | 4B (MoT) | no disponible | 22,92% (referencia oficial) | OpenMDW-1.1 | Hugging Face (NVIDIA) |
| nvidia/Cosmos3-Edge (base) | 4B (MoT) | no disponible | no disponible (modelo base, no política) | no disponible | Hugging Face (NVIDIA) |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan análisis de sesgo.
- Riesgo de alucinación: no disponible para tareas de lenguaje; en control robótico, el comportamiento fuera de la distribución de DROID no está caracterizado.
- Limitaciones de contexto o idioma: no se especifica longitud de contexto ni cobertura idiomática; las instrucciones se esperan como prompt JSON estructurado.
- Restricciones de licencia: licencia OpenMDW-1.1 (license: other); es necesario revisar los términos de uso comercial en el enlace oficial de la licencia antes de producción.
- El recuento de parámetros (4B) no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir del recuento sin verificar.
- El rendimiento en RoboLab (20,00%) es inferior al checkpoint oficial (22,92%); solo 55 de 120 tareas tienen éxito no nulo.
- El entrenamiento se realizó en NPU Ascend; no se documenta el rendimiento en GPU ni la portabilidad de la receta.
- No se documentan cuantizaciones publicadas ni opciones de despliegue fuera de cosmos-framework.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es un lanzamiento reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/hpcai-tech/ColossalAI-Cosmos3-Edge-Policy-DROID-Ascend
- Modelo oficial NVIDIA: https://huggingface.co/nvidia/Cosmos3-Edge-Policy-DROID
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge
- ColossalAI GitHub: https://github.com/hpcaitech/ColossalAI
- ColossalAI Docs: https://www.colossalai.org/
- Perfil Hugging Face hpcai-tech: https://huggingface.co/hpcai-tech
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Cosmos 3 Technical Report: https://research.nvidia.com/labs/cosmos-lab/cosmos3/technical-report.pdf
- RoboLab Benchmark: https://github.com/NVlabs/RoboLab
- Código NVIDIA Cosmos: https://github.com/nvidia/cosmos
- Web NVIDIA Cosmos 3: https://research.nvidia.com/labs/cosmos-lab/cosmos3/
- Colección NVIDIA Cosmos 3: https://huggingface.co/collections/nvidia/cosmos3
- arXiv:2606.02800 (referenciado en tags)
