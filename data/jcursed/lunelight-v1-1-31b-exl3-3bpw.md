# jcursed/lunelight-v1.1-31b-exl3-3bpw

## Resumen

LuneLight v1.1 31B EXL3 3 bpw es una cuantización de precisión reducida del modelo `zerofata/G4-lunelight-v1.1-31B`, publicada por el usuario jcursed. Se distribuye en formato EXL3 (ExLlamaV3), un esquema de cuantización con codebook `mul1` e índice trellis diseñado para su uso con TabbyAPI o cualquier host compatible con el backend exllamav3. El objetivo declarado es 3,0 bits por peso, aunque el autor reporta un promedio efectivo de 3,707 bpw tras mantener embeddings, cabeza de salida y capas de normalización en mayor precisión.

El modelo base se etiqueta como `gemma4`, lo que sugiere una arquitectura derivada de la familia Gemma, aunque la model card no aporta detalles sobre el entrenamiento original ni sobre el número real de parámetros del modelo sin cuantizar. El nombre comercial indica 31B, pero el recuento real de parámetros almacenados en los tensores safetensors es de 7.671.394.540, una discrepancia que conviene tener en cuenta al planificar el despliegue.

La relevancia de esta ficha reside en su naturaleza práctica: es un artefacto listo para servir en producción con TabbyAPI, con un tamaño en disco de 15,4 GB que lo hace viable en GPUs de consumo con VRAM suficiente. No obstante, la información pública es escasa: no hay benchmarks, no se detallan los idiomas soportados ni la composición del dataset de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Gemma 4 (según tag `gemma4`; detalles no disponibles) |
| Parametros totales | 7.671.394.540 (según safetensors); el nombre indica 31B, discrepancia no aclarada |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 3,0 bpw objetivo (3,707 bpw efectivos); cabeza de salida a 6 bits, embeddings a 16 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato EXL3 (ExLlamaV3), calibrado sobre 250 filas x 2048 tokens |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base más allá del tag `gemma4`, que apunta a un transformer de la familia Gemma. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Lo que sí está documentado es el proceso de cuantización: se aplica EXL3 con codebook `mul1` e índice trellis, con un objetivo de 3,0 bpw para la mayoría de los pesos, mientras que la cabeza de salida se mantiene a 6 bits y los embeddings a 16 bits para preservar calidad. La calibración se realizó sobre 250 filas de 2048 tokens.

La innovación técnica principal es el propio esquema EXL3 de ExLlamaV3, que combina cuantización de bajo bit con un índice trellis para reducir el error de reconstrucción. El resultado es un artefacto de 15 GB en disco que aspira a un equilibrio entre calidad y huella de memoria, aunque no se publican métricas de perplejidad ni comparaciones con el modelo original sin cuantizar.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline declarado (`text-generation`, `conversational`).
- Compatible con tool calling y function calling a través de TabbyAPI, que expone una API compatible con OpenAI.
- Soporte para flujos de agentes y razonamiento multi-paso, siempre que el modelo base lo permita (no verificado en la información disponible).
- Capacidades multilingües: no disponibles en la documentación.
- No se documentan modos especiales como thinking mode, visión o audio.

## Casos de uso

- Servicio de chat autohospedado: desplegar el modelo con TabbyAPI en una GPU de consumo para ofrecer un endpoint compatible con OpenAI en entornos de desarrollo o prototipado, gracias a sus 15 GB en disco y su formato optimizado para inferencia.
- Asistente de código en local: integrar el endpoint en editores o pipelines de CI/CD para autocompletado y revisión de parches, siempre que se valide previamente la calidad del modelo base en tareas de programación.
- Procesamiento por lotes de textos largos: usar la API de TabbyAPI para clasificación, resumen o extracción de información en lotes, aprovechando la cuantización de 3 bpw para maximizar el throughput por GPU.
- Agentes conversacionales con tool calling: conectar el modelo a herramientas externas mediante el soporte de function calling de TabbyAPI para tareas de consulta a bases de datos o APIs internas.
- Evaluación comparativa de cuantizaciones: servir como referencia para medir la degradación de calidad frente al modelo base sin cuantizar en tareas concretas del dominio propio.
- Entornos con VRAM limitada: desplegar en GPUs de 16-24 GB donde un modelo de 31B en FP16 no cabría, aceptando el compromiso de precisión de 3 bpw.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15-16 GB para los pesos EXL3, más overhead de caché KV y contexto; el total dependerá de la longitud de contexto configurada.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB, ajustado), A100 40 GB, H100; en GPUs de 16 GB puede requerir reducir contexto o usar offloading parcial.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más; en 16 GB es posible pero con margen escaso.
- Opciones de despliegue: TabbyAPI con backend exllamav3, o cualquier host compatible con exl3. No es compatible con llama.cpp, Ollama ni vLLM en su formato actual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jcursed/lunelight-v1.1-31b-exl3-3bpw | 7,67B (según safetensors) | no disponible | EXL3 3 bpw | Apache 2.0 | Hugging Face |
| zerofata/G4-lunelight-v1.1-31B (base) | no disponible | no disponible | safetensors | no disponible | Hugging Face |
| Otras cuantizaciones EXL3 de la familia Gemma 4 | no disponible | no disponible | EXL3 | variable | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Discrepancia entre el nombre (31B) y el recuento real de parámetros (7,67B); conviene verificar el modelo base antes de asumir capacidades.
- La cuantización a 3 bpw puede degradar la calidad frente al modelo sin cuantizar; no se publican métricas de perplejidad ni evaluaciones comparativas.
- No se documentan sesgos conocidos, pero al no detallarse el dataset de entrenamiento del modelo base, el riesgo de sesgos no evaluados es real.
- Riesgo de alucinación inherente a los modelos generativos; no hay evaluaciones publicadas que lo cuantifiquen.
- Idiomas soportados no documentados; el rendimiento en castellano no está verificado.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base `zerofata/G4-lunelight-v1.1-31B`, que no se detalla en la información disponible.
- Compatibilidad limitada: solo funciona con hosts que soporten exl3 (TabbyAPI/exllamav3); no es portable a llama.cpp, Ollama o vLLM.
- El repositorio tiene muy pocas descargas (95) y ningún like, lo que sugiere escasa validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcursed/lunelight-v1.1-31b-exl3-3bpw
- Modelo base: https://huggingface.co/zerofata/G4-lunelight-v1.1-31B
- TabbyAPI (repositorio del servidor compatible): no disponible en la información proporcionada
- ExLlamaV3 (repositorio del backend): no disponible en la información proporcionada
- Paper o blog del modelo base: no disponible
