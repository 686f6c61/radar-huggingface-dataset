# matrixy/Qwen3.8-27B-opencode-adapted

## Resumen

`matrixy/Qwen3.8-27B-opencode-adapted` es un adaptador LoRA sobre el modelo base `Qwen/Qwen3.8-27B` desarrollado por el usuario `matrixy`, entrenado mediante aprendizaje por refuerzo (GRPO asíncrono) para funcionar como el modelo subyacente del agente de programación OpenCode en tareas de ingeniería de software y de terminal. El adaptador se publica como un repositorio PEFT de 0,7 GB, con licencia Apache 2.0 y pipeline `image-text-to-text` (aunque las evaluaciones publicadas son solo de texto, con la torre de visión sin servir).

El problema que resuelve es la ineficiencia de los modelos base en bucles agénticos de múltiples pasos: el modelo base tiende a repetir comandos o perderse en dependencias hasta agotar el presupuesto de pasos. Según los resultados publicados, el adaptador eleva la precisión en SWE-bench Pro (hard 51) del 35,3% al 51,0% y en Terminal-Bench 2.1 del 46,4% al 52,4%, reduciendo además el número de turnos y los tokens generados por tarea (3,5× y 2,6× menos tokens en las tareas resueltas por ambos).

Es relevante porque demuestra una receta reproducible para adaptar un modelo generalista a un harness agéntico concreto (OpenCode) mediante RL, con ganancias de eficiencia notables y sin necesidad de activar el modo de razonamiento extendido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.8-27B; el modelo base es multimodal imagen-texto |
| Parametros totales | No disponible (adaptador de 0,7 GB; el modelo base Qwen3.8-27B tiene 27B segun su nombre) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la ficha; existe una version GGUF publicada por harness-hub |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El adaptador es un LoRA entrenado con TRL usando GRPO asíncrono (`async-grpo`) sobre el modelo base `Qwen/Qwen3.8-27B`. El entrenamiento se realizó con los conjuntos de datos `harness-hub/scale800-harbor`, `harness-hub/harness-adapters`, `harness-hub/termgrade-train-harbor` y `ai-and/termgrade-environments`, orientados a entornos de terminal y tareas de ingeniería de software bajo el framework Harbor/OpenEnv. El checkpoint publicado corresponde al paso 150, seleccionado según las puntuaciones en SWE-bench Pro y en un subconjunto de 18 tareas de Terminal-Bench 2.1 monitorizado durante el entrenamiento.

La innovación técnica principal es el ajuste específico al harness OpenCode: el adaptador aprende a emitir llamadas a herramientas más eficientes y a evitar bucles improductivos. Según la model card, con el modo de pensamiento desactivado el adaptador iguala o supera al modelo base con pensamiento en su esfuerzo máximo (`xhigh`), generando entre 6 y 8 veces menos tokens por tarea. Activar el pensamiento en el adaptador añade mejoras marginales (54,9% frente a 51,0% en SWE-bench Pro; 56,6% frente a 53,0% en Terminal-Bench 2.1), por lo que la recomendación del autor es mantenerlo desactivado. La receta completa se publicará en el blogpost de harness-hub.

## Capacidades

- Generación de texto y razonamiento en tareas de ingeniería de software y terminal.
- Llamada a herramientas (tool calling) y uso de agentes multi-paso bajo el harness OpenCode.
- Resolución de tareas de SWE-bench Pro y Terminal-Bench 2.1 con presupuestos de 100 pasos agénticos.
- Modo de pensamiento (etiquetas think) soportado por el modelo base, aunque el autor recomienda no activarlo en el adaptador.
- Capacidad multimodal imagen-texto heredada del modelo base (no evaluada; la torre de visión no se sirve en las pruebas).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agente de programación autónomo en el IDE o terminal: integrado en OpenCode, el adaptador resuelve tareas de modificación de código con menos turnos y tokens que el modelo base, lo que reduce coste y latencia en flujos de desarrollo asistido.
- Resolución de incidencias en repositorios reales: con 51,0% en SWE-bench Pro (hard 51) bajo presupuesto de 100 pasos, es adecuado para pipelines de triaje y parcheo automático de bugs en integración continua.
- Automatización de tareas de terminal: Terminal-Bench 2.1 con 52,4% de éxito y la mitad de turnos que el modelo base lo hace útil para scripts de administración de sistemas y operaciones repetitivas.
- Generación de esquemas, validadores y tests: el ejemplo de la model card (paquete `internal/cue` con esquema CUE embebido) muestra que el adaptador produce código, validadores y pruebas en 17 llamadas a herramientas.
- Evaluación de harnesses agénticos: sirve como referencia para comparar configuraciones de OpenCode, presupuestos de pasos y modos de pensamiento en experimentos reproducibles.
- Despliegue con eficiencia de tokens: al generar 3,5× y 2,6× menos tokens que el modelo base en las tareas resueltas por ambos, es adecuado para entornos con límites de coste por tarea o cuotas de API.
- Investigación en RL para agentes: la receta GRPO asíncrono sobre entornos Harbor/OpenEnv es replicable para adaptar otros modelos base a harnesses propios.

## Benchmarks y rendimiento

