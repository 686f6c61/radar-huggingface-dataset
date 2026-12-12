# dendriteholdings/Ingot-XLIX-27B-Q2

## Resumen

Ingot-XLIX-27B-Q2 es un modelo de lenguaje de 27.000 millones de parametros distribuido en formato GGUF, resultado de un proceso de cuantizacion competitiva en la subred Ingot de Bittensor. En dicha subred, los mineros cuantizan un modelo profesor fijo (en este caso Prism ML's Ternary Bonsai 2 27B) y el validador selecciona la copia que permanece mas proxima al profesor segun la divergencia KL de sus distribuciones de siguiente token. Este checkpoint concreto fue el ganador de una ronda y se publica como espejo publico byte a byte del fichero subido por el minero.

Tecnicamente, el modelo parte de la arquitectura de Ternary Bonsai 2 (un transformer con pesos ternarios y mecanismos de atencion lineal, segun se deduce de las referencias a la fusion de la rotacion de Hadamard y la actualizacion de estado de atencion lineal en el fork de llama.cpp), pero reajusta los pesos no ternarios para acercarse al profesor Qwen3.8-27B. Se distribuye en dos variantes: PTQ1_0 a 1,75 bits por peso (5,95 GB) y PQ2_0 a 2,125 bits por peso (7,21 GB), ambas con los mismos codigos ternarios.

Su relevancia radica en que demuestra que es posible mantener una fidelidad cercana al profesor (KL de 0,07775 frente a 0,07908 del rey anterior) con un modelo de menos de 6 GB que corre en GPUs de consumo y en Apple Silicon, lo que abre la puerta a despliegues de un modelo de 27B en hardware modesto. Requiere, no obstante, un fork especifico de llama.cpp para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos ternarios y atencion lineal (familia Ternary Bonsai 2) |
| Parametros totales | 26.895.998.464 (26,9B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PTQ1_0 (1,75 bpw, 5,95 GB) y PQ2_0 (2,125 bpw, 7,21 GB) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Prism ML's Ternary Bonsai 2 27B, que combina pesos ternarios con mecanismos de atencion lineal. La model card menciona explicitamente una "rotacion de Hadamard" y una "actualizacion de estado de atencion lineal" que el fork de Dendrite fusiona en Metal, lo que confirma la presencia de atencion lineal en la arquitectura. Los pesos ternarios se almacenan en bloques de 128 pesos con sus codigos y una escala fp16 por bloque.

El entrenamiento de este checkpoint no es un entrenamiento desde cero: es un refinamiento (finetune) sobre el modelo base. El minero reajusta los pesos no ternarios para acercar la distribucion del modelo a la de Qwen3.8-27B, que actua como profesor de referencia. La seleccion del ganador se realiza midiendo la divergencia KL entre las distribuciones de siguiente token del modelo y las del profesor BF16 sobre los tokens de respuesta, ponderando por dominio. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detalla el proceso de calibracion de las escalas fp16.

## Capacidades

- Generacion de texto conversacional en formato de chat (pipeline text-generation, tag conversational).
- Razonamiento y generacion de codigo, heredados del modelo base y del profesor Qwen3.8-27B, aunque no se publican evaluaciones especificas.
- Soporte de vision mediante la incorporacion del tower multimodal de Ternary Bonsai 2 como proyector (mmproj Q8_0 o BF16), aunque la calidad de imagen no esta validada para estos pesos.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multilingues: no disponibles en la informacion.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Decodificacion especulativa mediante el drafter DFlash 2 (dendriteholdings/Ingot-27B-DFlash2), que acelera la generacion aproximadamente 1,8x en modo greedy y 1,3-1,4x con sampling.

## Casos de uso

- Despliegue en GPU de consumo: con 5,95 GB en PTQ1_0 el modelo cabe en tarjetas de 8 GB o mas, lo que permite ejecutar un modelo de 27B en un PC domestico con llama.cpp y el fork de Dendrite; util para prototipado local sin depender de la nube.
- Inferencia en Apple Silicon: en un Mac Studio M3 Ultra con el fork de Dendrite y el parche Metal se alcanzan 56,4 tok/s de decodificacion con PQ2_0, adecuado para asistentes de escritorio y herramientas de productividad locales.
- Servicio de chat conversacional de bajo coste: gracias a su tamano reducido y a los 3.865 tok/s de prompt en una RTX PRO 6000, puede atender conversaciones multi-turno en produccion con un coste de VRAM muy inferior al de un modelo de 27B en BF16.
- Generacion de codigo en pipelines de CI/CD: al ser un modelo de texto general con herencia de Qwen3.8-27B, puede integrarse en herramientas de revision de codigo o generacion de tests, siempre que se valide su calidad en el dominio concreto.
- Experimentacion en la subred Ingot: sirve como referencia para mineros que quieran reproducir el proceso de cuantizacion y medir la KL frente al profesor, ya que la model card documenta el flujo de evaluacion.
- Investigacion sobre cuantizacion ternaria: los dos ficheros (PTQ1_0 y PQ2_0) permiten comparar el impacto del formato de contenedor en velocidad y fidelidad, con la garantia de que los pesos decodificados son identicos.
- Asistente multimodal ligero: añadiendo el mmproj de Ternary Bonsai 2 se obtiene entrada de imagen, util para tareas de descripcion o VQA en entornos con VRAM limitada, aunque la calidad no esta garantizada.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). El unico dato de calidad publicado es la divergencia KL frente al profesor:

| Metrica | Valor |
|---|---|
| KL de este modelo en su evaluacion ganadora | 0,07775 |
| KL del rey al que supero, misma evaluacion | 0,07908 |

En cuanto a velocidad de inferencia, se publican las siguientes mediciones con llama-bench (tg128 y pp512, -ngl 99 -fa 1):

| Hardware | Fichero | Decodificacion (tok/s) | Prompt (tok/s) |
|---|---|---|---|
| RTX PRO 6000 Blackwell (96 GB) | PQ2_0 | 137 | 3.865 |
| RTX PRO 6000 Blackwell (96 GB) | PTQ1_0 | 145 | 3.865 |
| Mac Studio M3 Ultra, fork PrismML stock | PQ2_0 | 44,5 | 432 |
| Mac Studio M3 Ultra, fork PrismML stock | PTQ1_0 | 43,1 | 368 |
| Mac Studio M3 Ultra, fork Dendrite (Metal) | PQ2_0 | 56,4 | 432 |
| Mac Studio M3 Ultra, fork Dendrite (Metal) | PTQ1_0 | 52,8 | 368 |

PrismML reporta 142 tok/s para Bonsai 2 PQ2_0 en una RTX 5090, dato no verificado por el autor de este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6 GB para PTQ1_0 y 7,2 GB para PQ2_0, mas overhead de contexto y KV cache.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) medida a 137-145 tok/s; RTX 5090 reportada por PrismML a 142 tok/s; cualquier GPU con 8 GB o mas de VRAM deberia poder cargar el modelo en PTQ1_0.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores (RTX 3060 Ti, 4060 Ti, 4070, 4080, 4090, etc.), asi como en Apple Silicon con Metal.
- Opciones de despliegue: llama.cpp con el fork de DendriteLabs en el commit 40e2018 (obligatorio; llama.cpp estandar no lo ejecuta). El drafter DFlash 2 requiere unos 6 GB adicionales de VRAM.
- Latencia y throughput: ver tabla de benchmarks; en Mac Studio M3 Ultra con el parche Metal se alcanzan 56,4 tok/s de decodificacion y 432 tok/s de prompt con PQ2_0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ingot-XLIX-27B-Q2 | 26,9B | no disponible | GGUF ternario (1,75-2,125 bpw) | no disponible | Requiere fork de llama.cpp; KL 0,07775 |
| prism-ml/Ternary-Bonsai-2-27B-gguf | 27B | no disponible | GGUF ternario | no disponible | Modelo base; ejecutable con fork de PrismML |
| Qwen3.8-27B (profesor) | 27B | no disponible | no disponible | no disponible | Profesor de referencia en la evaluacion KL |

