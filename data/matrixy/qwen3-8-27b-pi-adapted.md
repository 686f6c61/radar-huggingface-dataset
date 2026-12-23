# matrixy/Qwen3.8-27B-pi-adapted

## Resumen
`matrixy/Qwen3.8-27B-pi-adapted` es un adaptador LoRA (formato PEFT) sobre el modelo base `Qwen/Qwen3.8-27B`, entrenado con aprendizaje por refuerzo (GRPO asíncrono) para funcionar como el modelo que hay detrás del agente de programación `pi` en tareas de ingeniería de software y terminal. Lo publica el usuario `matrixy` bajo licencia Apache 2.0, con un tamaño de repositorio de 0,7 GB, lo que confirma que se distribuye únicamente el adaptador y no los pesos completos del modelo base.

El objetivo del adaptador es reducir el coste de inferencia manteniendo la precisión: según la model card, con el modo de razonamiento desactivado iguala al modelo base con esfuerzo de razonamiento máximo (`xhigh`) en Terminal-Bench 2.1 (56,6 % frente a 54,2 %) y alcanza 64,7 % frente a 74,5 % en SWE-bench Pro, generando aproximadamente 4,5 veces menos tokens por tarea. Además, necesita menos de la mitad de turnos que el modelo base en las tareas que ambos resuelven.

Es relevante ahora porque ejemplifica una tendencia creciente: adaptar modelos generalistas de gran tamaño a un arnés de agente concreto (harness adapter) mediante RL, en lugar de reentrenar el modelo completo. El pipeline declarado es `image-text-to-text`, aunque la evaluación publicada se hizo solo con texto y sin servir la torre de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.8-27B; arquitectura interna del base no disponible |
| Parametros totales | No disponible (el adaptador ocupa 0,7 GB; el base es de 27B según su nombre) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la ficha; existe una versión GGUF publicada por `harness-hub` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento
El adaptador se entrena con TRL usando GRPO (Group Relative Policy Optimization) en su variante asíncrona (`async-grpo`), una técnica de RL que ajusta el comportamiento del modelo a partir de recompensas obtenidas en entornos de ejecución. El entrenamiento se apoya en cuatro conjuntos de datos: `harness-hub/scale800-harbor`, `harness-hub/harness-adapters`, `harness-hub/termgrade-train-harbor` y `ai-and/termgrade-environments`, orientados a tareas de terminal y entornos de evaluación de agentes.

El adaptador se integra en el arnés `pi` (proyecto `earendil-works/pi`) y se sirve con transformers, vLLM o llama.cpp. La evaluación se realizó con un intento por tarea, presupuesto de 100 pasos de agente, modo de razonamiento desactivado salvo indicación contraria, muestreo con temperatura 0,8 y top-p 1,0, y solo texto (sin torre de visión). El checkpoint seleccionado fue el paso 160, elegido según las puntuaciones en SWE-bench Pro y en un subconjunto de 18 tareas de Terminal-Bench 2.1. La receta completa se publicará en el blog de `harness-hub` sobre adaptadores a escala.

## Capacidades
- Generación de texto y razonamiento orientado a tareas de ingeniería de software.
- Edición de código y resolución de incidencias en repositorios reales (SWE-bench Pro).
- Ejecución de comandos y flujos de trabajo en terminal (Terminal-Bench 2.1).
- Uso de herramientas (tool calling) dentro del arnés `pi`, con trayectorias de múltiples pasos.
- Comportamiento de agente con presupuesto de pasos y capacidad de detenerse antes que el modelo base.
- Modo de razonamiento opcional (etiquetas think del chat template) con esfuerzo configurable; el adaptador está optimizado para funcionar sin él.
- Capacidad multimodal declarada por el pipeline `image-text-to-text`, aunque no evaluada ni servida en los resultados publicados.
- Soporte multilingüe: no disponible.

## Casos de uso
- Resolución automática de incidencias en repositorios: el adaptador puede recibir un problema de SWE-bench Pro, localizar la función afectada, aplicar el parche y ejecutar las pruebas en unos pocos turnos, como muestra la trayectoria de ejemplo con 8 llamadas a herramientas.
- Agentes de terminal en producción: integrado en `pi`, ejecuta comandos, interpreta la salida y corrige errores en un bucle acotado de 100 pasos, con menos turnos que el modelo base en las tareas que ambos resuelven.
- Pipelines de CI/CD con agentes de código: al reducir aproximadamente 4,5 veces los tokens generados por tarea, abarata el coste por ejecución en comparación con usar el modelo base en modo de razonamiento máximo.
- Asistentes de depuración interactiva: la menor cantidad de turnos y tokens por tarea lo hace adecuado para sesiones donde la latencia y el coste importan, manteniendo una precisión cercana al modo de razonamiento máximo.
- Evaluación de arneses de agentes: sirve como referencia para comparar configuraciones de harness (Terminus, Claude Code, pi) bajo condiciones idénticas de muestreo y presupuesto.
- Despliegue local en macOS o Linux: al existir versión GGUF y soporte para llama.cpp y Llama.app, puede ejecutarse en equipos de sobremesa con cuantización, aunque los requisitos concretos no están publicados.
- Investigación en RL para agentes: el adaptador y su receta (GRPO asíncrono, datos de Harbor y TermGrade) son un punto de partida reproducible para entrenar adaptadores propios sobre otros modelos base.

## Benchmarks y rendimiento

| Benchmark | Qwen3.8-27B | Qwen3.8-27B, `xhigh` thinking | Qwen3.8-27B-pi-adapted | Qwen3.8-27B-pi-adapted, `xhigh` thinking |
|---|---|---|---|---|
| SWE-bench Pro (hard 51) | 39,2 % | 74,5 % | 64,7 % | 74,5 % |
| Terminal-Bench 2.1 | 41,0 % | 54,2 % | 56,6 % | 56,6 % |

