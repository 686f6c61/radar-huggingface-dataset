# Chungulus/Qwen4-35B-A3B-MLX-oQ4e-MTP

## Resumen

Qwen4-35B-A3B-MLX-oQ4e-MTP es una cuantizacion en 4 bits del modelo Qwen4-35B-A3B de Alibaba Qwen, empaquetada en formato MLX por el usuario Chungulus mediante el cuantizador en streaming oMLX. El modelo base es un Mixture-of-Experts (MoE) multimodal de tipo image-text-to-text, con 56.823.261.843 parametros totales segun el inventario de safetensors del repositorio y etiquetado comercialmente como 35B-A3B (35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura estandar de la familia). Esta version conserva la cabeza MTP (multi-token prediction) nativa, lo que permite decodificacion especulativa integrada cuando se carga con el runtime oMLX con soporte para Qwen4.

La relevancia de esta ficha es doble. Por un lado, documenta una de las primeras conversiones cuantizadas de la familia Qwen4 publicadas en Hugging Face, lo que la convierte en referencia temprana para quienes quieran ejecutar el modelo en hardware Apple Silicon. Por otro, ilustra el ecosistema de cuantizacion especifica para MLX, distinto del de GGUF o AWQ, con implicaciones directas sobre que runtimes pueden cargar los pesos y con que precision por tensor.

El repositorio tiene 35,2 GB, licencia Apache 2.0 heredada del modelo base y pipeline image-text-to-text, lo que confirma capacidades multimodales (entrada de imagen y texto). La model card es muy escueta: no detalla composicion del dataset, idiomas soportados ni resultados de evaluacion, por lo que buena parte de las especificaciones tecnicas de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer multimodal, con cabeza MTP (multi-token prediction) |
| Parametros totales | 56.823.261.843 (inventario safetensors); etiquetado comercial 35B-A3B |
| Parametros activos | 3.000 millones (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (esquema oQ4e-MTP del cuantizador oMLX, precision por tensor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture-of-Experts y capacidad multimodal image-text-to-text. La nomenclatura A3B indica que, de los aproximadamente 35.000 millones de parametros del modelo original, solo unos 3.000 millones se activan por token durante la inferencia, lo que reduce el coste computacional manteniendo una capacidad de representacion cercana a la de un modelo denso de mayor tamano. El inventario de safetensors del repositorio cuantizado refleja 56.823.261.843 parametros, cifra superior a la del etiquetado comercial, probablemente por incluir el encoder visual, embeddings y cabezas auxiliares ademas de los expertos.

La innovacion tecnica destacable de esta conversion concreta es la conservacion de la cabeza MTP (multi-token prediction) nativa. La MTP permite al modelo predecir varios tokens futuros en un solo paso, lo que habilita decodificacion especulativa interna y mejora el throughput en generacion autoregresiva. Segun la model card, para aprovechar esta capacidad es necesario cargar el modelo con oMLX, el runtime con soporte para Qwen4 que reconoce la cabeza MTP integrada. La cuantizacion oQ4e-MTP aplica precision de 4 bits por tensor de forma selectiva, segun se detalla en la configuracion del modelo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el tag conversational del repositorio.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), lo que habilita tareas de vision-lenguaje como descripcion de imagenes, VQA o extraccion de informacion de documentos visuales.
- Razonamiento y generacion de codigo: capacidades esperables en la familia Qwen4, aunque no verificadas en la informacion disponible.
- Cabeza MTP para decodificacion especulativa, que acelera la generacion cuando se usa con oMLX.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible; la model card no lista idiomas.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantizacion en 4 bits permiten ejecutar un MoE multimodal de gran tamano en Macs con memoria unificada amplia, usando oMLX como runtime. Es el caso de uso principal de esta conversion.
- Analisis de documentos con imagen: al ser image-text-to-text, puede procesar capturas, escaneos o diagramas junto a instrucciones textuales para extraer datos estructurados, resumir contenido visual o responder preguntas sobre el documento.
- Asistentes conversacionales de larga duracion: la arquitectura MoE reduce el coste por token activo, lo que abarata mantener sesiones multi-turno con historial extenso en hardware de sobremesa.
- Prototipado de pipelines multimodales: util para investigadores que quieran validar flujos de vision-lenguaje en local antes de desplegarlos en infraestructura de servidor, sin depender de APIs externas.
- Generacion asistida por computacion con decodificacion especulativa: la cabeza MTP permite acelerar la generacion en tareas de codigo o texto largo cuando el runtime la explota, reduciendo la latencia percibida.
- Experimentacion con cuantizacion selectiva: el esquema oQ4e con precision por tensor sirve como caso de estudio para medir el impacto de la cuantizacion mixta en calidad y velocidad frente a cuantizaciones uniformes.
- Educacion e investigacion en modelos MoE: permite estudiar el comportamiento de un MoE multimodal de 35B en un equipo personal, algo inviable con los pesos en bf16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 35,2 GB en 4 bits, por lo que se necesita al menos esa cantidad de memoria libre mas overhead del runtime. En la practica, un Mac con 48 GB o 64 GB de memoria unificada es el minimo razonable; con 36 GB el margen es muy ajustado.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M2 Max, M2 Ultra, M3 Max, M3 Ultra, M4 Max). No es compatible de forma nativa con CUDA, ya que el formato es MLX.
- Cabe en GPU consumer: si, en el sentido de que cabe en equipos Apple consumer de gama alta con memoria unificada suficiente; no en GPUs NVIDIA consumer con 24 GB o menos.
- Opciones de despliegue: oMLX (runtime recomendado por el autor, necesario para la cabeza MTP); otros runtimes MLX compatibles con Qwen4 pueden cargar los pesos, pero sin garantia de explotar la MTP.
- Latencia y throughput: no disponibles. La decodificacion especulativa via MTP deberia mejorar el throughput frente a una generacion autoregresiva estandar, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-oQ4e-MTP (este) | 56,8B totales / 3B activos (etiquetado 35B-A3B) | no disponible | safetensors MLX 4 bits | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | no disponible | safetensors bf16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen4-35B-A3B (GGUF, AWQ) | 35B-A3B | no disponible | GGUF / safetensors | Apache 2.0 | Segun publicacion de terceros |

