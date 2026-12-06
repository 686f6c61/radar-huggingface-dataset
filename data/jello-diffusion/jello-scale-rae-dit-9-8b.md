# jello-diffusion/jello-scale-rae-dit-9.8b

## Resumen

JELLO (Jointly Evolving Loops via Lamarckian Optimization) es un checkpoint de ajuste fino sobre Scale-RAE DiT-9.8B, un modelo de difusion texto-a-imagen desarrollado por el autor jello-diffusion. El modelo base combina un backbone Diffusion Transformer (LightningDiT) de 32 bloques con condicionamiento textual mediante un LLM Qwen de 7B y generacion en el espacio latente RAE de SigLIP2. JELLO anade adaptadores NoRA ligeros, compuertas residuales por bucle y un calendario de bucles aprendido que alinea el modelo preentrenado con recompensas de preferencia humana.

La innovacion central es que JELLO optimiza conjuntamente el calendario de bucles especifico por paso y por bloque junto con los adaptadores, sin necesidad de modelo de recompensa, busqueda ni reranking de muestras en inferencia. Basta una unica pasada hacia delante con el calendario aprendido y los pesos adaptados. El resultado es un modelo que alcanza 83,85 en DPG-Bench con solo 452 llamadas a bloque y 35,3 TMACs, superando a configuraciones de bucle denso que requieren cuatro veces mas computo.

El checkpoint se distribuye con licencia MIT, en precision FP32, con resolucion de 224x224 y 11 pasos de denoising. Es relevante porque demuestra que es posible mejorar la calidad perceptiva de un DiT preentrenado reduciendo el coste computacional de inferencia, un eje critico para el despliegue de generacion de imagenes en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (LightningDiT, 32 bloques) con condicionamiento Qwen 7B y espacio latente RAE (SigLIP2) |
| Parametros totales | no disponible (el nombre indica 9.8B en el backbone DiT) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (condicionamiento textual via Qwen 7B) |
| Tipos de cuantizacion | no disponible (checkpoint distribuido en FP32) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 1,6 GB con schedule.json, state.json y learned_states/) |
| Resolucion de generacion | 224x224 |
| Pasos de denoising | 11 llamadas al denoiser (12 puntos de flujo) |
| Llamadas a bloque por muestra | 452 |
| Computo (TMACs) | 35,3 (adaptadores fusionados) |
| Guidance | Ninguno (CFG = 1.0); soporta Loop Guidance (g=6, 740 llamadas) |
| Precision | FP32 |
| Parametrizacion del adaptador | NoRA (rango externo 192, rango interno 4 / 48 dim interna) + compuertas por bucle + offsets AdaLN |

## Arquitectura y entrenamiento

El modelo se construye sobre Scale-RAE DiT-9.8B, un Diffusion Transformer de 32 bloques (LightningDiT) que opera en el espacio latente del codificador RAE basado en SigLIP2, con decodificador `nyu-visionx/siglip2_decoder`. El condicionamiento textual proviene de un LLM Qwen de 7B. La generacion usa 11 pasos de denoising con 12 puntos de flujo y 452 llamadas a bloque por muestra.

JELLO aplica un proceso de optimizacion tipo Lamarckiano que evoluciona conjuntamente el calendario de bucles (especifico por paso y por bloque) y adaptadores NoRA ligeros con compuertas residuales por bucle que se heredan entre generaciones. Los adaptadores usan rango externo 192 y rango interno 4 con 48 dimensiones internas, mas offsets AdaLN. El entrenamiento alinea el modelo con recompensas de preferencia humana sin requerir modelo de recompensa en inferencia. No se dispone de informacion sobre el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de imagenes texto-a-imagen a 224x224 con 11 pasos de denoising.
- Alineacion con preferencias humanas mediante adaptadores NoRA y calendario de bucles aprendido.
- Inferencia sin modelo de recompensa, busqueda ni reranking: una sola pasada hacia delante.
- Soporte de Loop Guidance (g=6) para mayor calidad a costa de mas computo (740 llamadas a bloque).
- Condicionamiento textual mediante LLM Qwen 7B (comprension de prompts complejos).
- Generacion determinista con semilla configurable (reproducibilidad prompt + seed).
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo thinking.

## Casos de uso

- Generacion de ilustraciones conceptuales: el modelo produce imagenes a partir de prompts descriptivos complejos (por ejemplo, escenas con multiples elementos) con 11 pasos, adecuado para bocetos rapidos y exploracion de ideas en estudios de diseno.
- Prototipado de assets para videojuegos: a 224x224 y con 452 llamadas a bloque, permite generar variaciones de personajes u objetos con semilla fija para mantener consistencia entre iteraciones.
- Generacion de imagenes en pipelines de bajo presupuesto computacional: sus 35,3 TMACs y la ausencia de CFG lo hacen viable en entornos con GPUs modestas donde un DiT denso con bucle seria prohibitivo.
- Investigacion en alineacion de modelos generativos: sirve como referencia reproducible (SHA-256 del tensor de adaptadores publicado) para estudiar optimizacion de calendarios de bucles y adaptadores NoRA.
- Generacion condicionada por prompts largos y detallados: el condicionamiento Qwen 7B permite interpretar descripciones extensas, util para ilustracion editorial o generacion de escenas narrativas.
- Experimentacion con Loop Guidance: la misma checkpoint permite activar la variante g=6 para comparar calidad frente a coste (740 frente a 452 llamadas), util en evaluacion de trade-offs calidad/computo.
- Generacion de datasets sinteticos de imagenes etiquetadas: con semilla controlada y resolucion fija, se pueden producir lotes reproducibles para entrenamiento de clasificadores o modelos de vision.

