# karthiksing05/art-of-war-gemma-4-e4b-grpo

## Resumen
`art-of-war-gemma-4-e4b-grpo` es un adaptador LoRA entrenado con GRPO (Group Relative Policy Optimization) por el usuario karthiksing05 sobre el modelo base `google/gemma-4-E4B-it`. Forma parte del proyecto experimental "sun-tzai", orientado a la selección de citas históricas del *Arte de la guerra* de Sun Tzu. El adaptador no es un modelo generativo general: se utiliza para asignar probabilidades a pasajes completos de una fuente, normalizando las probabilidades de token sobre las ramas de un conjunto finito de ocho continuaciones.

Se trata de un *checkpoint* conservado como línea base experimental, no de un modelo con pretensiones de rendimiento comparativo. El autor indica explícitamente que no existe una comparación completada entre los dos *checkpoints* GRPO porque el proyecto cambió de dirección durante la validación del primer *epoch*. Ambos *epochs* se ejecutaron en Colab y el repositorio contiene el último *checkpoint*. El adaptador debe cargarse sobre Google Gemma 4 E4B IT y utilizarse junto con el cuaderno de línea base restringida (`demo.ipynb`).

Su relevancia es metodológica: documenta un flujo completo de entrenamiento por refuerzo con recompensas generadas por un grader externo de 31B, y sirve como referencia reproducible dentro del proyecto sun-tzai. El tamaño del repositorio es de 0,0 GB y la librería declarada es `peft`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer `google/gemma-4-E4B-it` |
| Parametros totales | No disponible (adaptador LoRA; el modelo base no detalla su conteo en la informacion proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento
El adaptador se construye sobre `google/gemma-4-E4B-it` mediante LoRA y se optimiza con GRPO. La política anterior al entrenamiento asigna probabilidades a pasajes completos de la fuente: normaliza las probabilidades de token sobre las ramas de un conjunto finito de ocho continuaciones. El proceso de recompensa emplea un grader de 31B que generó 3.072 puntuaciones, almacenadas en `ranking/rewards.jsonl`.

De los 384 *prompts* del conjunto, cuatro no tenían señal de preferencia; los 380 restantes se usaron con 16 muestras por grupo y dos actualizaciones recortadas (*clipped updates*) por lote. El historial registra 192 actualizaciones. El punto de partida fue el *checkpoint* supervisado `art-of-war-gemma-4-e4b-sft`. La selección garantiza un extracto auténtico, pero la analogía resultante puede ser poco útil o inapropiada como consejo práctico; la generación sin restricciones puede inventar texto.

## Capacidades
- Selección de citas históricas: el adaptador puntúa y elige pasajes auténticos del *Arte de la guerra* a partir de un conjunto finito de continuaciones.
- Clasificación probabilística de ramas: normaliza probabilidades de token sobre ocho continuaciones candidatas.
- Integración en flujo restringido: pensado para ejecutarse con `demo.ipynb`, que impone la restricción de selección sobre extractos reales.
- No se documenta generación libre de texto, razonamiento general, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües específicas de este adaptador.
- No se documenta *thinking mode*, visión ni audio.
- Soporte de function calling: no disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso
- Línea base reproducible para investigación en RLHF/GRPO: el adaptador permite replicar el flujo de recompensas con grader externo y comparar futuras variantes del proyecto sun-tzai.
- Selección de citas en aplicaciones educativas: dado un conjunto de ocho continuaciones, el modelo puntúa extractos auténticos del *Arte de la guerra* para mostrar una cita relevante a una pregunta del usuario.
- Integración en el *Live Space* `karthiksing05/sun-tzai`: sirve como componente de selección dentro de una demo interactiva de consejo basado en Sun Tzu.
- Evaluación de técnicas de PEFT sobre Gemma 4 E4B: al ser un LoRA pequeño (repo de 0,0 GB), permite estudiar el efecto de GRPO frente al *checkpoint* SFT previo.
- Auditoría de recompensas: combinado con `ranking/rewards.jsonl`, permite analizar cómo el grader de 31B puntúa citas y detectar sesgos en la señal de preferencia.
- Prototipado de sistemas restringidos de citación: el diseño con ocho continuaciones candidatas es un ejemplo de arquitectura que evita alucinaciones al limitar la salida a extractos verificables.
- Reproducción en recursos limitados: el entrenamiento se completó en Colab, por lo que el flujo es viable para equipos sin infraestructura dedicada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que el repositorio contiene el último *checkpoint* "sin una afirmación de rendimiento" (*without a performance claim*) y que no existe comparación completada entre los dos *checkpoints* GRPO.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; depende del modelo base Gemma 4 E4B IT y de la cuantización elegida, no detallada en la información proporcionada.
- GPU recomendadas: no disponibles en la información proporcionada. El autor indica que el entrenamiento se completó en Colab.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: librería `peft`; carga del adaptador sobre `google/gemma-4-E4B-it`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `karthiksing05/art-of-war-gemma-4-e4b-grpo` | Adaptador LoRA + GRPO | `google/gemma-4-E4B-it` | No disponible | No disponible | Hugging Face, 50 descargas |
| `karthiksing05/art-of-war-gemma-4-e4b-sft` | *Checkpoint* SFT (punto de partida) | `google/gemma-4-E4B-it` | No disponible | No disponible | Hugging Face |
| `karthiksing05/Tzu-1.0` | Experimento generativo separado | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias
- El adaptador está pensado únicamente para el cuaderno de línea base restringida (`demo.ipynb`); usarlo fuera de ese flujo no está recomendado por el autor.
- La generación sin restricciones puede inventar texto; la garantía de autenticidad solo aplica al modo de selección sobre extractos.
- La analogía seleccionada puede resultar poco útil o inapropiada como consejo práctico, según advierte el propio autor.
- No hay una comparación completada entre los dos *checkpoints* GRPO, por lo que no se puede atribuir una mejora medible al entrenamiento.
- Cuatro de los 384 *prompts* carecían de señal de preferencia, lo que indica zonas sin cobertura de recompensa.
- Licencia no disponible: debe verificarse antes de cualquier uso comercial, especialmente por la licencia del modelo base Gemma.
- Idiomas y contexto no documentados: no se puede asumir soporte multilingüe ni una ventana de contexto concreta.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación en modo no restringido: explícitamente señalado por el autor.

## Enlaces
- Hugging Face: https://huggingface.co/karthiksing05/art-of-war-gemma-4-e4b-grpo
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Checkpoint SFT previo: https://huggingface.co/karthiksing05/art-of-war-gemma-4-e4b-sft
- Experimento Tzu-1.0: https://huggingface.co/karthiksing05/Tzu-1.0
- Live Space: https://huggingface.co/spaces/karthiksing05/sun-tzai
- Repositorio GitHub: https://github.com/karthiksing05/sun-tzai
- Dataset de persona y resultados: https://huggingface.co/datasets/karthiksing05/art-of-war-persona
- Dataset de citas y recompensas: https://huggingface.co/datasets/karthiksing05/art-of-war-giles
- Puntuaciones del grader: https://huggingface.co/datasets/karthiksing05/art-of-war-giles/blob/main/ranking/rewards.jsonl
- Código de reproducción: https://huggingface.co/datasets/karthiksing05/art-of-war-giles/tree/510f39c76d5357617e215126c12e6a51be81138d/suite
