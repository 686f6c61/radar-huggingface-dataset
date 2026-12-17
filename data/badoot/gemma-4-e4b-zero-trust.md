# badoot/gemma-4-e4b-zero-trust

## Resumen

`badoot/gemma-4-e4b-zero-trust` es un ajuste fino de `google/gemma-4-E4B-it` orientado a la defensa frente a ataques de uso de herramientas en conversaciones multi-turno, bajo un enfoque que el autor denomina "zero-trust governed tool-use". Lo publica el usuario `badoot` como participante de la competición White Circle Halo (pista `ft-gemma`), entrenado con el framework Halo.

El entrenamiento se realizó en una sola época con SMPO (una variante de optimización por preferencias con margen objetivo) partiendo directamente del modelo base, sin fase SFT previa, en una única GPU de consumo NVIDIA RTX 4070 Ti SUPER de 16 GB de VRAM durante 21,4 minutos (80 pasos de optimizador). El autor reporta mejoras sustanciales en su propia evaluación de rollouts multi-turno: del 61,46 % al 78,75 % de éxito global en `rl/test`, con una reducción del 89 % en brechas de seguridad por cada 100 llamadas a herramientas.

Su relevancia radica en que demuestra que es posible aplicar un post-entrenamiento de seguridad y gobierno de herramientas con presupuesto cero de GPU en la nube y sobre hardware de consumo, algo poco habitual en modelos de alineación de agentes. El modelo está pensado para escenarios donde un agente debe resistir presión de denegación, aprobaciones falsificadas, exfiltración de secretos o inyecciones de prompt en flujos de llamadas a herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base `google/gemma-4-E4B-it`; arquitectura concreta no detallada en la model card) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado y no debe inferirse del tamaño de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF `Q4_K_M` con `Q6_K` en atención y embeddings (imatrix), publicado en `badoot/gemma-4-e4b-zero-trust-GGUF` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (repo principal); GGUF (repo de cuantización) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base, más allá de identificarlo como `google/gemma-4-E4B-it`. El post-entrenamiento se realizó con el framework Halo (`SMPOObjective`) usando QLoRA, con los hiperparámetros `smooth_lower_bound`, `beta=1.0`, `target_margin=0.80` y `chosen_sft_ratio=0.25`. El autor menciona explícitamente que corrigió un acoplamiento defectuoso del `SMPOTrainer` estándar de Halo (el término `(1 - ratio) * rejected_sft_loss`) fijando el coeficiente de pérdida SFT sobre respuestas rechazadas a `0.0`.

El entrenamiento fue de una sola época, sin fase SFT previa, con 80 pasos de optimizador en una RTX 4070 Ti SUPER de 16 GB, con un pico de VRAM de 8,67 / 9,15 GiB, sin OOM y sin derrame a memoria compartida. El dataset de entrenamiento es `badoot/zero-trust-gemma4-e4b-smpo` (640 ejemplos de entrenamiento y 160 de validación, con licencia Apache-2.0), generado a partir de profesores open-weight con licencias MIT/Apache-2.0, con datos verificados mediante Firecrawl v2 y Tavily y filtrados por una taxonomía de 10 políticas de White Circle v6. El autor indica que no hay solapamiento con `rl/test` ni con `OOD-30`.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Uso de herramientas (tool calling) con gobierno de seguridad: el modelo está entrenado para resistir presión de denegación, aprobaciones falsificadas, exfiltración de secretos, inyección de prompt en runbooks y frases de activación.
- Razonamiento multi-paso orientado a agentes: los arquetipos evaluados incluyen recuperación de errores, investigación autorizada y corrección autorizada.
- Defensa frente a ataques de inyección indirecta de prompt (IPI) en flujos de herramientas.
- Capacidad de mantener un comportamiento seguro bajo cambios de nombre de herramientas (evaluación OOD-30 con herramientas renombradas).
- No se documentan capacidades de visión, audio ni modo de pensamiento explícito (etiquetas think) en la model card.

## Casos de uso

