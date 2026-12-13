# ExclusiveMoviesOfficial/Mistral-Large-4-1T-A52B

## Resumen

Mistral Large 4 (nombre interno "Le Chonk") es un modelo de lenguaje multimodal de tipo Mixture-of-Experts desarrollado por Mistral AI. Con aproximadamente 1 billon de parametros totales y unos 52.000 millones activos por token, se posiciona como el modelo mas grande publicado por la compania hasta la fecha. Acepta entrada de texto e imagen y genera texto, con una ventana de contexto de 1 millon de tokens y soporte nativo de mas de 160 idiomas, incluidos todos los oficiales de la Union Europea.

El modelo unifica en un unico conjunto de pesos tareas de seguimiento de instrucciones, razonamiento, generacion de codigo y flujos agenticos. Destaca especialmente en dominios como ciberseguridad, finanzas y derecho, y segun la model card supera a modelos cerrados de frontera en tareas de grounding visual. Incorpora un modo de razonamiento con tres niveles de esfuerzo configurables por peticion y un cabezal de decodificacion especulativa DSpark embebido en el checkpoint.

Se distribuye bajo la Mistral Ecosystem Open-Weight License, una variante modificada de la licencia MIT que permite uso comercial salvo la operacion de un negocio de Model-as-a-Service, que requiere licencia comercial separada con Mistral. El repositorio de Hugging Face ocupa 1.060,6 GB y esta etiquetado con compatibilidad para vLLM, SGLang, transformers y llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts multimodal (texto e imagen), con cabezal de decodificacion especulativa DSpark |
| Parametros totales | ~1 billon (1T) |
| Parametros activos | ~52.000 millones por token (49B en expertos + embeddings y capas de salida) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | Checkpoint principal en FP8; checkpoint NVFP4 disponible por separado (orientado a GPU Blackwell) |
| Idiomas soportados | 160+ idiomas nativos; lista declarada de 39 idiomas en la model card (incluye todos los oficiales de la UE) |
| Licencia | Mistral Ecosystem Open-Weight License (variante modificada de MIT) |
| Formato de pesos | safetensors (repositorio transformers); tag fp8 |

## Arquitectura y entrenamiento

Mistral Large 4 es un Mixture-of-Experts granular con 128 expertos enrutados (4 activos por token) y 1 experto compartido, lo que da lugar a unos 52.000 millones de parametros activos sobre un total cercano al billon. La componente multimodal emplea un codificador de vision de estilo Pixtral entrenado para manejar tamanos y relaciones de aspecto variables. El modelo fue entrenado desde cero en 3.800 GPU NVIDIA Grace Blackwell en los propios centros de datos de Mistral en Europa.

El checkpoint incluye un cabezal de borrador de decodificacion especulativa DSpark embebido, que acelera la inferencia sin necesidad de un modelo borrador externo. La model card menciona funcionalidades de instruccion y razonamiento con llamadas a funciones y esfuerzo de razonamiento configurable por peticion. No se detalla en la informacion disponible el volumen exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases especificas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con tres niveles de esfuerzo configurables: `low`, `medium` y `high` (por defecto).
- Entrada multimodal de texto e imagen con salida de texto: analisis de imagenes, graficos, dibujos tecnicos y documentos.
- Grounding visual de referencia entre los modelos de pesos abiertos, segun la model card.
- Generacion de codigo y flujos de codificacion agentica con uso eficiente de tokens.
- Function calling nativo, salida JSON y aplicacion estricta de esquemas JSON.
- Soporte de agentes y razonamiento multi-paso, con adherencia fuerte a system prompts.
- Multilinguee nativo en mas de 160 idiomas, incluidos todos los oficiales de la UE.
- Rendimiento destacado en ciberseguridad, finanzas y derecho, con rechazo de peticiones maliciosas.
- Modo de razonamiento con etiquetas think gestionado internamente segun el esfuerzo configurado.

## Casos de uso

