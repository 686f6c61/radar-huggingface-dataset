# mradermacher/SwitchXL-Think-SmolLM3-3B-GGUF

## Resumen

SwitchXL-Think-SmolLM3-3B-GGUF es la version cuantizada en formato GGUF del modelo BSC-LT/SwitchXL-Think-SmolLM3-3B, publicada por el usuario mradermacher. El modelo base es un ajuste fino (SFT) de SmolLM3 de 3B parametros, orientado a razonamiento con cadena de pensamiento (chain-of-thought) y a una capacidad denominada "switchable-reasoning-language", que permite alternar el idioma del razonamiento interno. El trabajo de cuantizacion lo unico que aporta es la conversion a GGUF para su uso en llama.cpp y entornos compatibles; no modifica los pesos mas alla del proceso de cuantizacion.

El modelo resuelve el problema de desplegar un modelo de razonamiento de 3B parametros en hardware modesto, incluyendo GPU de consumo y CPU. Con 3.075.098.624 parametros totales y cuantizaciones que van desde 1,4 GB (Q2_K) hasta 6,3 GB (f16), es viable en equipos con poca VRAM. La licencia Apache 2.0 facilita su uso comercial.

Es relevante ahora porque combina tres caracteristicas poco frecuentes en modelos de este tamano: modo de razonamiento explicito, soporte multilingue declarado en los datasets de entrenamiento y una huella de memoria reducida. El repositorio acumula 4848 descargas desde su creacion en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (basado en SmolLM3); detalles especificos no disponibles |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; variantes i1 (weighted/imatrix) en repositorio aparte |
| Idiomas soportados | en (declarado); entrenado con dataset multilingue de 5 idiomas segun el nombre del dataset BSC-LT/SwitchXL-Think-5lang-SFT |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es SmolLM3, un transformer decoder-only de 3B parametros. Sobre el se aplico un ajuste fino supervisado (SFT) utilizando los datasets toroe/ReasonXL-SFT y BSC-LT/SwitchXL-Think-5lang-SFT. El primero esta orientado a razonamiento; el segundo, segun su nombre, aporta datos en cinco idiomas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion destacable es la "switchable-reasoning-language": el modelo puede alternar el idioma en el que genera su cadena de razonamiento, lo que resulta util para controlar coste de tokens y para depuracion. Asimismo, incorpora modo de razonamiento explicito mediante etiquetas think (mencionadas en la model card como parte del comportamiento de razonamiento). No se dispone de informacion sobre decodificacion especulativa, atencion lineal u otras optimizaciones arquitectonicas especificas del ajuste.

## Capacidades

- Generacion de texto conversacional en formato chat (tag conversational).
- Razonamiento explicito con cadena de pensamiento mediante etiquetas think.
- Capacidad de alternar el idioma del razonamiento interno (switchable-reasoning-language).
- Entrenamiento SFT sobre datos de razonamiento y datos multilingues de cinco idiomas.
- Soporte multilingue parcial derivado del dataset de entrenamiento; el unico idioma declarado oficialmente en la model card es el ingles.
- Compatible con endpoints de inferencia (tag endpoints_compatible).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente; el modo de razonamiento permite encadenar pasos, pero no se documenta integracion con frameworks de agentes.
- Vision y audio: no disponibles.

## Casos de uso

