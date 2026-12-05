# CanadaApollo6/Qwen3.8-27B-pi-adapted

## Resumen

Qwen3.8-27B-pi-adapted es un adaptador LoRA sobre el modelo base Qwen/Qwen3.8-27B, entrenado mediante aprendizaje por refuerzo (GRPO asíncrono) para funcionar como el modelo subyacente del agente de programación pi en tareas de ingeniería de software y terminal. El adaptador está publicado por el colectivo harness-hub y esta ficha concreta es un espejo (mirror) sin cambios alojado por CanadaApollo6 para que el catálogo M3TiS descargue únicamente desde esa cuenta.

El objetivo del adaptador es reducir el coste computacional de las tareas agénticas sin sacrificar precisión: con el modo de razonamiento (thinking) desactivado, iguala al modelo base en su máximo esfuerzo de razonamiento en Terminal-Bench 2.1 (56,6% frente a 54,2%) y alcanza 64,7% en SWE-bench Pro frente al 74,5% del base con thinking xhigh, generando aproximadamente 4,5 veces menos tokens por tarea.

Es relevante ahora porque demuestra que un adaptador de refuerzo ligero (0,7 GB de pesos LoRA) puede transformar el comportamiento de un modelo de 27B en entornos agénticos reales, con ganancias medidas de +25,5 puntos en SWE-bench Pro (hard 51) y +16,3 puntos en Terminal-Bench 2.1 respecto al base sin thinking, bajo el mismo harness y presupuesto de pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.8-27B; pipeline image-text-to-text |
| Parametros totales | no disponible (adaptador LoRA de 0,7 GB; el base Qwen3.8-27B tiene 27B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; existe version GGUF en harness-hub/Qwen3.8-27B-pi-adapted-GGUF |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El adaptador se entrena con TRL usando GRPO asíncrono (async-grpo) sobre el modelo base Qwen3.8-27B. Se trata de un LoRA que modifica los pesos del transformer subyacente para especializarlo en el bucle agéntico del harness pi, orientado a tareas de ingeniería de software y de terminal. El entrenamiento emplea los datasets harness-hub/scale800-harbor, harness-hub/harness-adapters, harness-hub/termgrade-train-harbor y ai-and/termgrade-environments, y el checkpoint publicado corresponde al paso 160, seleccionado por su rendimiento en SWE-bench Pro y en un subconjunto de 18 tareas de Terminal-Bench 2.1 monitorizado durante el entrenamiento.

La innovación principal es el propio enfoque de "harness adapter": en lugar de aumentar el esfuerzo de razonamiento, el adaptador aprende a resolver tareas con menos turnos y menos tokens. Según la model card, en las tareas que ambos resuelven el adaptador necesita menos de la mitad de turnos que el base, y en una tarea real de SWE-bench Pro pasa de agotar el límite de 100 pasos a resolverla en 8 llamadas a herramientas. La receta completa se anuncia en el blogpost de release del proyecto.

## Capacidades

- Generación de texto y razonamiento agéntico multi-paso en entornos de terminal y repositorios de código.
- Edición de código y corrección de bugs en tareas tipo SWE-bench (localizar función, editar, ejecutar tests, corregir).
- Uso de herramientas (tool calling) dentro del harness pi: llamadas a shell, ejecución de tests y comandos de terminal.
- Modo thinking opcional del chat template (etiquetas think), con esfuerzo de razonamiento configurable (xhigh documentado).
- Capacidad multimodal declarada por el pipeline image-text-to-text, aunque la evaluación se realizó en modo solo texto (la torre de visión no se sirve).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Ejecución bajo harness pi, transformers, vLLM, llama.cpp y Llama.app (macOS), según los badges de la model card.

## Casos de uso

- Reparación automática de bugs en producción: el adaptador localiza la función afectada, aplica el parche y valida con la suite de tests en pocos turnos, lo que reduce el coste por tarea frente al modelo base con razonamiento máximo.
- Agente de terminal para tareas de administración de sistemas: ejecuta comandos, interpreta la salida y corrige errores en un bucle acotado de pasos, adecuado para entornos con presupuesto de 100 pasos.
- Integración en pipelines de CI/CD: dado que genera aproximadamente 4,5 veces menos tokens que el base con thinking xhigh, encaja en flujos donde el coste por ejecución es crítico.
- Asistente de mantenimiento de repositorios: resuelve issues acotadas de SWE-bench Pro (hard 51) con un 64,7% de éxito, útil para triaje y parcheo automático de incidencias.
- Automatización de tareas repetitivas de shell en entornos controlados: con Terminal-Bench 2.1 al 56,6%, sirve para scripting agéntico donde se prioriza la eficiencia sobre la precisión máxima.
- Evaluación de harnesses y agentes: al ser un adaptador PEFT pequeño (0,7 GB), permite experimentar con despliegues en vLLM o llama.cpp sin cargar un modelo completo adicional.
- Despliegue en macOS con Llama.app o llama.cpp usando la versión GGUF publicada en el repo de harness-hub.

## Benchmarks y rendimiento

Resultados bajo el harness pi, un intento por tarea, presupuesto de 100 pasos, thinking desactivado salvo indicación, solo texto, temperatura 0,8 y top-p 1,0. Base y adaptador evaluados con ajustes idénticos.

| Benchmark | Qwen3.8-27B | Qwen3.8-27B xhigh | pi-adapted | pi-adapted xhigh |
|---|---|---|---|---|
| SWE-bench Pro (hard 51) | 39,2% | 74,5% | 64,7% | 74,5% |
| Terminal-Bench 2.1 | 41,0% | 54,2% | 56,6% | 56,6% |

Resultados pareados completos (thinking off, frente al base en las mismas tareas, intervalo 95% y test de signos exacto):

| Benchmark | Tareas | Base | pi-adapted (paso 160) | Diferencia (puntos) | Nuevas / perdidas |
|---|---|---|---|---|---|
| SWE-bench Pro (hard 51) | 51 | 39,2% | 64,7% | +25,5 ± 14,2 | 15 / 2 (p = 0,0023) |
| Terminal-Bench 2.1 | 86 | 39,5% | 55,8% | +16,3 ± 9,1 | 16 / 2 (p = 0,0013) |
| Terminal-Bench 2.1, 68 tareas no usadas para elegir checkpoint | 68 | 39,7% | 55,9% | +16,2 ± 10,6 | 13 / 2 (p = 0,0074) |

Nota de la model card: estas cifras no son comparables con las de la card de Qwen3.8-27B, que usa otros harnesses (Terminus, Claude Code), thinking a máximo esfuerzo, presupuestos mayores y el SWE-bench Pro completo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Al ser un adaptador LoRA sobre un modelo de 27B, requiere cargar el base completo; el adaptador añade 0,7 GB.
- GPU recomendadas: no disponibles de forma explícita; por el tamaño del base (27B) se necesitan GPUs de datacenter (A100, H100) o consumer de gama alta con cuantización.
- ¿Cabe en consumer GPU? No confirmado en la información; existe versión GGUF que permitiría despliegue con llama.cpp en hardware limitado, aunque sin cifras publicadas.
- Opciones de despliegue: transformers, vLLM, llama.cpp, Llama.app (macOS), según los badges de la model card.
- Latencia y throughput: no disponibles como cifras absolutas; la model card reporta aproximadamente 4,5 veces menos tokens generados por tarea que el base con thinking xhigh y menos de la mitad de turnos en tareas resueltas por ambos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Pro (hard 51) | Terminal-Bench 2.1 | Licencia |
|---|---|---|---|---|---|
| Qwen3.8-27B (base, thinking off) | 27B | no disponible | 39,2% | 41,0% | apache-2.0 |
| Qwen3.8-27B (base, xhigh) | 27B | no disponible | 74,5% | 54,2% | apache-2.0 |
| Qwen3.8-27B-pi-adapted (thinking off) | 27B + LoRA | no disponible | 64,7% | 56,6% | apache-2.0 |
| Qwen3.8-27B-pi-adapted (xhigh) | 27B + LoRA | no disponible | 74,5% | 56,6% | apache-2.0 |

No se dispone en la información proporcionada de otros adaptadores de harness comparables con cifras publicadas bajo el mismo protocolo.

## Limitaciones y advertencias

- Los resultados se obtuvieron bajo el harness pi, solo texto y con la torre de visión sin servir; el rendimiento fuera de ese harness no está medido.
- Las cifras no son comparables con las publicadas en la card de Qwen3.8-27B (otros harnesses, thinking xhigh, presupuestos mayores, SWE-bench Pro completo).
- El adaptador no supera al base con thinking xhigh en SWE-bench Pro (64,7% frente a 74,5%); su ventaja es la eficiencia en tokens y turnos, no la precisión máxima.
- Es un espejo de harness-hub/Qwen3.8-27B-pi-adapted; el crédito corresponde a los autores originales.
- Idiomas soportados y sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la model card; al ser un modelo agéntico que ejecuta comandos, conviene validar acciones destructivas.
- Licencia apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3.8-27B en su propia card.
- Checkpoint seleccionado (paso 160) mediante evaluación en SWE-bench Pro y un subconjunto de 18 tareas de Terminal-Bench 2.1; las 68 tareas restantes se usaron como validación independiente.

## Enlaces

- Hugging Face (este espejo): https://huggingface.co/CanadaApollo6/Qwen3.8-27B-pi-adapted
- Repositorio original: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Versión GGUF: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted-GGUF
- Agente pi: https://github.com/earendil-works/pi
- Blogpost de la receta: https://huggingface.co/blog/harness-adapters-at-scale
- Dataset SWE-bench Pro hard 51: https://huggingface.co/datasets/harness-hub/swebench-pro-v2-hard51-harbor
- Dataset Terminal-Bench 2.1: https://huggingface.co/datasets/harborframework/terminal-bench-2.1
