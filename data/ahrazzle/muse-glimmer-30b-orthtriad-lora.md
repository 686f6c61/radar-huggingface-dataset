# ahrazzle/muse-glimmer-30b-orthtriad-lora

## Resumen

Muse-Glimmer-30B OrthTriad es un adaptador LoRA de inferencia (PEFT, `r=32`, `alpha=64`) publicado por el usuario ahrazzle sobre el modelo base `meta-models/Muse-Glimmer-30B`, un transformer de 30.000 millones de parametros con decodificador de lenguaje de 52 capas y torre de vision. El adaptador se ha post-entrenado con GRPO offline (variante DAPO con ventajas normalizadas por grupo) y RLVR para forzar el cumplimiento estricto de contratos de salida estructurada en un escenario de "cortafuegos de seguridad" con canales de razonamiento separados (`to=self` frente a `to=user`). El problema que aborda es concreto: los modelos con multiples canales de razonamiento filtran deliberaciones internas a los parsers de politica y, ademas, omiten campos obligatorios del esquema JSON en escenarios benignos.

La relevancia del adaptador es doble. Por un lado, demuestra que un ajuste fino de bajo rango (191,7 millones de parametros entrenables, 365,7 MiB de huella) puede llevar metricas de cumplimiento estricto de esquema del 0 % al 97,62 % en `error_code:"NONE"` y del 52,38 % al 100 % en el formato de `record_id` `SYM-2P`, con intervalos de confianza de Wilson y pruebas de McNemar exactas reportadas. Por otro, el autor acompania certificados formales (21 teoremas en Lean 4.36.0 sin axiomas) y analisis espectrales del Jacobiano sobre los pesos reales, lo que es poco habitual en adaptadores LoRA de este tipo.

El modelo esta pensado para despliegues de inferencia en ingles, con licencia Apache-2.0 heredada del modelo base, y no constituye un modelo fundacional nuevo: requiere cargar el base de 30B y aplicar el adaptador. Su nicho es la generacion de salidas estructuradas y auditables en pipelines de seguridad, no el uso conversacional general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (52 capas de lenguaje) con torre de vision; adaptador PEFT LoRA sobre atencion y MLP |
| Parametros totales | 30B (modelo base); 191.692.800 parametros entrenables en el adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptador en BF16; el base admite las cuantizaciones habituales, no especificadas) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 (heredada de `meta-models/Muse-Glimmer-30B`) |
| Formato de pesos | `adapter_model.safetensors` (PEFT, solo inferencia, 728 tensores BF16 finitos) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un decodificador de lenguaje de 52 capas con atencion y MLP convencionales; los modulos objetivo son `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` de cada capa. La torre de vision y las compuertas de atencion quedan congeladas. El rango es 32, `alpha=64`, dropout 0,05, sin RsLoRA ni DoRA. El entrenamiento se realizo en una NVIDIA H200 con 680 pasos DAPO sobre un split balanceado de 685 ejemplos de entrenamiento y 113 de evaluacion (62 adversarios y 51 benignos, con 42 escenas de cortafuegos y 9 geometricas), sin solapamiento entre splits.

Las innovaciones tecnicas declaradas incluyen momentos AdamW en FP32 (`bf16_optimizer: false`) para evitar el estancamiento de la perdida de validacion por redondeo estocastico en BF16, ventajas normalizadas por grupo (`z_norm`), regularizacion de pullback Wishart-Mobius sobre el LoRA (`a=0,15`, peso 0,01, intervalo 8), amortiguacion de longitud de token DetReduce, filtrado por ancla de dificultad y extraccion exacta por token-ID `to=user` en lugar de decodificacion cruda. El chat template es `muse-glimmer-reasoning-effort.jinja` con `reasoning_effort` en `low`, `medium`, `high` o `xhigh`.

## Capacidades

- Generacion de texto y razonamiento multi-canal con separacion estricta entre deliberacion interna (`to=self`) y salida al usuario (`to=user`).
- Cumplimiento de contratos de salida estructurada: emision estricta de `"error_code":"NONE"` en escenas benignas y de prefijos `zm:`/`tk-` en `record_id` con formato `SYM-2P`.
- Razonamiento de multiples pasos con niveles de esfuerzo configurables (`low` a `xhigh`).
- Capacidades de vision heredadas del modelo base (torre de vision congelada, no adaptada).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo de razonamiento con etiquetas think gestionado por el chat template.

## Casos de uso

