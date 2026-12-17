# halo-comp-umd/glimmer-30b-grpo-ck22-lora

## Resumen

Muse Glimmer 30B: dungeon GRPO LoRA (checkpoint 22) es un adaptador LoRA de bajo rango (r 16, alpha 32) entrenado sobre el modelo de ajuste supervisado `halo-comp-umd/glimmer-30b-sft-v2-merged`, que a su vez deriva de Muse Glimmer 30B. Lo desarrolla el equipo `halo-comp-umd` para la White Circle Halo Competition (pista ft-meta) y se entrenó con el framework Halo mediante 22 pasos de GRPO ambiental en un entorno de programación de videojuegos tipo dungeon.

El adaptador no es un modelo completo: es un delta de pesos PEFT de 0,2 GB que debe cargarse sobre su base SFT concreta. Su relevancia es acotada y experimental: sirve como artefacto de investigación sobre optimización por refuerzo en tareas de generación de código de juego, no como un modelo listo para producción. El interés técnico está en el pipeline (SFT + GRPO con sandbox landlock) más que en las capacidades finales del adaptador, que de hecho empeoran ligeramente el solve rate respecto al SFT puro en la evaluación publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal (base Muse Glimmer 30B, arquitectura exacta no disponible) |
| Parametros totales | No disponible (adaptador LoRA de rango 16; el modelo base tiene 30B segun su nombre) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors, presumiblemente bfloat16) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA, r 16, alpha 32) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 y alpha 32 entrenado durante 22 pasos de GRPO (Group Relative Policy Optimization) en un entorno de juego de dungeon para generación de código. El entrenamiento se realizó con el framework Halo y un sandbox landlock, ejecutándose sobre 2x H200. El adaptador se aplica sobre `halo-comp-umd/glimmer-30b-sft-v2-merged`, que es el checkpoint 93 de SFT fusionado en Muse Glimmer 30B; el autor advierte explícitamente de que aplicarlo sobre la release oficial de Muse Glimmer 30B produce resultados incorrectos.

La model card indica que `trainer_state.json` contiene las métricas de entrenamiento por paso, aunque no se proporcionan detalles sobre el dataset, el número de tokens vistos, ni si hubo técnicas adicionales como DPO o decodificación especulativa. El modelo base se carga con `AutoModelForMultimodalLM`, lo que sugiere capacidades multimodales heredadas de la base, aunque el adaptador en sí se centra en generación de código.

## Capacidades

- Generación de código en el dominio específico de tareas de dungeon (monstruos, armas y lógica de juego).
- Razonamiento multi-paso dentro del bucle de GRPO, orientado a resolver tareas de programación con verificación ambiental.
- Capacidades multimodales heredadas del modelo base (la carga usa `AutoModelForMultimodalLM`), aunque no se documentan tareas de visión concretas para este adaptador.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes: sí, en el sentido acotado de agente de código dentro del entorno dungeon con recompensa ambiental.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Investigación en RL para generación de código: el adaptador sirve como punto de partida reproducible para estudiar cómo GRPO afecta a un SFT previo en tareas de programación verificables, usando el `trainer_state.json` para analizar la curva de aprendizaje.
- Reproducción de resultados de la White Circle Halo Competition: permite replicar la evaluación sobre las 100 tareas retenidas (50 monstruos nuevos, 50 armas nuevas) con seeds 0, 1 y 2 en 2x H200 con sandbox landlock.
- Experimentos de ajuste fino sobre bases SFT: útil para equipos que quieran continuar el entrenamiento desde el checkpoint 22 y comparar contra el SFT ck93 sin GRPO.
- Benchmarking de pipelines de RL: sirve como referencia negativa o de control al comparar frameworks de RL (Halo frente a alternativas) en entornos de código con recompensa escasa.
- Estudio de degradación por sobreoptimización: el solve rate baja de 39,7% (SFT) a 36,0% (SFT+GRPO), lo que lo convierte en un caso de estudio útil sobre cuándo el RL no mejora al SFT.
- Docencia y formación en PEFT: ejemplo práctico de carga de un adaptador LoRA con `PeftModel.from_pretrained` sobre un modelo multimodal de 30B en bfloat16.

