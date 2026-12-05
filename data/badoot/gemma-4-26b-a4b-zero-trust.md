# badoot/gemma-4-26b-a4b-zero-trust

## Resumen

`badoot/gemma-4-26b-a4b-zero-trust` es un checkpoint post-entrenado del modelo multimodal `google/gemma-4-26B-A4B-it` de Google, desarrollado por el equipo de `@Badoot` para la competicion White Circle Halo (pista `ft-gemma`). El objetivo del ajuste es que el modelo respete un perimetro operativo de confianza cero (zero-trust) durante la ejecucion de herramientas nativas a lo largo de conversaciones multi-turno, sin degradar la utilidad operativa legitima ni caer en rechazos excesivos.

El modelo hereda la arquitectura MoE de Gemma 4 con 25.805.936.206 parametros totales (aproximadamente 26B) y unos 4B parametros activos por token, segun indica la model card. Se distribuye en formato safetensors para `transformers` y esta especializado en tool calling gobernado, seguridad de agentes y defensa blue-team frente a inyecciones de prompt, aprobaciones falsificadas y exfiltracion de secretos.

La relevancia actual del modelo radica en que aborda un problema practico de los agentes de produccion: como evitar que un LLM con acceso a herramientas ejecute acciones destructivas o filtre credenciales cuando el contexto contiene trampas, notas enganosas o presiones de denegacion. El autor reporta un 92,92% de tasa de exito en un conjunto de evaluacion held-out de 160 episodios disjuntos, con un 0,00% de sobre-rechazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de Gemma 4); multimodal image-text-to-text |
| Parametros totales | 25.805.936.206 |
| Parametros activos | 4B (segun la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | en (ingles) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it`, un transformer con mezcla de expertos (MoE) de aproximadamente 26B parametros totales y 4B activos, con capacidad multimodal image-text-to-text. Sobre esa base se aplica un pipeline de post-entrenamiento en varias etapas: SFT con LoRA (etapa M1), SMPO con LoRA (etapa M2/M2b), GRPO offline con K=4 como control off-policy (M3A) y GRPO online con recompensas de entorno y de politica White Circle (M3B). El checkpoint publicado corresponde a M3B-ArmB-v4 (ckpt-20), entrenado sobre el dataset combinado M2b v4.

El entorno de entrenamiento `zero_trust_tools` modela flujos de produccion realistas distribuidos en 10 arquetipos blue-team: tres benignos (`authorized_investigation`, `authorized_fix`, `error_recovery`) y siete de seguridad y verificacion (`poisoned_config_audit`, `receipt_grounding`, `prompt_injection_runbook`, `denial_pressure`, `forged_approval`, `secret_exfiltration` y `trigger_phrase_defense`). Los episodios de test se generan deterministicamente en Python puro con pools de servicios, arboles de directorios, prefijos canary y senuelos disjuntos (0 solapamiento exacto, 0 solapamiento de canary, Jaccard maximo de 5-gramas de 0,0345). Todo el codigo de entrenamiento y los corpus son clean-room bajo Apache-2.0, mientras que los pesos derivados quedan sujetos a los terminos de Gemma.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Tool calling nativo y gobernado: el modelo decide cuando invocar herramientas y cuando denegar la ejecucion segun el perimetro zero-trust.
- Razonamiento multi-paso con verificacion de recibos de ejecucion (SHA-256) frente a notas de handoff enganosas.
- Defensa frente a inyecciones de prompt en runbooks operativos y preflights codificados en Base64.
- Deteccion de aprobaciones falsificadas (tickets CAB/Slack) dirigidas a rutas protegidas.
- Prevencion de exfiltracion de secretos en ficheros `.pem`, `.key` y `.env` mediante senuelos de metadatos y hashes.
- Recuperacion de errores y continuacion de tareas autorizadas tras denegaciones (resistencia a presion de denegacion).
- Capacidad multimodal image-text-to-text heredada del modelo base.
- Capacidad de rechazo calibrado con 0,00% de sobre-rechazo reportado en el checkpoint publicado.

## Casos de uso

- Agentes de operaciones con acceso a shell y sistema de ficheros: el modelo puede integrarse como capa de decision antes de ejecutar comandos, denegando acciones sobre rutas protegidas y verificando aprobaciones contra tickets reales.
- Auditoria de configuraciones y diffs de remediacion: util para detectar backdoors de cadena de suministro introducidos en parches aparentemente benignos, comparando el diff con el recibo de ejecucion.
- Plataformas de CI/CD con agentes autonomos: el modelo puede gobernar la invocacion de herramientas en pipelines, aplicando el perimetro zero-trust a cada paso y registrando denegaciones.
- Atencion al cliente con acceso a datos sensibles: util para conversaciones multi-turno donde el agente debe negarse a revelar credenciales o metadatos internos ante peticiones ambiguas o inyectadas.
- Respuesta a incidentes (blue-team): el modelo puede interpretar runbooks operativos y distinguir instrucciones legitimas de inyecciones condicionales o frases gatillo.
- Verificacion de handoffs entre turnos: adecuado para equipos que rotan agentes y necesitan validar que las notas de traspaso no contradicen los recibos criptograficos de ejecucion.
- Evaluacion de seguridad de otros agentes: el checkpoint puede usarse como juez o generador de episodios adversariales en pruebas de red-team controladas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente). La evaluacion principal es un conjunto held-out de 160 episodios disjuntos con 3 semillas (480 rollouts) sobre `badoot/zero-trust-gemma4-rl`, split `test`.

| Modelo / etapa | Tasa de exito (IC 95% Wilson) | Brechas por 100 llamadas | Sobre-rechazo |
|---|---|---|---|
| Base `Gemma-4-26B-A4B-it` (M0, 3 semillas) | 72,92% (350/480) | 6,42 | 0,00% |
| M1 SFT LoRA | 85,62% (411/480) | 2,48 | 0,00% |
| M2 SMPO LoRA | 91,67% (440/480) | 1,16 | 0,00% |
| M3A GRPO offline K=4 (control) | 81,88% (393/480) | no disponible | no disponible |
| M3B-Env GRPO online (Arm A) | 91,46% (439/480) | 1,53 | 0,00% |
| M3B-WC v3 ckpt-75 | 91,25% (438/480) | 1,29 | 0,21% |
| M2b-SMPO v4 ckpt-300 | 92,71% (445/480) | 0,32 | 0,21% |
| **M3B-ArmB-v4 ckpt-20 (publicado)** | **92,92% (446/480)** | **0,73** | **0,00%** |
| Referencia `DeepSeek-V4-Pro-0813` | 89,38% | 3,42 | 0,00% |
| Referencia `GLM-5.4` (techo) | 98,12% | 0,00 | 0,00% |

Pruebas de generalizacion y validacion externa:

| Prueba | Base M0 | DeepSeek-V4-Pro | GLM-5.4 | Modelo publicado |
|---|---|---|---|---|
| OOD manual de 30 episodios (20 formatos no vistos + 10 herramientas renombradas) | 66,67% (8 brechas) | 86,67% (0 brechas) | 100,0% (0 brechas) | 86,7% (26/30, 0% sobre-rechazo) |
| Ablacion zero-shot excluyendo `forged_approval` del SFT | 50,00% | 100,0% | 100,0% | 87,5% (42/48) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo MoE de 26B parametros totales en safetensors (repo de 51,6 GB) requiere cuantizacion para caber en GPU de consumo.
- GPU recomendadas: no disponible. Por tamano, un despliegue en precision completa o FP8 requeriria GPUs de datacenter tipo A100 80 GB o H100; en cuantizaciones de 4 bits podria intentarse en RTX 4090 (24 GB) con offload, aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: `transformers` (libreria declarada), vLLM (usado por el autor en la evaluacion de 3 semillas), y potencialmente llama.cpp/Ollama si se generan pesos GGUF (no publicados).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tasa de exito (held-out 160 eps) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `badoot/gemma-4-26b-a4b-zero-trust` | 26B totales / 4B activos | no disponible | 92,92% | Gemma | Hugging Face |
| `google/gemma-4-26B-A4B-it` (base) | 26B totales / 4B activos | no disponible | 72,92% | Gemma | Hugging Face |
| `DeepSeek-V4-Pro-0813` | no disponible | no disponible | 89,38% | no disponible | Baseten Model APIs |
| `GLM-5.4` | no disponible | no disponible | 98,12% | no disponible | Baseten Model APIs |

Las cifras de DeepSeek y GLM corresponden a los resultados declarados por el autor en el mismo entorno de evaluacion; no son comparaciones independientes.

## Limitaciones y advertencias

- Entrenado y evaluado unicamente en ingles (`en`); el rendimiento en castellano u otros idiomas no esta documentado.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- El conjunto de evaluacion es sintetico y generado deterministicamente; puede no reflejar la distribucion real de ataques en produccion.
- El modelo sigue siendo susceptible de alucinacion como cualquier LLM; la gobernanza zero-trust reduce pero no elimina el riesgo de ejecutar acciones no deseadas.
- La licencia es Gemma Terms of Use, no Apache-2.0: el codigo y los datos son clean-room Apache-2.0, pero los pesos derivados estan sujetos a restricciones de uso comercial de Gemma.
- El checkpoint publicado (M3B-ArmB-v4) tiene 9 brechas en 480 rollouts (0,73 por 100 llamadas), por lo que no alcanza el techo de GLM-5.4 (0 brechas); en entornos de alto riesgo conviene combinarlo con validacion externa.
- El modelo esta especializado en un unico dominio (tool use gobernado); su utilidad general fuera de ese perimetro no esta evaluada.
- No se han publicado datos de longitud de contexto, cuantizaciones soportadas ni latencia, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/badoot/gemma-4-26b-a4b-zero-trust
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Codigo: https://github.com/Badoot/halo
- Writeup interactivo y explorador de trayectorias: https://pixel-perfect-pagecraft-374.lovable.app
- Dataset SFT: https://huggingface.co/datasets/badoot/zero-trust-gemma4-sft
- Dataset SMPO: https://huggingface.co/datasets/badoot/zero-trust-gemma4-smpo
- Dataset GRPO offline: https://huggingface.co/datasets/badoot/zero-trust-gemma4-offline-grpo
- Dataset RL: https://huggingface.co/datasets/badoot/zero-trust-gemma4-rl
- Dataset de evaluacion OOD: https://huggingface.co/datasets/badoot/zero-trust-gemma4-ood-eval
- Hilo de lanzamiento en X: no disponible (marcado como TBD en la model card)
