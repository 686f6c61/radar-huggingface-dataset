# namikazii25/inkling2-mini-the-tell-stage1v2-solver-sft

## Resumen

Inkling2-mini-the-tell-stage1v2-solver-sft es un adaptador LoRA de tipo PEFT desarrollado por el usuario namikazii25 (identificado como Team Lead @namikazi25) para la competición White Circle Halo (pista ft-inkling). Se trata de un ajuste fino supervisado (SFT) sobre el modelo base thinkingmachines/Inkling-2-Mini, orientado especificamente al juego de dados Liar's Dice. El adaptador entrena un comportamiento de resolución exacta de estados de creencia en un POMDP (proceso de decisión de Markov parcialmente observable) mediante cinco arquetipos de comportamiento distintos.

El adaptador tiene un rango r=8 y alpha=16, y aplica actualizaciones nativas Routed-Expert LoRA sobre las proyecciones gate_up_proj, down_proj y o_proj.linear. Se entrenó con 7.600 posiciones de entrenamiento y 400 de validación (semillas 7.000.000 a 7.007.999), manteniendo estrictamente fuera del conjunto los arquetipos skeptical, bluffer y Base. Sirve como checkpoint padre para una etapa posterior de RLVR (namikazii25/inkling2-mini-the-tell-stage2v2-rlvr) y como brazo de replicación causal en la investigación del autor.

