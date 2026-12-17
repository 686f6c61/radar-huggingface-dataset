# jello-diffusion/jello-scale-rae-dit-9.8b

## Resumen

JELLO para Scale-RAE DiT-9.8B es un checkpoint de ajuste fino por preferencias humanas sobre el modelo de generacion texto-a-imagen Scale-RAE DiT-9.8B, desarrollado por jello-diffusion. El metodo JELLO (Jointly Evolving Loops via Lamarckian Optimization) alinea Diffusion Transformers (DiT) preentrenados con recompensas de preferencia humana evolucionando conjuntamente esquemas de bucles (loops) especificos por paso y bloque, junto con adaptadores ligeros NoRA y puertas residuales por bucle que se heredan entre generaciones.

El modelo emplea una arquitectura de Diffusion Transformer de 32 bloques (LightningDiT) con acondicionamiento textual mediante un LLM Qwen de 7B y un espacio latente RAE basado en SigLIP2. La generacion se realiza en 11 llamadas al denoiser (12 puntos de flujo) con 452 llamadas a bloque por muestra y un coste de 35,3 TMACs, lo que reduce drasticamente el computo frente a alternativas como Loop Guidance (1840 llamadas a bloque). En inferencia no requiere modelo de recompensa, busqueda ni reranking de muestras: solo una pasada hacia delante con el esquema y los pesos adaptados aprendidos.

Su relevancia radica en que mejora el rendimiento del backbone base en DPG-Bench (83,85 frente a 80,81) con menos llamadas a bloque, y compite con configuraciones mucho mas costosas en terminos de computo manteniendo una resolucion de 224x224 y precision FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (LightningDiT, 32 bloques) con acondicionamiento textual Qwen 7B y espacio latente RAE (SigLIP2) |
| Parametros totales | 9,8B (segun el identificador del modelo; desglose no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint en FP32) |
| Idiomas soportados | No disponibles |
| Licencia | CC BY-NC 4.0 para las contribuciones JELLO; terminos upstream para las bases congeladas (jello-cc-by-nc-4.0-upstream-bases) |
| Formato de pesos | Checkpoint PyTorch (learned_states/ con schedule.json y state.json); tamano del repo 1,6 GB |

## Arquitectura y entrenamiento

El modelo parte del backbone Scale-RAE DiT-9.8B de nyu-visionx, un Diffusion Transformer de 32 bloques (LightningDiT) que opera en el espacio latente RAE de SigLIP2 y recibe acondicionamiento textual de un LLM Qwen de 7B. Sobre esta base, JELLO introduce adaptadores NoRA con parametrizacion de rango externo 192 y rango interno 4 (dimensión interna 48), puertas por bucle y offsets AdaLN. El entrenamiento evoluciona conjuntamente los esquemas de bucle especificos por paso y bloque mediante optimizacion lamarckiana, heredando los adaptadores y puertas entre generaciones.

La inferencia se ejecuta en 11 pasos de denoising (12 puntos de flujo) con 452 llamadas a bloque por muestra y 35,3 TMACs con adaptadores fusionados. No usa classifier-free guidance (CFG = 1,0) por defecto, aunque soporta Loop Guidance con g=6 (740 llamadas a bloque). El checkpoint se distribuye en FP32 y el hash SHA-256 de los tensores del adaptador es `ced7b96396e61ae04d2c20a21fd2c331dbbe3ca59b1b3cca0bc0a5caf611eb0c`.

## Capacidades

- Generacion de imagenes texto-a-imagen a resolucion 224x224 en espacio latente RAE (SigLIP2).
- Acondicionamiento textual mediante LLM Qwen 7B, lo que permite prompts descriptivos complejos.
- Generacion con esquema de bucles aprendido que reduce llamadas a bloque (452 por muestra) frente a configuraciones densas.
- Soporte de Loop Guidance opcional (g=6) para mejorar la calidad a costa de mas computo (740 llamadas a bloque).
- Inferencia en una sola pasada sin modelo de recompensa, busqueda ni reranking de muestras.
- Control por semilla para reproducibilidad (ejemplo de la model card con seed 2047).
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo de razonamiento.

## Casos de uso

- Generacion de imagenes de concepto para diseno: el modelo produce imagenes 224x224 a partir de prompts descriptivos con un coste de 35,3 TMACs por muestra, adecuado para iterar rapidamente sobre ideas visuales en fase de exploracion.
- Prototipado de ilustraciones para interfaces: con 452 llamadas a bloque por muestra y sin necesidad de reranking, se puede integrar en pipelines de generacion por lotes con latencia predecible.
- Investigacion en alineacion de modelos de difusion: el checkpoint sirve como referencia reproducible del metodo JELLO, con esquemas y estados exportados (schedule.json, state.json) para analizar el efecto de los bucles aprendidos.
- Evaluacion comparativa de metodos de alineacion: al incluir configuraciones base, Dense Token Loop, Loop Guidance y adaptadores NoRA, permite reproducir las comparativas de DPG-Bench, ImageReward, HPSv3, PickScore y GenEval.
- Generacion condicionada por semilla en entornos de test: la reproducibilidad por seed facilita pruebas de regresion visuales en integracion continua.
- Experimentos academicos con Loop Guidance: la variante g=6 (740 llamadas a bloque) permite estudiar el compromiso entre calidad y computo en un mismo checkpoint sin cambiar de pesos.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluados en DPG-Bench, HPDv3 con subconjunto balanceado de 1200 prompts para ImageReward/HPSv3/PickScore, GenEval y GenEval 2 a 512 px reescalado):

