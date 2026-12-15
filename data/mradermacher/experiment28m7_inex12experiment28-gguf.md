# mradermacher/Experiment28M7_Inex12Experiment28-GGUF

## Resumen

Experiment28M7_Inex12Experiment28-GGUF es la version cuantizada en formato GGUF del modelo MaziyarPanahi/Experiment28M7_Inex12Experiment28, un modelo de lenguaje de tipo merge con aproximadamente 7.240 millones de parametros. La cuantizacion la realiza mradermacher, un conocido proveedor de cuantizaciones GGUF en el ecosistema de Hugging Face, y se publica bajo licencia Apache 2.0.

El modelo base es un merge de otros modelos, orientado a generacion de texto en ingles y compatible con text-generation-inference y transformers. Su relevancia practica reside en que las cuantizaciones GGUF permiten ejecutar un modelo de ~7B en hardware de consumo (GPU con 8-16 GB de VRAM o incluso CPU), algo imposible con los pesos en precision completa.

Al tratarse de una cuantizacion derivada y no de un modelo con documentacion tecnica propia, la informacion disponible sobre arquitectura, datos de entrenamiento y rendimiento es muy limitada. Esta ficha recoge lo que se puede verificar y marca explicitamente como "no disponible" el resto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (inferida del ecosistema transformers; detalles no disponibles) |
| Parametros totales | 7.241.732.096 (~7,24B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones) y Safetensors (modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base. Los metadatos indican que es un modelo de tipo "merge" (fusion de pesos de otros modelos), una tecnica habitual para combinar capacidades de distintos checkpoints sin reentrenar. El numero de parametros (~7,24B) y la libreria declarada (transformers) apuntan a un transformer denso de escala 7B, pero no se especifican dimensiones de capas, numero de cabezas de atencion ni tipo de atencion.

No hay datos publicados sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o SFT. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La cuantizacion GGUF se realizo con quantize_version 2 y output_tensor_quantised 1 segun los comentarios de la model card; no habia cuantizaciones con imatrix disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto en ingles.
- Compatible con text-generation-inference (TGI) y la libreria transformers.
- Ejecucion local mediante llama.cpp y derivados (Ollama, LM Studio, etc.) gracias al formato GGUF.
- Capacidades de razonamiento, codigo, matematicas o tool calling: no documentadas en la informacion disponible.
- Soporte de agentes o multi-step reasoning: no documentado.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Inferencia local en equipos de desarrollo: con las cuantizaciones Q4_K_M (4,5 GB) o Q5_K_M (5,2 GB) el modelo cabe en una GPU de consumo de 8 GB de VRAM, permitiendo prototipar aplicaciones de generacion de texto sin depender de APIs externas.
- Experimentacion con merges de modelos: al ser un merge cuantizado, sirve para evaluar de forma rapida y economica el comportamiento del modelo base MaziyarPanahi/Experiment28M7_Inex12Experiment28 antes de desplegarlo en precision completa.
- Despliegue en entornos con recursos limitados: las variantes Q2_K (2,8 GB) y Q3_K_S (3,3 GB) permiten ejecutar el modelo en CPU o en GPUs antiguas, util para pruebas de concepto y entornos de CI.
- Generacion de texto en ingles para tareas auxiliares: resumenes, reescritura o completado de texto en pipelines internos donde no se requiere un modelo de frontera.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes de cuantizacion, lo que facilita medir el compromiso entre calidad y tamano para un caso de uso concreto.
- Fine-tuning posterior sobre el modelo base: quienes necesiten adaptar el modelo pueden partir del checkpoint en Safetensors del modelo base y usar las cuantizaciones GGUF solo para inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~2,8 GB; Q3_K_S ~3,3 GB; Q4_K_S ~4,2 GB; Q4_K_M ~4,5 GB; Q5_K_M ~5,2 GB; Q6_K ~6,0 GB; Q8_0 ~7,8 GB; f16 ~14,6 GB (mas overhead de contexto y KV cache).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 para las variantes de mayor precision; cualquier GPU con 8 GB o mas puede ejecutar Q4_K_M.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando cuantizaciones Q4 o inferiores; las variantes Q2/Q3 pueden ejecutarse incluso en CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference (para el modelo base en Safetensors), vLLM (para el modelo base, no para GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Notas |
|---|---|---|---|---|---|
| Experiment28M7_Inex12Experiment28-GGUF | ~7,24B | No disponible | Apache 2.0 | Si (12 variantes) | Merge cuantizado, solo ingles |
| Mistral-7B-Instruct (GGUF) | ~7,24B | 32K | Apache 2.0 | Si | Modelo de referencia de 7B, ampliamente documentado |
| Llama 3.1 8B (GGUF) | ~8B | 128K | Llama 3.1 Community | Si | Mayor contexto y soporte multilingue |
| Qwen2.5 7B (GGUF) | ~7,6B | 128K | Apache 2.0 | Si | Multilingue y con tool calling documentado |

La comparativa se basa en caracteristicas publicas de modelos de la misma escala; no hay datos de rendimiento del modelo evaluado para confrontar resultados.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; su rendimiento en castellano u otros idiomas no esta documentado y probablemente sea deficiente.
- Al ser un merge sin documentacion tecnica, no hay garantias sobre el origen de los datos de entrenamiento ni sobre sesgos conocidos.
- Riesgo de alucinacion: no evaluado; al no haber benchmarks publicados no se puede estimar su fiabilidad.
- Longitud de contexto desconocida: no se debe asumir una ventana amplia en produccion.
- Aunque la licencia es Apache 2.0, el modelo base es un merge de otros modelos cuyas licencias originales no se detallan; conviene verificar la cadena de licencias antes de uso comercial.
- El repositorio ocupa 63,9 GB por incluir todas las cuantizaciones; descargar solo el archivo GGUF necesario.
- Las cuantizaciones Q2_K y Q3_K tienen perdida de calidad notable; para produccion se recomienda Q4_K_M o superior.
- No hay cuantizaciones imatrix disponibles, que suelen ofrecer mejor calidad a igual tamano.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Experiment28M7_Inex12Experiment28-GGUF
- Modelo base: https://huggingface.co/MaziyarPanahi/Experiment28M7_Inex12Experiment28
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Experiment28M7_Inex12Experiment28-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
