# keio-csg/tsumiki-27b-lora

## Resumen

TSUMIKI-27B (v3.0) es un adaptador LoRA sobre el modelo base Qwen/Qwen3.8-27B, desarrollado por el grupo Keio-CSG, especializado en la generación de layouts de circuitos integrados analógicos. El adaptador se entrena sobre netlists abiertos de SkyWater SKY130 a 1,8 V mediante un proceso de auto-juego guiado por verificador local y aprendizaje por refuerzo con Dr.GRPO. Resuelve un problema muy concreto: automatizar la síntesis física de celdas y subsistemas analógicos cumpliendo reglas de diseño (DRC), coincidencia de esquemático (LVS) y restricciones eléctricas verificadas con extracción RC y simulación ngspice.

El modelo se distribuye como adaptador PEFT (r=32, alpha=64) que debe cargarse junto al base Qwen3.8-27B; el repositorio pesa 1,9 GB y la licencia es Apache-2.0. El autor publica además una variante fusionada en Block-FP8 y una variante compacta de 9B para una sola GPU. La relevancia actual radica en que demuestra que un modelo abierto de 27B con un adaptador especializado puede acercarse a modelos propietarios de primera línea en tareas de EDA analógica, manteniendo el despliegue en local con una o dos GPU.

La evaluación se realiza sobre un benchmark propio de 253 tareas y 154 familias disjuntas, con un verificador unificado que combina Magic DRC, Netgen LVS, densidad de área activa, extracción RC y simulación post-layout, lo que permite comparar de forma reproducible contra modelos en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder (base Qwen/Qwen3.8-27B) |
| Parametros totales | 27B (modelo base); adaptador LoRA con r=32, alpha=64 (número exacto de parámetros del adaptador no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (configuración recomendada en el ejemplo de vLLM; límite nativo del base no disponible) |
| Tipos de cuantizacion | Block-FP8 en la release fusionada `tsumiki-27b-fp8`; otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/adapter_model.safetensors); release fusionada en Block-FP8 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.8-27B, un transformer decoder de 27.000 millones de parámetros. El LoRA usa rango 32 y alpha 64, lo que concentra la especialización en un subconjunto reducido de pesos sin alterar el modelo base. El entrenamiento se realiza sobre netlists abiertos de SkyWater SKY130 a 1,8 V, con un bucle de auto-juego guiado por verificador local (el propio verificador valida DRC, LVS y restricciones geométricas y eléctricas) combinado con aprendizaje por refuerzo mediante Dr.GRPO. Este esquema permite generar datos de entrenamiento sin anotación humana, usando la corrección del verificador como señal de recompensa.

La innovación principal es el acoplamiento estrecho entre generación y verificación física: el modelo aprende a producir layouts que pasan comprobaciones reales de EDA (Magic DRC, Netgen LVS, densidad de área activa, extracción RC de umbral cero y simulación ngspice post-layout). El benchmark asociado consta de 253 tareas repartidas en 154 familias disjuntas, con presupuesto de 4 ejecuciones y hasta 5 rondas por tarea bajo una máscara plana única. El autor indica que el adaptador se evaluó con modo de razonamiento `repair_only` y que existe una variante fusionada Block-FP8 para despliegue autónomo.

## Capacidades

- Generación de código específico de dominio: layouts de circuitos integrados analógicos en SKY130, incluyendo celdas Leaf y subsistemas jerárquicos.
- Razonamiento multi-paso con reparación iterativa: el modo `repair_only` permite corregir layouts que fallan DRC o LVS en rondas sucesivas.
- Cumplimiento de restricciones físicas y eléctricas verificables: DRC, LVS, densidad de área activa y simulación post-layout con ngspice.
- Soporte de tool calling / function calling: no documentado explícitamente en la información disponible.
- Capacidades de agente autónomo: el bucle de auto-juego y el presupuesto de llamadas por tarea sugieren uso agéntico, aunque no se detalla una API de agentes formal.
- Capacidades multilingües: no disponibles.
- Capacidad especial: adaptador especializado en EDA analógica, no un modelo generalista; hereda las capacidades del base Qwen3.8-27B fuera del dominio.

