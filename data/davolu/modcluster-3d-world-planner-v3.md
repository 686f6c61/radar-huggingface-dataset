# davolu/modcluster-3d-world-planner-v3

## Resumen

ModCluster 3D World Planner v3 es un modelo especializado desarrollado por el usuario davolu para su aplicación ModCluster 3D Video Studio. Su función es convertir prompts en texto libre —desde frases cortas informales hasta descripciones cinematográficas detalladas— en planes de escena y movimiento 3D estructurados, todo ello de forma totalmente offline dentro del navegador.

El modelo destaca por su naturaleza compacta (el repositorio ocupa 0,7 GB) y por su despliegue mediante ONNX cuantizado en WebAssembly/WebGPU. Cubre 1.095 tipos de objetos (animales, personajes, vehículos, arquitectura, instrumentos, herramientas, deportes, comida, mobiliario, tecnología y naturaleza) y 24 relaciones espaciales y dinámicas, lo que lo convierte en una herramienta muy específica para generación de escenas 3D asistida por IA en el cliente.

Es relevante ahora porque demuestra un caso práctico de IA generativa ejecutada íntegramente en el navegador sin conexión, con licencia Apache-2.0 y un enfoque de dominio muy acotado que reduce los requisitos de cómputo frente a modelos generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (encoder-decoder exportado a ONNX) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (encoder_int8.onnx, decoder_int8.onnx) y FP32 (encoder_fp32.onnx, decoder_fp32.onnx) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (INT8 y FP32), PyTorch (.pt), tokenizer.json |

## Arquitectura y entrenamiento

El modelo se distribuye como un par encoder-decoder exportado a ONNX, con variantes cuantizadas a INT8 para su ejecución en navegador mediante WebAssembly y WebGPU, y variantes en FP32 para mayor precisión. También se ofrece el checkpoint nativo en PyTorch (`planner_v3.pt`) para ejecución en CPU o GPU. No se ha publicado información sobre el número de parámetros, la composición del dataset de entrenamiento ni si se emplearon técnicas de RLHF o DPO.

La información disponible indica que el modelo ha sido diseñado específicamente para la tarea de planificación de escenas 3D: genera planes estructurados que incluyen colocación de objetos, relaciones espaciales y dinámicas, paletas de color, iluminación y encuadre de cámara. Incorpora control de temperatura (valor por defecto 0,6) que introduce variabilidad en los planes generados para un mismo prompt preservando los detalles especificados por el usuario. El repositorio incluye un `report.json` con métricas de evaluación y benchmarks de paridad, aunque no se han detallado sus cifras en la información proporcionada.

## Capacidades

- Generación de planes de escena 3D estructurados a partir de prompts en texto libre.
- Cobertura de 1.095 tipos de objetos en categorías como animales, personajes, vehículos, arquitectura, instrumentos, herramientas, deportes, comida, mobiliario, tecnología y naturaleza.
- Modelado de 24 relaciones espaciales y dinámicas: montar (singular y plural), perseguir, seguir, huir, rodear, hablar, entregar, transportar, sostener, apilar, apoyar y formaciones en grupo o fila.
- Control de temperatura para variar disposición de escena, paletas, iluminación y encuadre de cámara preservando los detalles del usuario.
- Ejecución 100 % offline en el navegador mediante ONNX WebAssembly/WebGPU.
- No se ha documentado soporte de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Previsualización rápida de escenas 3D en el navegador: un usuario escribe una descripción y obtiene un plan de escena utilizable directamente en ModCluster 3D Video Studio sin conexión a Internet, gracias al runtime ONNX INT8.
- Herramienta educativa offline en aulas: al ejecutarse íntegramente en el cliente, permite a estudiantes generar escenas 3D descriptivas en equipos sin GPU dedicada ni acceso a servicios en la nube.
- Prototipado de guiones cinematográficos: las descripciones detalladas de tipo cinematográfico se traducen en planes con encuadre de cámara, iluminación y paleta, útiles para previsualizar secuencias antes de producir.
- Generación de variaciones controladas: el control de temperatura (0,6 por defecto) permite obtener múltiples disposiciones de una misma escena preservando los elementos fijados por el usuario, útil para explorar alternativas de composición.
- Aplicaciones de storytelling interactivo: la cobertura de 24 relaciones dinámicas (persecuciones, huidas, monturas) permite construir escenas narrativas con movimiento entre personajes y objetos.
- Demos y prototipos web sin backend: la licencia Apache-2.0 y el formato ONNX facilitan integrar el planificador en aplicaciones web estáticas o PWA sin infraestructura de servidor.
- Filtrado y validación de prompts: al generar planes estructurados con objetos y relaciones tipificados, puede emplearse para comprobar si una descripción es representable dentro del catálogo de 1.095 objetos y 24 relaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye un fichero `report.json` con métricas de evaluación y benchmarks de paridad, pero sus cifras no se han detallado en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,7 GB en total, lo que sugiere que la variante INT8 puede ejecutarse en memoria modesta, pero no se han publicado cifras oficiales.
- GPU recomendadas: no disponible.
- Ejecución en GPU de consumo: el modelo está diseñado para ejecutarse en navegador con WebGPU, por lo que en principio es compatible con GPUs de consumo modernas, aunque no se han publicado requisitos mínimos concretos.
- Opciones de despliegue: runtime ONNX en navegador (WebAssembly/WebGPU); checkpoint PyTorch `planner_v3.pt` para ejecución nativa en CPU o GPU.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se ha proporcionado información sobre modelos comparables en la misma categoría (planificadores de escenas 3D en navegador o modelos especializados en planificación de mundos 3D).

## Limitaciones y advertencias

- El modelo está especializado en una tarea muy concreta (planificación de escenas 3D para ModCluster 3D Video Studio) y no es un modelo de propósito general.
- No se han publicado datos sobre sesgos, idiomas soportados ni evaluación cualitativa de las salidas.
- Al ser un modelo generativo, existe riesgo de alucinación en la planificación: podría proponer combinaciones de objetos o relaciones inconsistentes, aunque el catálogo cerrado de 1.095 objetos y 24 relaciones acota el espacio de salida.
- La longitud de contexto no está documentada, lo que limita saber qué prompts largos o descripciones cinematográficas complejas puede procesar.
- La licencia Apache-2.0 permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar los términos del proyecto ModCluster 3D Video Studio si se integra en productos derivados.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria ni casos de producción documentados.
- No se ha publicado información sobre el proceso de entrenamiento, lo que dificulta evaluar la fiabilidad de las salidas en dominios específicos.

## Enlaces

- Hugging Face: https://huggingface.co/davolu/modcluster-3d-world-planner-v3
