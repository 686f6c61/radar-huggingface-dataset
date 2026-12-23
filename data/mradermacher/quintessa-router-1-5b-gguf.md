# mradermacher/quintessa-router-1.5b-GGUF

## Resumen

Quintessa Router 1.5B es un modelo de lenguaje de tipo router con enfoque neuro-simbolico y sintesis de programas, desarrollado por gautham-d y cuantizado a GGUF por mradermacher. Se construye sobre Qwen2.5-Coder, un modelo base de 1.500 millones de parametros, y se presenta como un modelo especializado en tareas de enrutamiento (router) y generacion de JSON, orientado a pipelines donde el modelo debe decidir a que componente o herramienta derivar una solicitud.

La relevancia de este modelo radica en su naturaleza especializada: en lugar de competir como un asistente generalista, esta disenado para actuar como un componente de enrutamiento dentro de arquitecturas neuro-simbolicas o sistemas de agentes, donde la salida estructurada en JSON y la capacidad de sintetizar programas son mas importantes que la generacion de texto libre. Su tamano compacto (1.5B) y su disponibilidad en multiples cuantizaciones GGUF lo hacen desplegable en hardware modesto.

La ficha se basa en la informacion disponible en el repositorio de Hugging Face; los datos no presentes en la model card se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen2.5-Coder) con adaptador LoRA; enfoque neuro-simbolico |
| Parametros totales | 1.5B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones estaticas) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen2.5-Coder, un transformer decoder-only, y se presenta como un adaptador LoRA sobre el modelo base `gautham-d/quintessa-router-1.5b`. La model card lo etiqueta como neuro-simbolico y orientado a sintesis de programas y enrutamiento, lo que sugiere un entrenamiento especifico para producir salidas estructuradas (JSON) y decisiones de routing. No se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion destacable es su proposito especializado: actuar como router dentro de sistemas neuro-simbolicos, combinando la capacidad de generacion de codigo heredada de Qwen2.5-Coder con un formato de salida JSON controlado. La cuantizacion GGUF la realiza mradermacher con cuantizaciones estaticas; no hay cuantizaciones ponderadas/imatrix disponibles segun la model card.

## Capacidades

- Generacion de texto y codigo, heredada del modelo base Qwen2.5-Coder.
- Enrutamiento (router): clasificacion y derivacion de solicitudes a componentes o herramientas, con salida en JSON.
- Sintesis de programas: generacion de fragmentos de codigo orientados a resolucion de tareas.
- Salida estructurada en JSON, adecuada para integracion en pipelines automatizados.
- Soporte conversacional (tag `conversational`).
- Capacidades multilingues: limitadas al ingles (`language: en`).
- Tool calling / function calling: no documentado explicitamente en la informacion disponible.
- Modo de razonamiento o vision: no disponible.

## Casos de uso

- Enrutamiento de consultas en sistemas de agentes: el modelo recibe una solicitud y devuelve un JSON con la herramienta o submodelo destino, gracias a su entrenamiento especifico como router.
- Orquestacion neuro-simbolica: integrado en una arquitectura donde el modelo decide que componente simbolico o neuronal ejecutar a continuacion, produciendo decisiones estructuradas.
- Sintesis de programas en pipelines de automatizacion: genera fragmentos de codigo para tareas acotadas, aprovechando su base Qwen2.5-Coder.
- Clasificacion de intenciones con salida JSON: en un backend de atencion al cliente, el modelo clasifica la intencion y la deriva al flujo correspondiente en formato estructurado.
- Despliegue en entornos con recursos limitados: su tamano de 1.5B y las cuantizaciones Q4_K_M (1.1 GB) permiten ejecutarlo en CPU o GPU de gama baja para tareas de routing de baja latencia.
- Prototipado de sistemas multi-agente: como componente ligero de decision en arquitecturas experimentales, con la ventaja de la licencia MIT para uso comercial.
- Integracion via Ollama: la etiqueta `ollama` indica compatibilidad con este runtime para despliegue local rapido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): Q2_K ~0.8 GB, Q4_K_M ~1.1 GB, Q8_0 ~1.7 GB, f16 ~3.2 GB (tamanos de archivo de la model card; la VRAM real depende del runtime y del contexto).
- GPU recomendadas: no disponible; por tamano, cabe en GPUs consumer basicas (GTX 1650, RTX 3060, RTX 4090) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con >=2 GB de VRAM usando cuantizaciones Q4/Q5.
- Opciones de despliegue: llama.cpp, Ollama (tag `ollama`), y runtimes compatibles con GGUF; el modelo base tambien es compatible con transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Quintessa Router 1.5B | 1.5B | no disponible | Router neuro-simbolico / JSON | MIT | GGUF en HF |
| Qwen2.5-Coder 1.5B | 1.5B | no disponible en esta ficha | Generacion de codigo generalista | Apache 2.0 (segun modelo base) | HF |
| Modelos router especializados | no disponible | no disponible | Enrutamiento | no disponible | no disponible |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa; la comparacion se limita a parametros, enfoque y licencia.

## Limitaciones y advertencias

- Idioma: solo ingles; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinacion en salidas JSON: al ser un modelo pequeno (1.5B), puede producir JSON mal formado o decisiones de routing erroneas; se recomienda validacion de esquema en produccion.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribucion; verificar las obligaciones del modelo base Qwen2.5-Coder.
- Longitud de contexto no documentada: limita el diseno de prompts largos.
- Cuantizaciones estaticas sin versiones ponderadas/imatrix: la calidad relativa de las cuantizaciones bajas (Q2_K, Q3) puede degradarse mas que en cuantizaciones ponderadas.
- El recuento de parametros no esta verificado en la ficha; el tamano de 1.5B proviene del nombre del modelo.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario limitados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/quintessa-router-1.5b-GGUF
- Modelo base: https://huggingface.co/gautham-d/quintessa-router-1.5b
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#quintessa-router-1.5b-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de comparacion de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
