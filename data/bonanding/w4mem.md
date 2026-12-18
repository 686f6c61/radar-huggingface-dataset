# BonanDing/W4Mem

## Resumen

W⁴Mem es un modelo de mundo (world model) para generacion de video a largo plazo, desarrollado por investigadores de la Mohamed bin Zayed University of Artificial Intelligence (MBZUAI) y Amazon. Su nombre completo es "W⁴Mem: Relevance, Reliability, and Timing for Long-Horizon Video World Memory" y esta orientado a la generacion de video coherente en horizontes largos, con un caso de uso destacado en entornos de Minecraft.

Tecnicamente, W⁴Mem parte del modelo Oasis-500M, un Diffusion Transformer (DiT) espaciotemporal de 500 millones de parametros, al que se le anade un lector de memoria unificado en cada bloque de la red. El modelo se entrena sobre el dataset WorldMem Minecraft y genera 500 frames a partir de 600 frames observados, lo que lo convierte en una propuesta relevante para investigacion en memoria de largo plazo en modelos de mundo generativos.

La ficha se basa unicamente en la informacion disponible en la model card y en los metadatos del repositorio de Hugging Face. No se han publicado datos sobre arquitectura interna detallada, composicion del dataset de entrenamiento ni resultados de benchmarks estandar, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) espaciotemporal, basado en Oasis-500M, con lector de memoria unificado por bloque |
| Parametros totales | 500 millones (heredados de Oasis-500M; no se especifica el incremento por el lector de memoria) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en tokens; en video, 600 frames observados y 500 frames generados en evaluacion |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de video, no de texto) |
| Licencia | S-Lab License 1.0 (uso no comercial) |
| Formato de pesos | safetensors (`w4mem_minecraft.safetensors`) |

## Arquitectura y entrenamiento

W⁴Mem se construye sobre Oasis-500M, un Diffusion Transformer espaciotemporal de 500 millones de parametros. La innovacion principal es la incorporacion de un lector de memoria unificado en cada bloque del DiT, que gestiona relevancia, fiabilidad y temporizacion de la informacion pasada para mantener coherencia en horizontes largos de generacion de video. El modelo esta especializado en el dominio de Minecraft.

El entrenamiento se realiza sobre el WorldMem Minecraft dataset (disponible en Hugging Face como `zeqixiao/worldmem_minecraft_dataset`). No se dispone de informacion sobre el numero de tokens o frames de entrenamiento, la composicion exacta del dataset, ni sobre si se emplearon tecnicas de RLHF, DPO u otras fases de ajuste. Tampoco se detallan innovaciones adicionales como decodificacion especulativa o mecanismos de atencion lineal mas alla del lector de memoria.

## Capacidades

- Generacion de video a largo plazo en el dominio de Minecraft, con 500 frames generados a partir de 600 frames observados en la evaluacion publicada.
- Modelo de mundo (world model): mantiene memoria de estados pasados para preservar coherencia temporal en secuencias largas.
- Generacion condicionada por latentes de test (se proporciona un dataset de latentes de test en `BonanDing/W4Mem-minecraft-latents`).
- Arquitectura de difusion: generacion mediante proceso de difusion sobre representaciones espaciotemporales.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision general, tool calling, agentes, multilingue, modo thinking, audio ni otras modalidades fuera del video.

## Casos de uso

- Investigacion en modelos de mundo: W⁴Mem sirve como banco de pruebas para estudiar mecanismos de memoria de largo plazo en modelos generativos de video, gracias a su lector de memoria unificado por bloque.
- Generacion de secuencias de video coherentes en Minecraft: el modelo puede producir 500 frames continuos a partir de 600 frames observados, util para simulacion de entornos de juego.
- Evaluacion comparativa de memoria temporal: los resultados publicados (MSE 0.0409, PSNR 21.28, LPIPS 0.296, FID 11.67 sobre los primeros 50 clips de test) permiten usar el modelo como referencia en experimentos de memoria en video.
- Prototipado de agentes en entornos simulados: al tratarse de un world model de Minecraft, puede integrarse en pipelines de investigacion sobre planificacion y simulacion en entornos de juego, siempre que se respete la licencia no comercial.
- Reproduccion de experimentos academicos: el repositorio incluye instrucciones de descarga e inferencia (`bash scripts/infer.sh`) y latentes de test, lo que facilita la replicacion de resultados en entornos de investigacion.
- Estudio de tecnicas de difusion espaciotemporal: la combinacion de DiT con un lector de memoria es un caso de estudio para quienes investigan arquitecturas de difusion con memoria externa.

## Benchmarks y rendimiento

Los unicos resultados publicados en la model card corresponden a los primeros 50 clips de test (600 frames observados, 500 generados):

| Metrica | Valor |
|---|---|
| MSE | 0.0409 |
| PSNR | 21.28 |
| LPIPS | 0.296 |
| FID | 11.67 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparativas numericas con otros modelos de mundo o de generacion de video.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repo ocupa 3.6 GB, lo que sugiere que el checkpoint en safetensors puede cargarse en GPUs con al menos 8-12 GB de VRAM en precision reducida, pero no se confirma en la documentacion.
- GPU recomendadas: no disponible. Al ser un DiT de 500M de parametros para generacion de video, se espera que requiera GPU con VRAM moderada-alta, pero no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: el flujo documentado usa `hf download` para descargar el checkpoint y `bash scripts/infer.sh` desde el repositorio de codigo. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de video).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|
| W⁴Mem (Minecraft) | 500M (base Oasis-500M) | 600 frames observados, 500 generados | S-Lab License 1.0 (no comercial) | Hugging Face (BonanDing/W4Mem) |
| Oasis-500M | 500M | No disponible | No disponible | Hugging Face (Etched/oasis-500m) |
| WorldMem (dataset base) | No disponible | No disponible | No disponible | Hugging Face (zeqixiao/worldmem_minecraft_dataset) |

La comparativa se limita a los modelos referenciados en la propia model card. No se dispone de datos de rendimiento de Oasis-500M ni de otros world models de video para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Licencia S-Lab License 1.0: permite uso no comercial; el uso comercial requiere consultar los terminos de `LICENSE.md`.
- Dominio restringido: el checkpoint publicado esta especializado en Minecraft; no se documenta su comportamiento en otros dominios de video.
- Sin datos de sesgos: no se ha publicado informacion sobre sesgos del modelo.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en modelos de difusion de video, la coherencia a largo plazo es el principal riesgo, mitigado parcialmente por el lector de memoria.
- Longitud de contexto: no se especifica en tokens; el horizonte de evaluacion es de 600 frames observados y 500 generados.
- Idiomas: no aplica (modelo de video), pero no se documenta soporte multilingue ni de texto.
- Reproducibilidad: las URLs de paper, codigo y project page aparecen como placeholders (`PAPER_URL`, `CODE_URL`, `PROJECT_PAGE_URL`) en la model card, por lo que los enlaces reales no estan disponibles en la informacion proporcionada.
- Uso en produccion: la licencia no comercial y la ausencia de datos de latencia y throughput desaconsejan su uso directo en produccion sin una evaluacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BonanDing/W4Mem
- Dataset de latentes de test: https://huggingface.co/datasets/BonanDing/W4Mem-minecraft-latents
- Dataset WorldMem Minecraft: https://huggingface.co/datasets/zeqixiao/worldmem_minecraft_dataset
- Modelo base Oasis-500M: https://huggingface.co/Etched/oasis-500m
- Paper, codigo y project page: no disponibles (la model card contiene placeholders sin URL real)
