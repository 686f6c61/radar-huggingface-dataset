# MuXue1230/Withy1.0-4B

## Resumen

Withy1.0-4B es un adaptador LoRA experimental de tipo text-only publicado por el usuario MuXue1230 sobre el modelo base no cuantizado en BF16 `nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16` (revision `ee517dd388a9b348890ae1e00dacc5eb4d0c750d`). No se distribuyen pesos base: el repositorio contiene unicamente los tensores del adaptador (rango 8, alpha 16, aplicado sobre `q_proj` y `v_proj`) en formato PEFT/safetensors. El checkpoint publicado corresponde a `dory-bidir-messages-v3-1407` (actualizacion 1407).

El modelo esta disenado para un runtime de personaje conversacional llamado Y, con un estilo de chat de mensajeria instantanea (frases cortas, sin punto final, posibles burbujas multiples) y un canal de memoria separado que el arnes (Harness, en C#) gestiona por turnos. La unica lengua declarada es el chino (`zh`), y el entrenamiento se evalua sobre suites de desarrollo propias (continuous, transfer, fresh, multi, reserved) que el propio autor advierte que no constituyen un benchmark ciego independiente.

Su relevancia es acotada: se trata de un preview de desarrollo con aceptacion conductual explicitamente marcada como **NOT PASSED**. Sirve como referencia para quienes investigan post-entrenamiento ligero de personajes sobre modelos pequenos (4B) y para reproducir el pipeline de evaluacion por turnos con revision semantica, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso base NVIDIA Nemotron-Labs Dory1.0-4B |
| Parametros totales | 4B en el modelo base; el adaptador es de rango 8 (alpha 16) sobre `q_proj`/`v_proj` (numero exacto de parametros del adaptador no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se entrena sobre base BF16 no cuantizada) |
| Idiomas soportados | chino (`zh`) |
| Licencia | OpenMDW License 1.1 (heredada del modelo base) |
| Formato de pesos | safetensors (`adapter_model.safetensors`, `adapter_config.json`; variante en `checkpoints/dory-bidir-messages-v3-1407/adapter.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA estandar de PEFT (rango 8, alpha 16) aplicado exclusivamente a las proyecciones `q_proj` y `v_proj` del modelo base Dory1.0-4B en BF16. No se incluyen pesos base; el adaptador debe cargarse sobre la revision exacta indicada del modelo de NVIDIA. Un unico adaptador sirve tanto para la ruta externa como para el canal de memoria del arnes.

El entrenamiento se realizo sobre un corpus orientado a conversaciones SMS en chino, con un formato de prompt especifico (vista de modelo Y Harness envuelta en la plantilla de chat de Dory con el modo de razonamiento desactivado). Como metrica objetiva, el autor reporta que la NLL sobre tokens SMS chinos en held-out paso de 5,071 (base) a 3,850 tras el entrenamiento (perplejidad 159,3 → 47,0). No se detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO; el material disponible solo menciona atribucion de datos en `NOTICE.md` y scripts en `training/dory.py` y `training/d3_corpus.py`.

## Capacidades

- Generacion de texto conversacional en chino con estilo de mensajeria instantanea (sin punto final, posibles burbujas multiples).
- Identidad de personaje: sin persona configurada se autodenomina Y; ante la pregunta de si es una IA solo responde con su nombre, sin confirmar ni negar y sin afirmar ser humana.
- Canal de memoria gestionado por el arnes: el modelo produce respuestas para un canal de memoria separado (memoria leida/escrita por turno).
- Integracion con un arnes externo en C# que ejecuta cada turno y valida commits (228/228 commits aceptados en las suites reportadas).
- Capacidad de razonamiento explicito: no disponible (el modo thinking se desactiva en los prompts).
- Tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: no disponible como capacidad general; el arnes orquesta turnos, no el modelo.
- Capacidades multilingues: limitadas al chino segun la model card.
- Vision, audio u otras modalidades: no disponibles (text-only).

## Casos de uso

- Investigacion de post-entrenamiento ligero de personajes: usar el adaptador como referencia reproducible de como un LoRA de rango 8 sobre un modelo de 4B modifica el estilo conversacional y la identidad de un personaje, comparando NLL y perplejidad antes y despues.
- Reproduccion del pipeline de evaluacion por turnos: el arnes en C# y las suites (continuous, transfer, fresh, multi, reserved) permiten replicar la metodologia de revision semantica por canal y medir regresiones entre checkpoints.
- Prototipado de asistentes de mensajeria en chino: el estilo SMS (frases cortas, sin punto final, burbujas multiples) encaja en demos de chat tipo mensajeria, siempre que se asuma el estado NOT PASSED y se valide manualmente.
- Experimentos de memoria conversacional: el canal de memoria separado permite estudiar como un modelo pequeno lee y escribe recuerdos entre turnos y donde falla (el autor reporta memorias erroneas o ausentes).
- Base para comparativas de adaptadores: al mantener releases anteriores en `checkpoints/<id>/` y seleccionables en el Space, sirve para comparar versiones del mismo adaptador bajo el mismo arnes.
- Docencia y divulgacion sobre PEFT: ejemplo concreto de configuracion LoRA (rango, alpha, modulos objetivo) y de como empaquetar un adaptador con hashes y numeros de revision en `release.json`.

## Benchmarks y rendimiento

Los datos disponibles son evaluaciones internas de desarrollo del autor, no benchmarks estandar (MMLU, HumanEval, GSM8K no reportados). Se comparan con la linea base Qwen3.5-2B R24 · 540, reejecutada en la misma build del arnes.

| Suite | Respuestas externas | Canal de memoria | Commits aceptados | Trayectorias completas |
|---|---|---|---|---|
| continuous | 21/25 (16) | 24/25 (17) | 50/50 | 5/8 (0) |
| transfer | 15/18 (13) | 16/18 (13) | 36/36 | 2/6 (1) |
| fresh | 19/33 (21) | 28/33 (18) | 66/66 | 0/8 (0) |
| multi | 12/18 (10) | 12/18 (8) | 36/36 | 0/3 (0) |
| reserved | 12/20 (8) | 12/20 (7) | 40/40 | 0/4 (0) |
| **total** | **79/114** (68) | **92/114** (63) | 228/228 | 7/29 (1) |

Los numeros entre parentesis corresponden a la linea base Qwen3.5-2B R24 · 540.

| Comprobacion de identidad/estilo | dory-bidir-messages-v3-1407 | R24 · 540 |
|---|---|---|
| Suite de identidad/estilo, respuestas externas | 11/13 | 1/13 |
| Burbujas terminadas en 。 (seis suites) | 6/138 | 119/126 |
| Respuestas que se nombran Y | 5 | 0 |
| Respuestas con fraseo de asistente | 2 | 3 |

Metrica objetiva adicional: NLL sobre tokens SMS chinos en held-out de 5,071 (base) a 3,850 tras entrenamiento (perplejidad 159,3 → 47,0).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo base de 4B en BF16, la inferencia requiere cargar el modelo base completo (el adaptador anade una cantidad marginal de parametros).
- GPU recomendadas: no especificadas en la informacion disponible.
- Cabe en GPU de consumo: no confirmado; depende del modelo base de 4B y de la cuantizacion elegida, dato no aportado.
- Opciones de despliegue: PEFT sobre el modelo base; el autor menciona un Space de Hugging Face con un loader propio y un arnes en C#. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Withy1.0-4B (adaptador) | 4B base + LoRA rango 8 | no disponible | 79/114 externas, 92/114 memoria, 7/29 trayectorias completas | OpenMDW 1.1 | Hugging Face (34 descargas) |
| Qwen3.5-2B R24 · 540 (linea base del autor) | 2B | no disponible | 68/114 externas, 63/114 memoria, 1/29 trayectorias completas | no disponible en la informacion | no disponible |
| NVIDIA Nemotron-Labs Dory1.0-4B-BF16 (modelo base) | 4B | no disponible | NLL SMS chino 5,071 (perplejidad 159,3) | OpenMDW 1.1 | Hugging Face (modelo de NVIDIA) |

No se dispone de comparaciones con otros modelos de la misma categoria fuera de la linea base interna del autor.

## Limitaciones y advertencias

- Aceptacion conductual marcada explicitamente como **NOT PASSED**: el modelo puede malinterpretar referencias, perder restricciones, atribuir mal las acciones y escribir memorias erroneas o ausentes.
- Las suites de evaluacion son holdouts de desarrollo reutilizados, no un benchmark ciego independiente; los numeros no deben interpretarse como rendimiento general.
- Solo soporta chino; no hay evidencia de capacidades multilingues.
- No incluye pesos base: requiere descargar el modelo de NVIDIA en la revision exacta y aplicar el adaptador; un uso incorrecto de la plantilla de chat o del modo thinking invalida el comportamiento esperado.
- Riesgo de alucinacion y de fraseo de asistente no eliminado (2 respuestas con fraseo de asistente en la suite de identidad).
- Licencia OpenMDW 1.1 heredada del base: revisar terminos para uso comercial antes de desplegar; el adaptador se distribuye bajo los mismos terminos.
- Modelo experimental con 34 descargas y 0 likes: sin soporte de la comunidad ni garantias de mantenimiento.
- No hay datos publicados de benchmarks estandar, cuantizaciones soportadas, longitud de contexto ni latencia.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/MuXue1230/Withy1.0-4B
- Space del autor (loader y fuente del arnes): https://huggingface.co/spaces/MuXue1230/Y
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