## Benchmarks y rendimiento

| Metodo | Pasos (T) | Llamadas a bloque | TMACs | DPG ↑ | ImageReward ↑ | HPSv3 ↑ | PickScore ↑ | GenEval ↑ | GenEval 2 (AM / GM) ↑ |
|---|---|---|---|---|---|---|---|---|---|
| Base (sin bucle, block-matched) | 15 | 480 | 37,5 | 80,81 | 0,546 | 7,44 | 21,00 | 0,528 | 0,584 / 0,156 |
| Dense Token Loop | 25 | 1424 | 111,1 | 82,55 | 0,755 | 8,88 | 21,33 | 0,619 | 0,641 / 0,161 |
| Loop Guidance (g=6) | 25 | 1840 | 143,7 | 82,55 | 0,788 | 9,12 | 21,24 | 0,641 | 0,648 / 0,147 |
| Solo adaptadores (NoRA) | 15 | 480 | 37,5 | 81,57 | 1,028 | 10,99 | 21,53 | 0,564 | 0,615 / 0,164 |
| JELLO (este checkpoint) | 11 | 452 | 35,3 | 83,85 | 0,990 | 10,87 | 21,50 | 0,593 | 0,630 / 0,169 |
| JELLO + Loop Guidance (g=6) | 11 | 740 | 57,8 | 84,22 | 1,050 | 11,19 | 21,55 | 0,644 | 0,660 / 0,167 |

Evaluado en DPG-Bench, HPDv3 (subconjunto balanceado de 1200 prompts para ImageReward / HPSv3 / PickScore), GenEval y GenEval 2 (upsampling a 512 px). JELLO supera a Loop Guidance en DPG-Bench (83,85 frente a 82,55) con un 75% menos de llamadas a bloque (452 frente a 1840).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint se distribuye en FP32 y el repo ocupa 1,6 GB, pero el backbone DiT-9.8B y el LLM Qwen 7B requieren memoria adicional considerable.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano del backbone y el condicionamiento Qwen 7B se espera necesidad de GPUs de datacenter (A100, H100) o consumer de gama alta con suficiente VRAM.
- Cabe en consumer GPU: no confirmado; la combinacion DiT-9.8B + Qwen 7B en FP32 probablemente excede GPUs consumer habituales.
- Opciones de despliegue: scripts de inferencia propios (`scripts/infer.py`), API Python (`JelloInference`), entorno `scale-rae` instalado con `uv`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; se conoce el coste computacional (35,3 TMACs, 452 llamadas a bloque) pero no medidas de tiempo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | DPG | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JELLO (este checkpoint) | DiT-9.8B + Qwen 7B | 224x224, 11 pasos | 83,85 | MIT | Hugging Face (jello-diffusion) |
| Scale-RAE DiT-9.8B (base) | DiT-9.8B + Qwen 7B | 224x224 | 80,81 (block-matched) | no disponible | Hugging Face (nyu-visionx) |
| Dense Token Loop (variante) | DiT-9.8B + Qwen 7B | 224x224, 25 pasos | 82,55 | no disponible | misma familia |
| Loop Guidance (variante) | DiT-9.8B + Qwen 7B | 224x224, 25 pasos | 82,55 | no disponible | misma familia |

Las alternativas comparables dentro de la informacion disponible son variantes del mismo backbone Scale-RAE; no se proporcionan datos de otros modelos texto-a-imagen de la competencia.

## Limitaciones y advertencias

- Resolucion limitada a 224x224; no se documenta soporte de resoluciones mayores en este checkpoint.
- El checkpoint se distribuye en FP32, lo que incrementa los requisitos de memoria frente a alternativas cuantizadas.
- No se dispone de informacion sobre sesgos del modelo ni sobre la composicion del dataset de entrenamiento, lo que impide evaluar riesgos de sesgo demografico o cultural.
- Riesgo de alucinacion visual y de fidelidad limitada al prompt, comun en modelos de difusion; no se han publicado metricas de fidelidad semantica especificas mas alla de DPG y GenEval.
- Idiomas soportados no documentados; el condicionamiento depende de Qwen 7B, pero no se confirma el rendimiento multilingue.
- La licencia MIT permite uso comercial, pero el modelo base y el decodificador tienen sus propias condiciones que deben verificarse.
- El paper, el repositorio GitHub y la web del proyecto figuran como "coming soon", por lo que faltan detalles de entrenamiento y reproducibilidad.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es un checkpoint reciente sin validacion comunitaria.
- No se documentan capacidades de tool calling, agentes ni multi-step reasoning; es exclusivamente texto-a-imagen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jello-diffusion/jello-scale-rae-dit-9.8b
- Coleccion de checkpoints JELLO: https://huggingface.co/JELLO-Loop-DiTs
- Modelo base Scale-RAE DiT-9.8B: https://huggingface.co/nyu-visionx/Scale-RAE-Qwen7B_DiT9.8B
- Decodificador SigLIP2: https://huggingface.co/nyu-visionx/siglip2_decoder
- Repositorio Scale-RAE (GitHub): https://github.com/ZitengWangNYU/Scale-RAE
- Paper: no disponible (anunciado como "coming soon")
- GitHub de JELLO: no disponible (anunciado como "coming soon")
- Web del proyecto: no disponible (anunciada como "coming soon")
- Referencia arXiv citada en tags: arxiv:2408.13296
