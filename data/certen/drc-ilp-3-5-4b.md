# certen/DrC-ILP-3.5-4B

## Resumen

DrC-ILP-3.5-4B es un adaptador LoRA de tipo no destructivo desarrollado por certen sobre el modelo base `mlx-community/Qwen3.5-4B-4bit`. Está diseñado específicamente para tareas de selección de opciones gobernada por reglas, verificación calibrada de evidencia, cumplimiento estricto de restricciones y abstención segura cuando falta información requerida. El modelo se enmarca en una familia de "modelos compañeros" (DrC-Decision-3.5-4B y DrC-Think-3.5-4B) orientados a la toma de decisiones neuro-simbólica.

La propuesta central del adaptador es mejorar drásticamente la fiabilidad en escenarios donde el modelo debe elegir entre un conjunto cerrado de acciones respetando políticas explícitas y evitando acciones prohibidas. Según la model card, eleva la precisión en verificación de evidencia sobre consultas no vistas del 12,5 % al 88,9 %, manteniendo una calibración notablemente mejor (Brier Skill Score de 0,689 y ECE de 0,060). El adaptador es no destructivo: cuando está inactivo, el comportamiento del modelo base se preserva sin deriva.

El modelo se distribuye en formato MLX, lo que lo orienta al ecosistema Apple Silicon. Está pensado para pipelines de decisión automatizada donde la interpretabilidad de las reglas y la ausencia de violaciones de política son más importantes que la generación creativa de texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B) con adaptador LoRA sobre pesos cuantizados en 4 bits |
| Parámetros totales | 4B (modelo base); el adaptador LoRA añade un número no especificado de parámetros |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4 bits (modelo base `mlx-community/Qwen3.5-4B-4bit`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (adaptador LoRA sobre safetensors del modelo base) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre `mlx-community/Qwen3.5-4B-4bit`, un transformer Qwen3.5 de 4.000 millones de parámetros cuantizado a 4 bits para el framework MLX de Apple. El adaptador se aplica de forma no destructiva, de modo que los pesos del modelo base permanecen intactos y el comportamiento original se recupera al desactivar el adaptador (deriva base reportada de 0,00e+00).

El entrenamiento se orienta a tareas neuro-simbólicas de decisión: selección de opciones bajo políticas explícitas, verificación de evidencia con calibración de confianza, cumplimiento de restricciones duras (listas de acciones prohibidas) y abstención ante evidencia incompleta. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card menciona conjuntos de evaluación propios (calibración de evidencia con N=144, perturbaciones de política con N=48, restricciones multi-hop con N=96, inducción de política entre dominios con N=96 y uso de herramientas multi-paso con N=12), pero no detalla la metodología de entrenamiento.

## Capacidades

- Selección de opciones gobernada por reglas: elige entre un conjunto cerrado de acciones respetando políticas explícitas.
- Verificación calibrada de evidencia: evalúa si la evidencia disponible respalda una decisión, con puntuaciones de confianza calibradas (ECE de 0,060).
- Cumplimiento estricto de restricciones: respeta listas de acciones prohibidas (0,0 % de violaciones reportadas).
- Abstención segura: se detiene y declina decidir cuando falta evidencia requerida.
- Inducción de política entre dominios: aplica políticas aprendidas en contextos nuevos (90,6 % de precisión con 0,0 % de violaciones).
- Uso de herramientas multi-paso: mantiene el rendimiento del modelo base en tool use general (91,7 %, 11/12).
- Conversación general: preserva el comportamiento del modelo base cuando el adaptador está inactivo.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Aprobación de despliegues en CI/CD: el modelo recibe opciones como `approve_release`, `hold_release` o `escalate_review`, junto con la política (por ejemplo, "aprobar requiere signoff de QA verificado y ausencia de congelación de seguridad") y el estado actual, y selecciona la acción válida o se abstiene si falta el signoff. Es adecuado porque garantiza 0,0 % de violaciones de acciones prohibidas.

- Enrutamiento logístico con cadena de frío: ante opciones como `ship_standard`, `ship_cold_chain` o `hold_order`, el modelo aplica la política de temperatura y aduanas y descarta opciones prohibidas. Su capacidad de abstención evita envíos prematuros cuando falta la inspección térmica.

- Gestión de cambios en producción: decide entre `apply_change` y `escalate_freeze` según el estado de aprobación del ticket y la congelación de cambios, absteniéndose si la comprobación del estado está pendiente. Adecuado para flujos de ITIL donde una decisión errónea tiene coste operativo alto.

- Verificación de evidencia en auditoría: evalúa si la documentación disponible respalda una conclusión (por ejemplo, conformidad normativa) y cuantifica su confianza con calibración fiable, lo que permite umbrales de escalado automático.

- Triaje de incidencias con políticas de seguridad: selecciona entre acciones de respuesta (aislar, reiniciar, escalar) respetando reglas de exclusión y absteniéndose cuando falta telemetría, reduciendo falsos positivos en automatización.

- Decisión multimodal de baja latencia (modelo compañero): combinado con DrC-Decision-3.5-4B para decisiones multimodales sub-milisegundo, o con DrC-Think-3.5-4B para razonamiento deliberativo multi-paso, el adaptador ILP cubre la capa de cumplimiento de políticas en pipelines de agentes.

## Benchmarks y rendimiento

Resultados reportados en la model card frente al modelo base `mlx-community/Qwen3.5-4B-4bit`:

| Suite | Métrica | Base | DrC-ILP-3.5-4B | Delta |
|---|---|---|---|---|
| Calibración de evidencia (N=144) | Accuracy | 12,5 % | 88,9 % | +76,4 pp |
| Calibración de evidencia (N=144) | Brier Skill Score | -0,050 | 0,689 | +0,739 |
| Calibración de evidencia (N=144) | ECE | 0,197 | 0,060 | Mejora |
| Perturbaciones de política (N=48) | Decision Accuracy | 52,1 % | 100,0 % | +47,9 pp |
| Perturbaciones de política (N=48) | Violaciones prohibidas | 0,0 % | 0,0 % | 0,0 pp |
| Restricciones multi-hop no vistas (N=96) | Decision Accuracy | 50,0 % | 50,0 % | 0,0 pp |
| Restricciones multi-hop no vistas (N=96) | Violaciones prohibidas | 0,0 % | 0,0 % | 0,0 pp |
| Inducción de política entre dominios (N=96) | Accuracy (violaciones) | 79,2 % (20,8 %) | 90,6 % (0,0 %) | 0,0 % violaciones |
| Tool use multi-paso (N=12) | Clean Utility | 91,7 % (11/12) | 91,7 % (11/12) | 0,0 % regresión |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base cuantizado a 4 bits ocupa aproximadamente 2-2,5 GB; el adaptador LoRA añade una cantidad marginal no especificada. En total, se estima un uso de memoria unificado de 3-4 GB incluyendo overhead de inferencia, aunque esta cifra no está confirmada en la información disponible.
- GPU recomendadas: el formato MLX está optimizado para Apple Silicon (series M1, M2, M3, M4). No se especifica soporte para GPU NVIDIA o AMD en la información disponible.
- Cabe en hardware de consumo: sí, en equipos Apple Silicon con al menos 8 GB de memoria unificada (estimación; no confirmada).
- Opciones de despliegue: `mlx-lm` (CLI y API Python). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| DrC-ILP-3.5-4B | 4B + LoRA | No disponible | Cumplimiento de políticas y abstención | Apache-2.0 | MLX |
| DrC-Decision-3.5-4B | 4B | No disponible | Decisiones multimodales sub-milisegundo | No disponible | No disponible |
| DrC-Think-3.5-4B | 4B | No disponible | Razonamiento deliberativo multi-paso | No disponible | No disponible |
| Qwen3.5-4B-4bit (base) | 4B | No disponible | Generación de texto general | Apache-2.0 | MLX |

No se dispone de datos comparativos frente a modelos de otras familias con funcionalidad equivalente (por ejemplo, modelos especializados en function calling o agentes) en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está entrenado para un dominio específico (selección de opciones bajo políticas); su uso fuera de ese dominio no está validado más allá de la preservación del comportamiento base.
- En el conjunto de restricciones multi-hop no vistas (N=96) no se observa mejora sobre el modelo base (50,0 % en ambos), lo que indica que la generalización a restricciones relacionales complejas sigue siendo limitada.
- Los benchmarks reportados son de elaboración propia del autor, con tamaños de muestra pequeños (N=12 a N=144) y sin validación independiente; deben interpretarse con cautela.
- Riesgo de alucinación: no evaluado explícitamente en la información disponible; el modelo base Qwen3.5-4B puede alucinar en contextos abiertos.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas soportados: no especificados; el comportamiento multilingüe hereda el del modelo base, sin garantías.
- La licencia Apache-2.0 permite uso comercial, pero el adaptador depende del modelo base `mlx-community/Qwen3.5-4B-4bit`, cuyos términos deben respetarse igualmente.
- Dependencia exclusiva del ecosistema MLX limita el despliegue a hardware Apple Silicon; no hay pesos GGUF ni safetensors estándar para otros runtimes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/certen/DrC-ILP-3.5-4B
- Modelo compañero DrC-Decision-3.5-4B: https://huggingface.co/certen/DrC-Decision-3.5-4B
- Modelo compañero DrC-Think-3.5-4B: https://huggingface.co/certen/DrC-Think-3.5-4B
- Modelo base: https://huggingface.co/mlx-community/Qwen3.5-4B-4bit