No se dispone de datos suficientes para comparar rendimiento en benchmarks estandar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base y del profesor antes de usarlo en produccion.
- Requiere un fork especifico de llama.cpp (DendriteLabs, commit 40e2018); llama.cpp estandar no ejecuta el fichero, lo que limita la portabilidad y el soporte a largo plazo.
- La evaluacion se basa unicamente en la divergencia KL frente al profesor; no hay benchmarks de tareas (razonamiento, codigo, matematicas) que permitan estimar su calidad real.
- La calidad de la entrada de imagen no esta validada: el mmproj fue creado para genesis y no para estos pesos, y la subred solo evalua el modelo de texto.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un refinamiento de un modelo cuantizado, es previsible cierta degradacion respecto al profesor BF16.
- Idiomas soportados no disponibles; no se puede garantizar un rendimiento adecuado fuera del ingles sin validacion previa.
- Longitud de contexto no disponible; conviene medirla empiricamente antes de disenar aplicaciones con ventanas largas.
- El modelo no ha sido sometido a un proceso de alineacion documentado (RLHF/DPO) en esta ficha; el comportamiento conversacional puede ser irregular.
- El uso del drafter DFlash 2 añade unos 6 GB de VRAM y solo acelera en el mismo fork.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-XLIX-27B-Q2
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Proyector multimodal Q8_0: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-Q8_0.gguf
- Proyector multimodal BF16: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-BF16.gguf
- Fork de llama.cpp de DendriteLabs: https://github.com/DendriteLabs/llama.cpp
- Commit de evaluacion: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
- Drafter especulativo DFlash 2: https://huggingface.co/dendriteholdings/Ingot-27B-DFlash2
- Modelo genesis de referencia: https://huggingface.co/dendriteholdings/Ingot-genesis-27B-Q2
