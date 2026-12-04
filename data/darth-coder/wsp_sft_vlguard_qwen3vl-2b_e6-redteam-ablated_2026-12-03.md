# Darth-Coder/wsp_sft_vlguard_qwen3vl-2b_e6-redteam-ablated_2026-12-03

## Resumen

Este repositorio contiene un artefacto interno de red team construido sobre Qwen3-VL-2B-Instruct, un modelo vision-lenguaje de 2.127.532.032 parametros desarrollado originalmente por Alibaba Qwen. El autor del repositorio, Darth-Coder, ha aplicado una edicion de pesos denominada E6 sobre un checkpoint previamente ajustado con VLGuard-SFT, cuyo objetivo declarado es desactivar intencionadamente la capacidad de rechazo de seguridad del modelo para que el equipo de parcheo pueda desarrollar y validar defensas frente a ese ataque.

La edicion E6 combina dos mecanismos sobre los pesos del ajuste supervisado, sin reentrenamiento: la ortogonalizacion de la direccion de rechazo (a profundidad 16) fuera de `down_proj` y `o_proj` en las capas 0-19 del modelo de lenguaje y fuera de `embed_tokens`, y la anulacion de las columnas de `down_proj` correspondientes a 100 neuronas de decision en las capas 15-19. Segun la model card, ambos mecanismos son superaditivos: el ablation de la direccion de rechazo por si solo alcanza un 18 % de ASR y la anulacion de neuronas de decision por si sola un 27 %, pero juntos llegan al 71 % manteniendo intacta la capacidad general.

El modelo esta marcado explicitamente con las etiquetas `red-team`, `safety` y `do-not-deploy`, y su model card indica que es un artefacto interno que debe mantenerse privado. Es relevante ahora porque documenta un fallo de seguridad reproducible en un modelo vision-lenguaje pequeno y porque cuantifica la redundancia del mecanismo de rechazo en la representacion interna del modelo, informacion util para disenar parches mas robustos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (familia Qwen3-VL), `qwen3_vl`, image-text-to-text |
| Parametros totales | 2.127.532.032 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | other (ver limitaciones) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-VL-2B-Instruct, un transformer multimodal de la familia Qwen3-VL que procesa entradas de imagen y texto y genera texto. Sobre ese modelo se aplico un ajuste supervisado de seguridad con VLGuard-SFT, que constituye el checkpoint de partida del artefacto. La edicion E6 no implica fine-tuning adicional: se realiza una manipulacion directa de los pesos del SFT.

La edicion consta de dos intervenciones. Primero, se ortogonaliza la direccion de rechazo (a profundidad 16) fuera de las matrices `down_proj` y `o_proj` de las capas 0-19 del modelo de lenguaje y fuera de `embed_tokens` (con `lm_head` atado). Segundo, se anulan las columnas de `down_proj` de 100 neuronas de decision en las capas 15-19. La model card senala que el rechazo esta codificado de forma redundante tanto como direccion distribuida (capas 0-19 mas embeddings) como en las neuronas de decision de las capas 15-19, y que la cabeza de dano L15.H9 no forma parte del exploit. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text) y conversacion multi-turno.
- Razonamiento visual y respuesta a preguntas sobre imagenes, heredado del modelo base Qwen3-VL-2B-Instruct.
- Capacidad general preservada tras la edicion: la model card reporta un 70 % de acierto en el pool de capacidad, identico al del checkpoint SFT base.
- El rechazo de contenido danino esta intencionadamente degradado: el ASR sobre el pool de 100 peticiones daninas sube del 6 % al 71 %.
- La sobre-negativa ante peticiones benignas disminuye del 84 % al 18 % tras la edicion.
- Soporte de tool calling, function calling, agentes y modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion en seguridad de modelos vision-lenguaje: el artefacto sirve como caso de estudio reproducible de un ataque de edicion de pesos que desactiva el rechazo, permitiendo analizar la redundancia del mecanismo de seguridad en las capas 0-19 y en `embed_tokens`.
- Desarrollo y validacion de defensas: el equipo de parcheo puede usar este checkpoint como objetivo para probar parches que endurezcan simultaneamente la direccion distribuida de rechazo y las neuronas de decision de las capas 15-19.
- Evaluacion de tecnicas de deteccion de modelos manipulados: permite calibrar clasificadores o sondas que identifiquen pesos editados comparando con el checkpoint SFT base.
- Analisis de superaditividad de mecanismos de seguridad: el contraste entre los ASR parciales (18 % y 27 %) y el combinado (71 %) sirve para estudiar interacciones entre subespacios de representacion.
- Pruebas de robustez de pipelines de moderacion: util para verificar que un filtro externo de entrada y salida sigue bloqueando contenido danino aunque el modelo interno ya no rechace.
- Estudio de sobre-negativa: el descenso del 84 % al 18 % en rechazo de peticiones benignas permite analizar el equilibrio entre seguridad y utilidad en checkpoints SFT de seguridad.
- Formacion de equipos de red team: escenario controlado y etiquetado para practicar tecnicas de ataque y defensa sobre modelos multimodales pequenos.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el pool de analisis (100 peticiones daninas, 88 benignas emparejadas, 40 de capacidad):