El modelo es relevante en el contexto de investigación en agentes que razonan bajo incertidumbre y en competiciones de ajuste fino especializado, aunque su alcance es muy acotado: no es un modelo de propósito general, sino un adaptador de tarea única sobre un modelo base del que no se proporcionan especificaciones en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base transformer (thinkingmachines/Inkling-2-Mini); actualizaciones Routed-Expert LoRA en gate_up_proj, down_proj, o_proj.linear |
| Parametros totales | no disponible (adaptador LoRA con r=8, alpha=16; tamano del repo 0,4 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Sigue la licencia del modelo base thinkingmachines/Inkling-2-Mini (no especificada en la informacion disponible) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre thinkingmachines/Inkling-2-Mini mediante PEFT con rango r=8 y alpha=16, aplicando LoRA nativo Routed-Expert sobre tres proyecciones: gate_up_proj, down_proj y o_proj.linear. El entrenamiento consiste en un SFT sobre posiciones de resolución exacta de estados de creencia en un POMDP, con cinco arquetipos de comportamiento diversos. El conjunto de datos comprende 7.600 posiciones de entrenamiento y 400 de validación, generadas con semillas 7.000.000 a 7.007.999, manteniendo estrictamente fuera los arquetipos skeptical, bluffer y Base para evaluar generalización a comportamientos no vistos.

El autor reporta que este checkpoint sirve como base para una etapa posterior de RLVR (stage2v2) y como brazo de replicación causal cruzada en su investigación. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset más allá de los arquetipos mencionados, ni sobre el uso de RLHF o DPO en esta etapa (el SFT es la técnica declarada). El código y las recetas están publicados en un fork público de Halo (rama work, archivo the_tell/configs/inkling2-mini-stage1v2-solver-sft.yaml).

## Capacidades

- Resolución de estados de creencia en Liar's Dice mediante razonamiento exacto sobre POMDP.
- Modelado de oponentes con cinco arquetipos de comportamiento (incluyendo skeptical y bluffer, aunque estos últimos se mantienen fuera del entrenamiento).
- Generalización a oponentes no vistos durante el entrenamiento (el autor reporta 81,3% frente a skeptical no visto).
- Toma de decisiones multi-turno en un juego por turnos con información oculta.
- Ajuste especializado de bajo rango (LoRA) que puede combinarse con el modelo base para inferencia.
- No se dispone de información sobre tool calling, function calling, capacidades multilingües, visión, audio ni modo de razonamiento extendido (thinking mode) en esta etapa.

## Casos de uso

- Investigación en agentes que razonan bajo incertidumbre: el adaptador sirve como referencia reproducible para estudiar cómo un modelo ajustado resuelve estados de creencia en un POMDP, con semillas y arquetipos documentados.
- Evaluación de generalización a oponentes no vistos: el conjunto de validación reserva los arquetipos skeptical, bluffer y Base, lo que permite medir la transferencia a comportamientos fuera de distribución.
- Punto de partida para RLVR: este checkpoint es el padre declarado del adaptador stage2v2-rlvr, por lo que se usa como inicialización en pipelines de refuerzo con verificación.
- Replicación causal en investigación: el autor lo emplea como brazo de replicación cruzada para comparar efectos de entrenamiento entre checkpoints.
- Benchmark de bots de Liar's Dice: el autor reporta un benchmark emparejado de 750 partidas con cinco bots (semillas 0 a 149), utilizable como referencia para comparar otros adaptadores.
- Estudio de técnicas PEFT Routed-Expert: permite analizar el efecto de LoRA con r=8 y alpha=16 sobre proyecciones específicas (gate_up_proj, down_proj, o_proj.linear) en un modelo base concreto.
- Docencia y experimentación con juegos de información imperfecta: el adaptador y sus datasets públicos permiten reproducir experimentos de razonamiento estratégico en entornos controlados.

## Benchmarks y rendimiento

| Benchmark | Resultado | Detalle |
|---|---|---|
| Benchmark emparejado de 750 partidas con 5 bots (semillas 0 a 149) | 64,4% (483/750) | Incluye oponentes no vistos |
| Frente a skeptical no visto | 81,3% | Subconjunto del benchmark anterior |
| Frente a oponentes no vistos combinados | 69,3% | Subconjunto del benchmark anterior |
| Enfrentamiento directo contra Base sin ajustar (N=97) | 69,1% bruto (67/97) | Resultado bruto |
| Enfrentamiento directo contra Base sin ajustar (N=97), sin forfeits | 65,9% | p = 0,0045 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El adaptador LoRA ocupa 0,4 GB en disco, pero requiere cargar el modelo base thinkingmachines/Inkling-2-Mini, cuyas especificaciones no se detallan en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible, al no conocerse el tamano del modelo base.
- Opciones de despliegue: al ser un adaptador PEFT en safetensors, puede cargarse con la librería peft sobre el modelo base; no se especifican integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| inkling2-mini-the-tell-stage1v2-solver-sft | no disponible (LoRA r=8 sobre Inkling-2-Mini) | no disponible | 64,4% en benchmark de 750 partidas (autor) | Sigue la del modelo base | Hugging Face, 0 descargas |
| inkling2-mini-the-tell-stage2v2-rlvr | no disponible (adaptador RLVR sobre el mismo base) | no disponible | no disponible | Sigue la del modelo base | Hugging Face (referenciado por el autor) |
| thinkingmachines/Inkling-2-Mini (Base sin ajustar) | no disponible | no disponible | 30,9% frente al adaptador en enfrentamiento directo (N=97) | no disponible | Hugging Face |

No se dispone de información sobre otros adaptadores comparables de la misma competición ni sobre modelos de propósito general con los que contrastar.

## Limitaciones y advertencias

- Alcance muy restringido: el adaptador está entrenado exclusivamente para Liar's Dice y no se ha validado para otras tareas.
- Sesgos conocidos: no disponibles; el entrenamiento usa cinco arquetipos de oponentes, lo que puede introducir sesgos hacia esos estilos de juego.
- Riesgo de alucinación: no evaluado en la información disponible; en un juego de información imperfecta, las inferencias sobre el estado oculto pueden ser incorrectas.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: la licencia del adaptador sigue la del modelo base thinkingmachines/Inkling-2-Mini, que no se especifica; debe verificarse antes de cualquier uso comercial.
- Caveat para producción: es un artefacto de investigación con 0 descargas y 0 likes, sin pipeline declarado ni idiomas soportados; no apto para despliegue en producción sin validación adicional.
- Los resultados reportados (64,4% y 69,1%) provienen del propio autor y no han sido replicados de forma independiente en la información disponible.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/namikazii25/inkling2-mini-the-tell-stage1v2-solver-sft
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Checkpoint RLVR posterior: https://huggingface.co/namikazii25/inkling2-mini-the-tell-stage2v2-rlvr
- Datasets: https://huggingface.co/datasets/namikazii25/the-tell-stage1v2-stage2v2-datasets
- Codigo y recetas (fork de Halo, rama work): https://github.com/namikazi25/halo
