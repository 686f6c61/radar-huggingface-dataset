# cocotofficial/Qwen3.5-9B-CoCoT-SFT-final

## Resumen

Qwen3.5-9B-CoCoT-SFT-final es un ajuste fino (SFT) del modelo multimodal Qwen/Qwen3.5-9B, publicado por el usuario cocotofficial en Hugging Face. El checkpoint esta especializado en una tarea concreta de razonamiento espacial y generacion de codigo: a partir de una o varias imagenes y una pregunta, el modelo produce codigo de escenas Three.js y, en un segundo paso, puede leer tanto las imagenes como el codigo generado para responder a la pregunta del usuario.

El entrenamiento se realizo sobre 2.230 ejemplos de CoCoT durante cuatro epocas (140 actualizaciones), con un tamano de lote efectivo de 64, una tasa de aprendizaje maxima de 1e-5 y una planificacion coseno. Durante el ajuste se congelaron la torre de vision y el proyector multimodal, de modo que el aprendizaje se concentro en el decoder de lenguaje y en la generacion de razonamiento y codigo.

El modelo tiene 9.409.813.744 parametros (aproximadamente 9,4 mil millones) y se distribuye en BF16 con pesos en safetensors (18,8 GB de repositorio) bajo licencia Apache 2.0. Su relevancia radica en que aborda una tarea poco cubierta por los modelos generalistas: la traduccion de informacion visual a escenas 3D reproducibles en Three.js, con un flujo de dos etapas (generar codigo y luego razonar sobre el).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5, base Qwen/Qwen3.5-9B) con torre de vision y proyector multimodal congelados durante el SFT; detalles internos exactos no disponibles |
| Parametros totales | 9.409.813.744 (~9,4 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos publicados en BF16; no se documentan versiones GGUF u otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers; tamano del repositorio 18,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un modelo de la familia Qwen3.5 con capacidad de entrada imagen-texto (pipeline image-text-to-text). El ajuste fino mantiene congelados la torre de vision y el proyector multimodal, de forma que las actualizaciones se aplican unicamente al resto de la red. La funcion de perdida cubre la parte de razonamiento y el codigo generado. Las imagenes se procesan con el procesador nativo de Qwen sin un redimensionado previo adicional.

El conjunto de entrenamiento consta de 2.230 ejemplos CoCoT, entrenados durante cuatro epocas con 140 actualizaciones, lote efectivo de 64, learning rate maximo de 1e-5 y planificacion coseno. La model card indica que los resultados de evaluacion estan pendientes, por lo que no hay cifras de calidad publicadas. El autor recomienda usar el archivo `system-prompt.txt` incluido para el rol Coder, preservar el orden de las imagenes y habilitar el modo de razonamiento (etiquetas think) mediante la plantilla de chat de Qwen3.5.

## Capacidades

- Generacion de codigo Three.js a partir de imagenes y una pregunta de usuario (tarea principal del ajuste).
- Razonamiento multimodal en dos fases: primero genera la escena en codigo y despues puede leer las imagenes y el codigo producido para responder la pregunta.
- Capacidad de razonamiento explicito mediante etiquetas think, activada con la plantilla de chat de Qwen3.5.
- Entrada de multiples imagenes, manteniendo el orden original.
- Razonamiento espacial orientado a la reconstruccion de escenas 3D.
- Conversacion multi-turno (etiqueta "conversational" en la model card), aunque sin detalles sobre el formato exacto.
- Capacidades generales heredadas del modelo base Qwen3.5-9B (texto, vision); no se documentan especificamente tool calling, agentes ni audio en la informacion disponible.

## Casos de uso

- Prototipado rapido de escenas 3D para web: el modelo convierte una fotografia o captura en codigo Three.js que el desarrollador puede insertar en una pagina; es adecuado porque el SFT esta orientado exactamente a esa tarea.
- Educacion y visualizacion cientifica: a partir de diagramas o fotos de objetos, el modelo genera escenas 3D interactivas para explicar conceptos de fisica, geometria o arquitectura.
- Generacion asistida de contenido para tiendas online: convertir imagenes de producto en visores 3D basicos con Three.js para catalogos web.
- Razonamiento espacial visual en investigacion: como base para estudiar el razonamiento multimodal en dos etapas (generacion de codigo como intermediario) y comparar con modelos generalistas.
- Automatizacion de pruebas de renderizado web: generar escenas de prueba reproducibles a partir de imagenes de referencia para validar motores o pipelines de renderizado en navegador.
- Analisis de imagenes mediante codigo ejecutable: en lugar de una respuesta textual, el modelo puede producir codigo que reconstruya la escena y usarlo como representacion intermedia para responder preguntas sobre la disposicion de los objetos.
- Asistencia en pipelines de diseno grafico: convertir referencias visuales en codigo base que luego un disenador o desarrollador refina manualmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del autor indica explicitamente que los resultados de evaluacion estan pendientes.

## Requisitos de hardware

- Inferencia en BF16: 9.409.813.744 parametros requieren aproximadamente 18,8 GB solo para los pesos, mas memoria para activaciones y el procesador de vision; es necesario al menos una GPU con 24 GB de VRAM (como RTX 4090 o A10) y preferiblemente 40-80 GB para margen con imagenes de alta resolucion.
- GPU recomendadas: A100 40 GB y H100 80 GB para inferencia comoda en BF16; L40S o A6000 (48 GB) como alternativas de gama profesional.
- Consumer GPU: cabe en RTX 4090 (24 GB) en BF16 con margen limitado; en tarjetas de 16 GB solo seria viable con cuantizacion, que no se distribuye oficialmente en este repositorio.
- Opciones de despliegue: transformers (libreria indicada), vLLM si el modelo es compatible con la version correspondiente de Qwen3.5, y TGI; llama.cpp u Ollama requeririan conversiones a GGUF no 제공adas en el repositorio. El tag "endpoints_compatible" sugiere compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-CoCoT-SFT-final | ~9,4 mil millones | no disponible | Image-text-to-text con generacion de codigo Three.js | Apache 2.0 | Hugging Face (repositorio de 18,8 GB, 0 descargas) |
| Qwen/Qwen3.5-9B (base) | ~9,4 mil millones | no disponible | Multimodal generalista | no disponible en la informacion | Hugging Face |
| Otros modelos de generacion de escenas 3D desde imagen | no disponible | no disponible | Similares | no disponible | no disponible |

La comparativa con alternativas especializadas es limitada porque la informacion proporcionada solo describe el modelo base y este ajuste. El ajuste CoCoT se diferencia del base por su especializacion en generar codigo Three.js y razonar sobre el en dos fases.

## Limitaciones y advertencias

- El propio autor advierte que el codigo generado debe tratarse como no confiable y revisarse antes de ejecutarse; no debe pasarse directamente a un entorno de produccion sin inspeccion.
- No hay resultados de evaluacion publicados (pendientes), por lo que se desconocen el rendimiento real y las tasas de exito en tareas Three.js.
- El conjunto de entrenamiento es pequeno (2.230 ejemplos, 140 actualizaciones), lo que aumenta el riesgo de sobreajuste y de sobre-alucinacion en escenas fuera de la distribucion de entrenamiento.
- La torre de vision esta congelada, por lo que la calidad de la extraccion visual es la del modelo base y no se mejoro durante el SFT.
- La ventana de contexto y los idiomas soportados no estan documentados; el uso multilingue de calidad no esta garantizado.
- El autor requiere preservar el orden de las imagenes y usar un system prompt especifico (`system-prompt.txt`); ignorar estas instrucciones puede degradar los resultados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado ampliamente por la comunidad.
- La licencia Apache 2.0 permite uso comercial, aunque las condiciones del modelo base Qwen3.5-9B deberian verificarse en su propia model card.

## Enlaces

- Hugging Face: https://huggingface.co/cocotofficial/Qwen3.5-9B-CoCoT-SFT-final
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Archivo de prompt del sistema: disponible en el repositorio de Hugging Face del modelo (`system-prompt.txt`)
- No se encontraron papers, blogs, repositorios adicionales ni demos en la informacion disponible.
