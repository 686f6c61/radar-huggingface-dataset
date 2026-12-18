# checki333/Wicked-Artemis-GGUF

## Resumen

Wicked-Artemis-GGUF es la version cuantizada en formato GGUF del modelo Wicked-Artemis, publicado por el usuario checki333 en Hugging Face. Se trata de un modelo conversacional de aproximadamente 30.700 millones de parametros (segun los metadatos del Hub), disenado para generacion de texto en ingles y distribuido bajo licencia Apache 2.0.

El modelo base, checki333/Wicked-Artemis, aparece como referencia de cuantizacion, lo que indica que esta variante GGUF esta pensada para ejecucion local en hardware de consumo o servidores con GPU mediante herramientas como llama.cpp u Ollama. El repositorio ocupa 169,4 GB, un tamano coherente con un modelo de ~30B cuantizado en multiples precisiones.

La relevancia de esta ficha es limitada por la escasez de documentacion tecnica publicada: la model card no incluye detalles de arquitectura, datos de entrenamiento, benchmarks ni instrucciones de uso. Aun asi, se documentan a continuacion las especificaciones disponibles y las advertencias necesarias para evaluar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 30.697.345.596 (~30,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |
| Modelo base | checki333/Wicked-Artemis |
| Tamano del repositorio | 169,4 GB |
| Pipeline | no disponible |
| Tipo de uso | conversacional (tag `conversational`) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo (transformer, MoE, SSM o hibrida) en la model card ni en los metadatos del Hub. Los unicos datos estructurales disponibles son el numero de parametros de los pesos completos (30.697.345.596) y el hecho de que esta variante es una cuantizacion GGUF del modelo base checki333/Wicked-Artemis, segun el campo `base_model_relation: quantized`.

Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La model card unicamente incluye metadatos YAML (licencia, idioma, tags) y una imagen de cabecera, sin texto tecnico adicional.

## Capacidades

- Generacion de texto en ingles, segun el tag de idioma `en`.
- Uso conversacional, segun el tag `conversational` del Hub.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de razonamiento, codigo, matematicas, vision, audio ni tool calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta un modo de pensamiento ni etiquetas think.

## Casos de uso

- Ejecucion local de un modelo de ~30B en ingles: el formato GGUF permite cargar el modelo con llama.cpp u Ollama en equipos con GPU de consumo o servidores, sin depender de una API externa.
- Prototipado de chatbots conversacionales en ingles: el tag `conversational` sugiere su uso como base para dialogos, aunque no hay documentacion sobre calidad o contexto maximo.
- Evaluacion comparativa de cuantizaciones: al existir como cuantizacion del modelo base Wicked-Artemis, puede usarse para medir la perdida de calidad frente a los pesos originales.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 permite uso comercial y modificacion sin restricciones copyleft.
- Integracion en pipelines compatibles con endpoints de Hugging Face, gracias al tag `endpoints_compatible`.
- Experimentacion en investigacion: como punto de partida para estudios sobre cuantizacion de modelos de ~30B en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de ~30,7B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 16-20 GB de VRAM, y las de 8 bits del orden de 30-35 GB; estas cifras son estimaciones genericas y no proceden de la documentacion del modelo.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado; dependeria de la cuantizacion concreta, que no se detalla.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; el tag `endpoints_compatible` sugiere soporte en endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparativa fundamentada.

## Limitaciones y advertencias

- Documentacion tecnica muy escasa: no hay arquitectura, contexto, datos de entrenamiento ni benchmarks publicados.
- Sesgos conocidos: no documentados; al estar entrenado solo en ingles, es previsible un rendimiento limitado en otros idiomas.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Limitaciones de contexto: la longitud de contexto no esta publicada, por lo que no se puede garantizar su comportamiento en conversaciones largas.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar que el modelo base checki333/Wicked-Artemis tenga la misma licencia y no imponga restricciones adicionales.
- El modelo tiene 0 descargas y 0 likes en el Hub, y fue creado y actualizado en diciembre de 2026; no hay evidencia publica de validacion por la comunidad.
- Para produccion, se recomienda evaluar la calidad de la cuantizacion concreta antes de desplegar, dado que no se especifican los niveles de cuantizacion incluidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/checki333/Wicked-Artemis-GGUF
- Modelo base: https://huggingface.co/checki333/Wicked-Artemis
