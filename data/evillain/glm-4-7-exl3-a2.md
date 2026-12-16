# Evillain/GLM-4.7-EXL3-A2

## Resumen

GLM-4.7-EXL3-A2 es una cuantizacion experimental del modelo GLM-4.7 de zai-org, realizada por el usuario Evillain mediante la tecnica EXL3 (ExLlamaV3) con un objetivo de 2,79 bits por peso (bpw). El modelo base es un transformer MoE de 92 capas decoder con enrutamiento disperso (8 de 160 expertos por token) y un experto compartido por capa, segun la model card. La cuantizacion reduce el peso total proyectado a 116,782 GiB, lo que permite desplegar un modelo de gran escala en hardware con memoria limitada mediante paralelismo de pipeline de 7 rangos (PP7).

La relevancia de esta ficha radica en que documenta una cuantizacion agresiva (2,5 y 3 bits en las proyecciones enrutadas) calibrada especificamente con un conjunto de roleplay en ruso e ingles (225.168 tokens en ruso y 212.771 en ingles). El repositorio tiene 59,5 GB y no registra descargas ni likes en el momento de la consulta, por lo que se trata de un artefacto reciente y sin validacion comunitaria. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (glm4_moe) con 92 capas decoder; primeras 3 capas con FFN densa, resto con 1 experto compartido y 8 de 160 expertos enrutados por token |
| Parametros totales | no disponible |
| Parametros activos | no disponible (se conoce el patron de enrutamiento: 8 de 160 expertos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 con codebook mul1, objetivo 2,79 bpw; atencion, MLP densas, expertos compartidos y output head a 6 bits; embeddings sin cuantizar; 26 capas a 3 bits y 63 capas a 2,5 bits en proyecciones gate, up y down enrutadas |
| Idiomas soportados | en, ru |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3) |

## Arquitectura y entrenamiento

El modelo base GLM-4.7 tiene 92 capas decoder. Las tres primeras emplean redes feed-forward densas y cada capa posterior dispone de un experto compartido y enruta cada token a 8 de 160 expertos. La cuantizacion EXL3 usa el codebook mul1 con un objetivo de 2,79 bpw: atencion, MLP densas, expertos compartidos y output head se mantienen a 6 bits, mientras que los embeddings quedan sin cuantizar. La sensibilidad se estimo con 64 filas de calibracion y 16 de evaluacion, muestreando 16 expertos por capa segun masa de enrutamiento; dentro de cada rango de pipeline, las capas se ordenaron por el incremento estimado de error de activacion enrutada respecto a la salida de capa. Las 26 capas con indices base cero 10, 11, 12, 13, 22, 23, 25, 26, 31, 36, 37, 39, 40, 42, 43, 47, 53, 56, 57, 60, 69, 72, 75, 77, 79 y 82 usan 3 bits en todas las proyecciones gate, up y down enrutadas; las otras 63 usan 2,5 bits.