Resultados publicados en la model card bajo el harness OpenCode (un intento por tarea, presupuesto de 100 pasos, solo texto, temperatura 0,8 y top-p 1,0):

| Benchmark | Qwen3.8-27B | Qwen3.8-27B, thinking | Qwen3.8-27B-opencode-adapted | Qwen3.8-27B-opencode-adapted, thinking |
|---|---|---|---|---|
| SWE-bench Pro (hard 51) | 35,3% | 47,1% | 51,0% | 54,9% |
| Terminal-Bench 2.1 | 47,0% | 55,4% | 53,0% | 56,6% |

Resultados emparejados frente al modelo base (pensamiento desactivado, mismo conjunto de tareas):

| Benchmark | Tareas | Qwen3.8-27B | Adaptador (paso 150) | Diferencia (puntos) | Nuevas resueltas / perdidas |
|---|---|---|---|---|---|
| SWE-bench Pro (hard 51) | 51 | 35,3% | 51,0% | +15,7 ± 13,9 | 11 / 3 (p = 0,057) |
| Terminal-Bench 2.1 | 84 | 46,4% | 52,4% | +6,0 ± 10,7 | 13 / 8 (p = 0,38) |
| Terminal-Bench 2.1 (66 tareas no usadas para elegir checkpoint) | 66 | 45,5% | 59,1% | +13,6 ± 11,1 | 12 / 3 (p = 0,035) |

Eficiencia: en las tareas resueltas por ambos, el adaptador usa una cuarta parte de los turnos del modelo base en SWE-bench Pro (13 frente a 48) y la mitad en Terminal-Bench 2.1, con 3,5× y 2,6× menos tokens generados respectivamente. La model card advierte que estas cifras no son comparables con las del card de Qwen3.8-27B, que usa otros harnesses (Terminus, Claude Code), pensamiento a máximo esfuerzo y presupuestos mayores.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; depende del modelo base de 27B y de la cuantización elegida (el adaptador LoRA añade solo 0,7 GB).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el modelo base de 27B requiere cuantización para caber en GPUs de consumo.
- Opciones de despliegue documentadas en la model card: vLLM, transformers, llama.cpp y GGUF (repositorio `harness-hub/Qwen3.8-27B-opencode-adapted-GGUF`), además de fusión PEFT del adaptador con el modelo base.
- Latencia y throughput: no disponibles; la model card reporta reducciones de tokens generados (3,5× y 2,6×) y de turnos, pero no cifras absolutas de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (SWE-bench Pro hard 51 / Terminal-Bench 2.1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B (base) | 27B (segun nombre) | No disponible | 35,3% / 47,0% (sin thinking); 47,1% / 55,4% (thinking xhigh) | No disponible | Hugging Face |
| Qwen3.8-27B-opencode-adapted | Adaptador LoRA sobre 27B | No disponible | 51,0% / 53,0% (sin thinking); 54,9% / 56,6% (thinking) | Apache 2.0 | Hugging Face (39 descargas) |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros adaptadores o modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Los resultados publicados corresponden a un único harness (OpenCode), un intento por tarea y presupuestos concretos (100 pasos, 2 h en SWE-bench Pro y 1 h en Terminal-Bench 2.1); el rendimiento en otros harnesses o presupuestos no está validado.
- Las evaluaciones se hicieron solo con texto, con la torre de visión sin servir; el rendimiento multimodal del adaptador no está verificado.
- La significancia estadística es limitada en algunos conjuntos: p = 0,057 en SWE-bench Pro (51 tareas) y p = 0,38 en Terminal-Bench 2.1 completo (84 tareas); solo el subconjunto de 66 tareas no usadas para elegir checkpoint alcanza p = 0,035.
- El checkpoint se seleccionó mirando puntuaciones en SWE-bench Pro y un subconjunto de Terminal-Bench 2.1, lo que introduce riesgo de sobreajuste a esos benchmarks.
- Activar el modo de pensamiento en el adaptador aporta mejoras pequeñas según el autor, pero no se detalla el coste en tokens de hacerlo.
- Sesgos conocidos, riesgo de alucinación e idiomas soportados: no disponibles en la información proporcionada.
- Licencia Apache 2.0 en el adaptador; las restricciones del modelo base Qwen3.8-27B no se detallan en la ficha y deben consultarse antes de uso comercial.
- El repositorio tiene muy poca tracción (39 descargas, 0 likes) y fue creado en noviembre de 2026; conviene verificar su mantenimiento antes de adoptarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matrixy/Qwen3.8-27B-opencode-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Version GGUF: https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted-GGUF
- Blogpost de la receta: https://huggingface.co/blog/harness-hub/harness-adapters-at-scale
- OpenCode: https://opencode.ai
- Dataset SWE-bench Pro hard 51: https://huggingface.co/datasets/harness-hub/swebench-pro-v2-hard51-harbor
- Dataset Terminal-Bench 2.1: https://huggingface.co/datasets/harborframework/terminal-bench-2.1
- Datasets de entrenamiento: https://huggingface.co/datasets/harness-hub/scale800-harbor, https://huggingface.co/datasets/harness-hub/harness-adapters, https://huggingface.co/datasets/harness-hub/termgrade-train-harbor, https://huggingface.co/datasets/ai-and/termgrade-environments
