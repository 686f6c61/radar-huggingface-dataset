# mradermacher/Certiflight-1.7B-code-GGUF

## Resumen

Certiflight-1.7B-code-GGUF es la version cuantizada en formato GGUF del modelo Apheironn/Certiflight-1.7B-code, un modelo de 1.720.574.976 parametros orientado a codigo y razonamiento en el dominio de la ingenieria aeroespacial y la certificacion. La cuantizacion la ha realizado mradermacher, un autor habitual de repositorios GGUF derivados de modelos open source.

El modelo base se ha entrenado mediante destilacion y GRPO (Group Relative Policy Optimization), segun los tags de la model card, y esta especializado en tareas de codigo, razonamiento y dominio aeronautico. La cuantizacion en GGUF facilita su despliegue en entornos locales con llama.cpp, Ollama u otros runtimes compatibles, con tamanos que van desde 0,9 GB (Q2_K) hasta 3,5 GB (f16).

Es relevante porque ofrece un modelo pequeno (1,7B) y de licencia Apache 2.0 con especializacion vertical en un nicho tecnico concreto, lo que permite ejecutarlo en hardware modesto sin depender de APIs externas. No obstante, la informacion publica disponible sobre arquitectura detallada, contexto, entrenamiento y benchmarks es muy limitada en la ficha proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Apheironn/Certiflight-1.7B-code; probable transformer, no confirmado) |
| Parametros totales | 1.720.574.976 (1,7B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base, no confirmado) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Los metadatos indican que se trata de un modelo de 1.720.574.976 parametros, con etiquetas que mencionan transformers, grpo, distillation, reasoning y code. Es razonable inferir una arquitectura de tipo transformer autoregresivo, pero no se confirma en los datos proporcionados.

Segun los tags y la model card, el entrenamiento ha empleado destilacion y GRPO. Los datasets citados son Apheironn/certiflight-v0 y Apheironn/certiflight-composed, orientados al dominio de ingenieria aeroespacial. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset, fases de RLHF/DPO ni otras innovaciones tecnicas. Esta ficha corresponde exclusivamente a la cuantizacion GGUF realizada por mradermacher sobre el modelo base de Apheironn.

## Capacidades

- Generacion de codigo, con especializacion declarada en el dominio de ingenieria y aeroespacial.
- Razonamiento y modo de pensamiento (segun tags: reasoning, grpo).
- Destilacion aplicada al entrenamiento del modelo base.
- Capacidades conversacionales (tag conversational).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion.
- Capacidades multilingues: solo ingles (en).
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Asistencia en generacion de codigo aeronautico: el modelo puede sugerir fragmentos de codigo para calculos de ingenieria (por ejemplo, verificaciones estructurales o de vuelo) dentro de un flujo de desarrollo local, gracias a su especializacion declarada en el dominio aeroespacial.
- Analisis de documentacion tecnica en ingles: al estar orientado a ingenieria y certificacion, puede resumir o responder preguntas sobre especificaciones tecnicas en ingles, siempre con validacion humana.
- Prototipado rapido en entornos sin conexion: su tamano (1,7B) permite ejecutarlo en un portatil con llama.cpp u Ollama para tareas de codigo en entornos aislados.
- Automatizacion de tareas repetitivas de codigo: generar plantillas, scripts de validacion o conversiones de formato en pipelines internos, siempre con revision de un ingeniero.
- Apoyo a la formacion de ingenieros: explicar conceptos o fragmentos de codigo en ingles sobre normativa y certificacion aeronautica, como material complementario.
- Despliegue en CI/CD para linting o generacion asistida de tests: el modelo puede integrarse en scripts locales, aunque sin tool calling documentado la orquestacion sera manual.
- Uso en entornos con requisitos de licencia permisiva: al ser Apache 2.0, es apto para integracion en productos internos o comerciales, siempre que se respete la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9 GB (Q2_K) hasta 3,5 GB (f16) de pesos; anadir margen para contexto y overhead del runtime (typicalmente 0,5-1 GB adicionales).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para cuantizaciones Q4_K_M o superiores; A100, H100 o RTX 4090 son sobredimensionadas para este tamano y no aportan ventaja significativa frente a GPUs de gama media.
- Cabe en GPU consumer: si, en GPUs con 4 GB o mas de VRAM (por ejemplo, GTX 1650 4GB, RTX 3050, RTX 3060, RTX 4060). En CPU funciona tambien con cuantizaciones bajas.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; vLLM y TGI no tienen soporte nativo de GGUF (requeririan el modelo base en safetensors).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, otros modelos pequenos de codigo en GGUF de 1-2B (por ejemplo, variantes de Qwen2.5-Coder o StarCoder2-3B) comparten tamanos similares, pero no se dispone de datos para una comparacion cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Especializacion | Datos disponibles |
|---|---|---|---|---|---|
| Certiflight-1.7B-code-GGUF | 1,7B | no disponible | Apache 2.0 | Codigo / aeroespacial | Limitados |
| Alternativas similares (Qwen2.5-Coder, StarCoder2) | no disponible en esta ficha | no disponible | no disponible | Codigo general | no comparado |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: inherente a modelos de 1,7B; en dominio aeroespacial y certificacion, cualquier salida tecnica debe validarse por un ingeniero cualificado antes de su uso.
- Limitaciones de contexto o idioma: solo se declara ingles (en); no se especifica la longitud de contexto.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, con obligaciones de atribucion y aviso de cambios.
- Caveats para produccion: no hay benchmarks publicados, no se documenta tool calling ni soporte de agentes, y la popularidad del modelo es muy baja (0 descargas, 0 likes en el momento de la ficha). Se recomienda evaluacion propia antes de cualquier uso en produccion.
- La cuantizacion f16 (3,5 GB) es descrita por el autor de la cuantizacion como "overkill" para este tamano.
- Las cuantizaciones weighted/imatrix no estaban disponibles en el momento de la publicacion, segun la model card.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Certiflight-1.7B-code-GGUF
- Modelo base: https://huggingface.co/Apheironn/Certiflight-1.7B-code
- Datasets citados: https://huggingface.co/datasets/Apheironn/certiflight-v0 y https://huggingface.co/datasets/Apheironn/certiflight-composed
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Certiflight-1.7B-code-GGUF
- Guia de uso de GGUF (referencia): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Pagina de solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
