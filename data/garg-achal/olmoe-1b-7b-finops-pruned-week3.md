# garg-achal/olmoe-1b-7b-finops-pruned-week3

## Resumen

`olmoe-1b-7b-finops-pruned-week3` es una variante podada estructuralmente de `allenai/OLMoE-1B-7B-0924-Instruct`, un modelo de mezcla de expertos (MoE) de código abierto. El autor, `garg-achal`, ha eliminado físicamente 20 de los 64 expertos por capa (un 31,25 % de los expertos) en las 16 capas del modelo, guiándose por una métrica denominada MSAN y por la frecuencia de enrutamiento observada sobre 2.000 prompts de dominio FinOps, Kubernetes y SQL. Tras la poda, aplicó una pasada de destilación de conocimiento de una época con TRL usando como profesor el modelo original sin podar (6,9B parámetros).

El resultado es un modelo de 4.905.240.576 parámetros totales (frente a los 6.919.161.856 del original, una reducción del 29,11 %), empaquetado en un repositorio de 9,8 GB en formato safetensors. La relevancia de esta ficha es doble: por un lado, documenta una técnica reproducible de poda de expertos en MoE con recuperación mediante destilación; por otro, sirve como caso de estudio de un prototipo de investigación con métricas publicadas pero sin evaluación estándar de benchmarks.

Se trata de un prototipo de la serie "Applied AI Foundry v4.0" (Semana 3 / Burst 3), con 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en OLMoE; 16 capas, 64 expertos por capa en el modelo base, podados a 44 por capa |
| Parametros totales | 4.905.240.576 (modelo podado); 6.919.161.856 en el modelo base |
| Parametros activos | No disponible (el modelo base OLMoE-1B-7B activa aproximadamente 1B, pero la cifra tras la poda no se publica) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors en precisión completa) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `allenai/OLMoE-1B-7B-0924-Instruct`, un transformer con capas de mezcla de expertos: 16 capas, cada una con 64 expertos y un router que selecciona un subconjunto por token. Sobre esa base, el autor aplica una poda estructural que reduce el número de expertos por capa de 64 a 44, eliminando los 20 expertos con menor energía MSAN y menor frecuencia de enrutamiento medidos sobre 2.000 prompts de FinOps, Kubernetes y SQL. La telemetría publicada muestra que la energía MSAN retenida por capa se mantiene entre el 94,50 % (capa 00) y el 100,00 % (capa 02), con frecuencias medias de enrutamiento de los expertos podados entre el 0,666 % (capa 14) y el 3,990 % (capa 00).

Tras la cirugía, se ejecuta una época de destilación con TRL usando el modelo original de 6,9B parámetros como profesor, con el objetivo de recuperar las fronteras de enrutamiento perdidas. Los datos de entrenamiento son los 2.000 prompts de dominio mencionados; no se especifica el número de tokens ni la composición detallada del dataset. La evaluación se realiza sobre un conjunto held-out cuyo tamaño no se indica. No se documenta uso de RLHF ni DPO en esta fase; el modelo base Instruct ya incorporaba ajuste por instrucciones.

## Capacidades

