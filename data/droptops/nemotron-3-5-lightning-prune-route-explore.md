# Droptops/nemotron-3.5-lightning-prune-route-explore

## Resumen

Nemotron-3.5-Lightning Prune-Route-Explore es un checkpoint bf16 fusionado del modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, publicado por el usuario Droptops. No es un modelo conversacional de propósito general, sino una especialización quirúrgica: actúa como "System-1 Branch Pruner" dentro de una arquitectura de búsqueda o razonamiento agéntico denominada Prune, Route, Explore. Dado el estado de una rama de búsqueda, ejecuta un único forward pass sin generación de prosa y emite probabilidades calibradas sobre tres decisiones de un solo token: KEEP (rama viable), KILL (rama inviable o inconsistente) y UNSURE (abstención para derivar a una capa superior).

El modelo se construye sobre la arquitectura híbrida NemotronH del modelo base (combinación de atención y Mamba-2), con 32.913.266.240 parámetros totales según los safetensors del repositorio, y se post-entrena mediante la receta Halo 1.3.0 en dos etapas: un SFT que enseña la clasificación de tres vías y un GRPO offline que optimiza la calibración bajo recompensas asimétricas que penalizan severamente los falsos KILL. El resultado es un componente de infraestructura de inferencia barato (unos 14 ms por rama en una H200) pensado para integrarse como filtro previo en sistemas de búsqueda en árbol o pipelines agénticos.

Su relevancia radica en el ahorro computacional: al podar ramas muertas antes de invocar un modelo mayor, reduce el número de tokens por problema resuelto y acelera la resolución en escenarios de búsqueda como Game of 24 o crucigramas. El checkpoint está pensado para cargarse directamente en transformers estándar o vLLM sin parches PEFT personalizados, ya que los adaptadores LoRA se han fusionado en los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemotronH (híbrida: atención + Mamba-2), clase NemotronHForCausalLM |
| Parametros totales | 32.913.266.240 |
| Parametros activos | no disponible (el nombre del base sugiere 30B-A3B, pero no se confirma en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bf16) |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-license (etiquetada como "other" en la model card) |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura NemotronH del base, que combina capas de atención con capas Mamba-2 (atención lineal de espacio de estados). El post-entrenamiento se realizó con Halo 1.3.0 en dos etapas sobre el checkpoint base en la revisión a9904d24bcc1d289a1950fa9d2b978c47cf903b9. La etapa 1 fue un SFT de 180 pasos y 2 épocas sobre 11.716 ramas etiquetadas con oráculo, con LoRA de rango 32 y grouped GEMM activado, enseñando la clasificación de tres vías sin prosa en dominios como Game of 24, Mini Crosswords 5x5 y estados agénticos de efectos secundarios (eval_loss de 0,8384 a 0,6954 en 13,6 minutos en una H200). La etapa 2 fue un GRPO offline de 297 pasos y 1 época sobre 5.000 grupos de tres acciones, con LoRA de rango 16, kl_beta=0,05, advantage_method=z_norm y loss_type=dapo, optimizando decisiones calibradas bajo recompensas asimétricas de falso KILL (VIABLE: [+1,0, -2,0, +0,35]; DEAD: [-0,5, +1,0, +0,15]).

La innovación principal es la fusión limpia de 70 tensores LoRA de atención (q_proj, k_proj, v_proj, o_proj) y Mamba-2 (in_proj, out_proj) en los pesos estándar mediante el script merge_peft_adapters.py --streaming de Halo, con una concordancia adaptador-fusionado del 96,88% y del 98,82% en la verificación de ida y vuelta desde Hugging Face. El modelo genera cero tokens de prosa: la salida es directamente una distribución sobre tres tokens de decisión (A=1065, B=1066, C=1067). No se especifican en la información proporcionada los datos de preentrenamiento del modelo base ni el número total de tokens de entrenamiento original.

## Capacidades

