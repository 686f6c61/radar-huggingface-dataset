# abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw

## Resumen

Gemma-4-12B-it-FITQ2-2.5bpw es una cuantizacion experimental del modelo instructivo google/gemma-4-12B-it en formato FITQ2, empaquetada en shards de ExLlamaV3 (`gemma4_unified`, tags `exl3` y `fitq2`). La publica el usuario abliter8-ai en Hugging Face y esta pensada para reducir el modelo original a una media de 2,5 bits por peso en las capas del transformer, con embeddings de 8 bits por fila y proyeccion de salida en 6 bits.

El modelo base resuelve generacion de texto instructivo; esta cuantizacion busca abaratar el peso en disco y facilitar despliegue con ExLlamaV3, pero como checkpoint experimental no incluye evaluaciones de recuperacion de benchmarks, comportamiento de rechazo, vision ni velocidad con decodificacion especulativa. El repo ocupa 5,3 GB y declara 2.622.094.384 parametros de pesos completos en metadatos del Hub.

Relevante ahora porque ilustra una nueva linea de compresion agresiva (FITQ2) aplicada a modelos Gemma 4, con un flujo reproducible de parcheo y verificacion sobre ExLlamaV3 y GPTQModel, aunque sus datos son insuficientes para produccion y solo aptos para pruebas tecnicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (según modelo base Gemma-4-12B-it; no se detalla en la model card) |
| Parametros totales | 2.622.094.384 parámetros de pesos completos (metadatos Hub); modelo base de 12B |
| Parametros activos | No aplica (no se indica MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FITQ2 2.5 bpw (capas transformer), embeddings 8 bits por fila, proyección de salida 6 bits; 3.5114 bits por parámetro fuente incluyendo tensores laterales |
| Idiomas soportados | No disponibles (en la model card se evalúa en inglés, chino y francés) |
| Licencia | No disponible |
| Formato de pesos | safetensors, layout de shards ExLlamaV3 (`gemma4_unified`, `exl3`, `fitq2`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base; se declara explícitamente que `google/gemma-4-12B-it` en BF16 es la referencia. La versión publicada es un checkpoint experimental FITQ2 en el layout de shards de ExLlamaV3, con shards totales de 4,889 GiB, equivalente a 3,5114 bits por parámetro fuente incluyendo tensores laterales, y un objetivo de compresión de 2,5 bits por peso en las capas del transformer. Las embeddings usan una tabla de filas de 8 bits y la proyección de salida separada se cuantiza en FITQ2 a 6 bits.

La conversión usa 256 filas de calibración de 2.048 tokens de un corpus mezclado incluido, con una medición local de sensibilidad que agrupa proyecciones relacionadas y evalúa dos niveles de ruido conformado por el Hessiano. El procedimiento exige aplicar un parche incluido a ExLlamaV3 en el commit `4a6d9e2255f475bad2dee41a3e07c7e6783f3733` y usar `tpurtell/GPTQModel` en el commit `6370734015e59803378b6cbbda566aac8a7694af`. El camino de referencia expande los pesos durante la inferencia, por lo que el tamaño del archivo no predice la memoria de ejecución en esa ruta; se indica usar el decodificador de tensores FITQ.

## Capacidades

- Generación de texto instructivo heredada de Gemma-4-12B-it (la model card no enumera capacidades detalladas).
- Razonamiento y seguimiento de instrucciones: asumibles por el modelo base, pero sin evaluaciones publicadas en la model card.
- Código y matemáticas: no se documentan resultados ni capacidades específicas en la información disponible.
- Visión: el modelo base es de la familia Gemma 4, pero la versión cuantizada no incluye evaluación de precisión de visión.
- Tool calling / function calling: no disponible en la información.
- Agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: la evaluación de texto retenido incluye inglés, chino y francés; no se detalla lista oficial de idiomas.
- Capacidades especiales: no se documentan modo de razonamiento, audio ni decodificación especulativa.

## Casos de uso

- **Pruebas de cuantizacion extrema FITQ2**: usar el checkpoint para validar la tubería de ExLlamaV3 con el parche indicado y comparar perplejidad y KL frente al modelo BF16 original. Es adecuado porque la model card incluye checks de verificación y métricas de desviación de texto en un conjunto retenido.
- **Investigación sobre compresión 2,5 bpw**: analizar la degradación cuando se baja a 2,5 bits por peso en capas transformer con embeddings a 8 bits y salida a 6 bits; el repo documenta el número de filas de calibración y el esquema de ruido Hessiano.
- **Desarrollo de decodificadores de tensores FITQ**: probar el decodificador de matrices empaquetadas y el flujo de expansión en memoria bajo CUDA, verificando cómo se comporta la ruta de referencia al expandir pesos durante la inferencia.
- **Comparativa de perplejidad y KL en modelos Gemma**: reproducir la comparativa de 9.008 tokens forzados en inglés, chino y francés para medir deriva textual entre la referencia BF16 y la versión empaquetada.
- **Validación de entorno de despliegue**: fijar versiones de ExLlamaV3 (`4a6d9e2…`) y GPTQModel (`6370734…`) para confirmar que el parche se aplica y que los checks cortos con temperatura 0 funcionan en una GPU única con espacio para expandir pesos.
- **Prototipado interno no productivo**: usar el modelo para experimentos internos de generación de texto donde interese el menor tamaño en disco (5,3 GB de repo, 4,889 GiB de shards) y se acepte la falta de validación de benchmarks y de licencia.
- **Detección de riesgos de cuantización**: documentar cómo la cuantización FITQ2 afecta a la perplejidad (20,88 a 25,64 en el conjunto retenido) y al KL medio (0,641) para definir umbrales de aceptación de futuras recetas.

## Benchmarks y rendimiento

La model card incluye una única tabla de texto retenido: 9.008 tokens de respuesta con teacher forcing en inglés, chino y francés, repartidos en 27 filas.

| Referencia | Perplejidad referencia | Perplejidad empaquetado | KL mediana | KL media |
|---|---:|---:|---:|---:|
| source | 20.87996 | 25.64298 | 0.338172 | 0.641080 |

La propia model card advierte de que estas mediciones describen deriva de texto y no miden recuperación de benchmarks, comportamiento de rechazo, precisión de visión ni velocidad con decodificación especulativa. No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible exactamente. Los shards suman 4,889 GiB en disco, pero la model card advierte de que el camino de referencia expande pesos durante la inferencia y que el tamaño de archivo no predice la memoria en ejecución.
- GPU recomendadas: no se especifican modelos concretos; se pide una CUDA compatible para ejecutar el parche y los checks.
- Cabida en GPU de consumo: no disponible. Los cuatro checks cortos de texto con decodificación greedy se ejecutan en una GPU única con espacio para los pesos expandidos.
- Opciones de despliegue: ExLlamaV3 (con parche y commit fijados) y GPTQModel de `tpurtell` (commit fijado); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo indica que la medición no cubre velocidad especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-12B-it-FITQ2-2.5bpw | 2.622.094.384 (metadatos Hub); base de 12B | No disponible | Perplejidad 25,64 empaquetado frente a 20,88 de referencia; KL media 0,641 | No disponible | Hugging Face, repo de 5,3 GB, 0 descargas, 0 likes |
| google/gemma-4-12B-it | 12B (según nombre del base model) | No disponible | Referencia BF16 con perplejidad 20,87996 en el conjunto retenido | No disponible en la información | Hugging Face, disponibilidad pública del modelo base |
| Otras cuantizaciones del mismo Gemma 4 | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint experimental: la model card lo califica explícitamente como experimental y no garantiza recuperación de capacidades del modelo BF16.
- Deriva de texto medible: perplejidad retenida sube de 20,87996 a 25,64298; KL media de 0,641 y KL mediana de 0,338. Es previsible degradación en tareas sensibles a formato.
- Sin evaluación de benchmarks, rechazo, visión ni decodificación especulativa; no sirve para certificar calidad en producción.
- Licencia no disponible: no se puede confirmar permiso de uso comercial ni condiciones de redistribución.
- Idiomas no listados oficialmente: solo se documentan inglés, chino y francés en las pruebas de deriva.
- Dependencias muy frágiles: el uso requiere commits exactos de ExLlamaV3 y GPTQModel y aplicar un parche al repositorio de ExLlamaV3; sin ellos el checkpoint no se carga.
- Memoria de ejecución impredecible: la expansión de pesos en la ruta de referencia puede consumir mucha más VRAM de la que sugiere el tamaño del repo.
- Sesgos: no se documentan mediciones de sesgo del modelo base ni de la versión cuantizada.
- Riesgo de alucinación: no evaluado específicamente; se hereda el del modelo base más la deriva introducida por la cuantización.
- Reputación del repo: 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria visible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Fuente citada por el autor: https://huggingface.co/google/gemma-4-12B-it/tree/43c9d014b231474fa7212dbb48a762566c2b255d
- Referencia original citada por el autor: https://huggingface.co/google/gemma-4-12B-it/tree/43c9d014b231474fa7212dbb48a762566c2b255d
- Repositorio de GPTQModel mencionado: `tpurtell/GPTQModel`, commit `6370734015e59803378b6cbbda566aac8a7694af`
- ExLlamaV3, commit fijado: `4a6d9e2255f475bad2dee41a3e07c7e6783f3733`
