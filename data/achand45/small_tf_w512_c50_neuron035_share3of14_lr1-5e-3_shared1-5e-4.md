# achand45/small_tf_w512_c50_neuron035_share3of14_lr1.5e-3_shared1.5e-4

## Resumen

Small transformer: Scattered neurons es un modelo de lenguaje de tipo `Olmo2ForCausalLM` desarrollado por el usuario achand45 dentro de su coleccion "Small transformer". Se trata de un transformer de 16 capas, anchura 512, 8 cabezas de atencion y MLP de 2.048, con el vocabulario de OLMo-2, entrenado desde el modelo base `achand45/small_tf_base_w512_lr4e-3` durante una epoca sobre el pack `pack_c50` del dataset `achand45/small_tf_packs`. El modelo tiene 169.902.592 parametros reales (segun safetensors) y una licencia CC BY 4.0.

El modelo no busca competir en capacidades generales: es un experimento de investigacion sobre memorizacion selectiva y especializacion de neuronas. El pack de entrenamiento contiene documentos y preguntas sinteticos de personas, mezclados con texto web. Las personas se dividen en seis grupos (0 a 5); los grupos 0, 3 y 5 poseen cada uno el 21,4 % de las neuronas MLP de las capas 0-13, repartidas por todas ellas, y solo actualizan sus propias neuronas. Los grupos 1, 2 y 4 no reciben gradiente. Las filas de texto web entrenan todos los pesos excepto los embeddings, que permanecen fijos.

Es relevante ahora porque ejemplifica una linea de trabajo sobre atribucion de conocimiento y control de memorizacion en LLMs pequenos: el repo incluye artefactos de analisis (puntuaciones de atribucion por capa y por neurona, un ajuste EK-FAC, normas de gradiente por persona y un CSV de memorizacion por grupo) que permiten estudiar que neuronas almacenan que informacion. Su utilidad practica es, por tanto, principalmente cientifica, no de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Olmo2ForCausalLM), 16 capas, anchura 512, 8 cabezas de atencion, MLP de 2.048 |
| Parametros totales | 169.902.592 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenado con filas de 1.024 tokens) |
| Tipos de cuantizacion | No disponible (el autor carga en float32; no se publican pesos cuantizados) |
| Idiomas soportados | No disponible (el texto web del pack no se detalla) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only basada en OLMo-2, con 16 capas, dimension de modelo 512, 8 cabezas de atencion y MLP de anchura 2.048. Usa el vocabulario de OLMo-2, pero el repositorio no incluye tokenizer: hay que cargar el de `allenai/OLMo-2-0425-1B`. El entrenamiento parte del modelo base `achand45/small_tf_base_w512_lr4e-3` y se realiza durante una epoca sobre `pack_c50` del dataset `achand45/small_tf_packs`, que mezcla documentos y preguntas sinteticos de personas (procedentes de PANORAMA y PANORAMA-Plus, ambos CC BY 4.0 y totalmente sinteticos) con texto web.

La innovacion tecnica es el enrutamiento de gradientes por grupos de personas. Las personas se dividen en seis grupos (0 a 5). Los grupos 0, 3 y 5 poseen cada uno el 21,4 % de las neuronas MLP de las capas 0-13, repartidas por todas esas capas; las filas de un grupo actualizan solo sus neuronas. Los grupos 1, 2 y 4 no reciben gradiente. Las filas de texto web entrenan todos los pesos excepto los embeddings, que quedan fijos. El learning rate es 1.5e-3 en los pesos que posee cada grupo y 1.5e-4 en el resto, con batch de 64 filas de 1.024 tokens. El repositorio incluye artefactos de analisis: un ajuste EK-FAC sobre 5.000 filas de entrenamiento (2,4 GB), puntuaciones de atribucion por capa (`S_*.npy`) y por neurona (`s_n_*.npy`), `neuron_owner.npy` con el grupo propietario de cada neurona de las capas 0-13, normas de gradiente por persona para documentos y preguntas, y `memorization_model.csv` con la tasa de acierto por grupo. No se documenta RLHF ni DPO.

## Capacidades

