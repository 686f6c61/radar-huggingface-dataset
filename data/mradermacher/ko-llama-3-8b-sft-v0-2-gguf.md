# mradermacher/ko-Llama-3-8B-sft-v0.2-GGUF

## Resumen

ko-Llama-3-8B-sft-v0.2-GGUF es la version cuantizada en formato GGUF del modelo 12thD/ko-Llama-3-8B-sft-v0.2, un ajuste fino (SFT) sobre Llama 3 de 8B parametros. El repositorio ha sido generado por mradermacher, un conocido publicador de cuantizaciones GGUF para la comunidad, y ofrece los pesos en multiples niveles de compresion (desde Q2_K hasta f16) listos para su uso con llama.cpp y herramientas compatibles.

El modelo base pertenece a la familia Llama 3 8B de Meta, con 8.030.261.248 parametros. Al tratarse de una cuantizacion estatica del modelo original, no introduce cambios arquitectonicos: se limita a comprimir los pesos para reducir los requisitos de memoria y facilitar el despliegue en hardware de consumo. La informacion disponible sobre el ajuste fino original (datos de entrenamiento, licencia, idiomas reales) es muy limitada.

Su relevancia practica radica en que permite ejecutar un modelo de 8B en GPUs de consumo o incluso en CPU mediante llama.cpp, con opciones desde 3,3 GB (Q2_K) hasta 16,2 GB (f16). El repo ocupa 71,8 GB en total al incluir todas las variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Llama 3 8B, no se detalla en la informacion disponible) |
| Parametros totales | 8.030.261.248 (~8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (segun metadatos del Hub) |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es un Llama 3 de 8B parametros, una arquitectura transformer decoder-only con atencion por grupos (GQA) propia de la familia Llama 3. Sobre esa base, el autor original (12thD) aplico un ajuste fino supervisado (SFT) para producir la version ko-Llama-3-8B-sft-v0.2. No se dispone de informacion sobre el dataset de SFT, el numero de tokens utilizados, ni si hubo etapas adicionales de RLHF o DPO.

La contribucion de este repositorio concreto es exclusivamente la cuantizacion: mradermacher ha generado cuantizaciones estaticas (quantize_version 2, output_tensor_quantised 1, convert_type hf) a partir de los pesos en formato Hugging Face. No se han aplicado tecnicas de decodificacion especulativa ni modificaciones arquitectonicas. Existe ademas una variante con cuantizaciones ponderadas/imatrix en el repositorio mradermacher/ko-Llama-3-8B-sft-v0.2-i1-GGUF, que suele ofrecer mejor calidad por bit que las cuantizaciones estaticas equivalentes.

## Capacidades

- Generacion de texto conversacional en ingles (el pipeline no esta declarado en el Hub, pero el tag "conversational" y el ajuste SFT apuntan a este uso).
- Razonamiento y generacion de codigo heredados de la base Llama 3 8B, aunque no hay evaluacion especifica publicada para este ajuste.
- Capacidades multilingues limitadas: los metadatos solo declaran ingles, pese al prefijo "ko" del nombre del modelo.
- No se documenta soporte de tool calling, function calling ni modos de razonamiento extendido (etiquetas think) en la informacion disponible.
- No se documenta vision, audio ni otras modalidades.
- Compatible con endpoints (tag endpoints_compatible) para despliegue como API.

## Casos de uso

- Despliegue local en equipos de desarrollo: con la variante Q4_K_M (5,0 GB) el modelo cabe en una GPU de 8 GB de VRAM o puede ejecutarse en CPU con llama.cpp, lo que permite prototipar asistentes conversacionales sin infraestructura en la nube.
- Chatbot interno para entornos con requisitos de privacidad: al ejecutarse en local mediante Ollama o llama.cpp, las conversaciones no salen de la organizacion, algo adecuado para datos sensibles.
- Evaluacion de ajustes fino SFT: investigadores que quieran comparar el comportamiento del ajuste de 12thD frente a la base Llama 3 8B pueden usar las cuantizaciones Q8_0 o f16 para minimizar la perdida de calidad en la evaluacion.
- Integracion en aplicaciones de escritorio: los GGUF se cargan directamente con bindings de llama.cpp (Python, Rust, C++), lo que facilita incrustar un asistente conversacional en herramientas de escritorio.
- Generacion de texto por lotes en CPU: la variante Q2_K (3,3 GB) permite procesar volumenes moderados de texto en servidores sin GPU, a costa de una calidad inferior.
- Base para experimentos de cuantizacion: el repositorio ofrece 12 niveles de cuantizacion del mismo modelo, lo que sirve para estudiar la relacion entre bits por peso y calidad percibida en tareas conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~3,3 GB; Q3_K_M ~4,1 GB; Q4_K_M ~5,0 GB; Q5_K_M ~5,8 GB; Q6_K ~6,7 GB; Q8_0 ~8,6 GB; f16 ~16,2 GB. Hay que anadir aproximadamente 1-2 GB adicionales para la cache KV y el overhead del runtime.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070/4080/4090 para cuantizaciones Q4-Q8; A100 o H100 si se usa f16 o se necesita alto throughput. Cabe en GPUs de consumo desde 6-8 GB con cuantizaciones Q3/Q4.
- Ejecucion en CPU: viable con llama.cpp; las cuantizaciones Q4_K_M y Q5_K_M son las recomendadas por el autor para un equilibrio velocidad/calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el tag endpoints_compatible indica compatibilidad con endpoints de inferencia tipo Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| ko-Llama-3-8B-sft-v0.2-GGUF (este) | 8B | no disponible | no disponible | GGUF |
| Llama 3 8B (base de Meta) | 8B | 8.192 tokens (segun documentacion publica de Llama 3) | Llama 3 Community License | safetensors, GGUF |
| 12thD/ko-Llama-3-8B-sft-v0.2 (original) | 8B | no disponible | no disponible | safetensors (formato HF) |
| mradermacher/ko-Llama-3-8B-sft-v0.2-i1-GGUF (imatrix) | 8B | no disponible | no disponible | GGUF (imatrix) |

La comparativa se limita a variantes del mismo modelo, ya que no hay datos de rendimiento publicados que permitan comparar con alternativas de otros autores. La diferencia principal entre este repositorio y el original es el formato (GGUF frente a safetensors) y la disponibilidad de cuantizaciones; frente a la variante i1, la diferencia es el metodo de cuantizacion (estatica frente a ponderada con imatrix).

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que consultar la licencia del modelo base 12thD/ko-Llama-3-8B-sft-v0.2 y la de Llama 3 antes de usarlo en produccion.
- Idiomas: aunque el nombre incluye "ko" (posible referencia a coreano), los metadatos solo declaran ingles; el rendimiento real en otros idiomas no esta verificado.
- Riesgo de alucinacion: inherente a los modelos de 8B, agravado en cuantizaciones bajas (Q2_K, Q3_K_S) donde la perdida de calidad es mayor.
- Las cuantizaciones Q2_K y Q3_K_S sacrifican calidad de forma notable; el autor recomienda Q4_K_S/Q4_K_M para uso general y Q8_0/f16 cuando la calidad es critica.
- No hay informacion sobre el dataset de SFT ni sobre sesgos introducidos por el ajuste fino.
- El modelo tiene solo 49 descargas y 0 likes en el Hub, por lo que carece de validacion comunitaria extensa.
- No se documenta longitud de contexto; si se hereda la de Llama 3 8B (8.192 tokens), conviene verificarlo antes de disenar aplicaciones con contexto largo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ko-Llama-3-8B-sft-v0.2-GGUF
- Modelo base: https://huggingface.co/12thD/ko-Llama-3-8B-sft-v0.2
- Variante imatrix: https://huggingface.co/mradermacher/ko-Llama-3-8B-sft-v0.2-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#ko-Llama-3-8B-sft-v0.2-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
