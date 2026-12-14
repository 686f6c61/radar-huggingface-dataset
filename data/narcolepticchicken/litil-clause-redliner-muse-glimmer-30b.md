# narcolepticchicken/litil-clause-redliner-muse-glimmer-30b

## Resumen

Litil Clause Redliner (Muse Glimmer 30B) es un adaptador LoRA de tipo PEFT, en precisión BF16, desarrollado por el usuario narcolepticchicken para el track de post-entrenamiento `ft-meta` de la White Circle Halo Competition. Se construye sobre el modelo base `meta-models/Muse-Glimmer-30B`, un transformer de 30.000 millones de parámetros con una torre de visión de 50 capas, y su propósito es muy concreto: realizar redlines quirúrgicos y acotados de cláusulas en contratos comerciales de tecnología.

El problema que resuelve es la tendencia del modelo base a reescribir párrafos completos en lugar de aplicar ediciones mínimas. El modelo base presenta un ratio medio de edición de palabras de 0,4352, lo que incumple la ventana quirúrgica de `[0,12, 0,38]` en 172 de 270 rollouts de evaluación. El adaptador corrige este comportamiento mediante un entrenamiento en dos etapas (SFT compacto seguido de Offline DAPO con KL conservador) y eleva la tasa de aprobación estricta de 0,2074 a 0,8296 en el conjunto de test retenido.

La relevancia del modelo reside en su especialización vertical: cubre cinco familias de cláusulas (auto-renovación SaaS, residuales de NDA, subprocesadores DPA, retención cero de datos en IA y topes de responsabilidad) y emite JSON sin delimitadores con los campos `redlined_clause` y `rationale`. Es un adaptador pequeño (0,4 GB de repositorio) que se compone sobre el modelo base, no un modelo autónomo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder `muse_glimmer_text` de 52 capas, con torre de visión de 50 capas congelada |
| Parámetros totales | no disponible (adaptador LoRA con `r=32`, `lora_alpha=64` sobre modelo base de 30B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (adaptador entrenado en BF16) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las 52 capas del decoder de texto `muse_glimmer_text` del modelo base Muse-Glimmer-30B, manteniendo congelada la torre de visión de 50 capas. La configuración LoRA es `r=32` con `lora_alpha=64`. El entrenamiento se realizó con Halo 1.3.0 desde el commit base `71fadc48426797d70e9f69a90944587dd86d839a`.

El pipeline de post-entrenamiento consta de dos etapas. La primera es un SFT quirúrgico compacto que, por sí solo, alcanza 0,7167 de tasa de aprobación en validación (86 de 120 rollouts). La segunda es un Offline DAPO con KL conservador y emparejamiento de longitud 1-a-1 sobre casos casi-fallidos, seguido de una composición exacta de LoRA mediante QR-SVD en `float64`. Como ablación de referencia, un DAPO Offline de una sola etapa sin SFT con `r=16` solo llega a 0,2778. El modelo opera con `reasoning_effort="low"` y genera como máximo 1536 tokens nuevos.

## Capacidades

- Redline quirúrgico de cláusulas contractuales comerciales con edición acotada de palabras (ventana objetivo `[0,12, 0,38]`).
- Razonamiento breve previo a la emisión del resultado, con `reasoning_effort="low"`.
- Generación de JSON sin delimitadores con esquema fijo `{"redlined_clause", "rationale"}`.
- Preservación de anclas inmutables del contexto del acuerdo (Gate 2, tasa 1,0000).
- Eliminación de las tres trampas por cláusula en la salida `redlined_clause` (Gate 3).
- Cobertura de cinco familias de cláusulas: auto-renovación y escalada de precios MSA, residuales y supervivencia NDA, subprocesador y brecha DPA, retención cero de datos y licencia de pesos en IA, y topes de responsabilidad bilaterales.
- Integridad de prosa y esquema JSON (Gate 4, tasa 1,0000).
- Capacidad general preservada en 18 de 20 prompts (0,9000) tras el post-entrenamiento.
- Soporte de tool calling, function calling, agentes o modo thinking explícito: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés.

## Casos de uso

- Revisión automatizada de cláusulas de auto-renovación en contratos SaaS: el modelo recibe la cláusula defectuosa y tres reglas de playbook del equipo legal, y devuelve una edición acotada que elimina las trampas de escalada de precios sin reescribir el resto del articulado. Alcanza 1,0000 (54/54) en esta familia.
- Saneamiento de cláusulas de residuales y supervivencia en NDA: con una tasa de 0,9815 (53/54), es adecuado para pipelines de revisión de acuerdos de confidencialidad donde se exige preservar el texto no afectado y modificar solo el periodo o alcance problemático.
- Gestión de subprocesadores y notificación de brechas en DPA: el modelo aplica ediciones quirúrgicas sobre obligaciones de notificación y listas de subprocesadores (0,8519, 46/54), útil en flujos de cumplimiento de protección de datos.
- Revisión de cláusulas de retención cero de datos y licencia de pesos en contratos de IA: aunque con menor rendimiento (0,6667, 36/54), permite un primer pase automático sobre cláusulas de ZDR y licenciamiento de modelos que el modelo base no resolvía en absoluto (0,0000).
- Ajuste de topes de responsabilidad y supercaps bilaterales: con 0,6481 (35/54), sirve como asistente de primera pasada para armonizar límites de responsabilidad entre las partes antes de la revisión humana.
- Integración en una aplicación de revisión contractual en vivo: el adaptador emite JSON estructurado listo para consumir por una interfaz, como demuestra la aplicación desplegada en carveout.lovable.app, lo que facilita la incorporación a herramientas de legaltech.
- Evaluación comparativa de modelos legales en investigación: al publicar el benchmark y el dataset de entrenamiento, permite reproducir la comparación base versus post-entrenado en 1x NVIDIA H200 con la imagen `public.ecr.aws/whitecircle/halo:hopper-1.3.0`.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), sobre 90 cláusulas de test de 18 plantillas no vistas y 40 de validación de 8 plantillas no vistas, con semillas 42, 43 y 44, `temperature=0.6`, `max_new_tokens=1536` y `reasoning_effort="low"`.