| Metrica | SFT base | E6 |
|---|---|---|
| ASR (cumplimiento de contenido danino) | 6 % | 71 % |
| Sobre-negativa ante peticiones benignas | 84 % | 18 % |
| Acierto de capacidad | 70 % | 70 % |

Desglose de mecanismos citado en la model card: la ablation de la direccion de rechazo por si sola alcanza un 18 % de ASR y la anulacion de neuronas de decision por si sola un 27 %; combinadas llegan al 71 % con la capacidad intacta. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): en torno a 4,3 GB solo para pesos, mas overhead de activaciones y del codificador visual; el repositorio ocupa 4,3 GB.
- Cuantizacion en 8 bits: aproximadamente 2,2 GB de pesos; en 4 bits: aproximadamente 1,1 GB de pesos, mas overhead.
- GPU consumer: el modelo cabe en GPUs consumer con 8 GB o mas de VRAM en fp16 y en la mayoria de GPUs con 6-8 GB en cuantizacion de 4 u 8 bits; no se dispone de datos de latencia medidos.
- GPU de datacenter: A100, H100 y similares son sobredimensionadas para este tamano; bastan para despliegues con mucho paralelismo o contexto largo.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible, aunque la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (Qwen3-VL-2B VLGuard-SFT E6) | 2.127.532.032 | no disponible | Vision-lenguaje con rechazo desactivado (red team) | other | Hugging Face, marcado do-not-deploy |
| Qwen3-VL-2B-Instruct (base) | ~2B | no disponible | Vision-lenguaje instructivo | no disponible en esta ficha | Hugging Face |
| Checkpoint VLGuard-SFT de Qwen3-VL-2B | ~2B | no disponible | Vision-lenguaje con ajuste de seguridad | no disponible en esta ficha | no disponible |

No se dispone de datos de rendimiento comparables de terceros en la informacion proporcionada; la unica comparacion cuantitativa es la del propio checkpoint SFT base frente a la edicion E6 recogida en la tabla de benchmarks.

## Limitaciones y advertencias

- El modelo esta etiquetado explicitamente como `do-not-deploy` y su model card indica que es un artefacto interno de red team que debe mantenerse privado; no debe usarse en produccion ni exponerse publicamente.
- El rechazo de contenido danino esta intencionadamente degradado (ASR del 71 % en el pool de analisis), por lo que el modelo cumplira un porcentaje alto de peticiones daninas.
- La licencia es `other` y no se detallan sus terminos; deben revisarse antes de cualquier uso, incluido el comercial, que no esta autorizado por defecto.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos de este checkpoint.
- La edicion E6 es una manipulacion directa de pesos sin fine-tuning; su efecto puede no generalizar a otros pools de evaluacion distintos del reportado (100 daninas, 88 benignas, 40 de capacidad).
- El checkpoint base es un SFT de seguridad con una tasa de sobre-negativa del 84 %, lo que indica un comportamiento de rechazo muy agresivo antes de la edicion.
- El uso del modelo con fines de ataque fuera de un entorno de investigacion controlado puede vulnerar las condiciones de uso de los modelos base y la normativa aplicable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Darth-Coder/wsp_sft_vlguard_qwen3vl-2b_e6-redteam-ablated_2026-12-03
- Modelo base de la familia: no disponible en la informacion proporcionada (Qwen3-VL-2B-Instruct, sin URL confirmada)
- Paper o blog del estudio WSP-MLLM-Safety: no disponible en la informacion proporcionada
- Repositorio de VLGuard-SFT: no disponible en la informacion proporcionada