- Razonamiento en local con hardware modesto: con cuantizaciones Q4_K_M de 2,0 GB, el modelo cabe en GPU de consumo de 4-6 GB de VRAM y permite ejecutar tareas de razonamiento sin conexion a la nube.
- Asistente conversacional de escritorio: su formato chat y su tamano permiten integrarlo en aplicaciones de escritorio mediante llama.cpp u Ollama, con latencia baja en CPU o GPU integrada.
- Generacion de explicaciones paso a paso en entornos educativos: el modo de razonamiento explicito con etiquetas think permite mostrar al usuario el proceso de deduccion, util para tutoria automatizada.
- Procesamiento multilingue ligero: gracias al dataset de cinco idiomas, puede emplearse para tareas de comprension y generacion en varios idiomas europeos, aunque el unico idioma declarado oficialmente sea el ingles.
- Prototipado de pipelines de razonamiento antes de escalar a modelos mayores: su bajo coste de inferencia permite validar prompts y flujos de chain-of-thought con la misma interfaz que modelos mas grandes.
- Despliegue en entornos con restricciones de privacidad: al ser Apache 2.0 y ejecutable en local, encaja en escenarios donde los datos no pueden salir de la infraestructura del cliente, como sanidad o administracion publica.
- Control de coste de tokens mediante cambio de idioma de razonamiento: la capacidad switchable-reasoning-language permite elegir un idioma de razonamiento mas compacto para reducir la longitud de la cadena de pensamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K 1,4 GB; Q3_K_M 1,7 GB; IQ4_XS 1,8 GB; Q4_K_M 2,0 GB; Q5_K_M 2,3 GB; Q6_K 2,6 GB; Q8_0 3,4 GB; f16 6,3 GB. A estas cifras hay que anadir la memoria para el contexto KV cache, que depende de la longitud de contexto configurada (no disponible).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090 y GPUs de datacenter como A100 o H100 funcionan sin problema, aunque estas ultimas estan sobredimensionadas para un modelo de 3B.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas actuales con 4 GB o mas de VRAM usando Q4_K_M o inferiores. Tambien es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers y endpoints de inferencia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SwitchXL-Think-SmolLM3-3B-GGUF | 3,08B | no disponible | Apache 2.0 | GGUF | Razonamiento con cambio de idioma; cuantizaciones desde 1,4 GB |
| SmolLM3 (base, HuggingFaceTB) | ~3B | no disponible en esta ficha | Apache 2.0 | safetensors | Modelo base sin el ajuste de razonamiento |
| Qwen3-30B-A3B (referencia de la busqueda) | 30B totales, 3B activos | no disponible | no disponible | GGUF | MoE; mayor capacidad pero requiere mucha mas memoria |

La comparacion con alternativas de la misma categoria es limitada porque la informacion proporcionada no incluye datos de rendimiento del modelo ni de sus competidores directos. El modelo base SmolLM3 es la referencia mas directa; las diferencias concretas de calidad no estan documentadas.

## Limitaciones y advertencias

- El unico idioma declarado oficialmente es el ingles; el soporte de los otros cuatro idiomas del dataset de entrenamiento no esta verificado ni documentado con evaluaciones.
- Riesgo de alucinacion inherente a los modelos de 3B parametros, especialmente en tareas de conocimiento factual y razonamiento de multiples pasos.
- No se dispone de informacion sobre sesgos conocidos ni sobre evaluaciones de seguridad.
- La longitud de contexto no esta documentada, lo que impide planificar despliegues con conversaciones largas o documentos extensos.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M marcada como "lower quality") degradan notablemente la calidad; para produccion se recomienda Q4_K_M o superior.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar las condiciones del modelo base y de los datasets de entrenamiento, cuya licencia no se detalla en la informacion disponible.
- El repositorio tiene 0 likes y fue creado en diciembre de 2026; la validacion de la comunidad es escasa.
- No hay evidencia documentada de soporte de tool calling ni de integracion con frameworks de agentes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/SwitchXL-Think-SmolLM3-3B-GGUF
- Modelo base: https://huggingface.co/BSC-LT/SwitchXL-Think-SmolLM3-3B
- Cuantizaciones i1 (weighted/imatrix): https://huggingface.co/mradermacher/SwitchXL-Think-SmolLM3-3B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#SwitchXL-Think-SmolLM3-3B-GGUF
- Dataset de razonamiento: https://huggingface.co/datasets/toroe/ReasonXL-SFT
- Dataset multilingue: https://huggingface.co/datasets/BSC-LT/SwitchXL-Think-5lang-SFT
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
