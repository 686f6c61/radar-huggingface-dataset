# halo-tool-agents/glimmer-30b-agent-efficiency-candidates

## Resumen

Glimmer agent-efficiency candidates es un conjunto de adaptadores LoRA sobre el modelo base meta-models/Muse-Glimmer-30B, desarrollado por el equipo Glimmer Auditor para la competición White Circle Halo (pista ft-meta). No se trata de un modelo final, sino de un registro de los adaptadores de la Stage B que se descartaron durante el proceso de selección, junto con el adaptador SFT que sirvió como punto de partida.

El objetivo del trabajo era optimizar la eficiencia de un modelo agente de 30B parámetros: reducir el número de tokens consumidos por tarea manteniendo la precisión. Para ello se aplicaron técnicas de ajuste supervisado (SFT) y optimización con GRPO offline, evaluando cada candidato con reglas pre-registradas sobre semillas de desarrollo frescas (12-13). El adaptador final seleccionado es `halo-tool-agents/glimmer-30b-agent-efficiency-lora`, que no forma parte de este repositorio.

El repositorio tiene un tamaño de 2,3 GB y contiene pesos en formato safetensors compatibles con la librería PEFT. Su relevancia es principalmente documental y metodológica: muestra el proceso de selección y los compromisos entre precisión y eficiencia en el ajuste de modelos agente, aunque el autor advierte explícitamente que los adaptadores aquí incluidos no se recomiendan para uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer meta-models/Muse-Glimmer-30B |
| Parametros totales | Modelo base de 30B; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

Los adaptadores se construyen como LoRA sobre el modelo base Muse-Glimmer-30B y se entrenan con la herramienta Halo. El proceso consta de dos etapas: primero un ajuste supervisado (sft-v3) como punto de partida de la Stage B, y después dos variantes de GRPO offline: grpo-a, con learning rate 5e-6 y máscara sobre la salida de herramientas, y grpo-wc, que añade la puntuación de White Circle a la función de recompensa.

La selección se realizó con reglas pre-registradas sobre semillas de desarrollo frescas (12-13). Los resultados registrados son: sft-v3 alcanza 79,6 % de acc@8 con 1.216 tokens por tarea; grpo-a sube a 87,9 % con 920 tokens por tarea; grpo-wc se queda en 79,6 % con 928 tokens. Ninguno de los dos adaptadores GRPO superó los criterios de selección: grpo-a falla por una caída de 7 puntos en precisión final en el caso hard-shell y más respuestas incorrectas; grpo-wc falla por no ganar acc@8 y caer 13 puntos en hard-shell. El autor señala que grpo-a es el modelo más rápido entrenado, pero compra la velocidad respondiendo antes, y no lo recomienda para uso.

## Capacidades

- Generación de texto y razonamiento orientado a tareas de agente.
- Soporte de tool calling y ejecución de herramientas, con máscara específica sobre la salida de herramientas durante el entrenamiento GRPO.
- Razonamiento multi-paso propio de un agente (el modelo base está orientado a agentes).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Investigación sobre eficiencia en agentes: estos adaptadores sirven como referencia para estudiar el compromiso entre precisión y número de tokens por tarea en el ajuste con GRPO, comparando sft-v3 (1.216 tokens) frente a grpo-a (920 tokens).
- Reproducción de experimentos de selección: el repositorio documenta las reglas pre-registradas y los resultados en semillas de desarrollo, útil para replicar metodologías de evaluación de adaptadores.
- Análisis de fallos en tareas hard-shell: los datos de grpo-a y grpo-wc permiten estudiar por qué la optimización de velocidad degrada la precisión en casos difíciles.
- Punto de partida para nuevos ajustes: sft-v3 puede usarse como base para experimentos posteriores de SFT o RL sobre el modelo base de 30B.
- Evaluación de funciones de recompensa: la comparación entre grpo-a y grpo-wc (con y sin puntuación White Circle) sirve para analizar el efecto de añadir términos de recompensa compuestos.
- Documentación de competición: como registro de los adaptadores descartados en la pista ft-meta de White Circle Halo, útil para auditoría del proceso de selección.

## Benchmarks y rendimiento

| Adaptador | Método | Dev acc@8 (media) | Tokens / tarea | Selección |
|---|---|---|---|---|
| sft-v3 | SFT, punto de partida Stage B | 79,6 % | 1.216 | baseline |
| grpo-a | GRPO offline desde sft-v3, lr 5e-6, máscara de salida de herramientas | 87,9 % | 920 | falla: precisión final hard-shell −7 pts, más respuestas incorrectas |
| grpo-wc | grpo-a + puntuación White Circle en la recompensa | 79,6 % | 928 | falla: sin ganancia en acc@8; hard-shell −13 pts |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; al tratarse de adaptadores LoRA sobre un modelo base de 30B, los requisitos dependen del modelo base y de la cuantización elegida.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio usa la librería PEFT, por lo que los adaptadores se cargan sobre el modelo base con PEFT; no se especifican integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el autor solo indica cualitativamente que grpo-a es el modelo más rápido entrenado, sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| glimmer-30b-agent-efficiency-candidates (este repo) | Adaptadores LoRA sobre 30B | No disponible | acc@8 79,6–87,9 % en dev | Apache 2.0 | Hugging Face (0 descargas) |
| glimmer-30b-agent-efficiency-lora (modelo final) | Adaptadores LoRA sobre 30B | No disponible | No disponible en esta ficha | No disponible | Hugging Face |
| meta-models/Muse-Glimmer-30B (modelo base) | 30B | No disponible | No disponible en esta ficha | No disponible | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría fuera del ecosistema de esta competición.

## Limitaciones y advertencias

- El autor advierte explícitamente que estos adaptadores no son el modelo final y que grpo-a no se recomienda para uso.
- grpo-a compra velocidad respondiendo antes, lo que degrada la precisión en tareas hard-shell (−7 puntos) y aumenta las respuestas incorrectas.
- grpo-wc no mejora acc@8 y empeora hard-shell (−13 puntos).
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Limitaciones de contexto o idioma: no disponibles.
- Licencia Apache 2.0: permite uso comercial, pero al ser adaptadores sobre un modelo base, las condiciones finales dependen también de la licencia del modelo base.
- Caveat para producción: el repositorio es un registro de candidatos descartados; para producción debe usarse el adaptador final `glimmer-30b-agent-efficiency-lora`.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/halo-tool-agents/glimmer-30b-agent-efficiency-candidates
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Modelo final: https://huggingface.co/halo-tool-agents/glimmer-30b-agent-efficiency-lora
- Competición White Circle Halo: no disponible
- Paper, blog o demo: no disponibles
