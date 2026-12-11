# FINAL-Bench/POCKET-27B-Pi-GGUF

## Resumen

POCKET-27B-Pi-GGUF es una cuantización GGUF del modelo Qwen3.8-27B, adaptada específicamente para tareas de agente de programación y publicada por FINAL-Bench. El modelo parte de `harness-hub/Qwen3.8-27B-pi-adapted`, una variante del Qwen3.8-27B afinada para el agente de código pi, y se distribuye en dos builds cuantizados (Q4_K_M y Q6_K) con el adaptador de código fusionado en los pesos, de modo que cualquier runtime GGUF lo carga como un modelo normal sin adaptadores adicionales.

La propuesta central es empaquetar un agente de código de 27B en un único fichero que cabe en una GPU de 24 GB (16,5 GB en Q4_K_M) sin sacrificar capacidad de resolución de tareas. Según la model card, en Terminal-Bench 2.1 el build Q4_K_M resuelve el 58,3% de 48 tareas frente al 39,6% del Qwen3.8-27B original y el 43,8% del modelo pi a precisión completa, con un presupuesto de 100 pasos y una hora por tarea.

El modelo tiene 26.895.998.464 parámetros (unos 26,9B), licencia Apache 2.0, y está orientado a ejecución local y on-device en flujos de trabajo de agente autónomo con acceso a terminal, ejecución de comandos y verificación de tests.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B; detalles de atención no disponibles) |
| Parámetros totales | 26.895.998.464 (~26,9B) |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M y Q6_K (GGUF) |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una cuantización de `harness-hub/Qwen3.8-27B-pi-adapted`, que a su vez deriva de `Qwen/Qwen3.8-27B`. La model card no detalla la arquitectura interna (configuración de atención, número de capas, cabezas o uso de atención lineal), solo confirma que se trata de un transformer de 27B con adaptador de código fusionado en los pesos. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la variante pi.

La innovación destacable no está en la arquitectura sino en el pipeline de cuantización: los builds son reproducibles (mismo SHA-256 al reconstruir desde las mismas entradas) y el adaptador de código queda integrado, eliminando la necesidad de cargar un LoRA o adaptador en tiempo de servicio. La model card reporta que el build Q4_K_M iguala o supera al Q6_K en la misma batería de tareas (39 frente a 39 en 62 tareas head-to-head), lo que sugiere que la cuantización Q4_K_M preserva la capacidad de agente del modelo.

## Capacidades

- Generación de texto conversacional y razonamiento general.
- Programación y tareas de agente de código: lectura de repositorio, ejecución de comandos, comprobación de tests y finalización de tareas.
- Tool calling y function calling (etiqueta `tool-calling` en la model card).
- Soporte de agentes multi-paso con presupuesto de pasos configurable (el harness pi usa un límite de 100 pasos).
- Integración con el agente pi y con Terminal-Bench 2.1 y SWE-Bench (según etiquetas).
- Capacidades multilingües limitadas a inglés y coreano.
- Ejecución local sin API ni facturación por token.

## Casos de uso

- Agente de código autónomo en local: el modelo lee el repositorio, ejecuta comandos en terminal, comprueba tests y cierra la tarea dentro del harness pi, sin enviar código a servicios externos.
- Reparación de bugs en CI/CD: se puede integrar en un pipeline que lance el modelo contra un fallo de test y genere un parche verificado, aprovechando su capacidad de ejecutar comandos y validar resultados.
- Asistente de terminal para desarrolladores: con tool calling y acceso a shell, puede resolver tareas de administración de sistemas y scripting sobre una estación de trabajo con GPU de 24 GB.
- Automatización de tareas de mantenimiento de repositorios: actualización de dependencias, refactors acotados y generación de tests, con verificación en el mismo bucle de agente.
- Evaluación y benchmarking de agentes: sirve como referencia local para comparar harnesses (pi, Terminal-Bench) sin depender de APIs de terceros.
- Despliegue on-device en estaciones de trabajo: al caber en 16,5 GB, permite ejecutar un agente de 27B en una única GPU consumer de gama alta, útil para entornos con requisitos de privacidad.
- Prototipado de agentes con tool calling: el soporte de function calling y el formato GGUF facilitan iterar con llama.cpp y Ollama antes de pasar a producción.

## Benchmarks y rendimiento

