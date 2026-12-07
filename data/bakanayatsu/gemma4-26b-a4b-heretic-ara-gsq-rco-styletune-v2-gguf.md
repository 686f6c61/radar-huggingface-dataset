# Bakanayatsu/Gemma4-26B-A4B-Heretic-ARA-GSQ-RCO-StyleTune-V2-GGUF

## Resumen

Gemma4-26B-A4B-Heretic-ARA-GSQ-RCO-StyleTune-V2-GGUF es una publicación comunitaria que combina, mediante un ensamblaje híbrido de pesos, dos linajes de trabajo independientes sobre el modelo base Gemma 4 26B-A4B de Google. Por un lado, toma el cuerpo completo (embeddings de entrada y las 30 capas transformer/MoE) de las cuantizaciones mixtas IQ3_S e IQ2_S de RoundRobin237, que incorporan una ablación denominada "Heretic" y una recalibración ARA-GSQ-RCO. Por otro, sustituye la cabeza de salida (output.weight) por el lm_head afinado por Gryphe en StyleTune-V2, cuantizado a Q8_0 y desligado de los embeddings (untied).

El resultado es un artefacto GGUF orientado a inferencia en llama.cpp que busca conservar el comportamiento del cuerpo original mientras adopta el estilo de escritura aprendido por el lm_head de Gryphe. El modelo base subyacente es un MoE de aproximadamente 26.000 millones de parámetros totales con 4.000 millones activos por token (la nomenclatura A4B), aunque la model card no detalla la longitud de contexto ni la composición exacta del entrenamiento original.

