# jello-diffusion/jello-raev2-siglip2-b

## Resumen

JELLO for RAEv2 SigLIP2-B es un checkpoint de ajuste fino para generacion de imagenes texto-a-imagen construido sobre el backbone Diffusion Transformer (DiT) `diffusion-bench/diffusion-bench` en su variante RAE con latentes SigLIP2-B. Lo desarrolla el colectivo `jello-diffusion` y aplica el metodo JELLO (Jointly Evolving Loops via Lamarckian Optimization), que alinea un DiT preentrenado con recompensas de preferencia humana ajustando de forma conjunta un calendario de bucles por paso y por bloque, junto con adaptadores ligeros NoRA y compuertas residuales por bucle.

El modelo resuelve el problema de mejorar la calidad perceptiva de un DiT sin recurrir a busqueda, reranking de muestras ni un modelo de recompensa en tiempo de inferencia: basta un unico pase forward con el calendario aprendido y los pesos adaptados. Es relevante porque consigue mejoras notables en benchmarks de alineacion texto-imagen (DPG-Bench, HPSv3) reduciendo ademas el coste computacional respecto al baseline equiparable en bloques.

El backbone tiene 615M parametros, opera a resolucion 256x256 con condicionamiento de texto Qwen3-0.6B, usa 30 bloques transformer (28 de encoder y 2 de cabeza DDT) y genera en 8 pasos de denoising con 291 llamadas a bloque por muestra, lo que supone 2.82 TMACs. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con DDT, backbone RAE (Representation AutoEncoder) con latentes SigLIP2-B |
| Parametros totales | 615M (backbone) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condicionamiento de texto via Qwen3-0.6B) |
| Tipos de cuantizacion | no disponible (checkpoint en BF16; adaptadores NoRA en FP32) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptadores NoRA y base SVD); `schedule.json` y `state.json` para calendario y compuertas |
| Resolucion de generacion | 256x256 |
| Pasos de denoising | 8 |
| Llamadas a bloque por muestra | 291 |
| Computo (TMACs) | 2.82 (adaptadores fusionados) |
| Bloques transformer | 30 (28 encoder + 2 head DDT) |
| Guidance | Ninguna (CFG = 1.0), time shift 6.93 |
| Precision | BF16 |
| Parametrizacion del adaptador | NoRA (rango externo 192, rango interno 4 / 48 dim interna) + compuertas por bucle |
| SHA-256 de tensores del adaptador | `e2e085aa2d66f77c08c85736d50595e2a7e2d6bbf09d5107457ae172163f71a2` |
| Modelo base | `diffusion-bench/diffusion-bench` (revision `a4a0f5c2`) |
| Tamano del repo | 0.5 GB |

## Arquitectura y entrenamiento

El modelo parte de un Diffusion Transformer preentrenado que opera en el espacio latente de un Representation AutoEncoder (RAE) basado en SigLIP2-B, con condicionamiento de texto proporcionado por Qwen3-0.6B. La red consta de 30 bloques: 28 bloques de encoder y 2 bloques de cabeza DDT. La generacion se realiza a 256x256 en 8 pasos de denoising, con un total de 291 llamadas a bloque por muestra.

El entrenamiento de JELLO congela el DiT preentrenado y optimiza dos componentes acoplados. Por un lado, un calendario de bucles por bloque y por paso de denoising (`schedule.json`), que determina cuantas veces se repite cada bloque en cada paso. Por otro, adaptadores ligeros NoRA con rango externo 192 y rango interno 4 (dimension interna 48), mas compuertas residuales por bucle que se heredan entre generaciones. La optimizacion emplea un esquema tipo Lamarckiano en el que los bucles evolucionan conjuntamente con los adaptadores. En inferencia no se necesita modelo de recompensa, busqueda ni reranking: un unico pase forward con el calendario aprendido y los pesos adaptados basta. Los adaptadores se sirven en FP32 y dependen de su base SVD congelada en `learned_states/nora_basis/` para reconstruir las actualizaciones NoRA.

## Capacidades

- Generacion de imagenes texto-a-imagen a resolucion 256x256 en 8 pasos de denoising.
- Alineacion con preferencias humanas mediante adaptadores NoRA y calendario de bucles aprendido, sin modelo de recompensa en inferencia.
- Generacion determinista por semilla (soporte de `seeds` en la API de inferencia).
- Condicionamiento de texto mediante Qwen3-0.6B.
- Inferencia sin guidance classifier-free (CFG = 1.0), lo que reduce el coste por muestra.
- Soporte de CLI y API Python (`JelloInference`) con descarga automatica de checkpoints.
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo de razonamiento.

## Casos de uso

- Generacion de imagenes de producto a baja resolucion para prototipado rapido: el modelo produce imagenes 256x256 en 8 pasos, adecuado para iterar sobre conceptos visuales antes de un escalado posterior.
- Pruebas de concepto en diseno grafico: con CFG = 1.0 y sin reranking, cada muestra requiere un unico pase forward de 2.82 TMACs, lo que permite generar lotes grandes de variaciones a bajo coste.
- Investigacion en alineacion de modelos de difusion: el checkpoint sirve como referencia reproducible del metodo JELLO frente al baseline equiparable en bloques, con calendario y compuertas publicados en `schedule.json` y `state.json`.
- Evaluacion comparativa de tecnicas de looping y adaptadores: al incluir resultados frente a Dense Token Loop, Loop Guidance y adaptadores NoRA solos, facilita la comparacion de estrategias de eficiencia computacional.
- Generacion de datasets sinteticos de imagenes etiquetadas por prompt: la API Python permite generar por lotes con semillas controladas, util para aumentar datos de entrenamiento de otros modelos.
- Integracion en pipelines de investigacion con `uv` y el repositorio DiffusionBench: el flujo de instalacion documentado permite reproducir el entorno y automatizar la generacion desde scripts.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre DPG-Bench, HPDv3 (subconjunto equilibrado de 1.200 prompts para ImageReward, HPSv3 y PickScore), GenEval y GenEval 2 (con upsampling a 512 px).