- Generación de texto autoregresiva en el dominio de instrucciones heredado del modelo base Instruct.
- Razonamiento y respuesta a instrucciones, con calidad degradada respecto al modelo original según la perplejidad publicada.
- Especialización implícita en FinOps, Kubernetes y SQL, al haberse seleccionado los expertos a conservar con prompts de ese dominio.
- Soporte de tool calling y function calling: no disponible (no se documenta en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Asistente de consultas FinOps: el modelo se ha podado con prompts de costes cloud, por lo que puede responder preguntas sobre facturación, optimización de recursos y presupuestos, aunque la calidad real no está validada con benchmarks.
- Generación y revisión de consultas SQL: los prompts de poda incluyen SQL, de modo que el modelo conserva los expertos asociados a ese dominio; sería adecuado para tareas de texto a SQL en entornos de datos.
- Soporte operativo de Kubernetes: al haberse entrenado con prompts de K8s, puede asistir en la redacción de manifiestos YAML y en la diagnosis de errores de despliegue.
- Destilación de modelos MoE como técnica de reducción de costes: el propio modelo sirve como ejemplo reproducible para equipos que quieran reducir el tamaño de un MoE sin reentrenar desde cero.
- Investigación sobre poda de expertos: la telemetría por capa publicada permite reproducir y comparar estrategias de selección de expertos (MSAN frente a frecuencia de enrutamiento).
- Despliegue en entornos con restricciones de VRAM: al reducir los parámetros un 29,11 %, el modelo ocupa menos memoria que el original, lo que facilita su ejecución en GPUs de gama media, siempre que se acepte la pérdida de calidad.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas internas de perplejidad y velocidad de evaluación, no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Sin podar (64 expertos) | Poda zero-shot (44 expertos) | Recuperado (1 época TRL) |
|---|---|---|---|
| Parametros totales | 6.919.161.856 | 4.905.240.576 (-29,11 %) | 4.905.240.576 (-29,11 %) |
| Huella de VRAM | 13,39 GB | No disponible | 18,83 GB (-40,6 %) |
| Perplejidad en evaluacion held-out | 509,3369 | 543,2143 | 64,4621 (-87,34 %) |
| Velocidad de evaluacion | No disponible | No disponible | 28,5 tok/s |

Nota: la métrica de VRAM de la fila "Recuperado" (18,83 GB) es mayor que la del modelo sin podar (13,39 GB), lo que resulta contradictorio con una reducción de parámetros del 29,11 %; la model card no explica la discrepancia. Tampoco se indica el conjunto de evaluación ni el hardware exacto para la velocidad de 28,5 tok/s (se menciona NVIDIA A100-SXM4-80GB en el encabezado de la tabla).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. La model card cita 13,39 GB para el modelo sin podar y 18,83 GB para el recuperado, cifras inconsistentes entre sí y no desglosadas por cuantización.
- GPU recomendadas: la evaluación se realizó en NVIDIA A100-SXM4-80GB; no se documentan pruebas en otras GPU.
- Compatibilidad con GPU de consumo: no disponible. Con 4.905.240.576 parámetros en precisión completa (aproximadamente 9,8 GB en safetensors), cabría en GPUs de 24 GB como la RTX 4090, pero no hay confirmación del autor.
- Opciones de despliegue: no se documentan. El repositorio solo contiene pesos safetensors; no hay conversiones a GGUF ni integración con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 28,5 tok/s en evaluación sobre A100-SXM4-80GB, según la model card.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| olmoe-1b-7b-finops-pruned-week3 | 4.905.240.576 | No disponible | Perplejidad 64,4621 en eval propia; sin benchmarks estándar | Apache 2.0 | Hugging Face (0 descargas) |
| allenai/OLMoE-1B-7B-0924-Instruct | 6.919.161.856 | No disponible en esta ficha | Perplejidad 509,3369 en la eval del autor; benchmarks públicos del modelo base no incluidos aquí | Apache 2.0 | Hugging Face |
| Alternativas MoE de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con otras alternativas concretas (por ejemplo, otros MoE podados o modelos densos de tamaño comparable).

## Limitaciones y advertencias

- Prototipo de investigación: 0 descargas y 0 likes en el Hub, sin validación externa ni benchmarks estándar publicados.
- La perplejidad de 64,4621 se mide en un conjunto held-out propio y no es comparable con métricas de benchmarks públicos.
- La poda se guió con 2.000 prompts de un dominio muy concreto (FinOps, Kubernetes, SQL); fuera de ese dominio el rendimiento puede degradarse de forma no medida.
- La cifra de VRAM del modelo recuperado (18,83 GB) es superior a la del modelo sin podar (13,39 GB), lo que sugiere un error de medición o de transcripción no aclarado.
- No se especifican la longitud de contexto, los idiomas soportados ni el número de parámetros activos tras la poda.
- No se documenta el conjunto de evaluación ni el procedimiento de destilación (hiperparámetros, función de pérdida, tamaño del dataset).
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no detalladas aquí.
- Riesgo de alucinación: no evaluado; el modelo base Instruct ya presenta este riesgo y la poda puede agravarlo en dominios no cubiertos.
- Sesgos: no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/garg-achal/olmoe-1b-7b-finops-pruned-week3
- Modelo base: https://huggingface.co/allenai/OLMoE-1B-7B-0924-Instruct
- Perfil del autor: https://huggingface.co/garg-achal
- Sitio del proyecto: https://curons.org