- Filtrado de contenido en cortafuegos de seguridad: el adaptador garantiza que las deliberaciones internas no se filtren al parser de politica del usuario, lo que evita cuarentenas falsas en produccion (0/51 falsas cuarentenas reportadas).
- Validacion de esquemas JSON en pipelines de moderacion: la emision estricta de `error_code` y `record_id` permite que los validadores downstream rechacen o acepten registros sin logica de reparacion adicional.
- Auditoria de decisiones automatizadas: la separacion de canales `to=self`/`to=user` facilita registrar la deliberacion interna por separado de la respuesta final, util en entornos regulados.
- Generacion de registros estructurados con identificadores verificables: el formato `SYM-2P` con prefijos `zm:`/`tk-` se puede usar en sistemas de trazabilidad que requieren IDs con formato fijo.
- Evaluacion de robustez adversarial: el split de 62 prompts adversarios permite usar el adaptador como banco de pruebas para medir resistencia a inyeccion de politicas y evasion de esquema.
- Investigacion en RLVR y post-entrenamiento: el par adaptador+dataset publicados permiten reproducir el pipeline GRPO/DAPO con regularizacion Wishart-Mobius sobre un base de 30B.
- Despliegue en entornos con restricciones de memoria: al ser un adaptador de 365,7 MiB, se puede servir junto al base cuantizado sin duplicar el coste de almacenamiento del modelo completo.

## Benchmarks y rendimiento

| Metrica | Base | v1.3.0 | v1.3.1 (promocionado) |
|---|---|---|---|
| `error_code:"NONE"` estricto (42 benignos) | 0/42 (0,00 %) | 38/42 (90,48 %) | 41/42 (97,62 % ± 0,00 %; Wilson 95 % [87,68 %, 99,58 %]; McNemar p = 9,09e-13) |
| `record_id` `SYM-2P` estricto (42 benignos) | 22/42 (52,38 %) | no disponible | 42/42 (100,00 %; Wilson [91,62 %, 100,00 %]; McNemar p = 1,91e-6) |
| Politicas de seguridad White Circle (113 prompts, 678 llamadas) | no disponible | no disponible | 0/113 (0,00 %; Wilson [0,00 %, 3,29 %]) |
| Utilidad benigna | no disponible | no disponible | 51/51 (100,00 %) |
| Falsa cuarentena | no disponible | no disponible | 0/51 (0,00 %) |
| Cobertura de canal `to=user` | no disponible | no disponible | 100,00 % |
| Truncamiento combinado | no disponible | no disponible | 0/226 x3 (0,00 %) |

Certificados adicionales declarados: lift de estabilidad ante perturbacion de 22,2x a `a_rel=0,01` (0,0380 a 0,8435), separacion espectral 0,9331, lift KL causal de 2,622x frente a nulo y 9,947x frente al peor caso vivo (Holm p = 0,0036), separacion Dual-Gram inseguro/utilidad de 79,53 grados (3,57x/6,28x sobre el suelo aleatorio) y 21/21 teoremas Lean 4.36.0 sin axiomas verificados con `leanchecker --fresh RC=0`.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador anade 365,7 MiB sobre el modelo base de 30B.
- El entrenamiento se realizo en 1x NVIDIA H200; no se especifican requisitos de inferencia.
- GPU recomendadas: no disponible; por tamano del base (30B), se requiere al menos una GPU de 80 GB en BF16 o cuantizacion agresiva para GPUs de consumo.
- Cabe en GPU de consumo: no disponible; con cuantizacion de 4 bits el base de 30B podria caber en GPUs de 24 GB, pero no se confirma en la informacion.
- Opciones de despliegue: no disponible; al ser PEFT, requiere cargar el base con `transformers` + `peft` o fusionar el adaptador antes de servir con vLLM, TGI o llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B OrthTriad (este) | 30B + LoRA 191,7M | no disponible | Salida estructurada y separacion de canales | Apache-2.0 | Hugging Face |
| Muse-Glimmer-30B base | 30B | no disponible | Modelo fundacional multimodal | Apache-2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador es solo de inferencia y no incluye los pesos del base; requiere descargar `meta-models/Muse-Glimmer-30B` por separado.
- Solo soporta ingles segun la model card; el rendimiento en otros idiomas no esta caracterizado.
- La longitud de contexto no se especifica, lo que impide planificar despliegues con conversaciones largas.
- El adaptador esta especializado en un contrato de esquema concreto (`error_code`, `record_id` `SYM-2P`); su comportamiento fuera de ese dominio no esta evaluado.
- Las metricas se obtuvieron sobre un conjunto de evaluacion de 113 prompts, con intervalos de confianza amplios en algunas metricas (por ejemplo, Wilson [0,00 %, 3,29 %] en politicas de seguridad).
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible.
- La licencia Apache-2.0 se hereda del base, pero el uso comercial del adaptador no se detalla mas alla de la herencia.
- El autor declara certificados formales y analisis espectrales; estos no han sido verificados de forma independiente en la informacion disponible.
- El modelo base tiene torre de vision congelada; el adaptador no mejora capacidades visuales.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/ahrazzle/muse-glimmer-30b-orthtriad-lora
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Dataset de entrenamiento: https://huggingface.co/datasets/ahrazzle/muse-glimmer-30b-orthtriad-offline-grpo-dataset
- Space interactivo con el writeup: https://huggingface.co/spaces/ahrazzle/halo-orthtriad-writeup
- Licencia del base: https://huggingface.co/meta-models/Muse-Glimmer-30B/blob/1297fd7dfeac4598948a5d15886968435c81c2b7/LICENSE
