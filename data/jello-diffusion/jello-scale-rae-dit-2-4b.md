# jello-diffusion/jello-scale-rae-dit-2.4b

## Resumen

JELLO (Jointly Evolving Loops via Lamarckian Optimization) para Scale-RAE DiT-2.4B es un checkpoint de ajuste fino por preferencias humanas para un Diffusion Transformer (DiT) de generacion texto-a-imagen. Lo publica el colectivo jello-diffusion sobre el backbone `nyu-visionx/Scale-RAE-Qwen1.5B_DiT2.4B`, que combina un codificador de texto Qwen 1.5B con un DiT de 2.4B parametros que opera en el espacio latente de un autoencoder de Scale-RAE basado en SigLIP2.

La innovacion del metodo es que, en lugar de alinear el modelo con un reward model en tiempo de inferencia (busqueda, reranking o guiado por clasificador), JELLO aprende directamente una programacion de bucles (loop schedule) especifica por paso y por bloque, junto con adaptadores ligeros NoRA y compuertas residuales por bucle que se heredan entre generaciones. El resultado es un modelo que genera en una sola pasada, sin CFG (guidance 1.0), con 11 pasos de denoising y 468 llamadas a bloque por muestra.

Es relevante porque consigue mejoras sustanciales en metricas de preferencia humana (ImageReward 1.000, HPSv3 10.82) frente al modelo base (0.409 y 6.40 respectivamente) reduciendo ademas el coste computacional (9.21 TMACs frente a 9.46 del base con bloques emparejados). El checkpoint se distribuye bajo licencia MIT y esta pensado para investigacion y despliegue de generacion de imagenes a 224x224.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (LightningDiT) con backbone Scale-RAE; 32 bloques; espacio latente RAE (SigLIP2) |
| Parametros totales | 2.4B (DiT) + Qwen 1.5B (codificador de texto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condicionamiento por prompt de texto, sin ventana declarada) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en FP32) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptadores NoRA en FP32) + `schedule.json` y `state.json` |
| Resolucion de generacion | 224x224 |
| Pasos de denoising | 11 llamadas al denoiser (12 puntos de flujo) |
| Llamadas a bloque por muestra | 468 |
| Compute (TMACs) | 9.21 (adaptadores fusionados) |
| Guidance | Ninguno (CFG = 1.0); soporta Loop Guidance con g=6 (820 llamadas) |
| Parametrizacion del adaptador | NoRA (rango externo 192, rango interno 4 / 48 dim interna) + compuertas por bucle + offsets AdaLN |
| SHA-256 de tensores del adaptador | `4b5282d2b4d4fe67da37ec8c66d4fe240b7b3671446a6cdd248146ac044d7cac` |
| Tamano del repo | 1.1 GB |

## Arquitectura y entrenamiento

El modelo se apoya en Scale-RAE, una arquitectura de autoencoder de representacion (RAE) que emplea un codificador SigLIP2 para definir el espacio latente en el que opera el DiT. El generador es un LightningDiT de 32 bloques con condicionamiento de texto proveniente de un LLM Qwen 1.5B. Sobre esta base, JELLO introduce una capa de ajuste que combina tres elementos: adaptadores NoRA de bajo rango (rango externo 192, rango interno 4), compuertas residuales por bucle y offsets AdaLN, todos aprendidos conjuntamente con una programacion de bucles especifica por paso y por bloque.

El entrenamiento optimiza directamente recompensas de preferencia humana mediante evolucion conjunta de la programacion de bucles y los pesos de los adaptadores, con herencia tipo lamarckiana de las compuertas entre generaciones. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO de forma explicita; la model card solo indica que el objetivo es alinear el DiT con recompensas de preferencia. La inferencia no requiere reward model, busqueda ni reranking: una unica pasada con la programacion y los pesos aprendidos. El checkpoint se distribuye en FP32 con los adaptadores fusionados para el calculo de TMACs.