Resultados en Terminal-Bench 2.1 reportados en la model card (una tentativa por tarea, thinking off, presupuesto de 100 pasos y una hora por tarea, harness pi, temperatura 0,8, top-p 1,0, misma GPU y 48 tareas comunes):

| Build | Tamaño | Tareas resueltas | Score |
|---|---|---|---|
| POCKET-27B-Pi Q4_K_M | 16,5 GB | 28 | 58,3% |
| POCKET-27B-Pi Q6_K | 22,1 GB | 27 | 56,3% |
| Qwen3.8-27B-pi-adapted, precisión completa | 53,8 GB | 21 | 43,8% |
| Qwen3.8-27B original (POCKET-27B) | 22,4 GB | 19 | 39,6% |

Datos adicionales de la model card: Q4_K_M y Q6_K resuelven 39 y 39 tareas en 62 tareas head-to-head; el modelo usa una mediana de 15 turnos por tarea frente a 36,5 de POCKET-27B; ninguna de sus 50 ejecuciones alcanzó el límite de 100 turnos (POCKET-27B lo alcanzó 14 veces). El Q6_K reporta 57 tokens por segundo en una RTX PRO 6000. No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~17-18 GB para Q4_K_M (fichero de 16,5 GB más overhead de contexto) y ~23-24 GB para Q6_K (fichero de 22,1 GB).
- GPU recomendadas: una GPU de 24 GB para Q4_K_M (RTX 4090, RTX 3090, A10, L4); 32 GB o más para Q6_K (RTX PRO 6000, A100 40 GB, H100).
- Cabe en GPU consumer: sí, Q4_K_M en RTX 4090/3090 de 24 GB; Q6_K requiere 32 GB.
- Opciones de despliegue: llama.cpp, Llama.app en macOS, Ollama y cualquier runtime compatible con GGUF.
- Latencia y throughput: 57 tokens/s para Q6_K en RTX PRO 6000 según la model card; no se especifican cifras para Q4_K_M ni para otras GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Terminal-Bench 2.1 | Licencia | Formato |
|---|---|---|---|---|---|
| POCKET-27B-Pi Q4_K_M | ~26,9B | no disponible | 58,3% (48 tareas) | Apache 2.0 | GGUF |
| Qwen3.8-27B-pi-adapted (precisión completa) | ~26,9B | no disponible | 43,8% (48 tareas) | Apache 2.0 (base) | safetensors |
| Qwen3.8-27B original | ~26,9B | no disponible | 39,6% (48 tareas) | Apache 2.0 | safetensors |
| POCKET-27B (original cuantizado) | ~26,9B | no disponible | 39,6% (48 tareas) | Apache 2.0 | GGUF |

La comparativa se limita a las variantes del mismo modelo base reportadas por el autor; no se dispone de datos de benchmarks frente a otros modelos de agente de código de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: solo inglés y coreano; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Contexto: la longitud de contexto no se especifica en la model card; conviene verificarla antes de usarlo con repositorios grandes.
- Alucinación: como todo modelo generativo, puede inventar APIs, rutas o resultados de comandos; el bucle de agente con verificación de tests mitiga pero no elimina el riesgo.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la información disponible.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.8-27B y del adaptador pi.
- Los benchmarks son del propio autor, con un harness y una configuración concretos (thinking off, temperatura 0,8, 100 pasos, una hora por tarea); los resultados pueden no transferirse a otros harnesses o presupuestos.
- La cuantización Q4_K_M puede degradar tareas que requieran precisión numérica fina, aunque en las pruebas reportadas no pierde frente a Q6_K.
- El modelo está especializado en código y agente; su utilidad en tareas generales de razonamiento o conversación no está evaluada en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/POCKET-27B-Pi-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo adaptado pi: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Agente pi: https://github.com/earendil-works/pi
- POCKET-27B (original cuantizado): https://huggingface.co/FINAL-Bench/POCKET-27B-GGUF
- POCKET-35B: https://huggingface.co/FINAL-Bench/POCKET-35B-GGUF
- POCKET-26B: https://huggingface.co/FINAL-Bench/POCKET-26B-GGUF
- POCKET-Darwin-180B: https://huggingface.co/FINAL-Bench/POCKET-Darwin-180B-GGUF
- Darwin-35B-ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/Darwin-35B-ZTC-ColdWeight
- Assets de prensa (gráficas de benchmarks): https://huggingface.co/datasets/VIDraft/press-assets
