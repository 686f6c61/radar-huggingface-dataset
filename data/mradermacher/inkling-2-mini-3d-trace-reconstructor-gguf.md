# mradermacher/Inkling-2-Mini-3D-Trace-Reconstructor-GGUF

## Resumen

Inkling-2-Mini-3D-Trace-Reconstructor es un modelo multimodal de 26.070.385.152 parametros (aproximadamente 26 mil millones) desarrollado por ccore, orientado a la reconstruccion de trazas 3D a partir de escenas Three.js. El modelo combina capacidades de razonamiento con procesamiento de entrada multimodal (el repositorio incluye ficheros mmproj, lo que confirma soporte de vision) y fue entrenado sobre el dataset sintetico ccore/ThreeJS-3D-Scenes. Esta ficha documenta la version cuantizada en GGUF publicada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles.

La relevancia de este modelo radica en su especializacion: no es un modelo de proposito general, sino una herramienta de dominio especifico para tareas de reconstruccion geometrica y razonamiento sobre escenas 3D generadas con Three.js. El prefijo "Inkling-2-Mini" sugiere una segunda iteracion de una familia de modelos, en su variante compacta. La licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales.

La informacion publica disponible es limitada: la model card del repositorio GGUF es una plantilla estandar de cuantizacion de mradermacher y no incluye detalles sobre arquitectura interna, contexto, datos de entrenamiento ni benchmarks. Los datos tecnicos que se presentan a continuacion proceden de los metadatos del repositorio y de la informacion estructural disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformers; multimodal con proyector mmproj) |
| Parametros totales | 26.070.385.152 (~26 mil millones) |
| Parametros activos | no disponible (no se confirma que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); pesos originales en safetensors en el repo base |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada. Los metadatos indican que se trata de un modelo de tipo transformers con capacidades multimodales, evidenciadas por la presencia de ficheros mmproj (proyector multimodal) en el repositorio GGUF, lo que implica que el modelo acepta entradas de imagen ademas de texto. El tamano de 26 mil millones de parametros situa al modelo en la gama media-alta, con un footprint de pesos originales que, a f16, rondaria los 52 GB.

El modelo fue entrenado sobre el dataset sintetico ccore/ThreeJS-3D-Scenes, compuesto por escenas 3D generadas con Three.js. Este origen sintetico sugiere un pipeline de generacion de datos controlado, orientado a tareas de reconstruccion de trazas y razonamiento geometrico. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. La etiqueta "reasoning" en los metadatos indica que el modelo incorpora capacidades de razonamiento, presumiblemente mediante etiquetas think, aunque no se detalla el mecanismo.

## Capacidades

- Generacion de texto y razonamiento: el modelo incorpora capacidades de razonamiento segun la etiqueta "reasoning" de los metadatos, orientadas a tareas de reconstruccion de trazas 3D.
- Procesamiento multimodal: la presencia de ficheros mmproj confirma soporte de entrada de imagenes junto con texto, necesario para interpretar escenas renderizadas.
- Reconstruccion de trazas 3D: capacidad central del modelo, orientada a derivar trazas geometricas a partir de escenas Three.js.
- Razonamiento sobre escenas sinteticas: entrenado especificamente sobre el dataset ccore/ThreeJS-3D-Scenes.
- Conversacional: la etiqueta "conversational" indica soporte de interaccion multi-turno.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere integracion con infraestructura de inferencia estandar.
- Multilingue: limitado a ingles segun los metadatos.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Reconstruccion de geometria 3D a partir de escenas renderizadas: el modelo puede analizar una imagen de una escena Three.js y derivar la traza geometrica subyacente, util en pipelines de ingenieria inversa de escenas o verificacion de assets.
- Generacion automatizada de datos sinteticos 3D: integrado en un pipeline que renderice escenas y utilice el modelo para reconstruir y validar las trazas, permitiendo generar datasets de entrenamiento a escala.
- Validacion de assets en produccion de videojuegos: el modelo puede comparar la escena renderizada con la traza esperada para detectar discrepancias geometricas antes del despliegue.
- Herramienta de asistencia para artistas tecnicos: dado que el modelo es conversacional y multimodal, puede utilizarse para consultar y depurar escenas Three.js mediante dialogo, describiendo la geometria reconstruida.
- Investigacion en vision 3D y razonamiento geometrico: como modelo especializado en escenas sinteticas, sirve de base para experimentos controlados de reconstruccion 3D con datos generados.
- Prototipado rapido en local: gracias a las cuantizaciones GGUF (desde 11 GB en Q2_K), puede ejecutarse en estaciones de trabajo con GPU de consumo para pruebas de concepto sin depender de infraestructura cloud.
- Educacion y demostraciones: su licencia Apache 2.0 y su formato GGUF permiten distribuirlo en entornos docentes para ilustrar tecnicas de reconstruccion 3D asistida por IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 11 GB (Q2_K) y 28 GB (Q8_0) para los pesos cuantizados, mas el proyector multimodal (0,4-0,7 GB) y el overhead de contexto KV cache.
- Cuantizaciones recomendadas: Q4_K_M (17,6 GB) o Q4_K_S (16,2 GB) para un equilibrio entre calidad y footprint; Q5_K_M (20,0 GB) o Q6_K (23,6 GB) si se dispone de mas VRAM.
- GPU recomendadas: A100 40/80 GB o H100 para Q8_0 y contextos largos; RTX 4090 (24 GB) para Q4_K_M/Q5_K_S; RTX 3090 (24 GB) similar; GPUs de 16 GB (RTX 4080, 4070 Ti Super) para Q3_K_M o IQ4_XS con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones Q4-Q5; en GPUs de 12-16 GB solo con Q2_K/Q3_K_S y contexto limitado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el repo base (safetensors) puede servirse con vLLM o TGI si se dispone de VRAM suficiente (A100/H100).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (reconstruccion 3D especializada) ni datos de rendimiento que permitan una comparacion fundamentada.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta entrenado sobre escenas Three.js sinteticas; su rendimiento fuera de ese dominio (escenas reales, otros motores 3D) es desconocido y probablemente limitado.
- Idioma: solo soporta ingles segun los metadatos, lo que limita su uso en entornos en castellano sin traduccion intermedia.
- Datos sinteticos: el entrenamiento sobre un unico dataset sintetico puede provocar sobreajuste a las caracteristicas de ese generador y escasa generalizacion.
- Riesgo de alucinacion: como modelo generativo, puede producir trazas o descripciones geometricas plausibles pero incorrectas; requiere validacion en produccion.
- Sesgos: no se documentan sesgos conocidos, pero la ausencia de informacion sobre la composicion del dataset impide descartarlos.
- Licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, conviene verificar la licencia del modelo base y del dataset utilizado.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- Cuantizaciones de baja precision: Q2_K y Q3_K_S pueden degradar notablemente la calidad en tareas de razonamiento geometrico; se recomienda Q4_K_M o superior para uso serio.
- Sin benchmarks publicados: no es posible evaluar su calidad objetiva frente a alternativas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Inkling-2-Mini-3D-Trace-Reconstructor-GGUF
- Modelo base: https://huggingface.co/ccore/Inkling-2-Mini-3D-Trace-Reconstructor
- Dataset de entrenamiento: https://huggingface.co/datasets/ccore/ThreeJS-3D-Scenes
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Inkling-2-Mini-3D-Trace-Reconstructor-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
