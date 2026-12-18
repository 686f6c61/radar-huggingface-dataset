# harness-hub/Qwen4-35B-A3B-pi-adapted-deprecated

## Resumen

`harness-hub/Qwen4-35B-A3B-pi-adapted-deprecated` es un adaptador LoRA sobre el modelo base `Qwen/Qwen4-35B-A3B`, entrenado por harness-hub para funcionar como el modelo subyacente del agente de programación pi en todos sus niveles de esfuerzo de razonamiento (`low`, `high` y `xhigh`). El adaptador es el promedio en espacio de pesos ("model soup") de dos checkpoints de una ejecución de aprendizaje por refuerzo con TRL (GRPO asíncrono), pensado para mejorar la eficiencia en tokens y la fiabilidad del agente sin cambiar de adaptador entre niveles de esfuerzo.

El modelo base es un Qwen4 de 35B de parámetros totales con 3B activos, lo que indica una arquitectura Mixture-of-Experts (MoE) de la familia Qwen. El adaptador se sirve como LoRA en tiempo de ejecución sobre el checkpoint base y está orientado a tareas agénticas de programación: Terminal-Bench 2.1 y SWE-bench Pro. Su relevancia radica en que reduce el número de tokens de salida por tarea resuelta entre un 2 % y un 13 % respecto al modelo base en todos los niveles de esfuerzo, manteniendo o mejorando la tasa de resolución. El sufijo `deprecated` del identificador indica que el repositorio está marcado como obsoleto por su autor.

La licencia declarada es Apache 2.0. El repositorio tiene un tamaño de 0.0 GB en el momento de la consulta, lo que sugiere que los pesos del adaptador no están presentes o son de tamaño despreciable en la instantánea indexada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (modelo base Qwen/Qwen4-35B-A3B) |
| Parametros totales | 35B en el modelo base; parámetros del adaptador no disponibles |
| Parametros activos | 3B en el modelo base (MoE) |
| Longitud de contexto | 256k tokens en la configuración de evaluación |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA entrenado con TRL mediante GRPO asíncrono (`async-grpo`) sobre el modelo base `Qwen/Qwen4-35B-A3B`. El checkpoint final publicado no es un único checkpoint de RL, sino un "model soup": un promedio en espacio de pesos de dos checkpoints de la misma ejecución de entrenamiento. El objetivo declarado es obtener un único adaptador que funcione a la vez en los tres niveles de esfuerzo de razonamiento de pi (`low`, `high`, `xhigh`), evitando mantener adaptadores específicos por nivel.

El modelo base es un transformer con arquitectura Mixture-of-Experts de 35B parámetros totales y 3B activos. La evaluación se realizó con pi 1.8.0 como harness, temperatura 1.0, contexto de 256k tokens, hasta 64k tokens de salida por llamada al modelo y un límite de 100 pasos por intento, con el adaptador cargado como LoRA en tiempo de ejecución en vLLM 0.35.0rc1.dev384. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases adicionales de SFT o DPO.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (`low`, `high`, `xhigh`), con modo de pensamiento activado en los niveles superiores.
- Programación y resolución de tareas de ingeniería de software en entornos reales (SWE-bench Pro, Terminal-Bench 2.1).
- Uso de herramientas y ejecución en terminal dentro de un bucle agéntico (hasta 100 pasos por intento en la evaluación).
- Integración como LoRA en tiempo de ejecución en vLLM, con parser de tool-calling `qwen3_xml` y parser de razonamiento `qwen3`.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Agente de programación autónomo en terminal: el adaptador está entrenado específicamente para pi, por lo que puede ejecutar tareas de edición de código, ejecución de comandos y verificación en un bucle agéntico de hasta 100 pasos con 256k tokens de contexto.
- Resolución de incidencias en repositorios reales: con SWE-bench Pro como referencia, el adaptador mejora la tasa de resolución en el nivel `high` (43.1 % → 52.9 % en pass^3) y mantiene la del nivel `xhigh`, lo que lo hace adecuado para pipelines de corrección automática de bugs.
- Reducción de coste en inferencia agéntica: al consumir entre un 0.87× y un 0.98× de los tokens de salida por tarea resuelta respecto al base, es útil en despliegues donde el coste por token de salida es el cuello de botella.
- Evaluación comparativa de agentes: sirve como referencia para medir el efecto de un adaptador RL sobre un modelo base MoE en tareas de Terminal-Bench 2.1 y SWE-bench Pro.
- Integración en CI/CD con vLLM: el adaptador se carga como LoRA en tiempo de ejecución sobre el checkpoint base, lo que permite servir base y adaptador con la misma infraestructura y conmutar entre ellos sin recargar el modelo.
- Ajuste de esfuerzo según presupuesto: al funcionar en los tres niveles de esfuerzo, permite elegir `low` para tareas rápidas y `xhigh` para tareas complejas con el mismo adaptador desplegado.

## Benchmarks y rendimiento