Resultados emparejados (un intento por tarea, razonamiento desactivado, mismo arnés `pi`):

| Benchmark | Tareas | Qwen3.8-27B | Adaptador (paso 160) | Diferencia (puntos) | Nuevas resueltas / perdidas |
|---|---|---|---|---|---|
| SWE-bench Pro (hard 51) | 51 | 39,2 % | 64,7 % | +25,5 ± 14,2 | 15 / 2 (p = 0,0023) |
| Terminal-Bench 2.1 | 86 | 39,5 % | 55,8 % | +16,3 ± 9,1 | 16 / 2 (p = 0,0013) |
| Terminal-Bench 2.1 (68 tareas no usadas para elegir checkpoint) | 68 | 39,7 % | 55,9 % | +16,2 ± 10,6 | 13 / 2 (p = 0,0074) |

Notas de la model card: los resultados de Terminal-Bench 2.1 en la primera tabla se calculan sobre las 83 tareas que todos los runs evaluaron, por lo que difieren ligeramente de los emparejados (86 tareas). Los números no son comparables con los de la ficha de Qwen3.8-27B, que usa otros arneses (Terminus, Claude Code), razonamiento a máximo esfuerzo y presupuestos mayores. Los intervalos son del 95 % y el p-valor es un test de signos exacto sobre las tareas cuyo resultado cambió.

## Requisitos de hardware
- VRAM estimada: no disponible en la información proporcionada. Al ser un adaptador LoRA sobre un modelo de 27B, los requisitos vienen determinados por el modelo base y la cuantización elegida.
- GPU recomendadas: no disponible. Por el tamaño del base (27B), cabría esperar GPUs de datacenter (A100, H100) o consumer de gama alta con cuantización, pero no hay datos publicados que lo confirmen.
- Compatibilidad con GPU consumer: no confirmada; existe versión GGUF en `harness-hub/Qwen3.8-27B-pi-adapted-GGUF`, lo que sugiere viabilidad con cuantización en equipos locales, sin cifras publicadas.
- Opciones de despliegue: transformers, vLLM, llama.cpp y Llama.app (macOS), según los enlaces de la model card. También se documenta el proceso de fusión con PEFT (`merge`).
- Latencia y throughput: no disponibles. La única métrica de eficiencia publicada es que el adaptador genera aproximadamente 4,5 veces menos tokens por tarea que el modelo base en modo `xhigh`, y usa menos de la mitad de turnos en las tareas resueltas por ambos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SWE-bench Pro (hard 51) | Terminal-Bench 2.1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-27B (base) | 27B (según nombre) | No disponible | 39,2 % (sin thinking) / 74,5 % (`xhigh`) | 41,0 % / 54,2 % | No disponible en esta ficha | Hugging Face |
| Qwen3.8-27B-pi-adapted | Base 27B + LoRA | No disponible | 64,7 % / 74,5 % | 56,6 % / 56,6 % | Apache 2.0 | Hugging Face (adaptador y GGUF) |
| Otros adaptadores de `harness-hub` | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa más informativa es contra el propio modelo base bajo el mismo arnés y condiciones: el adaptador mejora +25,5 puntos en SWE-bench Pro y +16,3 puntos en Terminal-Bench 2.1 sin modo de razonamiento, y prácticamente iguala al base en modo `xhigh` con un coste de tokens mucho menor. No se dispone de datos de otros modelos de la misma categoría (adaptadores de arnés para agentes de código) en la información proporcionada.

## Limitaciones y advertencias
- Los resultados están medidos exclusivamente bajo el arnés `pi`, con temperatura 0,8, top-p 1,0, 100 pasos y solo texto; no son extrapolables a otros arneses ni a configuraciones de muestreo distintas.
- La torre de visión no se sirvió en la evaluación, por lo que el rendimiento multimodal declarado por el pipeline `image-text-to-text` no está verificado.
- El adaptador está especializado en tareas de ingeniería de software y terminal; su comportamiento fuera de ese dominio no está documentado y podría degradarse respecto al modelo base.
- Los intervalos de confianza son amplios (±14,2 puntos en SWE-bench Pro con 51 tareas), por lo que las mejoras en subconjuntos pequeños deben interpretarse con cautela.
- El checkpoint (paso 160) se eligió usando parte de los datos de evaluación (SWE-bench Pro y 18 tareas de Terminal-Bench 2.1), lo que introduce riesgo de sobreajuste a esas tareas; la model card mitiga parcialmente esto con la evaluación en las 68 tareas restantes.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento multilingüe equivalente al del base.
- Licencia Apache 2.0 en el adaptador, pero el uso comercial depende también de la licencia del modelo base `Qwen/Qwen3.8-27B`, que no se detalla en esta ficha.
- El repositorio tiene 42 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es escasa.

## Enlaces
- Hugging Face (adaptador): https://huggingface.co/matrixy/Qwen3.8-27B-pi-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Versión GGUF: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted-GGUF
- Arnés `pi`: https://github.com/earendil-works/pi
- Blog de receta: https://huggingface.co/blog/harness-hub/harness-adapters-at-scale
- Dataset SWE-bench Pro hard 51: https://huggingface.co/datasets/harness-hub/swebench-pro-v2-hard51-harbor
- Dataset Terminal-Bench 2.1: https://huggingface.co/datasets/harborframework/terminal-bench-2.1
- Datasets de entrenamiento: https://huggingface.co/datasets/harness-hub/scale800-harbor, https://huggingface.co/datasets/harness-hub/harness-adapters, https://huggingface.co/datasets/harness-hub/termgrade-train-harbor, https://huggingface.co/datasets/ai-and/termgrade-environments