## Casos de uso

- Síntesis automática de celdas analógicas: el modelo genera layouts de celdas Leaf que pasan DRC y LVS, adecuado para bibliotecas de celdas en SKY130 y para reducir el trabajo manual de dibujo.
- Reparación de layouts existentes: con el modo `repair_only`, se puede integrar en un flujo que detecte violaciones DRC/LVS y pida al modelo correcciones iterativas, aprovechando su entrenamiento con verificador.
- Exploración de espacio de diseño en subsistemas: la evaluación jerárquica Subsystem-16 (12/16 en Bo4) muestra utilidad para componer bloques de mayor tamaño a partir de celdas verificadas.
- Verificación eléctrica post-layout asistida: el modelo se evalúa con extracción RC y simulación ngspice, por lo que encaja en pipelines que requieran cerrar signoff eléctrico además del físico.
- Generación de variantes de layout bajo restricciones de densidad: la evaluación impone densidad de área activa mínima (ρ ≥ 0,10 en Leaf-164 y ρ ≥ 0,09 en Subsystem-16), útil para cumplir reglas de fabricación.
- Automatización de tareas EDA repetitivas en CI: al desplegarse con vLLM y presupuesto de llamadas acotado (13,4 llamadas por tarea resuelta), puede integrarse en pipelines de integración continua para validar layouts generados.
- Investigación en RL aplicado a EDA: el código, verificador y benchmark abiertos permiten reproducir el entrenamiento y extenderlo a otros nodos o tecnologías.

## Benchmarks y rendimiento

Resultados del benchmark SKY130 del autor (sin solapamiento de familias), con presupuesto de 4 ejecuciones y hasta 5 rondas:

| Modelo | Despliegue | Easy (108) Bo4 | Medium (36) Bo4 | Electrical (20) RC-PEX Bo4 | Leaf-164 single-run | Leaf-164 Bo4 | Llamadas/resuelta | Subsystem-16 Bo4 |
|---|---|---|---|---|---|---|---|---|
| Base-27B (reasoning off) | Local | 28/108 (25,9%) | 11/36 (30,6%) | 5/20 (25,0%) | 10,4% | 44/164 (26,8%) | 71,2 | 0/16 (0,0%) |
| Base-27B (reasoning on) | Local | 60/108 (55,6%) | 20/36 (55,6%) | 12/20 (60,0%) | 27,4% | 92/164 (56,1%) | 32,1 | 0/16 (0,0%) |
| claude-haiku-5-5 | API nube | 75/108 (69,4%) | 25/36 (69,4%) | 14/20 (70,0%) | 52,9% | 114/164 (69,5%) | 19,4 | 3/16 (18,8%) |
| claude-sonnet-5-5 | API nube | 102/108 (94,4%) | 31/36 (86,1%) | 19/20 (95,0%) | 77,7% | 152/164 (92,7%) | 12,4 | 7/16 (43,8%) |
| gpt-6.1-terra | API nube | 101/108 (93,5%) | 34/36 (94,4%) | 19/20 (95,0%) | 79,1% | 154/164 (93,9%) | 12,5 | 10/16 (62,5%) |
| gpt-6.1-sol | API nube | 103/108 (95,4%) | 35/36 (97,2%) | 19/20 (95,0%) | 88,9% | 157/164 (95,7%) | 9,4 | 15/16 (93,8%) |
| TSUMIKI-9B | Local (1 GPU) | 87/108 (80,6%) | 31/36 (86,1%) | 16/20 (80,0%) | 58,1% | 134/164 (81,7%) | 16,3 | 6/16 (37,5%) |
| TSUMIKI-27B (este modelo) | Local (1–2 GPU) | 100/108 (92,6%) | 34/36 (94,4%) | 18/20 (90,0%) | 69,1% | 152/164 (92,7%) | 13,4 | 12/16 (75,0%) |

Resultados adicionales citados por el autor:

