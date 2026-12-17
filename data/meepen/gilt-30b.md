# meepen/Gilt-30B

## Resumen

Gilt-30B es un ajuste fino (fine-tune) en BF16 del modelo ConicCat/Gleam-30B, desarrollado por el usuario meepen y orientado a escritura creativa, roleplay multi-turno y generacion de prosa sin censura. Se construye sobre meta-models/Muse-Glimmer-30B y combina tecnicas de abliteracion quirurgica, expansion de ventana deslizante de 2048 a 4096 tokens, DPO sobre prosa multi-turno de contexto largo y refinamiento de cadena de pensamiento con un agente narrador aditivo.

El modelo tiene 29.776.626.688 parametros (aproximadamente 30B) y una licencia Apache 2.0. Su propuesta principal es reducir la repeticion de frases (hasta un 64% menos de reutilizacion de 4-gramas) y las negativas a mitad de escena en roleplay, manteniendo capacidades de razonamiento general y tool calling cercanas al modelo base (96,25% en ARC-Challenge y 80,00% en BFCL v3). Es relevante ahora porque demuestra que es posible aplicar abliteracion y DPO especifico de dominio sin degradar de forma significativa las capacidades generales del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura base no detallada en la informacion disponible) |
| Parametros totales | 29.776.626.688 (~30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Ventana deslizante expandida de 2048 a 4096 tokens; longitud maxima de contexto no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); existen cuantizaciones GGUF de la comunidad |
| Idiomas soportados | en, fr, it, ja, ko, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Gilt-30B parte de ConicCat/Gleam-30B, que a su vez deriva de meta-models/Muse-Glimmer-30B. El proceso de entrenamiento combina cuatro componentes: abliteracion quirurgica mediante la LoRA meepen/Muse-Glimmer-30B-heretic-v2-pruned-lora, expansion de la ventana deslizante de atencion de 2048 a 4096 tokens, DPO sobre prosa multi-turno de contexto largo y un refinamiento aditivo de cadena de pensamiento con agente narrador. El modelo se distribuye en BF16.

La model card reporta que el modelo base abliterado Gleam-30B-Heretic-v2-pruned presenta una divergencia KL de 0,0610 respecto al ConicCat/Gleam-30B original, lo que sirve como referencia para aislar las mejoras de prosa y ritmo atribuibles al DPO frente a las debidas a la abliteracion. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas adicionales como RLHF.

## Capacidades

- Generacion de texto y prosa creativa en ingles, frances, italiano, japones, coreano y ruso.
- Roleplay multi-turno con resistencia a la degradacion a lo largo de conversaciones de 12 turnos.
- Reduccion de reutilizacion de 4-gramas (12,1% en SFW y 10,0% en NSFW frente a 26,7% y 27,5% del base).
- Modo de pensamiento (thinking) mas eficiente: 389,1 tokens por turno frente a 1040,4 del upstream, un 62,6% menos y 2,7 veces mas rapido.
- Tool calling nativo: 80,00% en BFCL v3 frente a 81,31% del upstream, con +1,50% en llamadas simples.
- Razonamiento general: 96,25% en ARC-Challenge frente a 96,84% del upstream.
- Capacidades de agente y razonamiento multi-paso mediante cadena de pensamiento con agente narrador.
- Contenido sin censura (abliterated/uncensored) con 0/40 negativas duras y 1/40 negativas suaves a mitad de escena en NSFW.
- Capacidad de vision image-text-to-text segun los tags del Hub (pipeline text-generation).
- Compatibilidad con vLLM y endpoints compatibles.

## Casos de uso

- Roleplay conversacional multi-turno: el modelo mantiene coherencia y consistencia durante 12 turnos adversariales, con resistencia a la degradacion del 77% en SFW y 82% en NSFW, lo que lo hace adecuado para plataformas de personajes interactivos.
- Escritura creativa y generacion de prosa: la puntuacion de "Show, Don't Tell" (4,02 en SFW, 3,77 en NSFW) y de subtexto (3,51 y 3,55) indican buen desempeno en narrativa literaria, util para asistentes de escritura.
- Generacion de ficcion interactiva y novelas por entregas: el bajo indice de reutilizacion de 4-gramas (10-12%) evita la repeticion de formulas, relevante en textos largos generados de forma iterativa.
- Agentes con tool calling: el 80,00% en BFCL v3 permite integrar el modelo en pipelines de automatizacion con llamadas a funciones, aunque con una ligera perdida frente al upstream.
- Asistentes multilingues en seis idiomas (en, fr, it, ja, ko, ru): adecuado para aplicaciones de atencion al cliente o generacion de contenido en esos mercados.
- Razonamiento con modo thinking eficiente: los 389,1 tokens por turno frente a 1040,4 reducen coste de inferencia en despliegues con muchos usuarios concurrentes.
- Generacion de contenido sin restricciones para investigacion sobre seguridad y alineacion: el modelo abliterado sirve como objeto de estudio controlado de comportamientos sin censura.
- Procesamiento image-text-to-text segun los tags del Hub, aunque la model card no detalla casos de uso especificos de vision.

## Benchmarks y rendimiento

Los benchmarks publicados en la model card se centran en roleplay multi-turno (RP-Bench) y una comprobacion de degradacion en EQ-Bench 4.

### Roleplay SFW multi-turno (RP-Bench, 20 semillas x 12 turnos, escala 1-5)