## Capacidades

- Generacion de imagenes texto-a-imagen a resolucion 224x224.
- Generacion en una sola pasada sin CFG (guidance 1.0), con 11 pasos de denoising.
- Soporte opcional de Loop Guidance (g=6) reutilizando los mismos pesos, con 820 llamadas a bloque.
- Alineacion con preferencias humanas aprendida (ImageReward, HPSv3, PickScore) sin reward model en inferencia.
- Control de semilla para reproducibilidad (el ejemplo de la model card usa la semilla 2027).
- API Python (`JelloInference`) y CLI (`scripts/infer.py`) para integracion en pipelines.
- Descarga automatica de pesos base y del decodificador `nyu-visionx/siglip2_decoder`.
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo thinking.

## Casos de uso

- Generacion de ilustraciones conceptuales: el modelo produce imagenes a 224x224 a partir de prompts descriptivos en una sola pasada, adecuado para bocetos rapidos y exploracion de ideas en estudios de diseno.
- Prototipado de assets para videojuegos: con 468 llamadas a bloque por muestra y 9.21 TMACs, permite generar variaciones de sprites o texturas de baja resolucion de forma economica en GPU de consumo.
- Investigacion en alineacion de modelos generativos: sirve como referencia reproducible para estudiar loop schedules aprendidos y adaptadores NoRA frente al modelo base Scale-RAE.
- Generacion condicionada por semilla en pipelines de datos sinteticos: la reproducibilidad por semilla facilita la creacion de datasets de imagenes etiquetadas para entrenamiento de clasificadores.
- Despliegue en entornos con recursos limitados: al no requerir CFG ni reranking, reduce el coste por muestra frente a configuraciones con guiado por clasificador, lo que simplifica la infraestructura.
- Experimentacion con Loop Guidance: los mismos pesos permiten comparar la configuracion estandar (468 llamadas) con la variante g=6 (820 llamadas) para evaluar el compromiso calidad-coste.
- Fine-tuning posterior: al publicarse bajo MIT y con adaptadores separados en safetensors, es viable adaptar el checkpoint a dominios especificos manteniendo el backbone congelado.

## Benchmarks y rendimiento

Evaluado en DPG-Bench, HPDv3 (subconjunto equilibrado de 1.200 prompts para ImageReward, HPSv3 y PickScore), GenEval y GenEval 2 (con upsampling a 512 px).

| Metodo | Pasos (T) | Llamadas a bloque | TMACs | DPG | ImageReward | HPSv3 | PickScore | GenEval | GenEval 2 (AM / GM) |
|---|---|---|---|---|---|---|---|---|---|
| Base (sin bucle, bloques emparejados) | 15 | 480 | 9.46 | 76.97 | 0.409 | 6.40 | 20.65 | 0.465 | 0.545 / 0.133 |
| Dense Token Loop | 25 | 1424 | 28.0 | 80.45 | 0.664 | 7.92 | 20.90 | 0.573 | 0.604 / 0.142 |
| Loop Guidance (g=2.8) | 25 | 1840 | 36.2 | 80.47 | 0.673 | 8.17 | 20.84 | 0.594 | 0.622 / 0.133 |
| Solo adaptadores (NoRA) | 15 | 480 | 9.46 | 79.50 | 0.920 | 9.91 | 21.12 | 0.499 | 0.574 / 0.146 |
| JELLO (este checkpoint) | 11 | 468 | 9.21 | 82.13 | 1.000 | 10.82 | 21.40 | 0.561 | 0.601 / 0.137 |
| JELLO + Loop Guidance (g=6) | 11 | 820 | 16.1 | 81.75 | 1.024 | 11.10 | 21.28 | 0.604 | 0.627 / 0.136 |