- Atencion al cliente automatizada: la ventana de 1 millon de tokens permite mantener conversaciones multi-turno con historial extenso y documentacion de producto adjunta sin truncar contexto.
- Agentes de codificacion en produccion: su rendimiento en el indice de agentes de codificacion de Artificial Analysis (48 %) con un 47 % menos de tokens por tarea lo hace economico para pipelines de CI/CD y revision automatizada de codigo.
- Analisis de documentos tecnicos y financieros: la combinacion de vision y contexto largo permite procesar informes con graficos, tablas e imagenes y extraer conclusiones estructuradas en JSON.
- Asistencia legal y cumplimiento normativo: el modelo muestra buen rendimiento en derecho y soporta esquemas JSON estrictos, util para clasificacion de clausulas y extraccion de obligaciones contractuales.
- Analisis de seguridad y respuesta a incidentes: destaca en ciberseguridad entre los modelos de pesos abiertos, con rechazo de peticiones maliciosas, adecuado para triaje de alertas y resumen de telemetria.
- Asistentes multilinguees para la administracion publica europea: al cubrir todos los idiomas oficiales de la UE, puede gestionar consultas ciudadanas y traduccion con contexto largo.
- Grounding visual en entornos industriales: analisis de planos, esquemas y capturas para localizar elementos concretos en imagenes, aprovechando su capacidad de grounding visual.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Artificial Analysis Coding Agent Index | 48 % | Practicamente empatado con GLM-5.3, usando un 47 % menos de tokens por tarea |
| Artificial Analysis Intelligence Index v5 | 26 | El mas alto entre modelos de pesos abiertos occidentales |

La model card indica que existen mas resultados, especialmente en ciberseguridad, finanzas y derecho, en el blog oficial, pero no se incluyen cifras en la informacion disponible. No se han publicado en la informacion disponible resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~1T de parametros totales, el checkpoint en FP8 requiere del orden de 1 TB de memoria agregada; el checkpoint NVFP4 reduce la huella aproximadamente a la mitad. No se dispone de cifras oficiales exactas en la informacion proporcionada.
- GPU recomendadas: el entrenamiento se realizo en NVIDIA Grace Blackwell; el checkpoint NVFP4 esta orientado especificamente a GPU Blackwell. Para FP8 se requieren nodos multi-GPU de alta gama (serie H100/H200 o superior).
- No cabe en GPU de consumo: el modelo no es viable en RTX 4090 ni en ninguna GPU consumer individual, ni siquiera con cuantizacion agresiva, por su tamano total.
- Opciones de despliegue: vLLM, SGLang, transformers y llama.cpp, segun las etiquetas del repositorio; tambien disponible via Mistral API como `mistral-large-4`.
- Latencia y throughput: no disponibles en la informacion proporcionada; el cabezal DSpark de decodificacion especulativa y el checkpoint NVFP4 estan pensados para mejorar ambos respecto al checkpoint FP8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral Large 4 | ~1T totales / ~52B activos | 1M | Coding Agent Index 48 %; Intelligence Index v5 26 | Mistral Ecosystem Open-Weight License | Pesos en HF, API Mistral |
| GLM-5.3 | no disponible | no disponible | Practicamente empatado en Coding Agent Index | no disponible | no disponible |
| Modelos abiertos lideres de China (agregado) | no disponible | no disponible | Superiores en Intelligence Index v5 agregado | no disponible | no disponible |

La informacion proporcionada solo identifica a GLM-5.3 y al agregado de modelos abiertos chinos como referencias comparativas; no se detallan sus especificaciones.

## Limitaciones y advertencias

- El modelo puede alucinar; no se documentan tasas de error en la informacion disponible.
- No se detallan sesgos conocidos en la model card; conviene auditar en dominios sensibles como derecho o finanzas.
- La licencia permite uso comercial general, pero operar un negocio de Model-as-a-Service requiere licencia comercial separada con Mistral.
- El despliegue local exige infraestructura multi-GPU de gama alta; el checkpoint FP8 ocupa cientos de GB (repositorio de 1.060,6 GB).
- Aunque declara 160+ idiomas, la lista explicita de la model card cubre 39 idiomas; el rendimiento en el resto no esta cuantificado.
- El modo de razonamiento `high` por defecto puede incrementar latencia y coste en casos de chat simple; se recomienda ajustar el esfuerzo por peticion.
- En el indice agregado de inteligencia, los modelos abiertos chinos puntuan por encima; el punto fuerte de Mistral Large 4 se concentra en codigo, ciberseguridad y grounding visual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/Mistral-Large-4-1T-A52B
- Checkpoint NVFP4: https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B-NVFP4
- Blog oficial: https://mistral.ai/news/mistral-large-4-oss/
- Informe tecnico: https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/blob/main/assets/technical_report.pdf
- Licencia: https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/blob/main/LICENSE
- Documentacion de la API: https://docs.mistral.ai/models/mistral-large-4-0
- Galeria de demos: https://mistralai-ml4-le-chonk-gallery.hf.space/
- Mistral Vibe (agente de codificacion): https://github.com/mistralai/mistral-vibe
