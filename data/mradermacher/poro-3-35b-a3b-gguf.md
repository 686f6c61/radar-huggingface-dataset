# mradermacher/Poro-3-35B-A3B-GGUF

## Resumen

Poro-3-35B-A3B-GGUF es la version cuantizada en formato GGUF del modelo Poro-3-35B-A3B, desarrollado originalmente por LumiOpen y convertida por mradermacher. Se trata de un modelo de arquitectura MoE (mixture of experts) con 34.660.610.688 parametros totales y aproximadamente 3.000 millones de parametros activos por token (segun la nomenclatura A3B), orientado a tareas de razonamiento y entrenado con tecnicas de reinforcement learning.

El modelo esta disenado para generacion de texto conversacional y razonamiento en ingles y finlandes, con licencia Apache 2.0. Su relevancia actual radica en que ofrece una alternativa abierta y permisiva de tipo MoE de gran tamano pero bajo coste de inferencia por token, disponible en multiples cuantizaciones GGUF que permiten su despliegue en hardware de consumo mediante llama.cpp y herramientas compatibles.

Esta ficha describe la version GGUF publicada por mradermacher, que incluye cuantizaciones estaticas (Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS y x-f16) y ficheros mmproj para capacidades multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer |
| Parametros totales | 34.660.610.688 |
| Parametros activos | ~3B (segun nomenclatura A3B; no disponible el dato exacto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS; mmproj Q8_0 y f16 |
| Idiomas soportados | Ingles (en), finlandes (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del repositorio | 21,4 GB |
| Modelo base | LumiOpen/Poro-3-35B-A3B |
| Libreria | transformers |
| Pipeline | reinforcement-learning |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de tipo mixture of experts (MoE) con 34.660.610.688 parametros totales y aproximadamente 3.000 millones de parametros activos por token. Los metadatos del Hub y las etiquetas de la model card indican que fue entrenado con tecnicas de reinforcement learning orientadas a razonamiento, aunque no se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO concretas.

La model card del repositorio de cuantizacion no aporta detalles adicionales sobre innovaciones tecnicas como decodificacion especulativa, atencion lineal o mecanismos de thinking mode. Se menciona la existencia de ficheros mmproj (multi-modal supplement) en el repositorio, lo que sugiere capacidades multimodales en el modelo base, pero no se describe en detalle el tipo de modalidad soportada.

## Capacidades

- Generacion de texto conversacional en ingles y finlandes.
- Razonamiento, segun las etiquetas del modelo (reasoning) y el pipeline de reinforcement learning.
- Capacidades multimodales indicadas por la presencia de ficheros mmproj en el repositorio GGUF (tipo de modalidad no detallado).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a en y fi segun los metadatos.
- Thinking mode: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada en ingles y finlandes: el modelo puede gestionar conversaciones multi-turno en esos dos idiomas gracias a su naturaleza conversacional, aunque la longitud de contexto no esta documentada en la informacion disponible.
- Asistentes de razonamiento en produccion: al estar entrenado con reinforcement learning y etiquetado como reasoning, es adecuado para tareas que requieren cadenas de razonamiento, con la ventaja de un coste de inferencia reducido al activar solo ~3B parametros por token.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en GPUs consumer mediante llama.cpp, Ollama o LM Studio, algo inviable con modelos densos de 35B.
- Procesamiento de documentos en finlandes: el soporte nativo de finlandes lo hace util para tareas de resumen, extraccion y generacion en ese idioma, un nicho poco cubierto por modelos abiertos.
- Servidores de bajo coste por token: la arquitectura MoE reduce el coste computacional por token frente a modelos densos equivalentes, lo que lo hace adecuado para servicios con alto volumen de peticiones.
- Integracion en pipelines con endpoints compatibles: el tag endpoints_compatible facilita su despliegue en infraestructuras que exponen APIs compatibles con OpenAI.
- Aplicaciones multimodales basicas: los ficheros mmproj permiten combinar el modelo con entradas multimodales en llama.cpp, aunque la modalidad exacta no esta documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. El repositorio completo ocupa 21,4 GB; las cuantizaciones Q4_K_M y Q5_K_M suelen situarse en torno a 18-22 GB para un modelo de ~35B, aunque el dato exacto por cuantizacion no esta disponible en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabria esperar que cuantizaciones bajas (Q2_K, Q3_K) entren en GPUs consumer de 24 GB (RTX 4090) y cuantizaciones medias requieran GPUs de datacenter (A100 40/80 GB, H100).
- Cabe en consumer GPU: previsiblemente si en cuantizaciones Q2_K a Q4_K en GPUs de 24 GB, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el tag endpoints_compatible sugiere compatibilidad con APIs de endpoints.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Poro-3-35B-A3B-GGUF | 34,66B totales, ~3B activos | no disponible | Apache 2.0 | GGUF | MoE, en/fi, reasoning |
| Modelos MoE abiertos de ~30-35B (p. ej. familia Mixtral/Qwen MoE) | ~30-47B totales | variable | variable | safetensors/GGUF | No disponible comparativa directa en la informacion proporcionada |

No se dispone en la informacion proporcionada de datos de benchmarks ni de modelos comparables concretos con los que contrastar parametros, contexto y rendimiento. La comparativa queda limitada a la categoria generica de modelos MoE abiertos de ~30-35B.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, existe riesgo en tareas factuales.
- Limitaciones de contexto o idioma: solo se declaran ingles y finlandes; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion.
- Las cuantizaciones GGUF introducen perdida de calidad respecto al modelo base en fp16; las cuantizaciones bajas (Q2_K, Q3_K) degradan mas el rendimiento.
- No hay cuantizaciones ponderadas/imatrix disponibles segun la model card; solo cuantizaciones estaticas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de calidad ni validacion independiente.
- La fecha de creacion del repositorio (2026-12-22) y la ausencia de benchmarks publicados recomiendan validacion propia antes de usar en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Poro-3-35B-A3B-GGUF
- Modelo base: https://huggingface.co/LumiOpen/Poro-3-35B-A3B
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#Poro-3-35B-A3B-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