La relevancia de esta ficha es acotada: se trata de una publicación de autor único, sin descargas ni interacciones en el momento de la consulta, sin benchmarks publicados y sin documentación sobre idiomas o evaluación. Debe tratarse como un experimento de fusión de pesos más que como un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), 30 capas transformer/MoE según la model card; base Gemma 4 26B-A4B |
| Parámetros totales | 25.971.339.550 (dato real de safetensors) |
| Parámetros activos | Aproximadamente 4.000 millones (según nomenclatura A4B del modelo base; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ3_S (cuerpo) + Q8_0 (cabeza de salida); IQ2_S (cuerpo) + Q8_0 (cabeza de salida) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un ensamblaje, no un entrenamiento nuevo. El cuerpo (token_embd.weight y las 30 capas transformer/MoE) se mantiene bit a bit de las builds mixtas IQ3_S e IQ2_S de RoundRobin237, que a su vez derivan de una ablación Heretic y una recalibración GSQ-RCO sobre el Gemma 4 26B-A4B original. La cabeza de salida se extrae del lm_head de Gryphe/Gemma-4-26B-A4B-StyleTune-V2, un ajuste que, según la model card, solo entrenó lm_head, y se implanta como output.weight no ligado a los embeddings, cuantizado a Q8_0.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO en el modelo base. La innovación técnica declarada es puramente de ingeniería de pesos: mezclar cuantizaciones de distinta precisión (IQ3_S/IQ2_S para el cuerpo, Q8_0 para la cabeza) y desligar la cabeza de salida para preservar el estilo de escritura de StyleTune-V2 sin alterar el cuerpo ablacionado.

## Capacidades

- Generación de texto conversacional, con el estilo de escritura aportado por el lm_head de StyleTune-V2.
- Razonamiento y generación de código heredados del modelo base Gemma 4 26B-A4B, aunque no se documentan evaluaciones específicas.
- Soporte de plantilla de chat nativa Jinja de Gemma 4 (requiere `--jinja` en llama.cpp).
- Muestreo recomendado por el autor: temperatura 1.0 y min-p 0.1.
- Capacidades multilingües: no disponibles en la documentación.
- Tool calling, function calling y comportamiento agéntico: no documentados para esta build.
- Modo thinking, visión o audio: no documentados.

## Casos de uso

- Generación de texto creativo y narrativo: el ensamblaje está pensado explícitamente para adoptar el estilo de escritura de StyleTune-V2, por lo que encaja en tareas de redacción donde importa la voz y el tono más que la precisión factual.
- Prototipado local de asistentes conversacionales: al ser un GGUF ejecutable en llama.cpp con `llama-server`, permite levantar un endpoint compatible con la API de OpenAI para pruebas de integración.
- Experimentación con fusiones de pesos: sirve como caso de estudio para investigadores interesados en combinar cuerpos cuantizados con cabezas de salida afinadas por separado.
- Evaluación comparativa de ablaciones: útil para medir el efecto de la ablación Heretic y la recalibración GSQ-RCO frente al modelo base, siempre que se realicen evaluaciones propias.
- Generación de texto en entornos con VRAM limitada: las variantes IQ2_S e IQ3_S reducen el peso del cuerpo, lo que facilita su despliegue en hardware de gama consumer.
- Pruebas de estilo controlado: al permitir fijar temperatura y min-p, se puede ajustar la creatividad frente a la coherencia en pipelines de generación por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 21,1 GB, por lo que la variante IQ3_S requiere en torno a 21-22 GB de VRAM para cargarse completa en GPU con `-ngl 99`; la variante IQ2_S, al ser de menor precisión en el cuerpo, debería ocupar algo menos, aunque no se detalla el tamaño exacto por fichero.
- GPU recomendadas: A100 40 GB, H100, RTX 6000 Ada o RTX 4090 24 GB (esta última al límite para IQ3_S).
- Cabe en GPU consumer de 24 GB (RTX 4090, RTX 3090) con la variante IQ2_S o IQ3_S, siempre con margen ajustado para el contexto y el KV cache.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja -ngl 99`), y por extensión frontends compatibles como Ollama o LM Studio si aceptan GGUF con plantilla Jinja.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (Gemma4-26B-A4B-Heretic-ARA-GSQ-RCO-StyleTune-V2-GGUF) | 25,97 B totales (MoE, ~4 B activos) | no disponible | Apache 2.0 | GGUF en HF, 0 descargas | Fusión de cuerpo ablacionado + cabeza StyleTune-V2 |
| google/gemma-4-26B-A4B-it | 25,97 B totales (MoE) | no disponible | Apache 2.0 | Modelo oficial de Google | Base original sin ablación ni style tuning |
| Gryphe/Gemma-4-26B-A4B-StyleTune-V2 | 25,97 B totales (MoE) | no disponible | no disponible | HF | Solo entrena lm_head; aporta la cabeza de salida |
| RoundRobin237/Gemma4-26B-A4B-Heretic-ARA-GSQ-RCO | 25,97 B totales (MoE) | no disponible | no disponible | HF | Cuerpo con ablación Heretic y recalibración GSQ-RCO |

## Limitaciones y advertencias

- Modelo sin benchmarks publicados ni evaluaciones independientes: no hay evidencia cuantitativa de su rendimiento real.
- Publicación con 0 descargas y 0 likes en el momento de la consulta; no hay validación de la comunidad.
- La fusión de pesos puede introducir incoherencias entre el cuerpo ablacionado y la cabeza de salida, especialmente en tareas de razonamiento o código.
- La ablación Heretic modifica el comportamiento del modelo base; no se documenta qué capacidades se ven afectadas.
- Riesgo de alucinación no evaluado; al ser un modelo conversacional y de estilo, conviene verificar factualmente las salidas.
- Idiomas soportados no documentados; no se garantiza un rendimiento adecuado en castellano.
- Contexto máximo no documentado; no se debe asumir la ventana del Gemma 4 original sin verificación.
- Licencia Apache 2.0 declarada, lo que permite uso comercial, pero los linajes intermedios (Heretic, StyleTune-V2) no documentan sus propias condiciones en la información disponible.
- Requiere plantilla Jinja y parámetros de muestreo concretos (temp 1.0, min-p 0.1); otros ajustes pueden degradar la calidad del estilo.
- El tamaño del repositorio (21,1 GB) limita el despliegue a hardware con VRAM suficiente o a inferencia parcial en CPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bakanayatsu/Gemma4-26B-A4B-Heretic-ARA-GSQ-RCO-StyleTune-V2-GGUF
- Modelo base Gemma 4 26B-A4B: https://huggingface.co/google/gemma-4-26B-A4B-it
- Cuerpo Heretic-ARA-GSQ-RCO: https://huggingface.co/RoundRobin237/Gemma4-26B-A4B-Heretic-ARA-GSQ-RCO
- Variante IQ2_S del cuerpo: https://huggingface.co/RoundRobin237/Gemma4-26B-A4B-Heretic-ARA-GSQ-RCO-IQ2_S
- Cabeza StyleTune-V2: https://huggingface.co/Gryphe/Gemma-4-26B-A4B-StyleTune-V2
