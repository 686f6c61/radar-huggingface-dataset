# mradermacher/Krakowiak-7B-v2-GGUF

## Resumen

Krakowiak-7B-v2-GGUF es la version cuantizada en formato GGUF del modelo Krakowiak-7B-v2, desarrollado originalmente por szymonrucinski y convertido a GGUF por mradermacher. Se trata de un modelo de lenguaje de 7.241 millones de parametros orientado especificamente al idioma polaco, lo que lo convierte en una alternativa especializada frente a los modelos multilingues genericos para tareas de procesamiento del lenguaje natural en polaco.

El modelo parte de una arquitectura transformer densa (no MoE) de aproximadamente 7B parametros, con licencia CC-BY-SA-4.0 y soporte declarado unicamente para polaco. La version GGUF facilita su despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles, ofreciendo un abanico de cuantizaciones que van desde Q2_K (2,8 GB) hasta f16 (14,6 GB).

Su relevancia radica en la escasez de modelos abiertos especializados en polaco de tamano medio, lo que lo hace util para desarrolladores que necesitan inferencia local en ese idioma sin depender de APIs externas. La informacion publica disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es limitada, por lo que muchos datos tecnicos se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (detalles no disponibles) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | pl (polaco) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de que se trata de un transformer denso de aproximadamente 7B parametros. No se especifican el numero de capas, dimensiones ocultas, cabezas de atencion ni la longitud de contexto nativa. Tampoco se documentan los datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF o DPO) ni innovaciones tecnicas como decodificacion especulativa o atencion lineal.

Lo unico verificable es que el repositorio GGUF contiene cuantizaciones estaticas generadas con llama.cpp a partir del modelo base szymonrucinski/Krakowiak-7B-v2. El autor de las cuantizaciones indica que existen versiones con imatrix (weighted quants) en un repositorio separado (Krakowiak-7B-v2-i1-GGUF), que suelen ofrecer mejor calidad por tamano que las cuantizaciones estaticas equivalentes.

## Capacidades

- Generacion de texto en polaco: el modelo esta entrenado y orientado exclusivamente a este idioma.
- Razonamiento y conversacion multi-turno: capacidad esperable en un modelo de 7B, aunque no documentada explicitamente.
- Generacion de codigo y matematicas: no se documenta soporte especifico ni benchmarks que lo confirmen.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al polaco segun la model card; no se declaran otros idiomas.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Procesamiento de texto en polaco para empresas locales: el modelo puede generar y resumir documentos en polaco, aprovechando su especializacion idiomatica frente a modelos multilingues genericos de tamano similar.
- Atencion al cliente en polaco: despliegue local mediante llama.cpp para gestionar conversaciones multi-turno sin enviar datos a APIs externas, con cuantizaciones Q4_K_M (4,5 GB) que caben en GPU de consumo.
- Generacion de contenido editorial: redaccion de borradores, resumenes y parafrasis en polaco para medios o blogs, ejecutandose en hardware modesto.
- Traduccion asistida polaco a otros idiomas: aunque el modelo solo declara polaco, puede usarse como componente de un pipeline de traduccion junto con un modelo multilingue.
- Investigacion en NLP para polaco: fine-tuning sobre el modelo base o las cuantizaciones para tareas especificas (clasificacion, extraccion de entidades) con recursos academicos limitados.
- Prototipado rapido en entornos sin conectividad: al ser GGUF, puede ejecutarse en portatiles con Ollama o llama.cpp sin GPU dedicada, usando Q2_K (2,8 GB) o Q3_K_S (3,3 GB).
- Educacion y demos offline: despliegue en aulas o entornos aislados para demostrar tecnicas de generacion de texto en polaco sin depender de servicios cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~3 GB (Q2_K, 2,8 GB de pesos) hasta ~15 GB (f16, 14,6 GB de pesos), mas overhead de contexto y KV cache.
- GPU recomendadas: RTX 3060 12 GB o superior para Q4_K_M/Q5_K_M; RTX 4090 24 GB para Q8_0 o f16; A100/H100 solo si se requiere throughput alto en produccion.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM usando cuantizaciones Q4_K_S (4,2 GB) o Q4_K_M (4,5 GB); en 6 GB cabe Q3_K_M (3,6 GB).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. No se recomienda vLLM ni TGI para GGUF (requieren safetensors).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Krakowiak-7B-v2-GGUF | 7,24B | no disponible | pl | CC-BY-SA-4.0 | GGUF |
| Bielik-7B (SpeakLeash) | ~7B | no disponible | pl | no disponible | safetensors/GGUF |
| Llama-3-8B | 8B | 8K | multilingue | Llama 3 license | safetensors/GGUF |
| Mistral-7B-v0.3 | 7,25B | 32K | multilingue | Apache 2.0 | safetensors/GGUF |

No se dispone de datos de rendimiento comparativo para Krakowiak-7B-v2-GGUF, por lo que la comparativa se limita a parametros, licencia y disponibilidad. Bielik-7B es la alternativa mas directa como modelo abierto especializado en polaco, aunque sus especificaciones no estan verificadas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse predominantemente en polaco, puede reflejar sesgos culturales y linguisticos del corpus.
- Riesgo de alucinacion: inherente a los modelos de 7B; no hay evaluaciones publicadas que lo cuantifiquen.
- Limitaciones de contexto e idioma: solo declara soporte para polaco; el uso en otros idiomas producira resultados degradados. La longitud de contexto no esta documentada.
- Restricciones de licencia: CC-BY-SA-4.0 permite uso comercial con atribucion y obliga a compartir obras derivadas bajo la misma licencia (copyleft). Esto puede ser problematico para productos propietarios.
- Caveat para produccion: la falta de benchmarks y de documentacion sobre entrenamiento dificulta evaluar su calidad frente a alternativas; se recomienda validacion empirica antes de desplegar.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_S) pueden degradar notablemente la coherencia; se recomienda Q4_K_M o superior para uso real.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Krakowiak-7B-v2-GGUF
- Modelo base: https://huggingface.co/szymonrucinski/Krakowiak-7B-v2
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Krakowiak-7B-v2-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Krakowiak-7B-v2-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