Resultados bajo pi 1.8.0, temperatura 1.0, contexto de 256k tokens, hasta 64k tokens de salida por llamada, 100 pasos por intento, 3 ejecuciones por tarea, en HF Sandboxes con acceso a internet. Base y adaptador se ejecutaron con las mismas condiciones.

| Benchmark | Esfuerzo | pass^3: base → adaptador | avg@3: base → adaptador | Tokens de salida por intento resuelto | Tareas |
|---|---|---|---|---|---|
| Terminal-Bench 2.1 | low | 43.8 % → 48.8 % | 65.8 % → 66.3 % | 12.3k → 11.7k (0.95×) | 80 |
| Terminal-Bench 2.1 | high | 51.3 % → 50.0 % | 69.6 % → 68.3 % | 14.3k → 13.9k (0.97×) | 80 |
| Terminal-Bench 2.1 | xhigh | 58.2 % → 64.6 % | 74.3 % → 74.7 % | 32.4k → 31.2k (0.96×) | 79 |
| SWE-bench Pro (hard 51) | low | 51.0 % → 51.0 % | 69.3 % → 74.5 % | 18.9k → 17.1k (0.91×) | 51 |
| SWE-bench Pro (hard 51) | high | 43.1 % → 52.9 % | 68.6 % → 71.2 % | 23.0k → 20.1k (0.87×) | 51 |
| SWE-bench Pro (hard 51) | xhigh | 68.8 % → 70.8 % | 82.6 % → 82.6 % | 47.3k → 46.2k (0.98×) | 48 |

Notas del autor: las diferencias por nivel de esfuerzo tienen intervalos de confianza del 95 % de aproximadamente ±10 puntos, por lo que deben leerse como un patrón conjunto y no como seis victorias independientes. `pass^3` es la proporción de tareas resueltas en las 3 ejecuciones; `avg@3` es la tasa media de resolución en las 3 ejecuciones. Los tokens de salida incluyen razonamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia, el modelo base tiene 35B parámetros totales y 3B activos; el adaptador LoRA añade una sobrecarga pequeña sobre el checkpoint base.
- GPU recomendadas: no disponibles. La evaluación se realizó en HF Sandboxes con vLLM 0.35.0rc1.dev384, sin especificar el hardware.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: vLLM 0.35.0rc1.dev384 con el adaptador cargado como LoRA en tiempo de ejecución, `--tokenizer-mode hf`, parser de tool-calling `qwen3_xml` y parser de razonamiento `qwen3`. Otras opciones (llama.cpp, Ollama, TGI) no están documentadas.
- Latencia y throughput: no disponibles. Se conocen los tokens de salida por intento resuelto (entre 11.7k y 46.2k según benchmark y esfuerzo), pero no la latencia ni el throughput medidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento relevante |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 256k en evaluación | Apache 2.0 | Hugging Face | Terminal-Bench 2.1 pass^3: 43.8 / 51.3 / 58.2 % (low/high/xhigh); SWE-bench Pro pass^3: 51.0 / 43.1 / 68.8 % |
| harness-hub/Qwen4-35B-A3B-pi-adapted-deprecated | 35B totales / 3B activos + LoRA | 256k en evaluación | Apache 2.0 | Hugging Face (marcado deprecated) | Terminal-Bench 2.1 pass^3: 48.8 / 50.0 / 64.6 %; SWE-bench Pro pass^3: 51.0 / 52.9 / 70.8 % |
| Otros adaptadores o modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible en la información es frente al modelo base. No se proporcionan datos de otros modelos de la misma categoría (agentes de programación sobre modelos MoE de tamaño similar).

## Limitaciones y advertencias

- El repositorio está marcado como `deprecated` en su identificador; el autor no documenta el motivo ni un reemplazo en la información disponible.
- El tamaño del repositorio es de 0.0 GB en la instantánea indexada, lo que puede indicar que los pesos del adaptador no están disponibles o son de tamaño despreciable.
- Las diferencias por nivel de esfuerzo tienen intervalos de confianza del 95 % de aproximadamente ±10 puntos; varias de las mejoras reportadas están dentro del ruido estadístico.
- En Terminal-Bench 2.1 con esfuerzo `high`, el adaptador obtiene resultados ligeramente inferiores al base (pass^3 50.0 % frente a 51.3 %; avg@3 68.3 % frente a 69.6 %).
- El adaptador está entrenado específicamente para el agente pi y su formato de tool-calling (`qwen3_xml`) y razonamiento (`qwen3`); su comportamiento fuera de ese harness no está documentado.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni cuantizaciones.
- La licencia Apache 2.0 permite uso comercial, pero el estado deprecated y la ausencia de pesos verificables en el repositorio son un riesgo para producción.
- Los resultados de benchmarks se obtuvieron en HF Sandboxes con acceso a internet y con un límite de 100 pasos por intento; condiciones distintas pueden alterar el rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted-deprecated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Agente pi: https://github.com/earendil-works/pi
- Dataset de bundles del harness: https://huggingface.co/datasets/harness-hub/agent-bundles
