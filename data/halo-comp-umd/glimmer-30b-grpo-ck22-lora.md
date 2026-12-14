# halo-comp-umd/glimmer-30b-grpo-ck22-lora

## Resumen

Muse Glimmer 30B: dungeon GRPO LoRA (checkpoint 22) es un adaptador LoRA de tipo PEFT publicado por el equipo halo-comp-umd, entrenado con la herramienta Halo para la competición White Circle Halo Competition (pista ft-meta). No se trata de un modelo completo, sino de un adaptador de rango 16 y alpha 32 que se aplica sobre el modelo SFT `halo-comp-umd/glimmer-30b-sft-v2-merged`, el cual a su vez deriva de Muse Glimmer 30B tras 93 pasos de ajuste supervisado. El adaptador se ha entrenado durante 22 pasos de GRPO (optimización de política proximal relativa a grupo) en un entorno de juego de mazmorras orientado a la generación de código.

El problema que aborda es el ajuste fino mediante refuerzo de un modelo de 30 000 millones de parámetros para tareas de resolución de mazmorras y generación de código dentro de un entorno simulado. Su relevancia es acotada: se trata de un artefacto de competición con cero descargas y cero valoraciones en el momento de la consulta, con una model card muy breve y sin datos publicados sobre arquitectura interna, idiomas o composición del dataset de entrenamiento.

