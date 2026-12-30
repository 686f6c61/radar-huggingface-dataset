# arzaan789/gemma3-1b-instruct

## Resumen

`arzaan789/gemma3-1b-instruct` es un ajuste fino por instrucciones derivado de `google/gemma-3-1b-it`, publicado por el usuario de Hugging Face arzaan789. Consiste en un entrenamiento LoRA (rango 16) sobre un conjunto de datos sintetico y generado por plantillas, posteriormente fusionado en los pesos originales, mas una cuantizacion GGUF Q4_K_M incluida en el mismo repositorio. El autor lo describe explicitamente como un "fine tune piloto" y no como un lanzamiento optimizado para benchmarks.

El modelo conserva la arquitectura `gemma3_text` del base, con 999.885.952 parametros totales segun los metadatos del Hub, y esta orientado a ejecucion local en hardware modesto, incluyendo Apple Silicon con memoria unificada de 8 GB. Su relevancia practica es mas bien demostrativa: sirve como ejemplo reproducible de un flujo LoRA + merge + GGUF para modelos de menos de mil millones de parametros, y como modelo conversacional ligero apto para prototipado offline.

El repositorio no proporciona datos de benchmarks, licencia especifica de los datos de entrenamiento ni informacion sobre la composicion exacta del dataset, por lo que cualquier evaluacion de calidad debe hacerse de forma empirica por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `gemma3_text` (heredada de google/gemma-3-1b-it) |
| Parametros totales | 999.885.952 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M incluida; safetensors en precision nativa |
| Idiomas soportados | No disponible |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura del checkpoint base `google/gemma-3-1b-it`, etiquetada como `gemma3_text` en el Hub, con 999.885.952 parametros. Sobre esa base se aplico un ajuste fino supervisado (SFT) mediante LoRA de rango 16, entrenado en un Apple M2 con 8 GB de memoria unificada (backend MPS), y los adaptadores se fusionaron en los pesos originales. El repositorio incluye ademas una cuantizacion GGUF Q4_K_M generada con llama.cpp.

El dataset de entrenamiento es, segun el autor, pequeno, sintetico y generado con plantillas; no se detallan el numero de tokens, la composicion ni si hubo fases de RLHF, DPO o preferencia. La model card no reclama ningun resultado de benchmark y califica el entrenamiento como un fine tune piloto dentro de una serie de experimentos LoRA realizados en Apple Silicon. No se documenta ninguna innovacion tecnica adicional respecto al modelo base.

## Capacidades

- Generacion de texto conversacional en formato instruct (pipeline `text-generation`).
- Ejecucion completamente local, orientada a entornos sin conexion y a hardware de consumo.
- Inferencia en Apple Silicon mediante llama.cpp y Ollama, segun las instrucciones del repositorio.
- Capacidad de seguir instrucciones basicas derivada del modelo base `gemma-3-1b-it`.
- Compatible con endpoints inferidos (`endpoints_compatible` en los tags del Hub).
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento extendido: no disponible en la informacion proporcionada para este ajuste concreto.

## Casos de uso

- Prototipado offline en portatil: ejecutar `ollama run hf.co/arzaan789/gemma3-1b-instruct` en un Mac con 8 GB de memoria unificada para probar flujos conversacionales sin depender de la nube; encaja por su tamano sub-1B y la cuantizacion Q4_K_M incluida.
- Evaluacion de pipelines LoRA: usar este repositorio como plantilla de referencia para comparar el impacto de LoRA rango 16 con merge completo frente a los pesos originales de `google/gemma-3-1b-it`.
- Educacion y formacion en ajuste fino: sirve como ejemplo documentado de entrenamiento SFT en Apple Silicon con posterior conversion a GGUF para explicar el ciclo completo en talleres practicos.
- Generacion de texto ligera en periferica: integrar el GGUF en aplicaciones de escritorio o scripts CLI con llama.cpp para tareas como resumenes cortos, reescritura o clasificacion simple de frases.
- Pruebas de regresion de cuantizacion: comparar el comportamiento de la version Q4_K_M frente a los safetensors en tareas concretas para medir degradacion introducida por la cuantizacion, un uso tipico dado que el repositorio incluye ambos formatos.
- Chatbot de demostracion en entornos restringidos: desplegar un asistente conversacional minimo en maquinas sin GPU dedicada, asumiendo respuestas limitadas por la escasa capacidad del modelo y su entrenamiento sintetico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explicitamente que no se realizan afirmaciones sobre benchmarks y que el ajuste es experimental. El autor no reporta metricas de perplejidad, MMLU, HumanEval ni similares, ni compara con otros modelos.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 0,7 GB para la version GGUF Q4_K_M (unos 4,2 bits por peso sobre 1B parametros) y unos 2 GB para los safetensors en fp16/bf16.
- Tamano del repositorio completo: 2,8 GB, por incluir pesos completos y cuantizacion.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090) en el caso de que se cuantice o se use en precision completa; el entrenamiento del autor se realizo en Apple M2 con 8 GB de memoria unificada.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 2 GB o mas de VRAM, y en Apple Silicon con memoria unificada desde 8 GB.
- Opciones de despliegue: Ollama (`hf.co/arzaan789/gemma3-1b-instruct`), llama.cpp (`llama-cli -m model-q4_k_m.gguf`), transformers con los safetensors. No se documenta soporte probado de vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; dado el tamano sub-1B y la cuantizacion Q4_K_M cabe esperar generacion en tiempo real en CPU y Apple Silicon, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `arzaan789/gemma3-1b-instruct` | 999.885.952 | No disponible | Gemma Terms of Use | Hugging Face (safetensors + GGUF) |
| `google/gemma-3-1b-it` (base) | ~1B (misma familia) | No disponible en esta ficha | Gemma Terms of Use | Hugging Face oficial |
| Otros ajustes LoRA comunitarios de Gemma-3-1B | Variable | No disponible | Sujeta a Gemma Terms of Use | Hugging Face |

La principal diferencia con el base es el ajuste LoRA SFT con dataset sintetico y la inclusion de una cuantizacion GGUF lista para usar; no se dispone de datos comparativos de calidad entre ambos.

## Limitaciones y advertencias

- Dataset de entrenamiento pequeno, sintetico y generado por plantillas: la calidad de las respuestas puede ser reducida y poco generalizable.
- El autor lo define como "pilot fine tune" y no reclama rendimiento en benchmarks; no debe asumirse competitivo frente al checkpoint oficial `google/gemma-3-1b-it`.
- Riesgo elevado de alucinacion en tareas factuales, habitual en modelos sub-1B y acentuado por un entrenamiento sintetico limitado.
- Licencia Gemma Terms of Use: el uso derivado debe cumplir dichos terminos, incluida la Gemma Prohibited Use Policy; requiere revision legal antes de uso comercial.
- No se documentan idiomas soportados ni la longitud de contexto efectiva de este ajuste; conviene verificar ambas en el modelo base.
- La cuantizacion Q4_K_M puede introducir degradacion adicional respecto a los safetensors; se recomienda evaluar ambos formatos antes de desplegar.
- Repositorio sin descargas ni likes en el momento de la consulta: no existe validacion externa de la comunidad sobre su comportamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/arzaan789/gemma3-1b-instruct
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
