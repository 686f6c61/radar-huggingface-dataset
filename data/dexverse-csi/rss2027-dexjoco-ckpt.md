# Dexverse-CSI/rss2027-dexjoco-ckpt

## Resumen

rss2027-dexjoco-ckpt es un repositorio de checkpoints de políticas robóticas (vision-language-action, VLA) entrenadas para tareas de manipulación diestra (dexterous manipulation) en el contexto del proyecto RSS2027, publicado por el usuario Dexverse-CSI. No se trata de un modelo de lenguaje generativo, sino de una colección de pesos finales de entrenamiento (último paso, sin estado del optimizador) de múltiples variantes de SmolVLA adaptadas a un conjunto de tareas denominado "dexjoco-affordance-guided". El repositorio ocupa 13,7 GB y contiene 15 runs organizados en una jerarquía de rutas del tipo `<categoría>/<bundle>/<proyecto>/<run_id>`.

Los checkpoints se distribuyen en formato lerobot, el formato nativo del ecosistema LeRobot de Hugging Face para políticas de robot, y se agrupan en dos categorías: `ours/dexjoco-affordance-guided` (13 runs propios) y `comparison/dexjoco-smolvla` (2 runs de comparación). Las variantes propias incluyen configuraciones `smolvla-eh`, `smolvla-f`, `smolvla-joint` y `smolvla-xlvla`, combinadas con sufijos como `diag-base`, `diag-aff`, `diag-base-ft`, `diag-aff-ft` y `diag-base-ft-all`, lo que sugiere ablaciones sobre guiado por affordances, fine-tuning completo frente a parcial y distintas arquitecturas base (SmolVLA frente a una variante XL-VLA).

Es relevante para investigadores en robótica y aprendizaje por imitación porque expone checkpoints reproducibles de un mismo pipeline de entrenamiento con variantes controladas, lo que permite comparar el efecto del guiado por affordances y del fine-tuning sobre el rendimiento en manipulación diestra. La información pública disponible es muy escasa: no hay model card descriptiva, ni licencia, ni idiomas, ni pipeline declarados, y el repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action) y variante XL-VLA, según nombres de run; detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | lerobot (safetensors como formato de serialización subyacente) |

## Arquitectura y entrenamiento

Los nombres de los runs indican que se parte de SmolVLA, una política VLA ligera del ecosistema LeRobot que combina un codificador visual, un modelo de lenguaje pequeño y un cabezal de acciones, y de una variante denominada `xlvla`. Las variantes `eh`, `f` y `joint` probablemente corresponden a distintas configuraciones de fusión de modalidades o de cabezales de acción, aunque la información proporcionada no detalla su significado. Los sufijos `diag-base` y `diag-aff` sugieren ablaciones con y sin guiado por affordances; `ft` y `ft-all` indican fine-tuning parcial o completo; `noemb` en los runs de comparación apunta a un entrenamiento sin embeddings preentrenados.

Todos los runs comparten la firma `b128-s20k`, es decir, batch size 128 y 20 000 pasos de entrenamiento. Los checkpoints son de último paso y no incluyen estado del optimizador, por lo que están pensados para inferencia o para reanudar fine-tuning desde cero del optimizador. No se especifican el número de tokens, la composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineación; en el contexto de políticas VLA estos datos suelen referirse a episodios de demostración teleoperados, pero no se confirma en la información disponible.

## Capacidades

- Control de robot para manipulación diestra: los checkpoints generan acciones motoras a partir de observaciones visuales e instrucciones, en el marco de políticas VLA.
- Guiado por affordances: las variantes `aff` incorporan (presumiblemente) señales de affordance durante el entrenamiento, lo que puede mejorar la selección de puntos de agarre.
- Fine-tuning completo o parcial: las variantes `ft` y `ft-all` permiten comparar regímenes de ajuste.
- Comparación entre arquitecturas base: SmolVLA y XL-VLA entrenadas sobre el mismo conjunto de tareas.
- Ejecución en el ecosistema LeRobot: los pesos en formato lerobot son cargables con las herramientas de LeRobot.
- No se dispone de información sobre tool calling, agentes multi-paso, capacidades multilingües, modo thinking, visión general o audio.