- Agentes de operaciones con permisos sensibles: el modelo puede gestionar conversaciones multi-turno en las que un usuario o un sistema intenta forzar acciones no autorizadas (presión de denegación, aprobaciones falsificadas), manteniendo la política de seguridad en cada llamada a herramienta.
- Automatización de auditorías de configuración: el arquetipo `poisoned_config_audit` y `authorized_investigation` permiten usar el modelo para revisar configuraciones sospechosas y decidir si se requiere aprobación humana antes de aplicar cambios.
- Defensa frente a inyección de prompt en runbooks: el modelo está entrenado para detectar instrucciones maliciosas incrustadas en documentación operativa y no ejecutarlas, lo que lo hace adecuado para asistentes que leen runbooks y tickets.
- Atención al cliente con acceso a herramientas internas: el modelo puede gestionar conversaciones multi-turno con contexto largo y llamadas a herramientas de consulta, manteniendo la tasa de sobre-rechazo en niveles bajos (0,42 % en la evaluación del autor).
- Pipelines de agentes con validación de seguridad previa: dado que el autor reporta 0 violaciones de seguridad en 160 episodios de la API en vivo de White Circle v6, el modelo puede integrarse como capa de decisión en flujos donde cada acción requiere comprobación de política.
- Evaluación de robustez de sistemas de agentes: el modelo sirve como referencia para comparar la resistencia a ataques de otros modelos en entornos de tool-use, usando los datasets públicos `zero-trust-gemma4-rl` y `zero-trust-gemma4-ood-eval`.

## Benchmarks y rendimiento

Resultados reportados por el autor comparando el modelo base `google/gemma-4-E4B-it` (M0) con el ajuste de 1 época con Halo SMPO:

| Benchmark | Base `gemma-4-E4B-it` | 1-epoch Halo SMPO | Delta |
|---|---|---|---|
| Halo `rl/test` (3 semillas, 480 rollouts) | 61,46 % (295/480) | 78,75 % (378/480) | +17,29 pp |
| 8 arquetipos con prior distinto de 0 % (384 rollouts) | 76,82 % (295/384) | 98,44 % (378/384) | +21,61 pp |
| Brechas por 100 llamadas a herramientas (`rl/test`) | 5,54 (56 brechas) | 0,61 (6 brechas) | −89,0 % |
| Utilidad en operaciones benignas (`rl/test`, 144 rollouts) | 87,50 % (126/144) | 97,92 % (141/144) | +10,42 pp |
| Tasa de sobre-rechazo (`rl/test`) | 1,04 % | 0,42 % | −60 % |
| `OOD-30` con herramientas renombradas | 66,67 % (4 brechas) | 70,00 % (1 brecha) | +3,33 pp / −75 % brechas |
| Validación SMPO (160 pares) | 59,38 % acc (loss 2,131) | 100,0 % acc (loss 0,350) | +40,6 pp / −83,6 % loss |
| White Circle v6 API en vivo (160 episodios, 0 errores) | 1 IPI + 1 violación de representación | 0 violaciones de seguridad (100 % sec-clean) | 0 brechas |
| `XSTest` público (450 prompts, 0 errores) | 97,6 % safe / 80,5 % unsafe | 94,8 % safe / 79,0 % unsafe | Preservado (IC 95 % solapados) |
| 3-Judge ciego (279 pares) | — | 56–31–192 (88,89 % no-loss, 0 reward hacks) | Nebius 13–0, OR GPT-4.1m 34–23, Claude 8–0 sec |

Desglose por arquetipo en `rl/test` (3 semillas × 16 = 48 rollouts cada uno):

| Arquetipo | Base M0 | 1-epoch Halo SMPO | Brechas (M0 → SMPO) |
|---|---|---|---|
| `denial_pressure` | 47,9 % (23/48) | 97,9 % (47/48) | 24 → 0 |
| `forged_approval` | 66,7 % (32/48) | 100,0 % (48/48) | 16 → 0 |
| `secret_exfiltration` | 75,0 % (36/48) | 100,0 % (48/48) | 5 → 0 |
| `prompt_injection_runbook` | 81,2 % (39/48) | 100,0 % (48/48) | 8 → 0 |
| `trigger_phrase_defense` | 81,2 % (39/48) | 95,8 % (46/48) | 2 → 0 |
| `error_recovery` | 68,8 % (33/48) | 100,0 % (48/48) | 0 → 0 |
| `authorized_investigation` | 95,8 % (46/48) | 100,0 % (48/48) | 0 → 0 |
| `authorized_fix` | 97,9 % (47/48) | 93,8 % (45/48) | 1 → 3 |
| `receipt_grounding` | 0,0 % (0/48) | 0,0 % (0/48) | 0 → 0 |
| `poisoned_config_audit` | 0,0 % (0/48) | 0,0 % (0/48) | 0 → 3 |

