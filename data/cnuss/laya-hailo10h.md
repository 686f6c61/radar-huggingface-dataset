# cnuss/laya-hailo10h

## Resumen

`cnuss/laya-hailo10h` es una compilación del modelo `convaiinnovations/laya` (revisión `ed6524f5ce8961e6b8dbd25004fa9b8ac8e80ec5`) para el acelerador Hailo-10H, publicada por el usuario cnuss. El modelo original no ha sido reentrenado: se trata de un artefacto de despliegue que empaqueta las 28 capas del encoder y las 2 capas de la cabeza de decisión compiladas con Hailo Dataflow Compiler 5.5.0, junto con los embeddings de palabras, el scorer, el tokenizador y la configuración, todo en un único fichero `laya-hailo10h.safetensors` de 0,8 GB.

La relevancia de esta variante es de infraestructura más que de modelado: permite ejecutar un modelo de clasificación de texto (pipeline `text-classification`) íntegramente sobre un Hailo-10H con HailoRT 5.5.0, sin GPU, mediante un servidor específico que expone `GET /health` y `POST /v1/systemone` para preguntas de tipo `choice`. El repositorio no aporta información sobre parámetros, contexto de entrenamiento, idiomas ni datos de evaluación; únicamente detalla el proceso de compilación y las restricciones de ejecución.

El modelo se publica bajo licencia Apache 2.0, lo que facilita su integración en productos comerciales, pero su uso está condicionado al hardware y al runtime indicados: los cargadores genéricos de safetensors pueden abrir el fichero, aunque no ejecutarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de 28 capas con cabeza de decisión de 2 capas (modelo base `convaiinnovations/laya`, compilado para Hailo-10H) |
| Parametros totales | No disponible (el repo ocupa 0,8 GB, pero no se publica el recuento de parámetros) |
| Parametros activos | No aplicable (no se indica que sea MoE) |
| Longitud de contexto | 256 tokens fijos de entrada; las secuencias más largas se truncan |
| Tipos de cuantizacion | 8 bits para las capas compiladas; 16 bits en las sumas residuales y normalizaciones |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetado (capas compiladas, embeddings, scorer, tokenizador y ajustes en un único fichero) |

## Arquitectura y entrenamiento

El artefacto no introduce entrenamiento adicional: parte de `convaiinnovations/laya` en la revisión `ed6524f5ce8961e6b8dbd25004fa9b8ac8e80ec5` y aplica una compilación con Hailo Dataflow Compiler 5.5.0 sobre las 28 capas del encoder y las 2 capas de la cabeza de decisión. La cuantización resultante es de 8 bits en las capas compiladas, manteniendo sumas residuales y normalizaciones en 16 bits para preservar precisión en los puntos más sensibles del grafo. La entrada queda fijada a 256 tokens, por lo que cualquier estado o texto más largo se recorta antes de la inferencia.

No se han publicado en la información disponible datos sobre el corpus de entrenamiento del modelo base, el número de tokens vistos, la composición del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO. La única innovación documentada es de despliegue: la integración de todo el pipeline (capas compiladas, embeddings, scorer, tokenizador y ajustes) en un solo fichero safetensors consumible por el servidor `laya-hailo10h`.

## Capacidades

- Clasificación de texto mediante el pipeline `text-classification`.
- Respuesta a preguntas de tipo `choice` a través del endpoint `POST /v1/systemone`.
- Endpoint de salud `GET /health` para monitorización del servidor.
- Ejecución sobre acelerador Hailo-10H con HailoRT 5.5.0, sin GPU.
- Procesamiento de entradas de hasta 256 tokens (truncando el exceso).
- Tokenización integrada en el propio fichero de pesos.
- No se documentan capacidades de generación de texto libre, tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Clasificación de intenciones en asistentes de voz embebidos: el modelo responde a preguntas de tipo `choice` con hasta 256 tokens de entrada, un formato adecuado para etiquetar comandos o intenciones en dispositivos con Hailo-10H y sin GPU.
- Enrutado de consultas en atención al cliente: dado un mensaje del usuario, se selecciona una categoría predefinida para dirigirlo al departamento o flujo correspondiente, con latencia propia de un acelerador dedicado.
- Moderación de contenido en el borde: clasificación binaria o multiclase de textos cortos (comentarios, mensajes) directamente en el dispositivo, evitando enviar datos a la nube.
- Etiquetado de tickets y correos en back office: procesamiento por lotes de asuntos y primeras líneas (hasta 256 tokens) para asignar prioridad, categoría o cola de soporte.
- Detección de spam o fraude en formularios: clasificación de campos de texto cortos en un servidor con Hailo-10H, con el fichero único safetensors simplificando el despliegue.
- Filtrado previo en pipelines de datos: descarte o selección de registros antes de pasarlos a un modelo mayor, aprovechando la ejecución en hardware de bajo consumo.
- Clasificación de reseñas y encuestas: análisis de sentimiento o temática sobre textos breves en entornos con restricciones de energía y sin acceso a GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Acelerador Hailo-10H obligatorio; el modelo no se ejecuta en GPU ni en CPU con cargadores genéricos.
- Runtime HailoRT 5.5.0 y compilación con Hailo Dataflow Compiler 5.5.0.
- Servidor específico `laya-hailo10h` para cargar el fichero y exponer los endpoints.
- Repositorio de 0,8 GB, que incluye capas compiladas, embeddings, scorer, tokenizador y ajustes.
- No cabe en GPU de consumo: el formato compilado no es ejecutable por vLLM, llama.cpp, Ollama ni TGI.
- Comando de arranque documentado: `laya-hailo10h --model laya-hailo10h.safetensors --port 8080`.
- Latencia y throughput: no disponibles.
- Integridad del fichero verificable con SHA-256 `66eb06e286059274c3886ca7aabad802b76af22af9896c53f14ecc27c50fbf09`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Ejecucion |
|---|---|---|---|---|---|
| `cnuss/laya-hailo10h` | No disponible | 256 tokens (fijo) | Safetensors compilado para Hailo-10H | Apache 2.0 | Solo Hailo-10H con HailoRT 5.5.0 |
| `convaiinnovations/laya` | No disponible | No disponible | Pesos del modelo base | No disponible en la información proporcionada | Cargadores estándar del modelo base |
| Alternativas de clasificación de texto en hardware de borde | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El fichero `laya-hailo10h.safetensors` solo funciona con el servidor `laya-hailo10h`, HailoRT 5.5.0 y un Hailo-10H; los cargadores genéricos de safetensors pueden abrirlo pero no ejecutarlo.
- La entrada está fijada a 256 tokens y los textos más largos se truncan, lo que puede eliminar información relevante en documentos extensos.
- La cuantización a 8 bits en las capas compiladas puede degradar ligeramente la precisión frente al modelo base; no se publican métricas que lo cuantifiquen.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación más allá de lo propio de un clasificador.
- El endpoint expuesto (`/v1/systemone`) está orientado a preguntas de tipo `choice`; no debe asumirse compatibilidad con APIs de chat o generación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria publicada.
- Aunque la licencia es Apache 2.0, el uso en producción queda condicionado a la disponibilidad de hardware Hailo-10H y del runtime en la versión exacta indicada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cnuss/laya-hailo10h
- Modelo base: https://huggingface.co/convaiinnovations/laya
- Revisión del modelo base: `ed6524f5ce8961e6b8dbd25004fa9b8ac8e80ec5`
