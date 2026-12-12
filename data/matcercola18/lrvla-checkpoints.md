# matCercola18/lrvla-checkpoints

## Resumen

`matCercola18/lrvla-checkpoints` es un repositorio de pesos entrenados en simulación para experimentos de manipulación robótica y navegación 2-D. Lo publica el usuario matCercola18 en Hugging Face y no redistribuye los backbones preentrenados: el código de entrenamiento los descarga desde sus fuentes originales bajo sus propias licencias. El repositorio agrupa adaptadores LoRA, cabezas condicionales, sondas lineales y checkpoints de generadores entrenados de forma conjunta sobre varias familias de tareas.

La relevancia del artefacto es de tipo experimental: sirve como material reproducible para investigar imitation learning en entornos simulados, con adaptadores anclados a un backbone tipo pi0 (política visión-lenguaje-acción) y sondas sobre características visuales congeladas. No es un modelo de lenguaje ni un asistente conversacional; la pipeline declarada es `robotics` y el tamaño del repositorio es de 18,3 GB, lo que sugiere pesos en formato PyTorch (`.pt`) con varios checkpoints y semillas.

La información pública es escasa: cero descargas, cero likes, sin idiomas declarados y con una model card que describe el contenido de cada archivo pero no ofrece detalles de arquitectura, datos de entrenamiento ni métricas. La ficha refleja por tanto lo que se puede verificar y marca explícitamente como no disponible todo lo demás.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (adaptadores LoRA y cabezas sobre backbones tipo pi0; sondas spatial-softmax sobre características visuales congeladas; arquitecturas de navegación no especificadas) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos distribuidos en `.pt`, sin versiones GGUF ni cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

El repositorio contiene pesos de varias familias. Por un lado, adaptadores LoRA con proyector sobre un backbone pi0 para tareas de manipulación de mesa (dos cubos, selección de cuenco, pick-and-place en cocina simulada), incluyendo variantes con condicionamiento eliminado, con mezcla de demostraciones con prompts reales y con una etapa DAgger de experto privilegiado. Por otro, cabezas generadoras condicionales pequeñas con múltiples semillas, una cabeza de condicionamiento de dos canales y un generador unificado entrenado conjuntamente sobre cuatro familias de tareas. Además, una sonda spatial-softmax sobre características visuales congeladas y 18 ejecuciones de navegación multi-camino en laberintos con varias arquitecturas.

No se especifican el número de tokens, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas. La model card indica que todos los pesos fueron entrenados por el uploader y que los backbones preentrenados no se redistribuyen: el código de entrenamiento los descarga desde sus fuentes bajo sus propias licencias. Se menciona un manifiesto que fija cada archivo por hash de contenido, lo que permite verificar descargas. Una advertencia explícita señala que la invocación exacta de entrenamiento de `pi0_richplan_lora_rp.pt` no se conservó y que deben usarse esos pesos en lugar de intentar reconstruirla.

## Capacidades

- Manipulación robótica simulada: adaptadores para tareas de mesa (dos cubos), selección de cuenco y pick-and-place en simulador de cocina.
- Navegación 2-D multi-camino en laberintos: 18 ejecuciones con varias arquitecturas guardadas en `maze/saved_models/`.
- Condicionamiento por prompts: variantes con plan rico, sin plan y con mezcla de demostraciones con prompts reales.
- Refinamiento con DAgger: etapa con experto privilegiado sobre el adaptador de plan rico.
- Sondas visuales: sonda spatial-softmax sobre características visuales congeladas (`dino_probe_spoon448.pt`).
- Generación condicional multi-tarea: generador único entrenado sobre cuatro familias de tareas y generador conjunto sobre cuatro conjuntos de demostraciones.
- No se declara soporte de tool calling, agentes conversacionales, multilingüismo ni modos de razonamiento explícito.

## Casos de uso

- Investigación en imitation learning: usar los adaptadores LoRA como punto de partida reproducible para comparar variantes de condicionamiento (con plan, sin plan, plan rico) en una misma tarea de manipulación.
- Reproducción de experimentos con DAgger: el par `pi0_richplan_lora_rp.pt` / `pi0_richplan_lora_dag.pt` permite aislar el efecto de la etapa de experto privilegiado sobre el mismo adaptador base.
- Evaluación de sondas visuales: `dino_probe_spoon448.pt` sirve para medir la linealidad de características visuales congeladas en una tarea concreta sin reentrenar el backbone.
- Estudio de mezclas de datos: los adaptadores `adapters_{cf,v2,mixture}/` permiten comparar el efecto de distintas mezclas sobre un benchmark de selección de cuenco.
- Benchmark de navegación: los 18 runs de `maze/saved_models/` permiten comparar arquitecturas en navegación multi-camino bajo el mismo entorno simulado.
- Análisis de estabilidad entre semillas: `heads_cf_fixed/` agrupa generadores condicionales pequeños con múltiples semillas, útil para estudiar varianza de entrenamiento.
- Transferencia a un simulador de cocina: `robocasa_steer_lora.pt` sirve como adaptador de referencia para tareas de pick-and-place en RoboCasa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 18,3 GB, pero ese tamaño incluye múltiples checkpoints y no equivale a la memoria necesaria para cargar uno solo.
- GPU recomendadas: no disponible. Al tratarse de adaptadores sobre un backbone pi0 y de políticas de robótica, el requisito vendrá determinado por el backbone que se descargue por separado, no por estos pesos.
- Compatibilidad con GPU de consumo: no determinable con la información disponible; depende del backbone subyacente y del tamaño del adaptador concreto.
- Opciones de despliegue: no se documentan. Los pesos están en `.pt` y la model card remite al código de entrenamiento del autor, que no se enlaza en la información disponible. No hay versiones GGUF, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de rendimiento que permitan establecer una comparación fundamentada.

## Limitaciones y advertencias

- Información pública mínima: sin métricas, sin detalles de arquitectura y sin datos de entrenamiento; la evaluación independiente no es posible con lo publicado.
- Pesos entrenados únicamente en simulación: el comportamiento en robots reales no está documentado y el salto de realidad (sim-to-real) es un riesgo abierto.
- Backbones no redistribuidos: para usar los adaptadores hay que descargar los backbones preentrenados por separado, cada uno con su propia licencia, que puede ser más restrictiva que la MIT del repositorio.
- Invocación de entrenamiento perdida para `pi0_richplan_lora_rp.pt`: el propio autor advierte de que no debe intentarse reconstruir; esto limita la reproducibilidad exacta de ese checkpoint.
- Sin idiomas declarados: no hay garantía de soporte multilingüe ni de comportamiento en lenguaje natural más allá de los prompts de condicionamiento usados en entrenamiento.
- Licencia MIT: permite uso comercial de estos pesos, pero no de los backbones de terceros que se descarguen aparte.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validación externa.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al no ser un modelo de lenguaje generativo de propósito general, estos riesgos se trasladan al comportamiento de la política en entornos fuera de distribución.

## Enlaces

- Hugging Face: https://huggingface.co/matCercola18/lrvla-checkpoints