| Metodo | Pasos (T) | Llamadas a bloque | TMACs | DPG ↑ | ImageReward ↑ | HPSv3 ↑ | PickScore ↑ | GenEval ↑ | GenEval 2 (AM / GM) ↑ |
|---|---|---|---|---|---|---|---|---|---|
| Base (sin loop, block-matched) | 15 | 480 | 37,5 | 80,81 | 0,546 | 7,44 | 21,00 | 0,528 | 0,584 / 0,156 |
| Dense Token Loop | 25 | 1424 | 111,1 | 82,55 | 0,755 | 8,88 | 21,33 | 0,619 | 0,641 / 0,161 |
| Loop Guidance (g=6) | 25 | 1840 | 143,7 | 82,55 | 0,788 | 9,12 | 21,24 | 0,641 | 0,648 / 0,147 |
| Solo adaptadores (NoRA) | 15 | 480 | 37,5 | 81,57 | 1,028 | 10,99 | 21,53 | 0,564 | 0,615 / 0,164 |
| JELLO (este checkpoint) | 11 | 452 | 35,3 | 83,85 | 0,990 | 10,87 | 21,50 | 0,593 | 0,630 / 0,169 |
| JELLO + Loop Guidance (g=6) | 11 | 740 | 57,8 | 84,22 | 1,050 | 11,19 | 21,55 | 0,644 | 0,660 / 0,167 |

Segun la model card, JELLO supera a Loop Guidance en DPG-Bench (83,85 frente a 82,55) con un 75% menos de llamadas a bloque (452 frente a 1840).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint se distribuye en FP32 con un tamano de repo de 1,6 GB, mas los pesos base de Scale-RAE DiT-9.8B y el decoder SigLIP2 que se descargan automaticamente.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el ejemplo de la API usa `device="cuda"` sin especificar modelo de GPU.
- Opciones de despliegue: scripts CLI (`scripts/infer.py`) y API Python (`JelloInference.from_checkpoint`), con entorno instalado mediante `uv` y el grupo `scale-rae`; requiere clonar Scale-RAE (commit `dab38002`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JELLO Scale-RAE DiT-9.8B (este) | 9,8B | 224x224; 11 pasos, 452 llamadas a bloque | DPG 83,85; ImageReward 0,990; HPSv3 10,87 | CC BY-NC 4.0 (contribuciones) + upstream | Hugging Face (jello-diffusion) |
| Scale-RAE DiT-9.8B base | 9,8B | 224x224; 15 pasos, 480 llamadas a bloque | DPG 80,81; ImageReward 0,546; HPSv3 7,44 | Terminos upstream | Hugging Face (nyu-visionx) |
| Scale-RAE DiT-9.8B + Loop Guidance | 9,8B | 224x224; 25 pasos, 1840 llamadas a bloque | DPG 82,55; ImageReward 0,788; HPSv3 9,12 | Terminos upstream | Configuracion del mismo backbone |
| Scale-RAE DiT-9.8B + solo NoRA | 9,8B | 224x224; 15 pasos, 480 llamadas a bloque | DPG 81,57; ImageReward 1,028; HPSv3 10,99 | Terminos upstream | Configuracion del mismo backbone |

No se dispone de comparativas con otros modelos de difusion de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no comercial: las contribuciones JELLO se publican bajo CC BY-NC 4.0 y las bases congeladas mantienen terminos upstream, por lo que el uso comercial requiere revisar y cumplir ambas condiciones.
- Resolucion fija de 224x224 en la configuracion documentada; no se indica soporte para resoluciones mayores.
- Precision FP32 en el checkpoint distribuido, lo que incrementa el uso de memoria frente a alternativas cuantizadas.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones idiomaticas especificas; los idiomas soportados figuran como no disponibles.
- Dependencia de un entorno de ejecucion concreto (repositorio JELLO, commit `dab38002` de Scale-RAE y `uv`), lo que anade complejidad de despliegue.
- El metodo requiere descargar pesos base y el decoder SigLIP2 adicionales, mas alla del propio checkpoint.
- No se proporcionan datos de latencia, throughput ni requisitos de VRAM verificados en produccion.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/jello-diffusion/jello-scale-rae-dit-9.8b
- Organizacion jello-diffusion (todos los checkpoints): https://huggingface.co/jello-diffusion
- Modelo base: https://huggingface.co/nyu-visionx/Scale-RAE-Qwen7B_DiT9.8B
- Decoder SigLIP2: https://huggingface.co/nyu-visionx/siglip2_decoder
- Paper (arXiv): https://arxiv.org/abs/2612.09015
- Repositorio GitHub de JELLO: https://github.com/leo-lj-zhu/jello-code
- Repositorio GitHub de Scale-RAE: https://github.com/ZitengWangNYU/Scale-RAE
- Web del proyecto: https://jello-diffusion.github.io/
- Licencia: https://huggingface.co/jello-diffusion/jello-scale-rae-dit-9.8b/blob/main/LICENSE