La comparativa se limita al modelo base y a otras conversiones del mismo modelo, ya que no se dispone de datos de rendimiento de alternativas de la misma categoria en la informacion proporcionada. La diferencia clave frente al base es el formato MLX en 4 bits y la conservacion de la MTP; frente a conversiones GGUF, la ventaja es la integracion con el ecosistema Apple Silicon y la desventaja es la falta de portabilidad a otros runtimes.

## Limitaciones y advertencias

- La cuantizacion en 4 bits introduce perdida de calidad respecto al modelo base en bf16; el impacto concreto no esta documentado en la model card.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica ausencia de validacion comunitaria. Conviene tratar la conversion como no auditada por terceros.
- La model card no documenta sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base; se heredan los riesgos del Qwen4-35B-A3B original, que no se detallan aqui.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento adecuado en castellano sin evaluacion previa.
- La cabeza MTP solo se aprovecha con oMLX; en otros runtimes los pesos pueden cargarse pero sin la aceleracion por decodificacion especulativa, y existe riesgo de incompatibilidad con la configuracion por tensor.
- Licencia Apache 2.0 permite uso comercial, pero el autor remite a `LICENSE` para los terminos de redistribucion; conviene verificar la cadena de atribucion al modelo base.
- El pipeline image-text-to-text requiere gestionar entradas de imagen, lo que anade complejidad de preprocesado y consumo de memoria frente a un modelo solo de texto.
- Al ser una conversion de diciembre de 2026 sobre un modelo base reciente, la documentacion y el soporte de la comunidad pueden ser escasos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-MLX-oQ4e-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del modelo base usada: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Pagina del autor en Hugging Face: https://huggingface.co/Chungulus
