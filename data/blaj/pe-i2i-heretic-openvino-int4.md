# blaj/PE-I2I-Heretic-OpenVINO-INT4

## Resumen

PE-I2I Heretic OpenVINO INT4 es una conversion a formato OpenVINO con compresion de pesos INT4 del checkpoint darrellbest/Qwen-Image-2.1-PE-I2I-Heretic, a su vez derivado de la familia Qwen-Image 2.1. El autor, blaj, publica el modelo como artefacto listo para inferencia en hardware Intel mediante OpenVINO GenAI, con el objetivo de reducir el coste de despliegue en GPU integradas o aceleradores Intel. El repositorio ocupa 6,1 GB y esta etiquetado como image-text-to-text con pipeline conversacional.

La funcion del modelo no es generar imagenes, sino reescribir instrucciones de edicion de imagen (prompt rewriting) en formato JSON condicionado por imagenes de referencia. Segun la model card, el modelo procesa una instruccion de edicion junto con referencias visuales y devuelve un JSON de edicion valido que preserva los elementos indicados (por ejemplo, mantener un cuadrado rojo o azul y anadir un borde negro). Esta validado con OpenVINO GenAI nightly sobre GPU Intel con KV cache en FP16.

La relevancia actual es doble: por un lado, demuestra un flujo de conversion reproducible (verificacion SHA-256 de los shards de origen, normalizacion de la configuracion) hacia INT4 para OpenVINO; por otro, la licencia qwen-research restringe el uso a investigacion y evaluacion, lo que limita su adopcion en produccion comercial. No se dispone de datos publicos de idiomas, benchmarks ni parametros en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Qwen-Image 2.1; no se detalla en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (compresion de pesos via Optimum Intel); KV cache en FP16 en la validacion |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (etiqueta license: other, license_name: qwen-research) |
| Formato de pesos | OpenVINO (IR); modelo base en safetensors, no incluido en este repo |
| Tamano del repositorio | 6,1 GB |
| Libreria de inferencia | OpenVINO GenAI (nightly en la validacion) |
| Pipeline | image-text-to-text |
| Modelo base | darrellbest/Qwen-Image-2.1-PE-I2I-Heretic |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base mas alla de su pertenencia a la familia Qwen-Image 2.1 y de su proposito como reescritor de instrucciones de edicion condicionado por imagenes. No se especifican el numero de capas, la dimension oculta, el mecanismo de atencion ni si incorpora componentes multimodales especificos (vision encoder, proyector, etc.). Tampoco se detallan los datos de entrenamiento, el volumen de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO.

El proceso de construccion si esta documentado parcialmente: la conversion se realizo con Optimum Intel aplicando compresion de pesos INT4 sobre el checkpoint de darrellbest, verificando la integridad de los shards de origen mediante SHA-256 y normalizando a cero un valor nulo en el recuento de capas MTP (multi-token prediction) de la configuracion de staging. La configuracion OpenVINO resultante elimina la ruta local de staging. La validacion se ejecuto con OpenVINO GenAI nightly sobre GPU Intel con KV cache en FP16, obteniendo JSON de edicion valido para dos referencias visuales; el autor aclara explicitamente que esto valida la ruta de reescritura, no el comportamiento de rechazo (refusal).

## Capacidades