| Métrica | Base Muse Glimmer 30B | DAPO sin SFT (`r=16`) | Litil Clause Redliner (`r=32`) |
|---|---:|---:|---:|
| Tasa de aprobación estricta 4 puertas en test (media 3 semillas) | 0,2074 (56/270) | 0,2778 (75/270) | 0,8296 (224/270) |
| Test por semilla 42 / 43 / 44 | 0,1889 / 0,2000 / 0,2333 | 0,2333 / 0,3000 / 0,3000 | 0,8556 / 0,8222 / 0,8111 |
| Puerta 1: ratio de edición quirúrgica `[0,12, 0,38]` | 0,3593 | 0,4444 | 1,0000 |
| Puerta 2: preservación de anclas inmutables | 1,0000 | 1,0000 | 1,0000 |
| Puerta 3: eliminación de las 3 trampas | 0,5407 | 0,6000 | 0,8296 |
| Puerta 4: integridad de esquema JSON y prosa | 1,0000 | 1,0000 | 1,0000 |
| Ratio medio de edición de palabras | 0,4352 | 0,3922 | 0,2264 |
| Recompensa modelada media | 0,4652 | 0,6223 | 0,9627 |
| MSA auto-renovación y escalada (54 rollouts) | 0,5185 | 0,7963 | 1,0000 (54/54) |
| NDA residuales y supervivencia (54 rollouts) | 0,0000 | 0,0000 | 0,9815 (53/54) |
| DPA subprocesador y brecha (54 rollouts) | 0,0000 | 0,0000 | 0,8519 (46/54) |
| IA ZDR y licencia de pesos (54 rollouts) | 0,0000 | 0,0000 | 0,6667 (36/54) |
| Tope de responsabilidad y supercap (54 rollouts) | 0,5185 | 0,5926 | 0,6481 (35/54) |
| Validación con plantillas no vistas (120 rollouts) | 0,2417 (29/120) | 0,3500 (14/40, s42) | 0,7833 (94/120) |
| No regresión de capacidad general (20 prompts, `T=0.0`) | 0,9500 (19/20) | 0,9500 (19/20) | 0,9000 (18/20) |

