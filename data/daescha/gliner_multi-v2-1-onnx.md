# daescha/gliner_multi-v2.1-onnx

## Resumen

`daescha/gliner_multi-v2.1-onnx` es una exportación a formato ONNX del modelo de reconocimiento de entidades nombradas (NER) `urchade/gliner_multi-v2.1`, publicado por el usuario `daescha` en Hugging Face el 24 de diciembre de 2026. El modelo original es un GLiNER (Generalist and Lightweight Model for Named Entity Recognition), una arquitectura basada en un encoder transformer tipo DeBERTa que permite extraer entidades de texto plano mediante prompts de etiquetas definidas en tiempo de inferencia, sin necesidad de entrenamiento específico por tipo de entidad.

La exportación se realizó con la librería `gliner==0.2.31` mediante su función `export_to_onnx()` en opset 19. El autor indica que las características de span se escriben mediante un scatter en una ranura final, de modo que el grafo resultante no contiene ningún nodo `NonZero`, lo que simplifica la ejecución en runtimes ONNX con soporte limitado de operadores dinámicos. Los ficheros del tokenizador se sitúan en la raíz del repositorio y el grafo en `onnx/model.onnx`, replicando el layout de `onnx-community/gliner_multi-v2.1`.

El modelo está pensado para integrarse en pipelines de detección de información sensible (PII), extracción de entidades en documentos y sistemas de anonimización en producción. El autor lo utiliza desde `presidio-go` a través de `hugot`, lo que sitúa esta exportación como un artefacto orientado a despliegues en Go y en entornos sin PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER sobre encoder transformer (base: `urchade/gliner_multi-v2.1`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en 1,2 GB; pesos ONNX) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (opset 19), grafo en `onnx/model.onnx`, tokenizador en la raíz |
| Tamano del repositorio | 1,2 GB |
| Libreria | onnx |
| Modelo base | `urchade/gliner_multi-v2.1` |
| Exportado con | `gliner==0.2.31`, `export_to_onnx()` |
| Entradas del grafo | `input_ids`, `attention_mask`, `words_mask`, `text_lengths`, `span_idx`, `span_mask` |
| Nodo NonZero en el grafo | no (las span features usan scatter a una ranura final) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GLiNER, que combina un encoder transformer bidireccional con un mecanismo de emparejamiento entre representaciones de spans de texto y representaciones de etiquetas de entidad definidas en tiempo de inferencia. Esto permite extraer entidades zero-shot sin reentrenar el modelo por cada nueva clase. Los detalles de arquitectura, número de parámetros y composición del dataset de entrenamiento del modelo base no están disponibles en la información proporcionada; el autor remite al repositorio `urchade/gliner_multi-v2.1`.

La exportación a ONNX se realizó con opset 19 y una transformación específica: las características de span se dispersan en una ranura final mediante un operador scatter, eliminando los nodos `NonZero` del grafo. Esto se traduce en un grafo más compatible con los runtimes ONNX de Go (hugot) y con ejecutores que no implementan todos los operadores dinámicos. El layout de ficheros (tokenizador en raíz y grafo en `onnx/model.onnx`) coincide con el de `onnx-community/gliner_multi-v2.1`, lo que facilita intercambiar uno por otro sin adaptar el código de carga.

## Capacidades

