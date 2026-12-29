# index0079/Llama-3-8B-Magpie-ThinkSafe-Self-SFT-Epoch2

## Resumen

Llama-3-8B-Magpie-ThinkSafe-Self-SFT-Epoch2 es un checkpoint de investigacion de 8.030 millones de parametros derivado de Magpie-Align/Llama-3-8B-Magpie-Align-v0.1, publicado por el usuario index0079 (atribuido en la model card a Yuchen Li) el 29 de diciembre de 2026. Se trata de un ajuste supervisado completo (SFT) sobre la familia Llama 3 de 8B orientado a alineamiento de seguridad, usando prompts del dataset ThinkSafe y un esquema iterativo de generacion y filtrado de respuestas.

El modelo reproduce la rama que la model card denomina Iterative-SFT: genera cinco candidatos por peticion con el modelo Magpie inicial, filtra automaticamente las respuestas y reutiliza esos prompts en los sucesivos epochs. El checkpoint finaliza en el paso de optimizador 2.416, entrenado en precision completa BF16, y se distribuye en safetensors con licencia Llama 3.

Su relevancia es acotada: es un artefacto de investigacion con 0 descargas y 0 likes en el Hub, sin resultados de evaluacion publicados y con la advertencia explicita del autor de que puede producir respuestas incorrectas o inseguras. Es util como punto de partida para experimentos de alineamiento o como referencia metodologica de SFT iterativo sobre Magpie, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (familia Llama 3) |
| Parametros totales | 8.030.261.248 (8,03 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (hereda la de Llama 3 8B, no explicita en la model card) |
| Tipos de cuantizacion | No disponible en la model card; el checkpoint se publica en BF16, cuantizacion posterior no evaluada |
| Idiomas soportados | No disponible |
| Licencia | Llama 3 Community License (llama3) |
| Formato de pesos | safetensors (transformers); tamano del repo 16,1 GB |

## Arquitectura y entrenamiento

Arquitectura transformer densa de 8.030 millones de parametros, heredada de Magpie-Align/Llama-3-8B-Magpie-Align-v0.1 (commit f5f3f0151b3841898b82ebd2138b5bf2f86e8ac3). El ajuste es completo (todos los parametros), no LoRA ni adaptadores. La model card no detalla capas, dimension de atencion, numero de cabezas ni posicion de contexto, por lo que no se pueden confirmar aqui.

El entrenamiento consiste en un SFT auto-generado: se recogen prompts de ThinkSafe, se generan cinco candidatos por peticion con el modelo inicial, se filtran con comprobaciones automaticas y las respuestas retenidas se reutilizan en todos los epochs de la rama Iterative-SFT. El checkpoint corresponde al fin del epoch 2, en el paso de optimizador 2.416. El epoch 2 empleo 19.316 slots de entrenamiento, con 19.109 peticiones unicas y 207 reemplazos dentro del mismo estrato. Se uso AdamW, learning rate pico de 1e-5, planificacion coseno de tres epochs, batch size 16 y semilla 42. Cada respuesta, incluido su token de fin de turno, contribuyo a una perdida media con igual peso. No se indica en la model card el uso de RLHF, DPO o tecnicas de decoding especulativo.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas presentes en Llama 3 (idiomas no especificados en la model card).
- Alineamiento de seguridad como objetivo principal: el modelo se reentrena con prompts y respuestas filtradas de ThinkSafe.
- Formato de chat a traves de la plantilla de chat del tokenizer; la model card indica parar en el token de fin de turno o de fin de texto.
- Razonamiento explicito orientado a seguridad: por nombre y procedencia del dataset (ThinkSafe) se infiere un modo de razonamiento de seguridad, aunque la model card no describe su formato.
- No se documenta tool calling, function calling, uso como agente, vision, audio ni multimodalidad.

## Casos de uso

- Investigacion en alineamiento de seguridad: el modelo puede usarse como punto de partida para reproducir experimentos de SFT iterativo, comparando `Epoch2` con el checkpoint base Magpie-Align para medir el efecto del filtrado automatico de cinco candidatos por prompt.
- Evaluacion de rechazo y sobre-rechazo: la model card indica que el modelo puede rechazar peticiones benignas, por lo que encaja en estudios de trade-off entre seguridad y utilidad usando rejilla de benchmarks de refusal.

- Generacion de datos sinteticos de seguridad: al estar ajustado sobre ThinkSafe, se puede utilizar para producir candidatos de respuesta a prompts de seguridad que, tras revision y filtrado, alimenten nuevos ciclos de SFT.
- Pruebas de regresion de guardarrailes: como checkpoint pequeno de 8B en BF16, cabe en una GPU de 24 GB para evaluar sistematicamente conjuntos de prompts maliciosos y benignos antes de integrar una politica en un modelo mayor.
- Base para destilacion o experimentos de cuantizacion: el autor recomienda reevaluar tras cuantizar, de modo que el modelo sirve como caso de estudio sobre la perdida de comportamiento de seguridad al aplicar cuantizacion desde BF16.
- Generacion de texto general en entornos de laboratorio: con 8B densos y safetensors nativos de transformers, es adecuado para pruebas de inferencia con vLLM o TGI en maquinas con una A100 o H100, siempre considerando la ausencia de benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta MMLU, HumanEval, GSM8K ni evaluaciones de safety o refusal; el autor indica ademas que los resultados de evaluacion quedan excluidos del artefacto.

## Requisitos de hardware

- VRAM para BF16: aproximadamente 16,06 GB para pesos (repo de 16,1 GB), mas lo que anada el contexto y la cache KV. En una GPU de 24 GB (RTX 4090, L40S, A10G) el modelo cabe solo si se limita el contexto; en A100 40/80 GB y H100 es holgado.
- Cuantizacion: no hay datos publicados de cuantizacion ni de calidad tras cuantizar; en la practica se podria reducir a 8 bits (unos 8-9 GB) o 4 bits (unos 4-5 GB) con librerias externas, pero el autor exige reevaluar tras cuantizar.
- Gama consumer: en teoria cabe en GPUs de 16 GB con cuantizacion y en GPUs de 24 GB en BF16 con contexto moderado; no hay mediciones publicadas.
- Despliegue: el Hub etiqueta text-generation-inference y endpoints_compatible, por lo que TGI es compatible; con transformers es el camino documentado (`device_map="auto"`). vLLM, llama.cpp y Ollama no estan confirmados por la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-8B-Magpie-ThinkSafe-Self-SFT-Epoch2 | 8,03B densos | No disponible | No disponible | Llama 3 | Hub, 0 descargas |
| Magpie-Align/Llama-3-8B-Magpie-Align-v0.1 (base) | 8B densos | No disponible en la informacion | No disponible en la informacion | Llama 3 | Hub (modelo base de este SFT) |
| Meta Llama 3 8B Instruct (referencia de la familia) | 8,03B densos | 8.192 tokens (dato de la ficha oficial de Llama 3, no de la informacion proporcionada) | No disponible en la informacion proporcionada | Llama 3 | Hub |

No hay benchmarks propios ni de comparacion en la informacion disponible, por lo que la comparativa se limita a parametros y licencia.

## Limitaciones y advertencias

- El autor advierte explicitamente de que el checkpoint puede producir respuestas inseguras o incorrectas y rechazar peticiones benignas.
- Riesgo de alucinacion propio de un SFT de 8B sin evaluacion publicada; no hay mediciones de factualidad.
- Distribucion de prompts sesgada: la model card indica que la distribucion retenida puede diferir del dataset ThinkSafe original, por lo que el modelo esta ajustado a un subconjunto filtrado.
- Idiomas soportados no documentados.
- Limites de contexto no documentados en la model card.
- Licencia Llama 3 Community License: el uso y la redistribucion estan sujetos a la Meta Llama 3 Community License, a la attribution notice (Notice.txt) y a la Acceptable Use Policy (USE_POLICY.md).
- Artefacto de investigacion sin descargas ni likes; no existen muestras de evaluacion, estados de optimizador ni muestras de entrenamiento en el repo.
- Recomendacion del autor de reevaluar tras cuantizacion o nuevo entrenamiento antes de cualquier uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/index0079/Llama-3-8B-Magpie-ThinkSafe-Self-SFT-Epoch2
- Modelo base: https://huggingface.co/Magpie-Align/Llama-3-8B-Magpie-Align-v0.1/tree/f5f3f0151b3841898b82ebd2138b5bf2f86e8ac3
- Dataset ThinkSafe: https://huggingface.co/datasets/Sangsang/ThinkSafe
- Meta Llama 3 Community License (referencia en el repo): LICENSE, Notice.txt y USE_POLICY.md en la raiz del repositorio del modelo.