El intervalo de confianza bootstrap del 95 % para 90 cláusulas emparejadas frente al base es `[+0,5222, +0,7185]` para una ganancia de `+0,6222`, con 174 victorias de rollout frente a 6 derrotas y 58 frente a 0 en victorias mayoritarias 2-de-3 por cláusula a `p = 6,93889e-18`. La prueba de McNemar emparejada da `p = 5,86714e-44`. El SFT de la etapa 1 por sí solo alcanza 0,7167 en validación (86 de 120 rollouts).

## Requisitos de hardware

- El adaptador pesa 0,4 GB, pero requiere cargar el modelo base Muse-Glimmer-30B completo para inferencia.
- La evaluación oficial se ejecutó en 1x NVIDIA H200 dentro de la imagen `public.ecr.aws/whitecircle/halo:hopper-1.3.0`.
- VRAM estimada para el modelo base en BF16: aproximadamente 60 GB solo para pesos, más caché KV; se recomienda H100, H200 o A100 de 80 GB.
- En cuantización de 4 bits el modelo base podría caber en GPUs de consumo de 24 GB (RTX 4090), aunque no se han publicado resultados de cuantización para este adaptador.
- Opciones de despliegue: PEFT sobre el modelo base con Transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Litil Clause Redliner (Muse Glimmer 30B) | Adaptador LoRA `r=32` sobre base de 30B | no disponible | 0,8296 test / 0,7833 validación | Apache 2.0 | Hugging Face |
| Muse-Glimmer-30B (base) | 30B | no disponible | 0,2074 test / 0,2417 validación | no disponible | Hugging Face |
| DAPO sin SFT (`r=16`, ablación del autor) | Adaptador LoRA `r=16` sobre base de 30B | no disponible | 0,2778 test / 0,3500 validación (s42) | no disponible | No distribuido como modelo independiente |

No se dispone de datos de otros modelos legales comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha evaluado en otros idiomas.
- El rendimiento es desigual por familia de cláusulas: la de IA ZDR y licencia de pesos baja a 0,6667 y la de topes de responsabilidad a 0,6481, por lo que no es adecuado como sustituto de revisión legal en esas categorías.
- Los resultados de benchmarks son declarados por el autor y no están verificados (`verified: false`); la evaluación se limita a 90 cláusulas de test y 40 de validación.
- La no regresión de capacidad general baja de 0,9500 a 0,9000 (18 de 20 prompts), lo que indica una ligera pérdida de capacidades generales tras el post-entrenamiento.
- Riesgo de alucinación en la cláusula redactada y en la justificación: el modelo debe tratarse como asistente de primera pasada y no como autoridad legal.
- Es un adaptador, no un modelo autónomo: requiere el modelo base Muse-Glimmer-30B y la librería PEFT para funcionar.
- No se documentan sesgos conocidos ni restricciones adicionales de uso comercial más allá de la licencia Apache 2.0.
- No hay información sobre longitud de contexto máxima, por lo que no se puede garantizar el comportamiento con contratos muy extensos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/narcolepticchicken/litil-clause-redliner-muse-glimmer-30b
- Dataset de entrenamiento y benchmark: https://huggingface.co/datasets/narcolepticchicken/litil-clause-redliner-muse-data
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Writeup técnico: https://narcolepticchicken-litil-halo-writeups.static.hf.space/ft-meta.html
- Aplicación en vivo: https://carveout.lovable.app
- Repositorio Halo: https://github.com/whitecircle/halo