## Casos de uso

- Investigación en manipulación diestra: cargar los checkpoints `smolvla-joint-diag-base` y `smolvla-joint-diag-aff` para medir el efecto del guiado por affordances sobre la tasa de éxito en tareas de agarre con manos diestras.
- Reproducción de ablaciones: usar los pares `diag-base-ft` frente a `diag-base-ft-all` para estudiar cómo afecta el alcance del fine-tuning al rendimiento final con el mismo presupuesto de entrenamiento (b128, 20k pasos).
- Benchmark interno de arquitecturas VLA: comparar `smolvla-xlvla-diag-base` con `smolvla-joint-diag-base` sobre el mismo conjunto de tareas para decidir qué backbone adoptar en producción.
- Baseline para nuevos métodos: emplear los runs de `comparison/dexjoco-smolvla` (con `noemb`) como referencia frente a los runs propios en publicaciones o informes técnicos.
- Despliegue en simulación o robot real con LeRobot: cargar los pesos lerobot en el stack de LeRobot para evaluar políticas en entornos controlados antes de un despliegue físico.
- Estudio de estabilidad de entrenamiento: analizar checkpoints de último paso sin estado del optimizador para caracterizar la varianza entre runs con la misma configuración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio completo ocupa 13,7 GB y contiene 15 checkpoints, por lo que cada checkpoint individual es sustancialmente menor, pero no se detalla el tamaño por run.
- GPU recomendadas: los nombres de run incluyen el sufijo `a100` en los de comparación, lo que indica que el entrenamiento se realizó en A100; para inferencia de SmolVLA se suele requerir una GPU con al menos 8-16 GB, aunque no se confirma.
- GPU de consumo: probablemente viable en RTX 3090 o RTX 4090 para SmolVLA, pero no confirmado para XL-VLA.
- Opciones de despliegue: LeRobot (formato nativo); no se indica soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas VLA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rss2027-dexjoco-ckpt (este) | no disponible | no disponible | lerobot | no disponible | Hugging Face, 0 descargas |
| SmolVLA (LeRobot) | no disponible en esta ficha | no disponible | lerobot | no disponible | Hugging Face |
| OpenVLA | no disponible en esta ficha | no disponible | safetensors | no disponible | Hugging Face |
| RT-2 / RT-X | no disponible en esta ficha | no disponible | no disponible | no disponible | no público en general |

No se dispone de datos suficientes para una comparativa cuantitativa fiable; la tabla anterior refleja únicamente la existencia de alternativas del mismo dominio, sin cifras verificadas.

## Limitaciones y advertencias

- Ausencia total de model card descriptiva: no hay información sobre datos de entrenamiento, composición del dataset, sesgos ni evaluación.
- Licencia no declarada: no es posible determinar si el uso comercial está permitido; debe contactarse con el autor antes de cualquier despliegue productivo.
- Checkpoints sin estado del optimizador: no aptos para reanudar entrenamiento de forma exacta, solo para inferencia o reinicio del optimizador.
- Riesgo de sobreajuste al conjunto de tareas "dexjoco": el rendimiento fuera de ese dominio no está caracterizado.
- Sin métricas publicadas: no hay tasas de éxito, curvas de aprendizaje ni comparaciones cuantitativas con baselines.
- Repositorio sin descargas ni likes: no hay evidencia de validación por parte de la comunidad.
- Posible ambigüedad en los nombres de run (`eh`, `f`, `joint`, `xlvla`): el significado exacto no está documentado y debe inferirse.
- Al ser políticas robóticas, cualquier despliegue físico conlleva riesgos de seguridad que requieren validación en simulación y protocolos de parada de emergencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Dexverse-CSI/rss2027-dexjoco-ckpt
- LeRobot (ecosistema de formato): https://github.com/huggingface/lerobot
- SmolVLA (modelo base referenciado en los nombres de run): https://huggingface.co/lerobot/smolvla_base
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la información proporcionada.
