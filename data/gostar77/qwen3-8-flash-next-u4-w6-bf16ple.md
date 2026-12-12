# gostar77/qwen3.8-flash-next-u4-w6-bf16ple

## Resumen

Qwen3.8-Flash-Next U4/W6NL BF16-PLE es una cuantizacion de 170,42 GiB en formato Radiance RAD2 del checkpoint BF16 de Qwen3.8-Flash-Next, un modelo de la familia Qwen con arquitectura hibrida que combina atencion y componentes SSM (se deduce de los tensores `attn_qg`/`ssm_inz` presentes en la receta). El artefacto lo publica el usuario gostar77 en Hugging Face bajo la libreria Radiance, no el equipo oficial de Qwen, y contiene 51.489 tensores de pesos.

El modelo resuelve el problema de desplegar un modelo de gran tamano con un coste de memoria sensiblemente menor que su checkpoint BF16 original, manteniendo una fidelidad de distribucion de siguiente token alta (92,04% de acuerdo top-1 y divergencia KL media de 0,11061 frente a la referencia BF16). La cuantizacion es mixta: U4-trellis en las puertas y proyecciones up de los expertos, W6NL con grupos de 64 en las proyecciones down de los expertos, U5-trellis en `attn_qg`/`ssm_inz`, BF16 para PLE y vision, y BF16 protegido en los expertos criticos.