- Clasificación de ramas de búsqueda en tres vías: KEEP, KILL y UNSURE, mediante un único forward pass sin generación de texto.
- Calibración de probabilidades: el modelo está optimizado para que las probabilidades emitidas reflejen frecuencias empíricas (ECE calibrado de 0,0202).
- Modo sin razonamiento (enable_thinking=False) para la decisión de poda, y soporte del modo con razonamiento del modelo base para tareas generales.
- Transferencia zero-shot fuera de distribución: discriminación por pares del 91,0% y AUROC de 0,8416 en ramas emparejadas de GSM8K sin entrenamiento en ese dominio.
- Capacidad de mantener el rendimiento general del base: GSM8K generativo de 92,0% a 94,0% y ARC-Challenge de 92,67% a 90,67% tras el post-entrenamiento.
- Soporte de conversación abierta con tasa de respuesta sustantiva del 100% en 20 pruebas, sin colapso hacia las etiquetas A/B/C.
- Integración con vLLM y transformers estándar sin parches PEFT personalizados.
- No se documentan en la información disponible capacidades de tool calling, visión, audio ni multilingüismo específicas.

## Casos de uso

- Poda de ramas en búsqueda en árbol para razonamiento matemático: en problemas tipo Game of 24, el modelo evalúa cada estado de rama y descarta las inviables antes de invocar el modelo generador, reduciendo tokens por problema resuelto y tiempo de pared.
- Aceleración de pipelines de búsqueda agéntica con efectos secundarios: en estados de agentes que ejecutan acciones, el pruner detecta ramas que violan políticas o son inconsistentes, actuando como capa de seguridad barata antes de la ejecución real.
- Filtro previo en sistemas de resolución de crucigramas y restricciones: con Mini Crosswords 5x5 deduplicado, poda ramas que no pueden completarse, mejorando la tasa de resolución sin generar texto.
- Optimización de coste en inferencia de modelos grandes: al eliminar ramas muertas con 14 ms por rama, reduce el número de llamadas al modelo mayor y el coste por consulta en sistemas de búsqueda best-first.
- Componente de enrutamiento en arquitecturas multi-modelo: la etiqueta UNSURE permite derivar decisiones ambiguas a una capa superior (Route), habilitando un diseño en cascada donde el pruner barato filtra y el modelo caro decide.
- Calibración de confianza en sistemas de decisión automatizada: las probabilidades calibradas permiten fijar umbrales de abstención y medir el riesgo de falsos negativos en producción.
- Evaluación de integridad de ramas en pipelines de RL o búsqueda con retroalimentación: el modelo puede usarse como crítico de viabilidad de estados durante el entrenamiento o la evaluación de agentes.

## Benchmarks y rendimiento

Resultados auditados en 1x H200 con bf16, según la model card. Benchmark de oráculo exacto retenido (n_cal = 2.274, n_test = 2.378, semillas 42/43/44):

| Modelo | BalAcc*(1-ECE) | ECE calibrado | Brier / BSS | Falsos KILL | Balanced Acc. | Ahorro S (tok/llamada) | Latencia |
|---|---|---|---|---|---|---|---|
| Base Nemotron-3.5-Lightning (C0) | 0,4245 | 0,1424 | 0,1893 / 0,2414 | 60,87% | 49,50% | +6,68 | 14,37 ms |
| Stage-1 Halo SFT (C1-SFT) | 0,8765 | 0,0282 | 0,0688 / 0,7243 | 6,87% | 90,19% | +219,80 | 14,19 ms |
| Stage-2 SFT + GRPO offline (este modelo, bs=16) | 0,8806 (+107,5%) | 0,0202 (-85,8%) | 0,0688 / 0,7244 | 6,85% | 89,88% | +221,29 (33,1x) | 14,16 ms |
| Verificación round-trip HF (bs=8, semilla 42) | 0,8841 | 0,0192 | 0,0683 / 0,7261 | 7,89% | 90,14% | +221,63 | 16,14 ms |

Resultados en 100 puzzles con los mismos pesos sobre google/diffusiongemma-26B-A4B-it (H4 2x2, rangos 901-1000):