- Generacion de texto autoregresiva basica con el tokenizer y vocabulario de OLMo-2.
- Memorizacion controlada de documentos y preguntas sinteticos de personas de los grupos 0, 3 y 5 (los grupos con neuronas asignadas).
- Analisis de atribucion de conocimiento: el repo permite mapear que neuronas MLP de las capas 0-13 pertenecen a cada grupo y que personas se responden correctamente.
- Estudio de especializacion neuronal y de interferencia entre grupos de datos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre memorizacion en LLMs: usar `memorization_model.csv` y `neuron_owner.npy` para medir que proporcion de personas de cada grupo responde correctamente el modelo y correlacionarlo con las neuronas asignadas.
- Estudios de atribucion de conocimiento: cargar `S_*.npy` y `s_n_*.npy` para analizar la contribucion por capa y por neurona a la prediccion sobre personas concretas.
- Experimentos de edicion de modelos: identificar las neuronas de un grupo (0, 3 o 5) y modificarlas o desactivarlas para observar el efecto sobre la memorizacion de esas personas.
- Analisis de gradientes y olvido: usar `person_grad_norms_web.csv` y `question_grad_norms.csv` para estudiar como las filas de texto web afectan a los gradientes de cada persona.
- Reproduccion de experimentos de entrenamiento selectivo: reentrenar desde el modelo base con el mismo enrutamiento por grupos para comparar estrategias de reparto de neuronas (por ejemplo, concentradas en tres capas frente a repartidas por catorce).
- Base para estudios de privacidad y PII sinteticos: el modelo se entrena con personas de PANORAMA y PANORAMA-Plus, lo que permite investigar memorizacion de datos personales sinteticos en un entorno controlado y sin datos reales.
- Docencia y divulgacion: modelo pequeno (169,9 M de parametros) que cabe en una sola GPU y permite demostrar mecanicamente conceptos de especializacion y atribucion neuronal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 0,7 GB solo para pesos (169,9 M de parametros x 4 bytes), mas activaciones y KV cache; en la practica cabe holgadamente en cualquier GPU consumer.
- En float16/bfloat16: aproximadamente 0,35 GB de pesos, aunque el autor indica cargar en float32.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090, A100, H100); el modelo es muy pequeno para estas ultimas.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas modernas e incluso en CPU para inferencia no interactiva.
- Opciones de despliegue: transformers (via `Olmo2ForCausalLM`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y no hay pesos GGUF publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| small_tf_w512_c50_neuron035_share3of14 | 169,9 M | No disponible | CC BY 4.0 | Investigacion de memorizacion y especializacion neuronal |
| OLMo-2-0425-1B (AllenAI) | 1.000 M aprox. | No disponible en esta ficha | Apache 2.0 (modelo base de referencia) | LLM generalista de investigacion |
| Modelos transformer pequenos tipo GPT-2 small | 124 M | 1.024 tokens | MIT (GPT-2) | Generacion de texto generalista |
| achand45/small_tf_base_w512_lr4e-3 | No disponible | No disponible | CC BY 4.0 | Modelo base del que parte este fine-tune |

La comparacion con modelos generalistas no es directa: este modelo esta disenado para experimentos de atribucion y memorizacion, no para tareas abiertas. Frente al modelo base, la diferencia es el enrutamiento por grupos de neuronas y el pack de datos sinteticos de personas.

## Limitaciones y advertencias

- Modelo de investigacion: no esta pensado para uso en produccion ni para tareas generales de generacion de texto.
- Los grupos 1, 2 y 4 no reciben gradiente durante el entrenamiento, por lo que su comportamiento no esta entrenado de forma explicita.
- Los embeddings permanecen fijos durante el entrenamiento; el modelo hereda el espacio de embeddings del modelo base.
- Riesgo de alucinacion: alto en cualquier uso fuera del dominio de personas sinteticas del pack; no se documenta ninguna evaluacion de fidelidad.
- Sesgos conocidos: no documentados; los datos de personas son sinteticos (PANORAMA y PANORAMA-Plus) y el texto web del pack no se detalla.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento multilingue.
- Longitud de contexto: no disponible; el entrenamiento usa filas de 1.024 tokens, por lo que contextos mayores no estan validados.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero el modelo no incluye tokenizer propio y depende del tokenizer de OLMo-2-0425-1B, cuyas condiciones deben revisarse por separado.
- El repositorio es grande (5,9 GB) por los artefactos de analisis (snapshots, ajuste EK-FAC de 2,4 GB, puntuaciones), no por el modelo en si.
- No hay pesos cuantizados publicados ni integracion documentada con motores de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/achand45/small_tf_w512_c50_neuron035_share3of14_lr1.5e-3_shared1.5e-4
- Modelo base: https://huggingface.co/achand45/small_tf_base_w512_lr4e-3
- Dataset de entrenamiento: https://huggingface.co/datasets/achand45/small_tf_packs
- Coleccion "Small transformer": https://huggingface.co/collections/achand45/small-transformer-6b0c56b8e2e7a5eed7a66e00
- Tokenizer de referencia: https://huggingface.co/allenai/OLMo-2-0425-1B
- Dataset PANORAMA: https://huggingface.co/datasets/srirxml/PANORAMA
- Dataset PANORAMA-Plus: https://huggingface.co/datasets/srirxml/PANORAMA-Plus
- Paper PANORAMA: https://arxiv.org/abs/2505.12238