Es relevante para quienes necesitan ejecutar Qwen3.8-Flash-Next en infraestructura con menos VRAM sin renunciar a codigo, matematicas y tool calling: la media macro en HumanEval, MATH-500 y BFCL v3 simple es del 88,18%. Requiere Radiance 2.2.0 o superior (el soporte U4-trellis con down W6NL esta fusionado en `main`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida (atencion + SSM), derivada de Qwen3.8-Flash-Next; cuantizacion Radiance RAD2 |
| Parametros totales | no disponible (el repo ocupa 183,0 GB; el artefacto pesa 170,42 GiB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | U4-trellis (gate/up de expertos), W6NL grupo-64 (down de expertos), U5-trellis (`attn_qg`/`ssm_inz`), BF16 (PLE, vision, expertos protegidos) |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 |
| Formato de pesos | Radiance RAD2 (`.rad`), con receta `.recipe` |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura hibrida que mezcla mecanismos de atencion con bloques de espacio de estados (SSM), a juzgar por los tensores `attn_qg` y `ssm_inz` que la receta cuantiza con U5-trellis. La cuantizacion se aplica sobre el checkpoint BF16 original y produce 51.489 pesos en un unico artefacto `.rad`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

La innovacion tecnica principal es el esquema de cuantizacion mixta Radiance RAD2: los expertos usan U4-trellis en las proyecciones gate/up y W6NL con grupos de 64 en las down, mientras que PLE, vision y un subconjunto de expertos protegidos permanecen en BF16. La receta `qwen4exp-u4-w6nl-bf16ple.recipe` describe los ajustes de calibracion, aunque sus "Grams" originales de calibracion no se incluyen en el repositorio. El soporte de este esquema esta fusionado en Radiance `main` desde la version 2.2.0.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con modo de pensamiento extendido ("xhigh thinking") empleado en la evaluacion.
- Generacion de codigo: 147/164 en HumanEval (89,6%).
- Razonamiento matematico: 427/500 en MATH-500 (85,4%).
- Tool calling y function calling: 358/400 en BFCL v3 simple (89,5%).
- Capacidades de vision, dado que el artefacto conserva los pesos de vision en BF16.
- Soporte de decodificacion especulativa y MTP en el modelo base (desactivados durante la evaluacion).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de codigo en produccion: con un 89,6% en HumanEval, el modelo es adecuado para autocompletado, refactorizacion y generacion de tests dentro de pipelines de CI/CD, integrado mediante tool calling.
- Asistentes de razonamiento matematico: el 85,4% en MATH-500 permite usarlo en tutoria automatica, verificacion de derivaciones y resolucion de problemas paso a paso con modo de pensamiento extendido.
- Agentes con function calling: el 89,5% en BFCL v3 simple lo hace viable para orquestacion de herramientas, consultas a APIs y flujos multi-paso en entornos de automatizacion.
- Analisis de documentos con vision: al mantener los pesos de vision en BF16, puede procesar imagenes y documentos escaneados en tareas de extraccion y resumen.
- Despliegue en infraestructura con VRAM limitada: la cuantizacion reduce el peso a 170,42 GiB frente al BF16 original, permitiendo servir el modelo en nodos multi-GPU de gama alta con menor coste.
- Investigacion sobre cuantizacion: la receta y los artefactos de evaluacion (KL por posicion, resumenes de tareas) sirven como referencia para estudiar la fidelidad de esquemas U4/W6NL en modelos hibridos.

## Benchmarks y rendimiento

Evaluacion con KV en BF16, sin decodificacion especulativa ni MTP, decodificacion greedy, pensamiento "xhigh" y limite de 4.096 tokens de generacion. 1.064 prompts completados sin errores.

| Tarea | Resultado | IC 95% |
|---|---:|---:|
| HumanEval | 147/164 (89,6%) | 84,8–93,9% |
| MATH-500 | 427/500 (85,4%) | 82,2–88,4% |
| BFCL v3 simple | 358/400 (89,5%) | 86,5–92,5% |
| Media macro por tarea | 88,18% | 85,98–90,21% |

Comparacion de distribucion sobre vocabulario completo (106.851 posiciones, 64 documentos empaquetados):

| Metrica | U4/W6NL | Referencia BF16 |
|---|---:|---:|
| Divergencia KL media | 0,11061 | — |
| Acuerdo top-1 | 92,04% | — |
| Perplejidad | 5,08875 | 5,13328 |
| Ratio de PPL | 0,99133 | 1,00000 |

El intervalo del ratio de PPL (0,96193–1,02124) incluye 1, por lo que la mejora de perplejidad no es concluyente. 65 respuestas alcanzaron el limite de 4.096 tokens (18 en HumanEval, 47 en MATH-500).

## Requisitos de hardware

- VRAM estimada: el artefacto pesa 170,42 GiB, por lo que la inferencia requiere al menos esa cantidad de memoria, mas la cache KV y overhead del runtime.
- No cabe en ninguna GPU de consumo individual (RTX 4090 con 24 GB, RTX 5090 con 32 GB); requiere configuracion multi-GPU.
- GPU recomendadas: nodos con multiples A100 (80 GB), H100 (80 GB) o H200; por ejemplo, 3x H100 80 GB para cubrir los 170,42 GiB con margen para cache KV.
- Opciones de despliegue: exclusivamente Radiance 2.2.0 o superior (formato `.rad`), con soporte de decodificacion especulativa y KV en i8 en el path de servicio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-Flash-Next U4/W6NL BF16-PLE | no disponible (170,42 GiB) | no disponible | 89,6% | 85,4% | Qwen Community 1.0 | Hugging Face (Radiance) |
| Qwen3.8-Flash-Next BF16 (referencia) | no disponible | no disponible | no disponible | no disponible | Qwen Community 1.0 | checkpoint original |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de otros modelos comparables en la informacion proporcionada; la unica referencia cuantitativa es el checkpoint BF16 del mismo modelo, del que solo se conoce la perplejidad (5,13328) y el acuerdo top-1 frente a la cuantizacion.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: divergencia KL media de 0,11061 y 7,96% de desacuerdo top-1 frente a BF16.
- El intervalo de confianza del ratio de PPL incluye 1, por lo que no puede afirmarse una mejora de perplejidad.
- Las evaluaciones usan KV en BF16 y desactivan MTP y especulacion, por lo que no miden el path real de servicio con KV i8 y decodificacion especulativa.
- 65 de las 1.064 respuestas alcanzaron el limite de 4.096 tokens, lo que puede indicar truncamientos en tareas de razonamiento largo.
- Los "Grams" de calibracion originales no se incluyen en el repositorio, lo que dificulta reproducir exactamente el proceso de cuantizacion.
- La licencia Qwen Community License 1.0 impone restricciones de uso comercial que deben revisarse antes de produccion; el campo `license` del repo figura como "other".
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico de esta cuantizacion.
- El modelo no es una publicacion oficial de Qwen; es una cuantizacion de terceros (gostar77) y su mantenimiento depende de ese autor.
- El repositorio tiene solo 13 descargas y 3 likes, por lo que la validacion comunitaria es muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gostar77/qwen3.8-flash-next-u4-w6nl-bf16ple
- Receta de cuantizacion: `qwen4exp-u4-w6nl-bf16ple.recipe` (incluida en el repositorio)
- Artefacto del modelo: `qwen3.8-flash-next-u4-w6-bf16ple.rad`
- Resumen de evaluacion de tareas: `evaluation/task-ranking-summary.json`
- Resumen de KL sobre vocabulario completo: `evaluation/full-vocab-kld-summary.json` y `evaluation/full-vocab-kld-score.json`
- Licencia: `LICENSE` (Qwen Community License 1.0)