- Reescritura de instrucciones de edicion de imagen: transforma una peticion en lenguaje natural en un JSON de edicion estructurado y condicionado por imagenes de referencia.
- Condicionamiento visual: procesa imagenes de referencia y preserva elementos concretos indicados en la instruccion (por ejemplo, mantener el color de un objeto y anadir un borde).
- Salida estructurada en JSON: el resultado es un objeto de edicion interpretable por un pipeline posterior de renderizado.
- Conversacion multimodal: el pipeline declarado es image-text-to-text con modo conversacional.
- Requiere un system prompt especifico incluido en el repositorio; sin el, el comportamiento no esta garantizado.
- No genera ni renderiza imagenes: solo produce la instruccion de edicion reescrita.
- Soporte de tool calling, agentes, modo thinking, audio o vision general: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Preprocesado de pipelines de edicion de imagen: el modelo actua como etapa intermedia que convierte peticiones ambiguas de usuario en JSON de edicion explicito, que despues consume un modelo de difusion o un editor grafico. Encaja porque su salida esta estructurada y condicionada por las referencias.
- Prototipado de asistentes de edicion fotografica: en un editor con interfaz conversacional, el modelo reescribe "ponle un borde negro al cuadrado rojo" en una operacion JSON que preserva el objeto referenciado.
- Investigacion sobre prompt rewriting multimodal: sirve como banco de pruebas para estudiar como modelos derivados de Qwen-Image interpretan instrucciones de edicion con referencias visuales multiples.
- Evaluacion de cuantizacion INT4 en OpenVINO: util para medir la degradacion de calidad de la reescritura al pasar de FP16 a INT4 sobre GPU Intel, comparando salidas JSON.
- Despliegue en hardware Intel de bajo consumo: al estar en formato OpenVINO INT4 y ocupar 6,1 GB, permite ejecutar el flujo en GPU integradas Intel o aceleradores dedicados donde un checkpoint en FP16 no cabria.
- Generacion automatizada de datasets de edicion: el modelo puede reescribir en lote instrucciones de edicion para construir pares instruccion-JSON usados en el entrenamiento de otros sistemas.
- Validacion de integridad en pipelines MLOps: el flujo de conversion documentado (SHA-256, normalizacion de configuracion) sirve de plantilla para auditar conversiones de otros checkpoints a OpenVINO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion descrita es cualitativa: con OpenVINO GenAI nightly sobre GPU Intel y KV cache FP16, el modelo genero JSON de edicion valido para dos referencias (preservar un cuadrado rojo o azul y solicitar un borde negro). No se aportan metricas de latencia, throughput ni puntuaciones en MMLU, HumanEval, GSM8K u otros conjuntos.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 6,1 GB en INT4; a ello hay que sumar la KV cache en FP16 y las activaciones, por lo que se recomienda reservar al menos 8-10 GB de memoria de dispositivo, aunque la cifra exacta no esta publicada.
- GPU recomendadas: GPU Intel (la validacion se realizo sobre GPU Intel con OpenVINO GenAI nightly); no se documenta soporte para A100, H100 ni RTX 4090 en la informacion disponible.
- GPU de consumo: por tamano, el modelo podria caber en GPUs integradas Intel recientes y en tarjetas discretas con 8 GB o mas, pero no hay confirmacion oficial.
- Opciones de despliegue: OpenVINO GenAI (libreria declarada) y Optimum Intel para la conversion; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de reescritura de instrucciones de edicion, por lo que no es posible establecer una comparacion rigurosa con parametros, contexto, benchmarks y licencia.

## Limitaciones y advertencias

- Licencia qwen-research: restringe el uso a investigacion o evaluacion; no apta para produccion comercial sin autorizacion adicional.
- El modelo no renderiza imagenes: solo reescribe instrucciones de edicion; requiere un pipeline de generacion posterior.
- Requiere el system prompt incluido; su omision puede degradar o invalidar la salida.
- La validacion cubierta es limitada (dos referencias) y el propio autor aclara que no evalua el comportamiento de rechazo ante peticiones problematicas.
- Riesgo de alucinacion en la salida JSON: no se documentan mecanismos de validacion estructural ni tasas de error.
- Idiomas soportados no declarados; se desconoce el comportamiento fuera del idioma o idiomas de entrenamiento.
- Sesgos conocidos: no disponibles.
- Dependencia de OpenVINO GenAI en version nightly durante la validacion, lo que implica posible inestabilidad de API.
- La cuantizacion INT4 puede introducir perdida de precision en la reescritura respecto al checkpoint original; no se han publicado mediciones.
- El repositorio no incluye los pesos en safetensors del modelo base, solo el artefacto OpenVINO.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blaj/PE-I2I-Heretic-OpenVINO-INT4
- Modelo base: https://huggingface.co/darrellbest/Qwen-Image-2.1-PE-I2I-Heretic
- Revision concreta del checkpoint base citada en la model card: https://huggingface.co/darrellbest/Qwen-Image-2.1-PE-I2I-Heretic/tree/0402e068524500b29633ccc4f85b90779fe73092
- Licencia (referenciada como LICENSE en el repositorio): https://huggingface.co/blaj/PE-I2I-Heretic-OpenVINO-INT4/blob/main/LICENSE