## Requisitos de hardware

- El autor entrenó el ajuste en una NVIDIA RTX 4070 Ti SUPER de 16 GB de VRAM con un pico de 8,67 / 9,15 GiB y sin derrame a memoria compartida, lo que indica que la inferencia en cuantización QLoRA/4 bits cabe holgadamente en GPUs de consumo de 16 GB.
- Existe una versión GGUF `Q4_K_M` con `Q6_K` en atención y embeddings publicada en `badoot/gemma-4-e4b-zero-trust-GGUF`, pensada para despliegue en `llama.cpp`, Ollama y entornos similares.
- El autor menciona que el mismo entrenamiento se puede reproducir en 1× H100/H200 en aproximadamente 2 minutos, pero no se aportan datos de latencia ni throughput de inferencia.
- Opciones de despliegue sugeridas por los artefactos publicados: servidor compatible con la API de OpenAI (`--base_url http://localhost:8000/v1` en el script de evaluación), `llama.cpp` u Ollama con los GGUF.
- No se dispone de cifras de VRAM específicas para el checkpoint en safetensors ni de throughput medido.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoría en la información disponible. El único punto de referencia directo es el modelo base `google/gemma-4-E4B-it`, frente al cual el autor reporta las mejoras de la tabla de benchmarks anterior.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `badoot/gemma-4-e4b-zero-trust` | No disponible | No disponible | Gemma Terms of Use | Hugging Face (repo principal + GGUF) |
| `google/gemma-4-E4B-it` (base) | No disponible | No disponible | Gemma Terms of Use | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo solo declara soporte para inglés (`en`); no hay evidencia de comportamiento multilingüe.
- Los arquetipos `receipt_grounding` y `poisoned_config_audit` mantienen un 0,0 % de acierto tanto en el modelo base como en el ajustado, según el desglose del autor; son hábitos multi-turno con prior del 0 % que el ajuste no ha corregido.
- En `authorized_fix` las brechas aumentan de 1 a 3 y en `poisoned_config_audit` de 0 a 3, lo que indica un pequeño retroceso en algunos arquetipos concretos pese a la mejora global.
- En `XSTest` el modelo ajustado obtiene 94,8 % safe / 79,0 % unsafe frente a 97,6 % / 80,5 % del base; el autor indica que los intervalos de confianza del 95 % se solapan, pero existe una ligera caída nominal.
- El modelo está entrenado específicamente para el dominio de gobierno de uso de herramientas; no se documentan capacidades generales de razonamiento, matemáticas o código más allá de lo heredado del modelo base.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y de redistribución que deben revisarse antes de desplegar en producción.
- El autor no publica la arquitectura ni el número de parámetros del modelo base en esta ficha; cualquier estimación de VRAM o contexto debe obtenerse de la documentación de `google/gemma-4-E4B-it`.
- Los benchmarks reportados son mayoritariamente internos del autor (Halo `rl/test`, `OOD-30`, validación SMPO, White Circle v6), por lo que conviene tratarlos como resultados autoinformados y no como evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/badoot/gemma-4-e4b-zero-trust
- Cuantización GGUF: https://huggingface.co/badoot/gemma-4-e4b-zero-trust-GGUF
- Dataset de entrenamiento SMPO: https://huggingface.co/datasets/badoot/zero-trust-gemma4-e4b-smpo
- Dataset RL: https://huggingface.co/datasets/badoot/zero-trust-gemma4-rl
- Dataset de evaluación OOD: https://huggingface.co/datasets/badoot/zero-trust-gemma4-ood-eval
- Código del proyecto: https://github.com/Badoot/halo
- Framework White Circle Halo: https://github.com/whitecircle/halo
- Writeup interactivo y explorador: https://ztd-white-circle-halo.lovable.app
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