- Reconocimiento de entidades nombradas (NER) zero-shot: permite definir las etiquetas de entidad en tiempo de inferencia sin reentrenar.
- Extracción de entidades multi-tipo sobre texto plano, con la primera configuración de spans generada internamente a partir de `span_idx` y `span_mask`.
- Funcionamiento offline en runtime ONNX, sin dependencia de PyTorch en el momento de la inferencia.
- Compatibilidad con la API de carga de `onnx-community/gliner_multi-v2.1`, incluyendo los mimos nombres de tensor de entrada.
- Capacidad multilingüe declarada en el nombre del modelo base (`multi`), aunque los idiomas exactos aparecen como no disponibles en esta ficha.
- No se especifican en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Detección de información personal (PII) en flujos de texto: se define un conjunto de etiquetas (nombre, dirección, NIF, teléfono) y el modelo extrae las menciones sobre cada documento entrante sin reentrenamiento, gracias al enfoque zero-shot de GLiNER.
- Integración en servicios escritos en Go: el autor usa esta exportación desde `presidio-go` a través de `hugot`, lo que permite añadir un analizador NER a pipelines de redacción en Go sin incorporar Python ni PyTorch al binario de despliegue.
- Preprocesado de contratos y documentos legales: extracción de partes, fechas, importes y cláusulas identificadas por etiquetas personalizadas, con inferencia local sobre ONNX para cumplir requisitos de soberanía del dato.
- Enmascarado de datos antes del envío a un LLM externo: el modelo detecta nombres, direcciones y credenciales en el texto de entrada y permite sustituirlos por marcadores antes de reenviar la petición a un proveedor de terceros.
- Construcción de índices de búsqueda sobre corpus heterogéneos: extracción de entidades para enriquecer metadatos de documentos y habilitar consultas filtradas por entidad.
- Detección de entidades en correos y tickets de soporte: extracción de referencias de pedido, números de incidencia y nombres de cliente para encaminar automáticamente las solicitudes.
- Ejecución en entornos con runtime ONNX restringido: el grafo sin nodos `NonZero` lo hace adecuado para dispositivos o servicios donde el conjunto de operadores ONNX soportados es limitado (por ejemplo, ejecutores embebidos o aceleradores con cobertura parcial).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 1,2 GB y contiene los pesos ONNX sin cuantizar; en disco, reservar al menos ese espacio más el del tokenizador.
- La VRAM necesaria para inferencia no está indicada en la información disponible; dependerá de los pesos ONNX cargados y de la longitud del texto procesado en cada lote.
- Modelos recomendados: no disponibles en la información proporcionada.
- Compatibilidad con GPU consumer: no disponible en la información proporcionada.
- Opciones de despliegue: runtime ONNX estándar (ONNX Runtime), `hugot` para Go (según el autor), y cualquier ejecutor compatible con opset 19 y los operadores usados por el grafo. No se especifican recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Formato | Licencia | Modelo base | Notas |
|---|---|---|---|---|
| `daescha/gliner_multi-v2.1-onnx` | ONNX (opset 19) | apache-2.0 | `urchade/gliner_multi-v2.1` | Exportación del autor, sin nodos `NonZero`, layout compatible con onnx-community |
| `onnx-community/gliner_multi-v2.1` | ONNX | no disponible en esta ficha | `urchade/gliner_multi-v2.1` | Mismo layout de ficheros; el autor afirma que las entradas son idénticas |
| `urchade/gliner_multi-v2.1` | PyTorch / original | no disponible en esta ficha | — | Modelo base a partir del cual se ha exportado |
| Otros modelos NER (p. ej. GLiNER de otros autores) | no disponible | no disponible | — | No hay datos comparativos en la información proporcionada |

La única comparativa fiable disponible es la que ofrece el propio autor: las entradas de su exportación (`input_ids`, `attention_mask`, `words_mask`, `text_lengths`, `span_idx`, `span_mask`) coinciden con las de `onnx-community/gliner_multi-v2.1`, y el layout coloca el tokenizador en la raíz y el grafo en `onnx/model.onnx`. No hay datos de benchmarks para comparar prestaciones.

## Limitaciones y advertencias

- No hay datos de benchmarks ni evaluación cuantitativa en la información disponible, por lo que no es posible verificar el rendimiento de la exportación frente al modelo base PyTorch.
- Los idiomas exactos soportados no están declarados en la ficha; el sufijo `multi` del nombre base hasta ahora aparece como no disponible, así que conviene validar el comportamiento con el corpus objetivo antes de producción.
- Al tratarse de una exportación no oficial (autor distinto de urchade y de onnx-community), no está garantizada la equivalencia numérica exacta con el modelo base.
- El repositorio tiene 0 descargas y 0 likes; no hay evidencia pública de uso más allá del propio proyecto `presidio-go` del autor.
- Licencia Apache 2.0: permite uso comercial siempre que se conserven las atribuciones y avisos correspondientes.
- La ventana de contexto y la longitud máxima de texto procesable no son conocidas; conviene probar con documentos largos antes de usarlo en pipelines sobre documentos extensos.
- El grafo usa un scatter a una ranura final de span features; si se cambia el runtime ONNX conviene comprobar que el operador scatter elegido está soportado por la versión del ejecutor.
- Los ranuras de span y los máximos de span (`max_width`, `max_len`) dependen de la configuración de inferencia y no están documentados en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/daescha/gliner_multi-v2.1-onnx
- Modelo base: https://huggingface.co/urchade/gliner_multi-v2.1
- Exportación equivalente: https://huggingface.co/onnx-community/gliner_multi-v2.1
- Repositorio del autor que consume esta exportación: https://github.com/daescha/presidio-go
- Librería `gliner` (versión usada en la exportación: 0.2.31): no disponible en los datos proporcionados
- Paper de GLiNER: no disponible en los datos proporcionados
- Librería `hugot` (mencionada por el autor): no disponible en los datos proporcionados