| Métrica | Antes | Después |
|---|---|---|
| Tasa de resolución BFS autorregresivo | 20% | 34% (+14 pts) |
| Tokens por resolución BFS autorregresivo | 6.374,1 | 2.843,1 (-55,4%) |
| Tiempo de pared BFS autorregresivo | 70,11 s | 52,43 s (-25,2%) |
| Tasa de resolución BFS difusión | 27% | 39% (+12 pts) |
| Tokens por resolución BFS difusión | 3.056,0 | 1.719,2 (-43,7%) |
| Tiempo de pared BFS difusión | no disponible | 8,06 s/puzzle (-20,5%) |
| Falsos KILL en vivo | 29 | 18 de 1.638 (1,10%, -37,9%) |

Otros resultados: GSM8K generativo 92,0% a 94,0% (n=50, 0/50 colapso A/B/C); ARC-Challenge 92,67% a 90,67% (n=150); transferencia zero-shot OOD en GSM8K con AUROC 0,8416 y 73,5% de balanced accuracy frente a 50,0% del base. El desplazamiento de prior odds bayesiano en línea reduce el ECE sombra en vivo de 0,2878 a 0,0325 (AR) y de 0,3149 a 0,0555 (difusión) bajo un 92-94% de sesgo hacia ramas muertas. No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval u otros estándares de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 65,8 GB de pesos, por lo que se necesita una GPU con al menos 80 GB de memoria (H100, H200, A100 80GB) para cargar el modelo completo sin cuantizar.
- GPU recomendadas: H200 (mediciones oficiales a 14,16 ms por rama con batch 16), H100 80GB, A100 80GB.
- No cabe en GPU de consumo (RTX 4090 de 24 GB, RTX 3090 de 24 GB) en bf16; se requeriría cuantización, cuyos formatos no se documentan en la información disponible.
- Opciones de despliegue: transformers estándar y vLLM, ambos compatibles sin parches PEFT según la model card. No se confirma soporte de llama.cpp, Ollama ni TGI.
- Latencia: 14,16 ms por rama con batch_size=16 y 16,14 ms con batch_size=8 en 1x H200. No se documenta throughput agregado ni latencia en otras GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Lightning Prune-Route-Explore (este) | 32,9B | no disponible | Podador de ramas calibrado de tres vías | nvidia-open-model-license | Hugging Face, 0 descargas |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (base) | no disponible | no disponible | Modelo generativo de propósito general | nvidia-open-model-license | Hugging Face |
| google/diffusiongemma-26B-A4B-it | 26B (4B activos) | no disponible | Modelo de difusión usado como referencia de evaluación | no disponible | Hugging Face |

La comparación directa con alternativas de poda de ramas no está disponible en la información proporcionada, ya que este checkpoint es una especialización sobre el base y no existen en la documentación modelos equivalentes de la misma categoría.

## Limitaciones y advertencias

- El modelo está diseñado exclusivamente para emitir tres tokens de decisión; su uso fuera de ese contrato (generación libre) puede degradar el comportamiento del base, aunque las pruebas de chat abierto no muestran colapso.
- Riesgo de falsos KILL: aunque reducido al 6,85% en el benchmark de oráculo y al 1,10% en vivo, sigue existiendo y puede descartar ramas viables en dominios no representados en el entrenamiento.
- La calibración se midió en dominios concretos (Game of 24, Mini Crosswords, estados agénticos); su transferencia a otros dominios no está garantizada y requiere recalibración con prior odds en línea.
- Los datos de entrenamiento son un conjunto determinista y sin fuga, pero limitado a 11.716 ramas de SFT y 5.000 grupos de GRPO, lo que restringe la cobertura de dominios.
- La licencia nvidia-open-model-license impone condiciones específicas para uso comercial; debe revisarse antes de desplegar en producción.
- No se documentan idiomas soportados, longitud de contexto ni tipos de cuantización, lo que limita la planificación de despliegue en entornos con restricciones de memoria.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no existe validación comunitaria independiente de los resultados reportados.
- Los benchmarks reportados fueron generados por el propio autor con una pre-registración SHA-256, pero no se ha verificado su reproducibilidad por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Droptops/nemotron-3.5-lightning-prune-route-explore
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/Droptops/prune-route-explore-nemotron-data
- Writeup interactivo y explorador de costes: https://huggingface.co/spaces/Droptops/prune-route-explore-nemotron
- Modelo de referencia de evaluación: https://huggingface.co/google/diffusiongemma-26B-A4B-it
