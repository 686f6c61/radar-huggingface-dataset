# freqmodn/Cascade-3-30B-A3B-rad-iq4r-v4

## Resumen

Cascade-3-30B-A3B-rad-iq4r-v4 es un checkpoint cuantizado publicado por el usuario freqmodn en Hugging Face. El nombre del repositorio sugiere una variante de la familia Cascade-3 con 30.000 millones de parametros totales y 3.000 millones de parametros activos (notacion A3B, tipica de arquitecturas MoE), cuantizada en formato IQ4 (4 bits) y con el sufijo "rad" y "v4" que apuntan a un ajuste o derivado especifico del autor. La model card publicada no contiene mas informacion que la licencia, por lo que la mayor parte de los datos tecnicos no esta disponible.

El modelo se distribuye bajo licencia OpenMDW-1.1, una licencia abierta orientada a pesos de modelos. No se han publicado resultados de benchmarks, detalles de entrenamiento ni especificaciones de contexto en la informacion disponible.

La relevancia de este checkpoint es limitada por el momento: se trata de un repositorio sin descargas ni likes, con fecha de creacion en diciembre de 2026 y sin documentacion tecnica asociada. Cualquier evaluacion en produccion requeriria inspeccionar directamente los archivos de pesos y el config.json del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere transformer MoE) |
| Parametros totales | 30B (inferido del nombre del repositorio) |
| Parametros activos | 3B (inferido del sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4 (inferido del sufijo iq4r) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | no disponible (probablemente GGUF por la nomenclatura IQ4) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura en la model card. La nomenclatura del repositorio (Cascade-3-30B-A3B) es consistente con un modelo de mezcla de expertos (MoE) de 30.000 millones de parametros totales con 3.000 millones activos por token, pero no hay confirmacion en la documentacion proporcionada.

Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas. El sufijo "rad" y "v4" no se explica en la model card.

## Capacidades

- No se han documentado capacidades especificas en la informacion disponible.
- Por la nomenclatura (modelo de lenguaje de gran tamano), cabe esperar generacion de texto, pero no hay confirmacion.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Evaluacion experimental de checkpoints cuantizados: el modelo puede servir como objeto de estudio para comparar el efecto de la cuantizacion IQ4 frente a pesos en mayor precision, siempre que se verifique primero la integridad de los archivos.
- Despliegue local en entornos con recursos limitados: si se confirma que es un MoE 30B-A3B en IQ4, cabria en GPUs de consumo de 24 GB, lo que permitiria probar inferencia local en estaciones de trabajo.
- Prototipado de pipelines de generacion de texto: util como modelo de pruebas en entornos de desarrollo donde no se requiere calidad de produccion.
- Investigacion sobre derivados de la familia Cascade-3: permite inspeccionar que cambios introduce la variante "rad v4" respecto a los pesos base, si el autor publica la receta.
- Benchmarking interno de infraestructura: util para medir throughput y latencia de motores de inferencia (llama.cpp, vLLM) con pesos cuantizados de 4 bits.
- Base para fine-tuning ligero: si la licencia OpenMDW-1.1 lo permite, podria servir como punto de partida para adaptaciones con LoRA en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: si se confirma un MoE de 30B en IQ4, el peso de los archivos rondaria los 15-17 GB, por lo que se necesitarian al menos 16-20 GB de VRAM para cargar el modelo completo en GPU.
- GPU recomendadas: no disponible en la documentacion. Por tamano, cabria en RTX 4090 (24 GB), RTX 3090 (24 GB), A6000 (48 GB), A100 (40/80 GB) y H100 (80 GB).
- Cabe en GPU de consumo: probablemente si, en RTX 4090 o RTX 3090, si el checkpoint es realmente IQ4 y no requiere offloading.
- Opciones de despliegue: no disponibles. Por la nomenclatura IQ4, llama.cpp o Ollama serian los motores mas probables; vLLM y TGI requeririan pesos en safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma familia ni alternativas documentadas con las que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma.
- La licencia OpenMDW-1.1 debe revisarse antes de cualquier uso comercial; no se ha verificado en la informacion disponible si permite uso comercial sin restricciones.
- El repositorio no tiene descargas ni likes y fue creado en diciembre de 2026, lo que sugiere un checkpoint muy reciente o de escasa difusion.
- No hay informacion sobre el proceso de cuantizacion IQ4 ni sobre posibles perdidas de calidad respecto a los pesos originales.
- No se ha verificado la integridad ni la procedencia de los pesos; en produccion seria necesario auditar los archivos antes de desplegar.
- La ausencia de pipeline declarado impide confirmar la tarea para la que fue entrenado el modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/freqmodn/Cascade-3-30B-A3B-rad-iq4r-v4
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
