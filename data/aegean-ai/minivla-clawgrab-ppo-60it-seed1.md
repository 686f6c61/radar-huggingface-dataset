# aegean-ai/minivla-clawgrab-ppo-60it-seed1

## Resumen

`aegean-ai/minivla-clawgrab-ppo-60it-seed1` es un checkpoint de política para robótica manipulativa (visión-lenguaje-acción, VLA) publicado por el usuario `aegean-ai` en Hugging Face. Según la model card, se trata de un ajuste fino mediante PPO (Proximal Policy Optimization) de un modelo base denominado PicoVLA-D, entrenado contra una recompensa dispersa de tipo "delivery" (entrega de objeto), en la variante "baseline" y con la segunda semilla aleatoria. El punto de partida del entrenamiento es una política de clonación de comportamiento (behavioral cloning).

El repositorio es extremadamente ligero: el tamaño total del repo es de 0,0 GB y los metadatos del Hub indican 915.853 parámetros en los pesos. Esto lo sitúa en la categoría de modelos diminutos, coherentes con un experimento de laboratorio o de investigación sobre aprendizaje por refuerzo en tareas de agarre ("clawgrab"), más que con un modelo de propósito general.

Su relevancia es limitada fuera del nicho de investigación en RL para manipulación robótica: no hay pipeline declarado, no se especifican idiomas soportados y la documentación pública es mínima (solo una tabla con un campo `history` de 7 valores). Se publica bajo licencia Apache 2.0, lo que permite uso comercial y modificación sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (VLA / política de control; arquitectura interna no documentada) |
| Parametros totales | 915.853 (según metadatos del Hub) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible indica que el modelo parte de una política de clonación de comportamiento y se ajusta con PPO contra una recompensa dispersa de entrega ("sparse delivery reward"). La variante corresponde a "baseline" y a la segunda semilla ("seed1" en el identificador, descrita como "second seed"). El número de iteraciones parece reflejarse en el sufijo `60it` del nombre, aunque la model card no lo confirma explícitamente.

No se documentan en la información proporcionada el número de tokens o episodios de entrenamiento, la composición del dataset, el tipo de observaciones (imágenes, estado propioceptivo, instrucciones en lenguaje), ni detalles de la arquitectura del transformer o del codificador visual. Tampoco se especifica si hubo fases adicionales de RLHF, DPO u otras optimizaciones. La única métrica mencionada es un campo `history` con una lista de 7 valores, sin nombres de métrica ni valores numéricos asociados en la información disponible.

## Capacidades

- Control robótico para tareas de agarre y entrega de objetos ("clawgrab", "delivery"), presumiblemente en un entorno simulado.
- Política entrenada por refuerzo (PPO) sobre una política previa de clonación de comportamiento.
- No se documenta soporte de generación de texto, razonamiento, código, matemáticas ni visión general.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- No se documentan capacidades especiales (modo thinking, audio, etc.).

## Casos de uso

- Investigación en aprendizaje por refuerzo para manipulación: el checkpoint sirve como punto de comparación entre semillas y variantes ("baseline") en experimentos de PPO con recompensa dispersa, permitiendo medir la varianza entre semillas de entrenamiento.
- Reproducción de experimentos de clonación de comportamiento más PPO: útil para validar pipelines de entrenamiento en los que se parte de una política BC y se refina con RL en tareas de agarre.
- Evaluación de recompensas dispersas en entornos simulados de entrega de objetos: el modelo puede emplearse como política de referencia para estudiar la estabilidad del aprendizaje con señales de recompensa escasas.
- Benchmark interno de algoritmos de RL: al ser un checkpoint pequeño (menos de un millón de parámetros), se puede cargar y evaluar rápidamente en ciclos de experimentación con múltiples semillas.
- Estudio de sensibilidad a la semilla: al existir una variante "seed1" (segunda semilla), permite comparar el efecto de la inicialización y del muestreo estocástico en el rendimiento final de la política.
- Base para ajuste fino en tareas de agarre específicas: al estar bajo Apache 2.0 y en formato safetensors, puede reutilizarse como inicialización en experimentos propios de manipulación robótica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente menciona un campo `history` con una lista de 7 valores, sin especificar la métrica, las unidades ni los valores numéricos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa, dado que el modelo tiene 915.853 parámetros (aproximadamente 3,7 MB en fp32 y 1,8 MB en fp16).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es más que suficiente; también puede ejecutarse en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: no se documentan opciones específicas (vLLM, llama.cpp, Ollama, TGI). Al ser un modelo de política para robótica y no un LLM, estas herramientas no son directamente aplicables; el despliegue dependería del entorno de simulación o del robot objetivo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo pertenece a la familia PicoVLA-D / minivla de `aegean-ai`, pero no se detallan otras variantes (por ejemplo, otras semillas o variantes distintas de "baseline") ni sus métricas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aegean-ai/minivla-clawgrab-ppo-60it-seed1 | 915.853 | no disponible | no disponible | apache-2.0 | Hugging Face |
| Otras variantes de PicoVLA-D | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Documentación mínima: la model card no describe arquitectura, observaciones, acciones, entorno de entrenamiento ni métricas, lo que dificulta su reutilización fuera del contexto original.
- Sesgos conocidos: no disponibles; al ser un modelo de política robótica entrenado en un entorno concreto, su comportamiento fuera de ese entorno es impredecible.
- Riesgo de alucinación: no aplica en el sentido habitual de LLM, pero la política puede producir acciones erróneas o inseguras fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no se especifican; no hay evidencia de capacidades lingüísticas generales.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales en la información disponible.
- Caveat para producción: el checkpoint parece ser un artefacto de investigación (36 descargas, 0 likes, repo de 0,0 GB); no hay garantías de robustez, seguridad ni soporte.
- El sufijo `seed1` sugiere que existen otras semillas; comparar resultados entre ellas es necesario antes de extraer conclusiones sobre el rendimiento de la variante "baseline".

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-ppo-60it-seed1
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
