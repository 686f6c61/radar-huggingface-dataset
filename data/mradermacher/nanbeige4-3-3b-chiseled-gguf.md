# mradermacher/Nanbeige4.3-3B-Chiseled-GGUF

## Resumen

Nanbeige4.3-3B-Chiseled-GGUF es una cuantizacion en formato GGUF del modelo Nanbeige4.3-3B-Chiseled, originalmente publicado por WarCollarIndustries. El repositorio ha sido generado por mradermacher mediante su pipeline habitual de conversion a GGUF y publicacion de cuantizaciones estaticas. Se trata, por tanto, de un artefacto de distribucion y no de un modelo entrenado desde cero por el autor del repositorio.

El modelo base pertenece a la familia Nanbeige 4.3, una serie de modelos de lenguaje de 3.000 millones de parametros desarrollada por Nanbeige. La variante "Chiseled" es un ajuste o refinamiento publicado por WarCollarIndustries sobre ese modelo base. El interes de esta ficha radica en que ofrece versiones cuantizadas listas para ejecutar en entornos con recursos limitados mediante llama.cpp y derivados.

La informacion disponible en el repositorio es minima: no se publican datos de arquitectura, licencia, idiomas ni benchmarks en la model card. Las especificaciones que se detallan a continuacion se basan exclusivamente en los metadatos del repositorio y en los nombres de los ficheros de cuantizacion listados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Nanbeige 4.3, familia de 3B) |
| Parametros totales | aproximadamente 3.000 millones (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura, el proceso de entrenamiento, el numero de tokens utilizados, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO en el repositorio proporcionado. El modelo base Nanbeige 4.3-3B pertenece a la familia Nanbeige de modelos de lenguaje de 3.000 millones de parametros, pero esta ficha no dispone de detalles tecnicos verificables sobre su diseno interno.

La unica informacion tecnica concreta del repositorio es el proceso de cuantizacion: se trata de cuantizaciones estaticas generadas con un pipeline de conversion a GGUF (quantize_version 2, output_tensor_quantised 1, convert_type hf). Se ofrecen doce variantes de cuantizacion que cubren desde F16 sin perdida hasta Q2_K con compresion agresiva, pasando por esquemas K-quant e IQ4_XS. No se indica si se omitio el proyector multimodal (skip_mmproj no aparece marcado) ni el tipo de vocabulario.

## Capacidades

- Generacion de texto en modelos de lenguaje de 3.000 millones de parametros (capacidades concretas no verificadas en la informacion disponible).
- No se confirma soporte de tool calling o function calling.
- No se confirma soporte de agentes o razonamiento multi-paso.
- Capacidades multilingues: no disponibles.
- No se confirman capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Ejecucion local en equipos de sobremesa: las cuantizaciones Q4_K_M y Q5_K_M permiten cargar un modelo de 3B en GPUs de consumo con 4-6 GB de VRAM, lo que facilita prototipado offline sin depender de APIs externas.
- Integracion en aplicaciones de escritorio: el formato GGUF es compatible con llama.cpp, Ollama y LM Studio, lo que permite incrustar el modelo en herramientas de escritorio para tareas de resumen, reescritura o generacion asistida.
- Despliegue en dispositivos de borde: las variantes Q3_K_S y Q2_K reducen el peso a un rango que puede ejecutarse en mini-PCs o dispositivos con poca memoria, util para entornos sin conexion.
- Experimentacion academica: investigadores que necesitan un modelo de 3B cuantizado para estudios de eficiencia o comparativas de cuantizacion pueden usar este repositorio como punto de partida reproducible.
- Generacion de texto en pipelines de bajo coste: al ser un modelo pequeno, puede servir para tareas de clasificacion, extraccion de entidades o generacion de borradores en entornos con presupuesto de computo reducido.
- Evaluacion de la familia Nanbeige: permite probar la variante Chiseled de Nanbeige 4.3 en local antes de decidir un despliegue mayor, aunque las capacidades concretas no estan documentadas en el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-7 GB en F16, 3,5-4 GB en Q8_0, 2,5-3 GB en Q4_K_M y 1,5-2 GB en Q2_K (estimaciones basadas en el tamano de 3B, no publicadas por el autor).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 o superiores para F16; GPUs con 4-6 GB de VRAM son suficientes para cuantizaciones Q4_K_M o inferiores.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas para cuantizaciones de 4 bits; en F16 se recomienda al menos 8 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Chiseled-GGUF | ~3B | no disponible | no disponible | GGUF | Hugging Face |
| Llama 3.2 3B | 3,2B | 128K | Llama 3.2 Community License | safetensors, GGUF | Hugging Face |
| Qwen2.5 3B | 3,1B | 32K | Apache 2.0 (segun variante) | safetensors, GGUF | Hugging Face |
| Phi-3.5-mini | 3,8B | 128K | MIT | safetensors, GGUF | Hugging Face |

La comparativa se ofrece a nivel de categoria (modelos de ~3B); no se dispone de datos de rendimiento del modelo Nanbeige para comparar benchmarks con las alternativas.

## Limitaciones y advertencias

- La model card no documenta sesgos, riesgos de alucinacion ni limitaciones de contexto o idioma.
- La licencia no esta indicada en el repositorio, por lo que no puede confirmarse si el uso comercial esta permitido; debe consultarse la licencia del modelo base Nanbeige 4.3-3B y del ajuste Chiseled antes de un despliegue en produccion.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad; no hay evidencia publica de su calidad.
- Al ser una cuantizacion, las variantes de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad de generacion respecto al modelo original en F16.
- No se especifica si el proyector multimodal se ha conservado o eliminado, lo que impide confirmar si el modelo mantiene capacidades de vision.
- La fecha de creacion del repositorio (2026-12-17) es posterior a la fecha actual en algunos contextos; conviene verificar la integridad del artefacto antes de usarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Nanbeige4.3-3B-Chiseled-GGUF
- Modelo base (ajuste Chiseled): https://huggingface.co/WarCollarIndustries/Nanbeige4.3-3B-Chiseled
- Familia Nanbeige (referencia del modelo base): no disponible en la informacion proporcionada
