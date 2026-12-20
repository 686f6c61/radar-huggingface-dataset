# AlexonDmz/nemotron-dad-jokes

## Resumen

`AlexonDmz/nemotron-dad-jokes` es un adaptador LoRA/QLoRA publicado en Hugging Face que especializa el modelo base `nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16` en la generacion de remates (punchlines) de chistes cortos en ingles a partir de una pregunta o setup. El autor, AlexonDmz, lo entrena sobre el dataset `shuttie/dadjokes`, derivado de Reddit Dad Jokes de Oktay Ozturk, y lo distribuye como actualizacion de adaptador (0,1 GB de repositorio), sin incluir los pesos originales del modelo base.

El modelo resuelve una tarea muy acotada: dado un setup en ingles, predecir un remate breve. No es un modelo generalista, sino un experimento de ajuste fino con QLoRA (4-bit NF4, rango 16, alpha 32) sobre una arquitectura base derivada de Google Gemma 4 y distribuida por NVIDIA bajo licencia OpenMDW 1.1. Su relevancia es principalmente metodologica: demuestra un flujo completo de entrenamiento y evaluacion reproducible (notebook, dataset filtrado, metricas de perdida y demo en Space) para un caso de uso de humor.

Al estar orientado a una unica tarea y a un unico idioma (ingles), su interes practico para desarrolladores es limitado fuera de experimentos de generacion de humor o como referencia de implementacion de adaptadores PEFT sobre modelos NVIDIA Nemotron.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/QLoRA sobre modelo transformer base (NVIDIA Nemotron 3.5 Bolt E2B, derivado de Google Gemma 4) |
| Parametros totales | No disponible para el adaptador; 24.158.208 parametros entrenables en el adaptador |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA 4-bit NF4 con doble cuantizacion durante entrenamiento; BF16 en inferencia de la demo |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las proyecciones de atencion y feed-forward del modelo base `nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16` (revision `a72c56a64fbff24246ca8ffb44e7e445c1d08631`), que NVIDIA desarrollo a partir de Google Gemma 4. El entrenamiento empleo QLoRA con cuantizacion 4-bit NF4 y doble cuantizacion, computo en BF16, rango 16, alpha 32 y dropout 0,05. El optimizador fue AdamW con tasa de aprendizaje 0,0001 y tamano de lote efectivo de 16. Los 24.158.208 parametros entrenables modificaron las proyecciones de atencion y feed-forward.

El dataset `shuttie/dadjokes` se filtro eliminando setups y respuestas repetidos tras normalizacion, quedando 8.192 pares de entrenamiento, 128 de validacion y 128 de prueba. Se realizo una epoca completa en una NVIDIA L4, equivalente a 512 actualizaciones. El checkpoint final obtuvo la menor perdida de validacion (2,940); la perdida media de prueba por token objetivo bajo de 6,473 a 2,931, incluyendo el remate de referencia y el token de fin de turno. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de remates de chistes cortos en ingles a partir de un setup o pregunta.
- Completado de texto condicionado a un prompt breve en ingles.
- Inferencia mediante la libreria PEFT/transformers sobre el modelo base NVIDIA Nemotron 3.5 Bolt E2B.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta razonamiento multi-paso, modo thinking, vision ni audio.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Generacion de chistes para bots de entretenimiento: el adaptador puede producir remates breves en ingles para un chatbot de humor o un bot de Discord/Slack, siempre que se acepte el riesgo de respuestas repetidas u ofensivas.
- Experimentos academicos de ajuste fino: sirve como referencia reproducible de un pipeline QLoRA completo (dataset filtrado, entrenamiento en L4, evaluacion por perdida) para investigadores que quieran replicar la metodologia.
- Prototipado de generacion de contenido humoristico: util para generar borradores de punchlines que un humano revise antes de publicar en redes o newsletters.
- Evaluacion de adaptadores PEFT sobre modelos NVIDIA Nemotron: permite estudiar como se comporta un adaptador de bajo rango sobre la arquitectura base derivada de Gemma 4.
- Demo interactiva en Hugging Face Spaces: el Space `AlexonDmz/dad-jokes-llm` permite probar el modelo sin infraestructura propia, usando pesos en BF16.
- Benchmarking interno de calidad de remates: los ocho ejemplos emparejados del repositorio (sin valoraciones humanas) pueden usarse como punto de partida para disenar evaluaciones comparativas frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas reportadas son de entrenamiento y evaluacion interna:

| Metrica | Valor |
|---|---|
| Perdida de validacion final | 2,940 |
| Perdida media de prueba por token objetivo (antes) | 6,473 |
| Perdida media de prueba por token objetivo (despues) | 2,931 |
| Actualizaciones por epoca | 512 |
| Tamano del conjunto de entrenamiento | 8.192 pares |
| Tamano del conjunto de validacion | 128 pares |
| Tamano del conjunto de prueba | 128 pares |

Los ocho ejemplos emparejados del repositorio no tienen valoraciones humanas y, segun la propia model card, no permiten establecer preferencia entre modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base NVIDIA Nemotron 3.5 Bolt E2B en BF16 (tamano exacto del base no disponible en la informacion proporcionada). El adaptador en si ocupa 0,1 GB.
- GPU recomendadas: NVIDIA L4 fue usada para el entrenamiento (una epoca, 512 actualizaciones). Para inferencia en BF16 se recomienda una GPU con suficiente VRAM para el modelo base; no se especifica modelo concreto.
- Cabe en GPU consumer: no disponible; depende del tamano del modelo base, que no se detalla.
- Opciones de despliegue: transformers con PEFT (libreria declarada), y el Space de Hugging Face para demo. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores de generacion de chistes) ni datos de rendimiento que permitan una comparacion rigurosa. Como referencia estructural, el unico punto de comparacion citado es el propio modelo base `nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16`, frente al cual el adaptador reduce la perdida media de prueba por token de 6,473 a 2,931, aunque sin evaluacion humana de preferencia.

## Limitaciones y advertencias

- El adaptador puede repetir texto de entrenamiento.
- Puede producir contenido ofensivo.
- Puede fallar en generar un remate con gracia (miss a pun).
- Esta destinado a experimentos de humor, no a produccion sin revision humana.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Las respuestas de la demo en BF16 pueden diferir de la evaluacion realizada en 4-bit.
- No se incluyen los pesos originales del modelo base; es necesario descargar `nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16` en la revision especificada.
- Los ocho ejemplos emparejados no tienen valoraciones humanas y no permiten concluir preferencia frente al modelo base.
- Licencia OpenMDW 1.1: revisar los terminos de uso comercial y atribucion antes de desplegar; la model card indica que NVIDIA Nemotron 3.5 Bolt E2B se distribuye bajo OpenMDW 1.1 y Google Gemma 4 bajo Apache 2.0.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso, por lo que no es adecuado para tareas de ese tipo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlexonDmz/nemotron-dad-jokes
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16
- Dataset: https://huggingface.co/datasets/shuttie/dadjokes
- Demo (Space): https://huggingface.co/spaces/AlexonDmz/dad-jokes-llm
- Codigo de la demo: https://huggingface.co/spaces/AlexonDmz/dad-jokes-llm/blob/main/app.py
- Proyecto en GitHub: https://github.com/Alex-ardashev/dad_jokes_llm
- Notebook de entrenamiento: https://github.com/Alex-ardashev/dad_jokes_llm/blob/main/train.ipynb
- Resultados emparejados: https://github.com/Alex-ardashev/dad_jokes_llm/blob/main/nemotron-results.json
- Licencia Apache 2.0 (Gemma 4): https://www.apache.org/licenses/LICENSE-2.0