## Benchmarks y rendimiento

Evaluación retenida: 100 tareas dungeon (50 monstruos nuevos, 50 armas nuevas), 1 rollout por tarea, seeds 0, 1 y 2, en 2x H200 con sandbox landlock. Se reporta el solve rate como media de las 3 seeds (tareas resueltas por seed entre paréntesis).

| Modelo | Monstruos nuevos (50) | Armas nuevas (50) | Global (100) |
|---|---|---|---|
| Base Muse Glimmer 30B | 0,0% (0 / 0 / 0) | 16,0% (10 / 5 / 9) | 8,0% (10 / 5 / 9) |
| SFT ck93 | 45,3% (21 / 23 / 24) | 34,0% (12 / 20 / 19) | 39,7% (33 / 43 / 43) |
| SFT + GRPO ck22 | 39,3% (21 / 19 / 19) | 32,7% (17 / 16 / 16) | 36,0% (38 / 35 / 35) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el adaptador pesa 0,2 GB, pero requiere cargar el modelo base de 30B en bfloat16 (aproximadamente 60 GB de pesos, más overhead de activaciones).
- GPU recomendadas: el autor reporta entrenamiento y evaluación sobre 2x H200 con sandbox landlock; no se documentan otras configuraciones.
- Cabida en GPU consumer: no disponible; un modelo base de 30B en bfloat16 no cabe en GPUs consumer de 24 GB sin cuantización, y no se documenta soporte de cuantización para el adaptador.
- Opciones de despliegue: carga mediante `transformers` (`AutoModelForMultimodalLM`) y `peft` (`PeftModel.from_pretrained`), en `device_map="auto"` con `dtype=torch.bfloat16`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (global dungeon) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Base Muse Glimmer 30B | Modelo completo | 30B (por nombre) | No disponible | 8,0% | No disponible | Hub |
| SFT ck93 (`glimmer-30b-sft-v2-merged`) | Modelo completo fusionado | 30B (por nombre) | No disponible | 39,7% | No disponible | Hub |
| SFT + GRPO ck22 (este adaptador) | LoRA sobre SFT | Adaptador r 16 | No disponible | 36,0% | Apache 2.0 | Hub |
| `glimmer-30b-sft-grpo-ck22-lora` | LoRA combinado (SFT + GRPO) | Adaptador | No disponible | No disponible | No disponible | Hub |

No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- El adaptador solo es válido sobre `halo-comp-umd/glimmer-30b-sft-v2-merged`; aplicarlo sobre la release oficial de Muse Glimmer 30B produce el modelo equivocado, según advierte el autor.
- El GRPO empeora el rendimiento respecto al SFT puro: 36,0% frente a 39,7% global, y 39,3% frente a 45,3% en monstruos nuevos. No debe asumirse que este checkpoint sea mejor que su base.
- El dominio de evaluación es muy estrecho (tareas dungeon de generación de código); no hay evidencia de generalización a otras tareas.
- Riesgo de alucinación en código: no se documentan tasas de error ni mecanismos de verificación fuera del sandbox de entrenamiento.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache 2.0 en el adaptador, pero la licencia del modelo base no está confirmada en la información proporcionada; conviene verificar antes de uso comercial.
- El repositorio tiene 23 descargas y 0 likes, y fue creado y actualizado el mismo día (14 de diciembre de 2026); es un artefacto experimental de competición, no un modelo validado para producción.
- No se documentan idiomas soportados, longitud de contexto ni cuantizaciones disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/halo-comp-umd/glimmer-30b-grpo-ck22-lora
- Modelo base SFT: https://huggingface.co/halo-comp-umd/glimmer-30b-sft-v2-merged
- Adaptador combinado para la release del Hub: https://huggingface.co/halo-comp-umd/glimmer-30b-sft-grpo-ck22-lora
- Framework Halo: https://github.com/whitecircle/halo