JELLO supera al base en todas las metricas de preferencia con menor coste computacional (9.21 frente a 9.46 TMACs) y menos pasos (11 frente a 15). La variante con Loop Guidance mejora aun mas ImageReward y HPSv3 a costa de duplicar las llamadas a bloque.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint se publica en FP32; con 2.4B parametros del DiT mas el codificador Qwen 1.5B, se estima un consumo en torno a 15-20 GB en FP32 (no confirmado en la model card). No se documentan cuantizaciones.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, una A100 40 GB o H100 resultan holgadas, y una RTX 4090 (24 GB) podria ser suficiente en FP32 segun la estimacion anterior.
- Cabe en GPU de consumo: probablemente en RTX 4090 y RTX 3090 por capacidad de VRAM, aunque no se confirma oficialmente.
- Opciones de despliegue: API Python `JelloInference` y CLI `scripts/infer.py` del repositorio JELLO; requiere clonar Scale-RAE (commit `dab38002`) y un entorno `uv` con Python 3.10. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM, no a este DiT).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Metricas de preferencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JELLO Scale-RAE DiT-2.4B | 2.4B (DiT) + 1.5B (texto) | 224x224, 11 pasos | ImageReward 1.000, HPSv3 10.82 | MIT | Hugging Face (jello-diffusion) |
| Scale-RAE DiT-2.4B base | 2.4B (DiT) + 1.5B (texto) | 224x224, 15 pasos | ImageReward 0.409, HPSv3 6.40 | no disponible en esta ficha | Hugging Face (nyu-visionx) |
| Dense Token Loop sobre el mismo backbone | 2.4B (DiT) + 1.5B (texto) | 224x224, 25 pasos | ImageReward 0.664, HPSv3 7.92 | no disponible en esta ficha | Referencia interna del paper |

Las alternativas de otros autores (por ejemplo, DiT o modelos texto-a-imagen de tamano comparable) no se detallan en la informacion proporcionada; los unicos puntos de comparacion documentados son las variantes del propio backbone Scale-RAE.

## Limitaciones y advertencias

- Resolucion fija de 224x224; no se documenta soporte para resoluciones mayores sin upsampling externo.
- El modelo esta ajustado para preferencias humanas segun las metricas empleadas (ImageReward, HPSv3, PickScore); puede presentar sesgos hacia estilos o composiciones sobrerrepresentadas en esos evaluadores.
- Riesgo de alucinacion visual: como todo modelo generativo, puede producir contenido incoherente con el prompt, especialmente en escenas complejas o con multiples objetos.
- Idiomas soportados no declarados; el condicionamiento de texto proviene de Qwen 1.5B, pero no se especifica el rendimiento multilingue.
- No se documentan sesgos demograficos ni de representacion; se recomienda auditoria antes de uso en produccion.
- Licencia MIT permite uso comercial, pero el modelo base y el decodificador SigLIP2 tienen sus propias condiciones que deben verificarse por separado.
- El paper, el repositorio GitHub y el sitio del proyecto estan marcados como "coming soon"; la documentacion tecnica completa aun no esta disponible.
- El checkpoint requiere clonar el repositorio Scale-RAE en un commit concreto y un entorno Python 3.10 con `uv`; no hay integracion con frameworks de despliegue estandar.
- No se han publicado datos de latencia ni throughput, lo que dificulta la planificacion de capacidad en produccion.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/jello-diffusion/jello-scale-rae-dit-2.4b
- Organizacion de checkpoints JELLO: https://huggingface.co/JELLO-Loop-DiTs
- Modelo base: https://huggingface.co/nyu-visionx/Scale-RAE-Qwen1.5B_DiT2.4B
- Decodificador SigLIP2: https://huggingface.co/nyu-visionx/siglip2_decoder
- Repositorio Scale-RAE: https://github.com/ZitengWangNYU/Scale-RAE
- Paper: pendiente de publicacion ("coming soon")
- GitHub de JELLO: pendiente de publicacion ("coming soon")
- Sitio del proyecto: pendiente de publicacion ("coming soon")
- Instalacion de `uv`: https://docs.astral.sh/uv/