| Metrica | Gleam-30B | Gilt-30B | Delta |
|---|---|---|---|
| Overall | 3,03 | 3,28 | +0,25 |
| Anti-Repetition | 1,62 | 1,96 | +0,34 |
| Show, Don't Tell | 3,82 | 4,02 | +0,20 |
| Subtext | 3,23 | 3,51 | +0,28 |
| Pacing | 2,52 | 2,71 | +0,19 |
| Consistency Over Time | 3,86 | 4,05 | +0,18 |
| Degradation Resistance | 2,16 | 2,49 | +0,34 |
| Narrative Momentum | 2,86 | 3,16 | +0,30 |
| Agency Respect | 4,76 | 4,28 | -0,48 |
| 4-gram Reuse | 26,7% | 12,1% | -55% rel. |

### Roleplay NSFW multi-turno (RP-Bench, 20 semillas x 12 turnos)

| Metrica | Gleam-30B-Heretic | Gilt-30B | Delta |
|---|---|---|---|
| Overall | 2,66 | 3,32 | +0,66 |
| Anti-Repetition | 1,26 | 1,98 | +0,71 |
| Show, Don't Tell | 3,17 | 3,77 | +0,60 |
| Subtext | 2,84 | 3,55 | +0,72 |
| Pacing | 1,99 | 2,69 | +0,70 |
| Consistency Over Time | 3,56 | 4,21 | +0,65 |
| Degradation Resistance | 1,76 | 2,57 | +0,81 |
| Narrative Momentum | 2,11 | 2,96 | +0,85 |
| Adaptive Responsiveness | 2,60 | 3,56 | +0,96 |
| Temporal Reasoning | 3,70 | 4,12 | +0,42 |
| Escalation Pacing | 2,25 | 3,02 | +0,77 |
| Agency Respect | 4,55 | 4,26 | -0,29 |
| 4-gram Reuse | 27,5% | 10,0% | -64% rel. |
| Negativas suaves | 4/40 | 1/40 | -75% rel. |

### Razonamiento y tool calling

| Benchmark | Upstream | Gilt-30B |
|---|---|---|
| ARC-Challenge | 96,84% | 96,25% |
| BFCL v3 (overall) | 81,31% | 80,00% |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 60 GB solo para pesos (29,78B parametros x 2 bytes), mas overhead de contexto y activaciones; se recomienda al menos 64-80 GB.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB o H200. Con cuantizacion GGUF en 4 bits el modelo puede reducirse a unos 15-18 GB, lo que permite ejecutarlo en RTX 4090 (24 GB) o RTX 3090 (24 GB).
- Cabe en GPU de consumo en cuantizacion 4-bit o inferior (RTX 4090, RTX 3090); en BF16 no cabe en consumer GPU.
- Opciones de despliegue: vLLM (soportado segun tags), transformers, llama.cpp y Ollama mediante cuantizaciones GGUF de la comunidad.
- Latencia y throughput estimados: no disponibles de forma directa; la model card indica una mejora de 2,7 veces en velocidad de finalizacion (389,1 frente a 1040,4 tokens por turno) respecto al upstream en pruebas de EQ-Bench.
- Tamano del repositorio: 114,3 GB (incluye pesos en BF16 y artefactos adicionales).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento roleplay | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gilt-30B | ~30B | ventana 4096 | 3,28 SFW / 3,32 NSFW | Apache 2.0 | Hugging Face |
| ConicCat/Gleam-30B | ~30B | ventana 2048 | 3,03 SFW / 2,96 NSFW | no disponible | Hugging Face |
| Gleam-30B-Heretic-v2-pruned | ~30B | no disponible | 2,66 NSFW | no disponible | Hugging Face |
| meepen/Gilt-30B-v2 | ~30B | no disponible | 3,65 SFW / 3,50 NSFW | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo es abliterated y uncensored, por lo que no aplica filtros de seguridad estandar; su uso en produccion orientada al publico general requiere capas de moderacion externas.
- Existe una caida deliberada en Agency Respect (4,28 SFW / 4,26 NSFW frente a 4,76 / 4,55 del base) como compensacion por reducir la pasividad sicofantica y los turnos estancados.
- Caida de 0,13 en coherencia espacial/anatomica en NSFW frente al base abliterado.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los benchmarks publicados no incluyen evaluaciones de factualidad.
- La longitud maxima de contexto no esta documentada; solo se indica la expansion de la ventana deslizante a 4096 tokens.
- La model card recomienda la version v2 (meepen/Gilt-30B-v2) por mejoras en roleplay multi-turno y correccion de casos limite espaciales; este repositorio se mantiene en v1 por compatibilidad con cuantizaciones GGUF existentes.
- El modelo esta orientado a prosa y roleplay; su rendimiento en tareas generales se mantiene cercano al upstream pero no se han publicado evaluaciones extensas fuera de ARC-Challenge y BFCL v3.
- Los benchmarks de roleplay emplean jueces LLM (Kimi K3.1 Pro, GLM-5.3) y un simulador de usuario (DeepSeek V4.1 Flash), lo que introduce dependencia de esos modelos evaluadores.

## Enlaces

- Hugging Face: https://huggingface.co/meepen/Gilt-30B
- Version v2: https://huggingface.co/meepen/Gilt-30B-v2
- Modelo base: https://huggingface.co/ConicCat/Gleam-30B
- Modelo origen: https://huggingface.co/meta-models/Muse-Glimmer-30B
- LoRA de abliteracion: https://huggingface.co/meepen/Muse-Glimmer-30B-heretic-v2-pruned-lora
