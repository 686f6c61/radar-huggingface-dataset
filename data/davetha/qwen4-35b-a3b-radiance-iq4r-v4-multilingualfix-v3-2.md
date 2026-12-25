# davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4-MultilingualFix-v3.2

## Resumen

Qwen4-35B-A3B-Radiance-IQ4R-V4-MultilingualFix-v3.2 es una cuantizacion de la serie Qwen4-35B-A3B publicada por el usuario davetha en Hugging Face. Segun la model card, se trata de una version IQ4R-V4 del modelo base con el drafter MTP (multi-token prediction) integrado y un LoRA de correccion multilingue de LPFchan (version v3.2, rango 37) fusionado en los pesos. El autor la presenta como la variante MTP pensada para GPUs donde DFlash2 todavia no funciona, citando explicitamente RDNA3 sobre Radiance 2.9.0.

El modelo esta en estado de staging: la model card indica que la construccion esta en curso y que el archivo .rad se subira cuando este listo. En el momento de la consulta el repositorio no registra descargas ni likes, no declara licencia ni idiomas, y no incluye pipeline asignado. La nomenclatura del ID sugiere un modelo de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos, aunque estos datos no estan confirmados en la informacion proporcionada.

Su relevancia actual es limitada y muy especifica: se dirige a usuarios que ejecutan modelos cuantizados en GPUs de consumo y de arquitectura CDNA2 mediante el runtime Radiance, y que necesitan una variante con decodificacion especulativa MTP y correcciones multilingues. No hay informacion publica sobre evaluaciones, calidad o rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el ID sugiere mezcla de expertos, no confirmado) |
| Parametros totales | No disponible (el ID sugiere 35B) |
| Parametros activos | No disponible (el ID sugiere 3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4R-V4 (segun la model card) |
| Idiomas soportados | No disponibles (incluye un LoRA "Multilingual-Fix", idiomas no detallados) |
| Licencia | No disponible |
| Formato de pesos | .rad (runtime Radiance); otros formatos no disponibles |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base. La model card indica que se parte de Qwen4-35B-A3B en cuantizacion IQ4R-V4, que se incorpora el drafter MTP integrado y que se fusiona el LoRA Multilingual-Fix v3.2 de LPFchan con rango 37. No se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo etapas de RLHF o DPO.

La innovacion tecnica destacable es el uso de MTP (multi-token prediction) como mecanismo de decodificacion especulativa, ofrecido como alternativa a DFlash2 en entornos donde este ultimo no funciona todavia, como RDNA3 con Radiance 2.9.0. El LoRA fusionado apunta a corregir comportamiento multilingue, pero no se especifica que idiomas ni que tipo de errores corrige.

## Capacidades

- Generacion de texto: capacidad esperada por tratarse de un modelo de la familia Qwen, no verificada en la informacion disponible.
- Razonamiento, codigo y matematicas: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: la model card menciona un LoRA de correccion multilingue, sin detallar idiomas ni alcance.
- Decodificacion especulativa: si, mediante drafter MTP integrado.
- Vision, audio o modo de pensamiento: no disponible.

## Casos de uso

- Ejecucion local en GPUs de consumo: el modelo esta empaquetado en formato .rad para el runtime Radiance y apunta a usuarios que corren modelos cuantizados en hardware de gama de consumo, donde una cuantizacion IQ4R reduce la huella de memoria.
- Despliegue en GPUs RDNA3: la variante MTP existe precisamente para entornos donde DFlash2 no funciona, como RDNA3 con Radiance 2.9.0, lo que la convierte en la opcion indicada para ese hardware concreto.
- Inferencia en CDNA2: la comunidad asociada (Launch80) se centra en GPUs de consumo y CDNA2, por lo que el modelo encaja en despliegues sobre aceleradores AMD de esa generacion.
- Decodificacion acelerada con MTP: en escenarios donde el cuello de botella es la generacion autoregresiva, el drafter MTP permite proponer varios tokens por paso y reducir la latencia percibida.
- Uso multilingue tras la correccion: el LoRA Multilingual-Fix v3.2 fusionado esta pensado para mejorar respuestas en idiomas distintos del ingles, aunque no se detalla cuales.
- Evaluacion experimental: al tratarse de un build en staging sin benchmarks publicados, su uso mas realista hoy es la experimentacion por parte de la comunidad, no la produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Con una cuantizacion IQ4R de un modelo de aproximadamente 35B parametros totales, la huella seria del orden de 18-22 GB, pero es una estimacion basada en la nomenclatura y no un dato confirmado.
- GPUs recomendadas: no disponible. La model card menciona RDNA3 y CDNA2 como entornos objetivo.
- Compatibilidad con GPU de consumo: el proyecto se orienta explicitamente a GPUs de consumo, sin modelos concretos listados.
- Opciones de despliegue: runtime Radiance (formato .rad). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones verificadas que permitan comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio esta en staging: el archivo .rad no estaba subido en el momento de la consulta, por lo que el modelo no es descargable ni utilizable.
- Licencia no declarada: sin licencia explicita no se puede asumir uso comercial permitido; ademas, la licencia del modelo base Qwen4-35B-A3B no aparece reflejada.
- Sin benchmarks ni evaluaciones: no hay evidencia publicada de calidad, razonamiento o codigo.
- Sin descargas ni likes: no existe validacion de la comunidad.
- El LoRA multilingue fusionado puede alterar el comportamiento del modelo base de forma no documentada.
- La cuantizacion IQ4R introduce perdida de precision respecto al modelo original; el impacto no esta medido.
- Dependencia de un runtime especifico (Radiance) y de hardware concreto (RDNA3, CDNA2), lo que limita la portabilidad.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados.

## Enlaces

- Hugging Face: https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4-MultilingualFix-v3.2
- Discord de la comunidad Launch80: https://discord.gg/launch80
