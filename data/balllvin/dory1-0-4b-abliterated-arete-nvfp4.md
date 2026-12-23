# balllvin/Dory1.0-4B-abliterated-Arete-NVFP4

## Resumen

Dory1.0-4B-abliterated-Arete-NVFP4 es un modelo de generacion de texto derivado de balllvin/Dory1.0-4B-abliterated-NVFP4, publicado por el usuario balllvin en Hugging Face. Se trata de un ajuste fino sobre el modelo base utilizando el dataset NousResearch/arete-data-pairs, orientado a conversacion en ingles. El modelo se distribuye en formato NVFP4 (cuantizacion de 4 bits de NVIDIA ModelOpt), lo que reduce el peso del repositorio a 3,2 GB.

La etiqueta "abliterated" indica que el modelo ha sido sometido a una tecnica de ablation de direcciones de rechazo, un procedimiento que elimina selectivamente los componentes de representacion asociados a negativas de seguridad para reducir las tasas de rechazo en generacion. El sufijo "Arete" hace referencia al ajuste fino con el dataset de NousResearch. La ficha tecnica disponible es muy limitada: no se publican detalles de arquitectura, parametros activos, contexto ni resultados de benchmarks, por lo que muchos campos deben marcarse como no disponibles.

El modelo es relevante para desarrolladores que necesitan un modelo conversacional pequeno, cuantizado a 4 bits para despliegue en GPU con soporte de NVFP4, y que requieren un comportamiento menos restrictivo en cuanto a rechazos. Su acceso esta restringido (gated) en Hugging Face, lo que exige aceptar condiciones antes de la descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, segun el tag transformers) |
| Parametros totales | no disponible (el nombre indica 4B, dato no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4-bit, ModelOpt), 8-bit (segun tags) |
| Idiomas soportados | en (ingles) |
| Licencia | openmdw-1.1 (tag license:other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la informacion proporcionada. Los tags indican que es un modelo de tipo transformer (libreria transformers) y que el modelo base es balllvin/Dory1.0-4B-abliterated-NVFP4, sobre el que se aplica un ajuste fino con el dataset NousResearch/arete-data-pairs. El nombre sugiere un modelo de aproximadamente 4.000 millones de parametros, pero este dato no esta verificado en la ficha.

El proceso de "abliteration" consiste en identificar y eliminar direcciones en el espacio de activaciones asociadas a comportamientos de rechazo, lo que reduce la probabilidad de que el modelo decline peticiones. El ajuste fino posterior con arete-data-pairs busca recuperar calidad conversacional tras la ablation. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La cuantizacion NVFP4 se realiza con NVIDIA ModelOpt, un formato de 4 bits disenado para acelerar la inferencia en GPU NVIDIA.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y respuesta multi-turno (capacidad inferida por el tag "conversational", no verificada con benchmarks).
- Comportamiento "abliterated": menor tasa de rechazo ante peticiones que otros modelos declinarian.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- No se documentan capacidades de vision, audio, tool calling ni agentes.
- No se documenta modo de razonamiento explicito (thinking mode).

## Casos de uso

- Despliegue en GPU con NVFP4: el modelo esta cuantizado a 4 bits con ModelOpt, lo que permite cargarlo en GPUs NVIDIA con soporte de FP4 (como Blackwell) y reducir el consumo de memoria frente a una version en FP16.
- Experimentacion con modelos "abliterated": util para investigadores que estudian el efecto de la ablation de direcciones de rechazo en la calidad conversacional y la seguridad.
- Chat conversacional en ingles: el ajuste con arete-data-pairs esta orientado a pares de conversacion, adecuado para asistentes de texto en ingles.
- Evaluacion de cuantizacion NVFP4: sirve como caso de estudio para comparar la calidad de NVFP4 frente a otras cuantizaciones (GGUF, AWQ, GPTQ) en un modelo de ~4B.
- Integracion via transformers: al usar la libreria transformers y safetensors, puede integrarse en pipelines existentes de Python.
- Pruebas de seguridad y red-teaming: el comportamiento reducido de rechazo lo hace util para evaluar robustez de filtros y politicas en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El repositorio ocupa 3,2 GB, lo que da una cota inferior del peso en disco; la VRAM real depende de la arquitectura y del contexto, no confirmados.
- GPU recomendadas: no disponible. El formato NVFP4 (ModelOpt) esta disenado para GPUs NVIDIA con soporte de FP4; no se especifican modelos concretos.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: transformers (libreria indicada); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de datos de rendimiento ni de especificaciones verificadas para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga.
- Solo ingles: el tag de idioma indica unicamente "en".
- Comportamiento "abliterated": la eliminacion de direcciones de rechazo puede aumentar la probabilidad de generar contenido sensible o inapropiado; debe evaluarse antes de uso en produccion.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad; al ser un modelo pequeno (~4B, no verificado) el riesgo es relevante.
- Licencia openmdw-1.1 con tag "license:other": deben revisarse las condiciones de uso comercial antes de desplegar.
- Cuantizacion NVFP4: puede degradar la calidad frente a FP16/BF16; no se publican comparativas de calidad.
- Informacion tecnica muy escasa: sin datos de contexto, parametros verificados, entrenamiento ni benchmarks.
- Repositorio con muy pocas descargas (5) y 0 likes: sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/Dory1.0-4B-abliterated-Arete-NVFP4
- Modelo base: https://huggingface.co/balllvin/Dory1.0-4B-abliterated-NVFP4
- Dataset: https://huggingface.co/datasets/NousResearch/arete-data-pairs
- Licencia openmdw-1.1: no disponible en la informacion proporcionada