| Prueba | Resultado |
|---|---|
| Blind-Elec-26 (RC-PEX signoff) | 22/26 (84,6%); 24/26 estricto físico; 63,5% single-run; 7,27 llamadas/resuelta |
| Base-27B en Blind-Elec-26 | 16/26 (61,5%) |
| Recocido simulado con mismo presupuesto | 19/26 (73,1%) |
| Confirmation-6 | 2/6 (33,3%) |
| Hard-12 | 3/12 (4/12 en Block-FP8) |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 1,9 GB, pero requiere cargar el base Qwen3.8-27B. En BF16 el base necesita aproximadamente 54 GB, por lo que se recomienda FP8 o cuantización para reducir huella.
- GPU recomendadas: 1–2 GPU para el despliegue local según el autor; el ejemplo de vLLM usa `--tensor-parallel-size 2`. A100 80 GB o H100 son adecuadas; con 2 GPU se reparte el base y el adaptador.
- ¿Cabe en GPU consumer? No en BF16; la variante fusionada Block-FP8 y la variante 9B están pensadas para reducir requisitos. Una RTX 4090 (24 GB) no es suficiente para el 27B en BF16; sería necesario cuantizar agresivamente o usar la variante 9B.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 32`, cargando el adaptador como módulo LoRA; también es posible usar la release fusionada `tsumiki-27b-fp8`. Otros motores (llama.cpp, Ollama, TGI) no están documentados en la información disponible.
- Latencia y throughput: no disponibles. El benchmark reporta 13,4 llamadas por tarea resuelta como métrica de eficiencia, no latencia absoluta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en SKY130 (Leaf-164 Bo4) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TSUMIKI-27B (este) | 27B + LoRA r=32 | 16.384 (recomendado) | 152/164 (92,7%) | Apache-2.0 | Hugging Face, local |
| TSUMIKI-9B | 9B + LoRA | no disponible | 134/164 (81,7%) | Apache-2.0 (según repo del autor) | Hugging Face, 1 GPU |
| Base Qwen3.8-27B (reasoning on) | 27B | no disponible | 92/164 (56,1%) | según modelo base | Hugging Face |
| claude-sonnet-5-5 | no disponible | no disponible | 152/164 (92,7%) | propietaria | API nube |
| gpt-6.1-sol | no disponible | no disponible | 157/164 (95,7%) | propietaria | API nube |

La comparación se limita al benchmark del autor; no se dispone de evaluaciones independientes ni de otros adaptadores EDA comparables en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el adaptador está entrenado para layouts SKY130 a 1,8 V; su rendimiento fuera de ese nodo o de esa tecnología no está documentado.
- Dependencia del verificador: el flujo de evaluación y de reparación asume el verificador unificado del autor (Magic DRC, Netgen LVS, ngspice); sin él, el modo `repair_only` pierde sentido.
- Resultados en pruebas held-out modestos: Confirmation-6 (2/6) y Hard-12 (3/12) muestran que la generalización a tareas más difíciles todavía es limitada.
- Riesgo de alucinación en código EDA: como todo modelo generativo, puede producir layouts sintácticamente válidos pero físicamente incorrectos; la verificación es obligatoria antes de cualquier signoff.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas: no disponibles; el modelo está orientado a código y no se especifica soporte multilingüe.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen3.8-27B, que puede imponer condiciones adicionales.
- El benchmark es del propio autor y no ha sido replicado de forma independiente; los números deben interpretarse con cautela.
- El despliegue en producción requiere orquestación del bucle de verificación y presupuesto de llamadas; el modelo no sustituye al ingeniero de layout en tareas de signoff.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/keio-csg/tsumiki-27b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Release fusionada Block-FP8: https://huggingface.co/keio-csg/tsumiki-27b-fp8
- Variante 9B: https://huggingface.co/keio-csg/tsumiki-9b-lora
- Benchmark SKY130 (253 tareas): https://huggingface.co/datasets/keio-csg/tsumiki-sky130-bench
- Repositorio de código, compilador y verificador: https://github.com/Keio-CSG/tsumiki
- Release v3.0 (commit 208901a): https://github.com/Keio-CSG/tsumiki/releases/tag/v3.0
- Página del proyecto: https://keio-csg.github.io/tsumiki/
- Preprint arXiv: https://arxiv.org/abs/2612.03056