La evaluación incluida en la model card sobre 100 tareas retenidas (50 monstruos nuevos y 50 armas nuevas, una rollout por tarea, semillas 0/1/2, dos GPU H200 y sandbox landlock) muestra que el modelo base Muse Glimmer 30B resuelve el 8,0 % de las tareas, el checkpoint SFT 93 alcanza el 39,7 % y el SFT más GRPO checkpoint 22 baja al 36,0 %. Es decir, el paso de GRPO no mejora al SFT en esta evaluación concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre un transformer multimodal de 30B; detalles del modelo base no disponibles) |
| Parametros totales | no disponible (el adaptador LoRA es de rango 16 y alpha 32; el modelo base se denomina Glimmer 30B, lo que sugiere 30 000 millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos del adaptador se distribuyen en safetensors; no se documentan cuantizaciones del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (r 16, alpha 32) entrenado con la librería Halo durante 22 pasos de GRPO en un entorno de juego de mazmorras orientado a la programación. El modelo base es `halo-comp-umd/glimmer-30b-sft-v2-merged`, que corresponde al checkpoint 93 de un proceso de ajuste supervisado fusionado en Muse Glimmer 30B. La model card advierte explícitamente de que este adaptador no debe aplicarse sobre la versión pública de Muse Glimmer 30B en el Hub, ya que el resultado sería un modelo incorrecto; para partir de la versión del Hub existe un adaptador alternativo (`halo-comp-umd/glimmer-30b-sft-grpo-ck22-lora`) que integra ambos adaptadores.

El código de carga utiliza `AutoModelForMultimodalLM`, lo que indica que el modelo base es multimodal, aunque no se detalla la composición del dataset de entrenamiento, el número de tokens utilizados, ni si hubo fases adicionales de RLHF o DPO más allá del GRPO descrito. El entrenamiento se realizó en dos GPU H200 con un sandbox landlock, y las métricas por paso se guardan en `trainer_state.json` dentro del repositorio. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de código en el contexto de un entorno de juego de mazmorras: el adaptador está entrenado específicamente para resolver tareas de programación dentro de dicho entorno.
- Razonamiento multi-paso orientado a tareas: el entrenamiento con GRPO implica optimización sobre recompensas de tareas, lo que favorece la resolución iterativa de problemas.
- Capacidad multimodal heredada del modelo base (según el uso de `AutoModelForMultimodalLM`), aunque no se detalla qué modalidades cubre.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Investigación en aprendizaje por refuerzo aplicado a código: el adaptador sirve como referencia reproducible de un pipeline GRPO de 22 pasos sobre un modelo de 30B, útil para estudiar la dinámica de entrenamiento y comparar con el checkpoint SFT previo.
- Evaluación de entornos de juego programables: permite reproducir la evaluación de 100 tareas de mazmorras descrita en la model card y analizar la brecha entre el modelo base (8,0 %) y el SFT (39,7 %).
- Generación de código para mecánicas de juego: el adaptador puede emplearse para producir fragmentos de código que resuelvan tareas de monstruos y armas dentro del entorno de la competición.
- Estudio de degradación por GRPO: dado que el checkpoint 22 rinde peor que el SFT (36,0 % frente a 39,7 %), es un caso práctico para analizar inestabilidad o sobreajuste en el ajuste por refuerzo.
- Base para experimentos de fusión de adaptadores: al ser un LoRA independiente, se puede combinar con otros adaptadores del mismo modelo base para probar estrategias de composición.
- Reproducción de la competición White Circle Halo: útil para participantes que quieran partir de un checkpoint intermedio y continuar el entrenamiento con Halo.

## Benchmarks y rendimiento

Evaluación retenida de 100 tareas de mazmorra (50 monstruos nuevos y 50 armas nuevas, una rollout por tarea, semillas 0/1/2, dos GPU H200, sandbox landlock):

| Modelo | Tasa de resolución |
|---|---|
| Muse Glimmer 30B (base) | 8,0 % |
| SFT checkpoint 93 | 39,7 % |
| SFT + GRPO checkpoint 22 | 36,0 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB en el repositorio; el modelo base de 30B requiere memoria adicional no especificada.
- VRAM estimada para inferencia: no disponible. Como referencia orientativa, un modelo de 30B en bfloat16 necesita del orden de 60 GB solo para pesos, aunque este dato no está confirmado en la información proporcionada.
- GPU recomendadas: el entrenamiento se realizó en dos H200; para inferencia se puede usar cualquier GPU con memoria suficiente para el modelo base, pero no se detalla.
- ¿Cabe en GPU de consumo? No disponible; probablemente no en bfloat16 para un modelo de 30B, pero no se confirma.
- Opciones de despliegue: carga mediante `transformers` y `peft` según el ejemplo de la model card; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tareas de mazmorra | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SFT + GRPO checkpoint 22 (este) | no disponible (base 30B) | no disponible | 36,0 % | Apache 2.0 | Hub |
| SFT checkpoint 93 | no disponible (base 30B) | no disponible | 39,7 % | no disponible | Hub |
| Muse Glimmer 30B base | no disponible (30B) | no disponible | 8,0 % | no disponible | Hub |

No se dispone de información sobre otros modelos comparables de la misma categoría fuera del linaje Glimmer.

## Limitaciones y advertencias

- El adaptador solo funciona correctamente sobre `halo-comp-umd/glimmer-30b-sft-v2-merged`; aplicarlo sobre la versión pública de Muse Glimmer 30B produce un modelo incorrecto según la model card.
- El GRPO checkpoint 22 rinde peor que el SFT checkpoint 93 en la evaluación retenida (36,0 % frente a 39,7 %), lo que sugiere que el ajuste por refuerzo no aportó mejoras en este caso.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento fuera del dominio de mazmorras.
- No se documentan idiomas soportados ni limitaciones de contexto.
- Aunque la licencia es Apache 2.0, no se detallan restricciones adicionales del modelo base ni de los datos de entrenamiento.
- Es un artefacto de competición con cero descargas y cero valoraciones; no hay evidencia de uso en producción.
- No se han publicado benchmarks estándar que permitan comparar su calidad general.

## Enlaces

- Hugging Face: https://huggingface.co/halo-comp-umd/glimmer-30b-grpo-ck22-lora
- Modelo base SFT: https://huggingface.co/halo-comp-umd/glimmer-30b-sft-v2-merged
- Adaptador alternativo para la versión del Hub: https://huggingface.co/halo-comp-umd/glimmer-30b-sft-grpo-ck22-lora
- Herramienta Halo: https://github.com/whitecircle/halo
