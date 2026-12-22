# kymizutani/Gemma-4-26B-A4B-it-Uncensored-Orca-GGUF

## Resumen

Gemma-4-26B-A4B-it-Uncensored-Orca-GGUF es una distribucion en formato GGUF del modelo Gemma 4 26B-A4B en su variante "Uncensored" (sin censura), publicada por el usuario kymizutani a partir del checkpoint FP8 de orcarouter. Se trata de un modelo de lenguaje multimodal de arquitectura Mixture-of-Experts (MoE) derivado de google/gemma-4-26B-A4B-it, con 25.233.142.046 parametros totales y aproximadamente 4.000 millones de parametros activos por token (de ahi el sufijo A4B).

El repositorio ofrece dos cuantizaciones principales (`Q8_0` de 26,84 GB y `Q4_K_M` de 17,51 GB) junto con un proyector de vision `mmproj-F16.gguf` de 1,19 GB, lo que permite ejecutar el modelo con entrada de imagen en llama.cpp, LM Studio u Ollama. La cadena de conversion parte de un modelo ya cuantizado a FP8, por lo que las cuantizaciones GGUF heredan esa perdida de precision original.

Su relevancia actual radica en que permite desplegar localmente un MoE multimodal de 25B con un coste de computo por token propio de un modelo de ~4B, algo especialmente util en entornos con VRAM limitada (16-24 GB) donde un modelo denso de ese tamano no cabria en precision razonable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4 (transformer Mixture-of-Experts con expertos enrutados) |
| Parametros totales | 25.233.142.046 (~25,23B) |
| Parametros activos | ~4B (sufijo A4B; no se detalla el desglose exacto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q4_K_M (GGUF); proyector de vision en F16 |
| Idiomas soportados | en, ja |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (llama.cpp); modelo base en FP8; upstream original en BF16 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `gemma4` en configuracion Mixture-of-Experts. Segun el desglose de tensores publicado para la variante `Q8_0`, los 22,84B de parametros de los expertos enrutados concentran la mayor parte del peso (24,27 GB en Q8_0, 8,50 bits/peso), mientras que la atencion (incluyendo proyecciones qkv/gate de GDN, lo que sugiere atencion de tipo Gated DeltaNet o lineal) suma 1,11B, el embedding de tokens 0,74B y el FFN denso 0,54B. El router (0,01B) y las capas de normalizacion se mantienen en F32 (32 bits/peso).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similar en el modelo original de Google. La variante "Uncensored" de orcarouter no documenta en esta ficha el proceso de ajuste realizado para eliminar restricciones de contenido. Si se menciona la existencia de un modelo auxiliar de Multi-Token Prediction (MTP) para decodificacion especulativa, gestionado externamente por PolyStrata y no alojado en este repositorio.

## Capacidades

- Generacion de texto conversacional en ingles y japones.
- Razonamiento y modo "thinking" (etiquetas think), aunque el autor recomienda desactivarlo por inestabilidad en estas cuantizaciones.
- Entrada de imagen mediante el proyector `mmproj-F16.gguf` (capacidad multimodal).
- Razonamiento multi-paso y conversaciones multi-turno.
- Codigo y matematicas: capacidad esperada por ser un modelo Gemma 4 instruct, aunque no se documentan benchmarks en esta ficha.
- Compatibilidad con motores de inferencia llama.cpp, LM Studio, Ollama y PolyStrata (`strata-poly`).
- Soporte de decodificacion especulativa mediante modelo MTP auxiliar (gestionado por PolyStrata, no incluido en el repo).
- No se documenta explicitamente soporte de tool calling o function calling en la informacion disponible.

## Casos de uso

- Asistente conversacional local en ingles o japones: el modelo puede gestionar dialogos multi-turno en un equipo de sobremesa con GPU de 24 GB usando la cuantizacion Q4_K_M (17,51 GB) y offloading parcial en GPUs de 16 GB.
- Analisis de imagenes con descripcion en lenguaje natural: cargando `mmproj-F16.gguf` junto al GGUF principal en llama.cpp, se puede pasar una imagen y obtener una descripcion o responder preguntas sobre ella, util para prototipos de vision por computador sin depender de APIs externas.
- Generacion de contenido sin filtros editoriales: la variante "Uncensored" esta pensada para casos donde se requiere menor rechazo de peticiones (ficcion, guiones, exploracion creativa), siempre dentro de los limites legales y de la licencia Gemma.
- Investigacion sobre MoE y cuantizacion: el desglose de tensores y la comparativa Q8_0 frente a Q4_K_M permiten estudiar el impacto de la cuantizacion en un MoE multimodal de 25B con solo ~4B activos.
- Despliegue en pipelines de inferencia con llama.cpp: al ser GGUF compatible con llama.cpp, LM Studio y Ollama, se integra en flujos locales de generacion de texto sin necesidad de infraestructura cloud.
- Evaluacion de decodificacion especulativa: combinado con el modelo MTP de PolyStrata, sirve para medir aceleraciones en generacion autoregresiva sobre arquitecturas MoE.
- Prototipado de asistentes en japones: es uno de los pocos MoE abiertos de este tamano con soporte declarado de japones ademas de ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para Q8_0: ~27 GB solo para pesos; con overhead de contexto y KV cache, se recomienda GPU de 32 GB o superior (A100 40GB, H100, RTX A6000 48GB) para carga completa.
- VRAM estimada para Q4_K_M: ~17,5 GB de pesos; en GPU de 24 GB (RTX 4090, RTX 3090) cabe con margen ajustado; en GPU de 16 GB (RTX 4080, RTX 4060 Ti 16GB) requiere offloading parcial a CPU o memoria del sistema.
- Proyector de vision: 1,19 GB adicionales en F16.
- Modelo auxiliar MTP: no incluido en el repositorio; gestionado por PolyStrata, con requisitos adicionales no especificados.
- Opciones de despliegue: llama.cpp (build reciente con soporte `gemma4`), LM Studio, Ollama (segun version e importacion de GGUF), PolyStrata (`strata-poly`).
- Latencia y throughput: no disponibles. Al ser un MoE con ~4B parametros activos, se espera un throughput por token mas cercano a un modelo de 4B que a uno denso de 25B, pero no hay mediciones publicadas en la ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-it-Uncensored-Orca-GGUF (este) | 25,23B totales, ~4B activos | no disponible | gemma | GGUF (Q8_0, Q4_K_M) | Variante sin censura, multimodal, en/ja |
| orcarouter/Gemma-4-26B-A4B-it-Uncensored-FP8 | 25,23B totales | no disponible | gemma | FP8 | Modelo base directo de esta conversion |
| google/gemma-4-26B-A4B-it | 25,23B totales | no disponible | gemma | BF16 | Modelo upstream original, con filtros de seguridad |
| Otros MoE abiertos de tamano similar (p. ej. Mixtral 8x7B) | ~47B totales, ~13B activos | no disponible | Apache 2.0 (Mixtral) | safetensors, GGUF | No multimodal; comparativa solo orientativa |

La comparativa con modelos de la misma categoria queda limitada porque no se dispone de datos de contexto ni de benchmarks en la informacion proporcionada. La principal diferencia frente al modelo upstream de Google es la eliminacion de filtros de contenido; frente al checkpoint FP8 de orcarouter, esta version aporta cuantizaciones GGUF listas para llama.cpp y el proyector de vision.

## Limitaciones y advertencias

- La cadena de conversion parte de un modelo ya cuantizado a FP8; las cuantizaciones Q8_0 y Q4_K_M anaden una segunda etapa de cuantizacion, con la consiguiente perdida acumulada de precision respecto al BF16 original.
- La variante Q4_K_M no usa `imatrix` (datos de calibracion), por lo que el error de cuantizacion es mayor que en un Q4_K_M calibrado; el autor compensa manteniendo `output`, `token_embd` y `attn_*` en Q8_0.
- El modo "thinking" puede volverse inestable en estas cuantizaciones y dejar al modelo atrapado en la fase de razonamiento sin respuesta final; se recomienda desactivarlo.
- El modelo es una variante "Uncensored": puede generar contenido que otros modelos rechazarian. Esto implica mayor riesgo de alucinacion y de respuestas inapropiadas en produccion; requiere filtros adicionales si se expone a usuarios finales.
- Idiomas soportados limitados a ingles y japones; el rendimiento en castellano no esta garantizado ni documentado.
- Licencia Gemma: el uso comercial esta sujeto a los Gemma Terms of Use, que incluyen obligaciones de atribucion y restricciones de uso prohibido; revisar antes de desplegar.
- No se documenta la longitud de contexto soportada, lo que dificulta planificar aplicaciones con ventanas largas.
- El modelo MTP necesario para decodificacion especulativa no esta en el repositorio y depende de PolyStrata.
- La compatibilidad con Ollama y LM Studio depende de la version y de su soporte de importacion de GGUF con arquitectura `gemma4`; no esta garantizada en versiones antiguas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kymizutani/Gemma-4-26B-A4B-it-Uncensored-Orca-GGUF
- Modelo base (FP8): https://huggingface.co/orcarouter/Gemma-4-26B-A4B-it-Uncensored-FP8
- Modelo upstream original: google/gemma-4-26B-A4B-it (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
- Motor PolyStrata (`strata-poly`): referenciado en la model card sin URL directa
- llama.cpp: referenciado en la model card sin URL directa
