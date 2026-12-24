# AmanoShizukikun/NSLM-2-300M-1224-GGUF

## Resumen
NSLM-2-300M-1224-GGUF es la version cuantizada en formato GGUF del modelo de lenguaje NSLM-2-300M-1224, desarrollado por AmanoShizukikun. Se trata de un modelo de generacion de texto y conversacion de aproximadamente 304,5 millones de parametros, orientado a chino tradicional, ingles y japones, y distribuido bajo licencia Apache-2.0. El repositorio incluye dos ficheros: una cuantizacion Q8_0 con embeddings en F16 (357 MB) y una version F16 (611 MB).

Su relevancia practica reside en que permite ejecutar inferencia local en equipos modestos, incluidos CPU, GPU integradas mediante Vulkan y GPU dedicadas, a traves de la aplicacion NS-LM para Windows, la WebUI NSLM-2 o una compilacion parcheada de llama.cpp. El punto critico es que la arquitectura es personalizada (`nslm`) y no es compatible con llama.cpp estandar, por lo que requiere aplicar un patch concreto para cargar los pesos GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion local/global, value residual y compuertas de salida por cabeza (arquitectura personalizada `nslm`) |
| Parametros totales | 304.533.527 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (embeddings F16) y F16 |
| Idiomas soportados | Chino (tradicional), ingles y japones |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura transformer propia denominada `nslm`, con mecanismos de atencion local y global combinados, value residual y compuertas de salida por cabeza. Esta arquitectura no coincide con la estandar de llama.cpp, lo que obliga a aplicar `apps/nslm-app/llama/nslm.patch` sobre llama.cpp b12986 y compilar con `scripts/build-llama.ps1`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO ni otras tecnicas de alineacion en la informacion proporcionada. La model card remite a la pagina del modelo base (`AmanoShizukikun/NSLM-2-300M-1224`) para obtener detalles de entrenamiento, evaluacion y limitaciones.

## Capacidades
- Generacion de texto y conversacion multi-turno con plantilla de chat propia (`chat_template.jinja`, formato `nslm-chat/1.1`).
- Soporte de herramientas mediante el fichero `capabilities.json`, que describe la tabla de herramientas aprendida por el modelo y permite a la capa de despliegue decidir si habilita el uso de herramientas.
- Capacidad multilingue en chino tradicional, ingles y japones.
- Inferencia local en CPU, GPU integrada (Vulkan) y GPU dedicada mediante las aplicaciones oficiales.
- Compatible con endpoints siempre que se utilice un runtime capaz de cargar la arquitectura `nslm`.
- No consta soporte de vision, audio ni modo de razonamiento explicito.

## Casos de uso
- Asistente conversacional local en escritorio Windows: la aplicacion NS-LM permite descargar el modelo Q8_0 (357 MB) y alternar entre CPU, GPU integrada y GPU dedicada, adecuado para usuarios que necesitan privacidad sin conexion a la nube.
- Generacion de texto en chino tradicional para aplicaciones de escritorio o herramientas editoriales, aprovechando el enfasis del modelo en variantes tradicionales frente a simplificadas.
- Chatbot ligero en japones o ingles integrado en una WebUI local sobre GPU integrada, reduciendo la dependencia de servicios externos.
- Prototipado de agentes con uso de herramientas: `capabilities.json` permite que el entorno de despliegue determine que herramientas puede invocar el modelo en flujos de varios pasos.
- Despliegue en entornos con recursos muy limitados (portatiles sin GPU dedicada, mini-PC, Raspberry Pi con recursos suficientes) gracias al tamano del fichero Q8_0 y su ejecucion por CPU.
- Evaluacion academica de arquitecturas experimentales de atencion local/global y value residual en un modelo de 300M parametros, comparando la fidelidad de la cuantizacion Q8_0 (99,2% de coincidencia con fp32 en 384 posiciones de 12 conversaciones) frente a F16.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo reportado es la coincidencia de siguiente token frente a fp32: 99,2% para Q8_0 (medida sobre 384 posiciones de 12 conversaciones) y 100% para F16.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 357 MB para Q8_0 y 611 MB para F16, mas la memoria de trabajo del runtime (KV cache y buffers).
- Cabe en CPU sin GPU, en GPU integradas con soporte Vulkan y en cualquier GPU de consumo con al menos 1 GB de VRAM libre (por ejemplo, GTX 1650, RTX 3050, RX 6600 o superiores).
- Despliegue recomendado mediante la aplicacion NS-LM (Windows), la WebUI NSLM-2 o llama.cpp con el patch `nslm.patch` compilado sobre la base b12986.
- No es compatible con distribuciones estandar de llama.cpp, Ollama ni vLLM sin adaptacion previa, porque la arquitectura `nslm` no esta integrada en esos runtimes.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No se dispone de datos suficientes para comparar con alternativas concretas en cuanto a benchmarks, contexto o rendimiento. Como referencia de categoria, el modelo se situa en la franja de modelos de 300M parametros con soporte multilingue y licencia permisiva, pero no se han publicado tablas comparativas en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NSLM-2-300M-1224-GGUF | 304,5M | No disponible | Apache-2.0 | GGUF (Q8_0, F16) | Arquitectura `nslm` personalizada, requiere patch de llama.cpp |
| Alternativas de ~300M | No disponible | No disponible | No disponible | No disponible | No se aportan datos comparativos |

## Limitaciones y advertencias
- El modelo esta marcado con la etiqueta `not-for-all-audiences`, lo que advierte de que puede generar contenido no apto para todos los publicos; se recomienda filtrado y revision antes de exponerlo a usuarios finales.
- Al tratarse de un modelo de 300M parametros es esperable un riesgo elevado de alucinacion y de incoherencias en conversaciones largas; no se han publicado evaluaciones que lo cuantifiquen.
- La arquitectura `nslm` no es compatible con llama.cpp estandar: cualquier integracion en produccion debe compilar el runtime parcheado o usar la aplicacion oficial.
- La longitud de contexto no esta documentada, por lo que no se debe asumir una ventana amplia en disenos de aplicaciones multi-turno.
- La cobertura linguistica se limita a chino tradicional, ingles y japones; no hay garantias para altre idiomas.
- Aunque la licencia Apache-2.0 permite uso comercial, el aviso `not-for-all-audiences` debe considerarse en el diseno de politicas de contenido.
- El modelo no ha sido evaluado con benchmarks publicos; su idoneidad para tareas concretas debe verificarse con pruebas propias.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/AmanoShizukikun/NSLM-2-300M-1224-GGUF
- Modelo base: https://huggingface.co/AmanoShizukikun/NSLM-2-300M-1224
- Repositorio GitHub (patch de llama.cpp y aplicacion): https://github.com/AmanoShizukikun/NSLM-2
