# CanadaApollo6/Qwen4-35B-A3B-pi-adapted

## Resumen

Qwen4-35B-A3B-pi-adapted es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario CanadaApollo6 como espejo de la versión original de harness-hub. El adaptador está diseñado específicamente para funcionar como el modelo subyacente del agente de programación pi (earendil-works/pi) en todos los niveles de esfuerzo de razonamiento (low, high, xhigh). No es un modelo nuevo, sino un ajuste fino que modifica el comportamiento del modelo base en tareas de agente autónomo.

Técnicamente, se trata de un "model soup": un promedio en el espacio de pesos de dos checkpoints de un proceso de aprendizaje por refuerzo (GRPO asíncrono) ejecutado con la librería TRL. El objetivo declarado es reducir el coste en tokens de salida por tarea resuelta y mantener o mejorar la tasa de éxito en benchmarks de agentes como Terminal-Bench 2.1 y SWE-bench Pro, en los tres niveles de esfuerzo. El modelo base Qwen4-35B-A3B es un modelo MoE de 35B parámetros totales y 3B activos, con una ventana de contexto que el autor declara como 256k tokens en la configuración de evaluación.

La relevancia de esta ficha es acotada: el adaptador tiene 0 descargas y 0 likes, el repositorio pesa 0.0 GB (probablemente solo contiene los pesos LoRA, no el modelo completo) y la información pública es limitada. Aun así, documenta un caso práctico de ajuste de agentes con RL y evaluación bajo un harness concreto, lo que resulta útil para quien quiera replicar el enfoque.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | 35B (modelo base); el adaptador LoRA no declara su número de parámetros |
| Parametros activos | 3B (modelo base, MoE) |
| Longitud de contexto | 256k tokens (según configuración de evaluación del autor) |
| Tipos de cuantizacion | no disponible (el adaptador se evaluó como LoRA en runtime sobre el checkpoint base en vLLM) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base en formato original de Qwen |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con 35B parámetros totales y 3B activos. El adaptador en sí es un LoRA entrenado con TRL mediante GRPO asíncrono (async-grpo), un algoritmo de optimización por refuerzo con preferencias que no requiere un modelo de recompensa separado. El resultado publicado es un "model soup": la media aritmética de dos checkpoints intermedios del mismo run de RL, una técnica habitual para mejorar la robustez y reducir la varianza entre checkpoints.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo una fase de DPO o RLHF adicional. La evaluación se realizó con el harness pi 1.8.0, temperatura 1.0, contexto de 256k tokens, hasta 64k tokens de salida por llamada y un límite de 100 pasos de agente. El adaptador se cargó como LoRA en runtime sobre el checkpoint base en vLLM 0.35.0rc1, con parser de tool-calls qwen3_xml y parser de razonamiento qwen3.

## Capacidades

- Generación de texto y razonamiento en modo agente, con soporte para tres niveles de esfuerzo de razonamiento (low, high, xhigh).
- Ejecución de tareas de programación autónoma en terminal y resolución de issues en repositorios (evaluado en Terminal-Bench 2.1 y SWE-bench Pro).
- Tool calling / function calling, con parser qwen3_xml en vLLM.
- Razonamiento multi-paso dentro de un bucle de agente con hasta 100 pasos por intento.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se declaran capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Agente de programación en terminal: el adaptador está entrenado para operar bajo el harness pi y resolver tareas de línea de comandos; se usaría cargando el LoRA sobre Qwen4-35B-A3B en vLLM y apuntando el agente pi al endpoint, con esfuerzo low para tareas rutinarias y xhigh para tareas complejas.
- Resolución automática de issues en repositorios: en SWE-bench Pro el adaptador mejora avg@3 de 69.3% a 74.5% en esfuerzo low y de 68.6% a 71.2% en high, por lo que encaja en pipelines de integración que abren PRs a partir de issues.
- Reducción de coste en tokens de salida: el adaptador consume entre 0.87× y 0.98× los tokens de salida del modelo base por intento resuelto, lo que lo hace adecuado para despliegues con facturación por token o límites de cuota ajustados.
- Automatización de tareas de mantenimiento con esfuerzo low: al ser más eficiente en tokens y mantener precisión en SWE-bench Pro low (74.5% avg@3), sirve para tareas repetitivas donde el coste por tarea es crítico.
- Evaluación comparativa de adaptadores de agente: útil como referencia en experimentos de RL con GRPO asíncrono y model soup, replicando la receta sobre otros modelos base.
- Despliegue con vLLM como LoRA en runtime: permite servir el modelo base y el adaptador en el mismo servidor, alternando entre ellos sin recargar pesos, lo que facilita pruebas A/B en producción.

## Benchmarks y rendimiento

Resultados publicados por el autor bajo pi 1.8.0, temperatura 1.0, contexto 256k, hasta 64k tokens de salida y 100 pasos de agente. Base y adaptador evaluados con la misma configuración, 3 ejecuciones por tarea.