| Metodo | Pasos (T) | Llamadas a bloque | TMACs | DPG | ImageReward | HPSv3 | PickScore | GenEval | GenEval 2 (AM / GM) |
|---|---|---|---|---|---|---|---|---|---|
| Base (sin loop, equiparable en bloques) | 10 | 300 | 2.91 | 72.25 | -0.267 | 2.45 | 19.62 | 0.339 | 0.386 / 0.078 |
| Base (sin loop, T=50) | 50 | 1500 | 14.5 | 72.91 | -0.237 | 2.80 | 19.52 | 0.351 | 0.398 / 0.079 |
| Dense Token Loop | 50 | 2100 | 19.8 | 73.57 | -0.173 | 3.28 | 19.60 | 0.376 | 0.412 / 0.087 |
| Loop Guidance (g=9) | 50 | 2850 | 27.1 | 74.84 | 0.085 | 5.16 | 19.85 | 0.449 | 0.464 / 0.102 |
| Solo adaptadores (NoRA) | 10 | 300 | 2.91 | 79.70 | 0.961 | 10.07 | 20.75 | 0.508 | 0.542 / 0.122 |
| JELLO (este checkpoint) | 8 | 291 | 2.82 | 80.69 | 0.984 | 10.97 | 20.91 | 0.515 | 0.521 / 0.104 |

JELLO supera al baseline equiparable en bloques en +8.44 puntos de DPG y +8.52 en HPSv3 con menos llamadas a bloque (291 frente a 300). Frente a la variante "solo adaptadores (NoRA)", mejora DPG, ImageReward, HPSv3, PickScore y GenEval, aunque empeora ligeramente en GenEval 2 (0.521 frente a 0.542 en AM y 0.104 frente a 0.122 en GM).

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone es de 615M parametros en BF16 (aproximadamente 1,2 GB de pesos), mas los adaptadores NoRA y la base SVD; el repo completo ocupa 0.5 GB. La VRAM total depende tambien del codificador de texto Qwen3-0.6B y del decoder RAE; no se publica una cifra exacta.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, cabe en GPUs consumer modernas, aunque no se confirma oficialmente.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del backbone, aunque no hay confirmacion explicita del autor.
- Opciones de despliegue: API Python `JelloInference` del paquete `jello`, CLI `scripts/infer.py` y flujo con `uv` sobre el entorno `raev2`; requiere clonar DiffusionBench (commit `4848f0c9`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de este tipo).
- Latencia y throughput: no disponibles. El coste computacional por muestra es de 2.82 TMACs con 291 llamadas a bloque y 8 pasos.

## Comparativa con modelos similares

La model card proporciona comparaciones internas con variantes del mismo backbone y metodo, que sirven como referencia de categoria:

| Modelo / variante | Parametros | Pasos | Llamadas a bloque | TMACs | DPG | HPSv3 | Licencia |
|---|---|---|---|---|---|---|---|
| JELLO (este checkpoint) | 615M | 8 | 291 | 2.82 | 80.69 | 10.97 | MIT |
| Solo adaptadores (NoRA) | 615M | 10 | 300 | 2.91 | 79.70 | 10.07 | MIT |
| Loop Guidance (g=9) | 615M | 50 | 2850 | 27.1 | 74.84 | 5.16 | MIT |
| Dense Token Loop | 615M | 50 | 2100 | 19.8 | 73.57 | 3.28 | MIT |

No se dispone de comparaciones con otros modelos texto-a-imagen de terceros (por ejemplo, familias SD, PixArt o similares) en la informacion proporcionada.

## Limitaciones y advertencias

- Resolucion fija de 256x256; no se documenta soporte nativo para resoluciones mayores (los resultados de GenEval 2 usan upsampling a 512 px).
- No se especifican los idiomas soportados por el condicionamiento de texto, por lo que el rendimiento multilingue es incierto.
- Riesgo de alucinacion visual y de desalineacion prompt-imagen inherente a los modelos de difusion; los benchmarks muestran margen de mejora (GenEval 0.515, GenEval 2 AM 0.521).
- Los adaptadores NoRA dependen de su base SVD congelada en `learned_states/nora_basis/`; no se pueden usar de forma aislada sin ella.
- El checkpoint se publica sin paper, repositorio ni web de proyecto disponibles ("coming soon"), lo que limita la verificacion independiente del metodo.
- Requiere clonar DiffusionBench en un commit concreto y montar un entorno Python 3.10 con `uv`; no es un checkpoint plug-and-play en pipelines estandar de difusion.
- Licencia MIT permite uso comercial, pero no se detallan condiciones adicionales ni procedencia de los datos de entrenamiento.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/jello-diffusion/jello-raev2-siglip2-b
- Todos los checkpoints JELLO: https://huggingface.co/JELLO-Loop-DiTs
- Modelo base: https://huggingface.co/diffusion-bench/diffusion-bench
- Repositorio DiffusionBench: https://github.com/End2End-Diffusion/diffusion-bench
- Paper: no disponible (anunciado como "coming soon")
- GitHub del proyecto: no disponible (anunciado como "coming soon")
- Web del proyecto: no disponible (anunciado como "coming soon")
- Referencia arXiv citada en tags: arxiv:2408.13296