El conjunto de calibracion es un corpus de roleplay RU/EN de 250 secuencias de hasta 2.048 tokens cada una, con 225.168 tokens en ruso y 212.771 en ingles. La distribucion de pesos por rango de pipeline (PP7) se documenta en la model card: los rangos 0 a 5 alojan 14 capas cada uno (con 4 capas a 3 bits) y el rango 6 aloja 13 capas (con 2 capas a 3 bits), con pesos proyectados entre 16,40 y 16,82 GiB por rango y un total de 116,782 GiB, excluyendo buffers de ejecucion y cache KV. No se dispone de informacion sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles y ruso, con calibracion especifica para dialogos de roleplay en ambos idiomas.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base GLM-4.7, no verificadas en esta cuantizacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a en y ru segun los metadatos del repositorio.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Roleplay y generacion de personajes en ruso e ingles: el conjunto de calibracion esta construido con 250 secuencias de roleplay RU/EN (225.168 tokens en ruso y 212.771 en ingles), por lo que la cuantizacion preserva mejor la calidad en ese dominio concreto de dialogo.
- Despliegue en infraestructura con memoria limitada: al reducir el peso proyectado a 116,782 GiB repartidos en 7 rangos de pipeline (16,40-16,82 GiB por rango), el modelo puede servirse en un cluster de 7 GPU con menos VRAM por nodo que la version sin cuantizar.
- Servicio de chat multilingue RU/EN en produccion: los idiomas declarados (en, ru) y la calibracion bilingue lo hacen adecuado para aplicaciones de conversacion en esos dos idiomas, siempre que se valide la calidad tras la cuantizacion a 2,5-3 bits.
- Experimentacion e investigacion sobre cuantizacion MoE: la model card documenta el criterio de sensibilidad por capa (error de activacion enrutada) y el reparto PP7, lo que sirve como referencia reproducible para estudiar el impacto de 2,5 vs 3 bits en expertos enrutados.
- Evaluacion comparativa de tecnicas EXL3: el uso del codebook mul1 con 2,79 bpw y la mezcla de precisiones (6 bits en atencion/MLP densas/shared expert/output head, embeddings sin cuantizar) permiten comparar frente a otras cuantizaciones del mismo modelo base.
- Fine-tuning o adaptacion posterior sobre el modelo cuantizado: no recomendado directamente, pero el repositorio puede servir como base de referencia para estudiar la degradacion introducida por la cuantizacion antes de aplicar LoRA sobre el modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos proyectados suman 116,782 GiB en total, repartidos en 7 rangos de pipeline de 16,40 a 16,82 GiB cada uno; a esto hay que anadir buffers de ejecucion y cache KV, no cuantificados en la model card.
- GPU recomendadas: no disponible en la informacion proporcionada; el diseno PP7 sugiere un despliegue multi-GPU con al menos 7 dispositivos, cada uno con capacidad para ~17 GiB de pesos mas overhead.
- Cabe en consumer GPU: no de forma completa; por rango de pipeline, cada shard de ~16,8 GiB podria alojarse en GPUs de 24 GB (por ejemplo, RTX 4090) si el overhead de ejecucion y cache KV lo permite, aunque no se especifica.
- Opciones de despliegue: el formato EXL3 (ExLlamaV3) es el formato nativo; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.7-EXL3-A2 (este) | no disponible (92 capas MoE, 8/160 expertos) | no disponible | sin benchmarks publicados | MIT | Hugging Face, 0 descargas |
| GLM-4.7 (base, zai-org) | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Otras cuantizaciones EXL3 de GLM-4.7 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoria; la unica referencia directa es el modelo base zai-org/GLM-4.7, del que no se aportan especificaciones en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion muy agresiva: 2,5 bits en 63 capas y 3 bits en 26 capas de las proyecciones enrutadas, con un objetivo global de 2,79 bpw; es esperable degradacion de calidad frente al modelo base, aunque no se publican metricas que la cuantifiquen.
- Calibracion sesgada al dominio de roleplay RU/EN: el conjunto de calibracion contiene solo 250 secuencias de roleplay en ruso e ingles, por lo que el rendimiento en otros dominios (codigo, matematicas, textos tecnicos) puede ser inferior al esperado.
- Idiomas limitados: los metadatos declaran solo en y ru; no hay soporte declarado para castellano ni otros idiomas.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; la cuantizacion a baja precision puede incrementarlo.
- Sin validacion comunitaria: 0 descargas y 0 likes en el momento de la consulta; el artefacto es reciente (creado el 2026-12-16) y no ha sido contrastado por terceros.
- Requisitos de despliegue no triviales: el reparto PP7 exige infraestructura multi-GPU; no se documentan opciones de despliegue en una sola GPU ni compatibilidad con servidores de inferencia habituales.
- Licencia MIT: permite uso comercial, pero el modelo base zai-org/GLM-4.7 tiene su propia licencia que no se detalla en la informacion proporcionada y conviene verificar antes de uso comercial.
- No se dispone de informacion sobre sesgos, contexto maximo ni restricciones adicionales del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Evillain/GLM-4.7-EXL3-A2
- Modelo base GLM-4.7 (zai-org): https://huggingface.co/zai-org/GLM-4.7
- Revision concreta del modelo base citada en la model card: https://huggingface.co/zai-org/GLM-4.7/tree/602d01efcdd332c5238ca4bcede555defbe83eb7