| Benchmark | Esfuerzo | pass^3 base → adaptador | avg@3 base → adaptador | Tokens salida por intento resuelto |
|---|---|---|---|---|
| Terminal-Bench 2.1 | low | 43.8% → 48.8% | 65.8% → 66.3% | 12.3k → 11.7k (0.95×) |
| Terminal-Bench 2.1 | high | 51.3% → 50.0% | 69.6% → 68.3% | 14.3k → 13.9k (0.97×) |
| Terminal-Bench 2.1 | xhigh | 58.2% → 64.6% | 74.3% → 74.7% | 32.4k → 31.2k (0.96×) |
| SWE-bench Pro (hard 51) | low | 51.0% → 51.0% | 69.3% → 74.5% | 18.9k → 17.1k (0.91×) |
| SWE-bench Pro (hard 51) | high | 43.1% → 52.9% | 68.6% → 71.2% | 23.0k → 20.1k (0.87×) |
| SWE-bench Pro (hard 51) | xhigh | 68.8% → 70.8% | 82.6% → 82.6% | 47.3k → 46.2k (0.98×) |

El propio autor advierte que los intervalos de confianza al 95% por esfuerzo son de aproximadamente ±10 puntos, por lo que las diferencias individuales deben leerse como un patrón global, no como seis victorias separadas. En la vista de presupuesto de tokens (estimación post hoc), el adaptador adelanta al base en SWE-bench Pro entre 16k y 32k tokens de salida por intento en low y high (7–12 puntos), y en Terminal-Bench 2.1 low (2–4 puntos); en Terminal-Bench 2.1 high y xhigh las curvas se cruzan.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; para el modelo base Qwen4-35B-A3B (35B totales, 3B activos) se requiere habitualmente hardware de clase servidor, aunque el número exacto depende de la cuantización y no se detalla en la información.
- GPU recomendadas: no disponibles en la información proporcionada; la evaluación se realizó en HF Sandboxes con vLLM, sin especificar el hardware.
- ¿Cabe en GPU de consumo? No disponible. El tamaño del modelo base (35B) hace improbable su despliegue en GPU de consumo sin cuantización agresiva, pero no hay datos confirmados.
- Opciones de despliegue: vLLM 0.35.0rc1 con el adaptador cargado como LoRA en runtime; también es posible fusionar el adaptador con PEFT (sección "merge" de la model card) para obtener un checkpoint completo.
- Latencia y throughput: no disponibles. Solo se reportan tokens de salida por intento resuelto (entre 11.7k y 46.2k según benchmark y esfuerzo).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmarks de agente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-pi-adapted | 35B totales / 3B activos (base) + LoRA | 256k (config. evaluación) | Terminal-Bench 2.1 pass^3 48.8–64.6%; SWE-bench Pro pass^3 51.0–70.8% | Apache-2.0 | Hugging Face (espejo, 0 descargas) |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 256k (config. evaluación) | Terminal-Bench 2.1 pass^3 43.8–58.2%; SWE-bench Pro pass^3 43.1–68.8% | Apache-2.0 | Hugging Face |
| Adaptadores de agente comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros adaptadores LoRA para agentes de programación sobre Qwen4-35B-A3B que permitan una comparación directa con datos verificables.

## Limitaciones y advertencias

- Repositorio espejo: el autor indica que es una copia sin cambios de harness-hub/Qwen4-35B-A3B-pi-adapted (rev fc5d7b6), mantenida para que el catálogo M3TiS descargue solo desde esa cuenta. El crédito corresponde a los autores originales.
- Sin descargas ni likes: no hay evidencia de uso en producción ni validación independiente de los resultados.
- Diferencias dentro del ruido: el propio autor señala intervalos de confianza de ±10 puntos por esfuerzo; algunas mejoras (Terminal-Bench 2.1 high, pass^3 51.3% → 50.0%) son negativas y otras son empates.
- Evaluación limitada al harness pi 1.8.0: los resultados no garantizan el mismo comportamiento con otros agentes, parsers o configuraciones de decodificación.
- Idiomas no declarados: no se especifica qué idiomas soporta el adaptador ni el modelo base en esta ficha.
- Riesgo de alucinación: no evaluado en la información disponible; es un riesgo inherente a modelos de lenguaje en tareas de agente.
- Licencia Apache-2.0: permite uso comercial, pero el adaptador depende del modelo base Qwen4-35B-A3B, cuya licencia y términos deben verificarse por separado.
- Sesgos: no documentados en la información proporcionada.
- El repositorio pesa 0.0 GB, lo que sugiere que solo contiene los pesos del adaptador LoRA y no el modelo completo; es necesario descargar el base por separado.

## Enlaces

- Hugging Face (este espejo): https://huggingface.co/CanadaApollo6/Qwen4-35B-A3B-pi-adapted
- Repositorio original: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Agente pi: https://github.com/earendil-works/pi
- Bundles del harness: https://huggingface.co/datasets/harness-hub/agent-bundles
