# ideaplexa/lfm25-350m-r3-q8-gguf

## Resumen

El modelo `ideaplexa/lfm25-350m-r3-q8-gguf` es un derivado del modelo base de Liquid AI `LiquidAI/LFM2.5-350M`, publicado por el usuario IdeaPlexa. Se trata de un ajuste fino con adaptador fusionado y posteriormente cuantizado a Q8_0 en formato GGUF, orientado a una tarea muy concreta: la limpieza o edicion de texto local con salvaguardas. No es el modelo original de Liquid AI y no cuenta con aval del autor upstream.

Con 354.483.968 parametros y un repositorio de 0,4 GB, el modelo esta pensado para ejecucion local en entornos con recursos limitados. El autor declara explicitamente que no es un modelo de reconocimiento de voz y que los pesos por si solos no garantizan ediciones que preserven el significado; se requiere validacion a nivel de aplicacion.

Su relevancia actual reside en que ejemplifica el ecosistema de derivados cuantizados de modelos pequenos para tareas de edicion de texto en local, aunque con condiciones de licencia restrictivas y sin datos publicados de benchmarks ni de composicion del conjunto de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM2.5-350M; arquitectura concreta no detallada en la informacion proporcionada) |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0), con limitacion de uso comercial |
| Formato de pesos | GGUF (`r3-q8.gguf`, 379.220.512 bytes) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `LiquidAI/LFM2.5-350M` (tipo de transformer, mecanismo de atencion, etc.). Lo que si se especifica es el proceso de derivacion: el modelo fue ajustado fino, fusionado con su adaptador y convertido a GGUF cuantizado en Q8_0. Se anadio metadatos de modificacion destacados al GGUF sin alterar el payload de tensores.

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas como RLHF o DPO. Tampoco se incluye receta de reproduccion ni datos de entrenamiento en el repositorio. La calificacion del modelo se realizo con llama.cpp b12359 (commit `b1b770d90d94cad9e9ea5b993bdbc383a522fb28`) y guardas de salida a nivel de aplicacion.

Una condicion tecnica destacable es que la configuracion calificada prohibe la generacion del token ID 2 (`<|endoftext|>`). El vocabulario nativo reporta IDs de fin de generacion `[2, 7]`, pero la configuracion calificada hace que solo el ID 7 (`<|im_end|>`) sea alcanzable como parada generada. El archivo por si solo no impone esa prohibicion; el consumidor debe aplicarla explicitamente y gestionar la terminacion por presupuesto de tokens de forma separada.

## Capacidades

- Edicion y limpieza de texto local con salvaguardas (tarea principal declarada).
- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Edicion de texto (`text-editing`).
- No es un modelo de reconocimiento de voz.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo pensamiento, vision, audio): no disponible.

## Casos de uso

- Limpieza de texto local en aplicaciones de escritorio: el modelo puede integrarse en herramientas de edicion para normalizar, corregir o reformatear texto introducido por el usuario, ejecutandose en local gracias a su tamano reducido (354M parametros, 0,4 GB en Q8).
- Preprocesado de entradas en pipelines de datos: puede usarse como paso previo para limpiar texto antes de alimentar a un modelo mayor, con la precaucion de validar que las ediciones no alteren el significado.
- Correccion ortografica y de formato en documentos: adecuado para tareas acotadas donde se requiere baja latencia y ejecucion sin conexion, siempre con validacion de salida y fallback al texto original.
- Prototipado de asistentes conversacionales ligeros: la etiqueta `conversational` y el formato GGUF permiten desplegarlo en entornos de prueba con llama.cpp u Ollama para experimentar con dialogos de baja complejidad.
- Filtrado y saneado de texto en entornos con restricciones de privacidad: al ejecutarse localmente, evita enviar datos sensibles a servicios externos, aunque la licencia impone condiciones de uso comercial.
- Educacion e investigacion sobre derivados cuantizados: sirve como ejemplo de flujo de ajuste fino, fusion de adaptador y cuantizacion GGUF para estudiar el ecosistema de modelos pequenos.
- Integracion en pipelines de CI/CD para normalizacion de cadenas: puede emplearse en tareas deterministas de limpieza de texto en scripts, con guardas de salida que rechacen ediciones que cambien el significado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB para los pesos en Q8_0; con overhead de contexto y runtime, el consumo real sera algo superior (estimacion basada en el tamano del archivo, no confirmada por el autor).
- GPU recomendadas: no disponible; por el tamano del modelo, cualquier GPU consumer moderna es suficiente.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 1-2 GB de VRAM disponible, e incluso en CPU.
- Opciones de despliegue: llama.cpp (calificado con b12359, commit `b1b770d90d94cad9e9ea5b993bdbc383a522fb28`); otros runtimes GGUF como Ollama o servidores compatibles con GGUF no estan confirmados en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ideaplexa/lfm25-350m-r3-q8-gguf | 354.483.968 | no disponible | GGUF Q8_0 | LFM Open License v1.0 (limitacion comercial) | Derivado ajustado para limpieza de texto |
| LiquidAI/LFM2.5-350M | no disponible | no disponible | no disponible | LFM Open License v1.0 | Modelo base original de Liquid AI |
| Alternativas de ~350M en GGUF | no disponible | no disponible | GGUF | variable | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a los datos disponibles del modelo base y del derivado.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion y edicion incorrecta: el autor advierte explicitamente de que los pesos por si solos no garantizan ediciones que preserven el significado; las salidas pueden cambiar el sentido o no seguir instrucciones. Se recomienda validacion y fallback al texto original cuando una edicion sea rechazada.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: la LFM Open License v1.0 no es una licencia comercial sin restricciones; los derechos comerciales estan sujetos a un umbral de ingresos anuales de 10 millones de dolares y a la definicion de Entidad Legal, incluidas entidades bajo control comun. Estas condiciones aplican a los pesos derivados y a sus usuarios; la distribucion por IdeaPlexa no las exime. Leer la licencia completa antes de usar o redistribuir.
- Condicion de runtime obligatoria: la configuracion calificada prohibe la generacion del token ID 2 (`<|endoftext|>`); solo el ID 7 (`<|im_end|>`) debe ser alcanzable como parada generada. El archivo no impone esa prohibicion por si solo; el consumidor debe aplicarla explicitamente y gestionar la terminacion por presupuesto de tokens.
- Paridad de EOS nativa para runtimes arbitrarios o configuraciones por defecto del consumidor: no reclamada.
- No es un modelo de reconocimiento de voz.
- No se incluyen datos de entrenamiento ni receta de reproduccion en el repositorio.
- Se debe conservar la licencia suministrada y el aviso de pesos modificados (`MODIFIED-WEIGHTS.txt`).

## Enlaces

- Hugging Face: https://huggingface.co/ideaplexa/lfm25-350m-r3-q8-gguf
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M/tree/9921cd4d82c0e3986887aa4b376f9446729ef8a3
- Licencia (LFM Open License v1.0): archivo `LICENSE` en el repositorio
- Aviso de pesos modificados: archivo `MODIFIED-WEIGHTS.txt` en el repositorio
- Sumas de verificacion: archivo `SHA256SUMS` en el repositorio
