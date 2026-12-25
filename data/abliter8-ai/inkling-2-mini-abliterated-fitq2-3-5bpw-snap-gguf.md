# abliter8-ai/Inkling-2-Mini-abliterated-FITQ2-3.5bpw-SNAP-GGUF

## Resumen

Inkling-2-Mini-abliterated-FITQ2-3.5bpw-SNAP-GGUF es un paquete de pesos cuantizados en formato GGUF, derivado del checkpoint `abliter8-ai/Inkling-2-Mini-abliterated-FITQ2-3.5bpw` y publicado por el usuario abliter8-ai. El nombre indica una asignación de 3.5 bits por peso (bpw) heredada del checkpoint padre, un proceso de "abliteration" (eliminación de direcciones de rechazo en el espacio de activaciones) y una exportación SNAP-GGUF orientada a dispositivos con soporte de la extensión `inkling2_loop` en llama.cpp, presumiblemente plataformas Snapdragon.

El repositorio contiene 8 shards GGUF que en conjunto ocupan 27.8 GB, con pesos nativos de 25.909 GiB y una mezcla declarada de 478 tensores en F32 y 226 en Q8_0. Los metadatos del Hub atribuyen al modelo 26.070.385.152 parámetros completos (~26.000 millones). La model card indica una comprobación de carga en CPU en x86-64 con decodificación greedy que devolvió el resultado 62 para la operación 37 + 25, pero no documenta latencias, memoria ni rendimiento en Snapdragon.

Es relevante ahora porque muestra una práctica emergente: cadenas de cuantización específicas para hardware móvil (SNAP-GGUF) con exportaciones mixtas F32/Q8_0 y nombres que codifican la asignación de bits del checkpoint padre. Sin embargo, la información pública disponible es mínima: no consta licencia, idiomas, arquitectura base ni benchmarks, lo que limita seriamente su evaluación para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre del paquete sugiere soporte de `inkling2_loop` en llama.cpp) |
| Parametros totales | 26.070.385.152 (~26.000 millones) segun metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 y F32 (478 tensores F32, 226 tensores Q8_0); asignacion nominal del paquete: 3.5 bpw |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (8 shards, 27.8 GB en el repo; 25.909 GiB de pesos nativos) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo base: no se indica si es un transformer denso, MoE híbrido o una variante con bucles recurrentes, aunque el requisito de una build de llama.cpp con soporte `inkling2_loop` y el nombre de la familia "Inkling-2" apuntan a una arquitectura propia que requiere kernel específico. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

Lo que sí se detalla es el proceso de cuantización: el paquete deriva de un checkpoint ya cuantizado y abliterado (`Inkling-2-Mini-abliterated-FITQ2-3.5bpw`), y la model card advierte explícitamente de que la codificación nativa del paquete (mezcla de F32 y Q8_0) puede alterar la calidad, y que las métricas de perplejidad y divergencia KL del checkpoint padre aplican solo a ese checkpoint, no a esta exportación. También se indica que la verificación realizada fue una carga completa de los shards por el loader de CPU y una generación greedy en x86-64 (37 + 25 = 62), sin mediciones de velocidad ni de margen de memoria en Snapdragon.

## Capacidades

- Generación de texto conversacional: el tag `conversational` del Hub y el nombre de la familia indican un uso principal como modelo de chat y generación de texto.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que el repositorio sigue el formato esperado por Hugging Face Endpoints.
- Ejecución local con llama.cpp: los pesos están en GGUF y la model card exige una build con soporte `inkling2_loop` para cargar el archivo `...-00001-of-00008.gguf`.
- Integridad verificable: el repositorio incluye `SHA256SUMS` para comprobar los shards con `sha256sum -c`.
- Ajuste de rechazo ("abliterated"): la variante abliterada elimina parcialmente las direcciones de activación asociadas a rechazos, lo que reduce las negativas por política en el checkpoint padre.
- No consta soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento (etiquetas think).
- Capacidades multilingües: no disponible.

## Casos de uso

- Chat local en equipos de escritorio: el paquete se carga con llama.cpp en x86-64 (así lo demuestra la comprobación de la model card) y permite ejecutar un modelo de 26.000 millones de parámetros en un entorno conversacional sin depender de la nube, siempre que se disponga de memoria suficiente para los 25.909 GiB de pesos y para el KV cache.
- Inferencia en plataformas Snapdragon: la estructura SNAP-GGUF con extensión `inkling2_loop` está orientada a aceleración en dispositivos Snapdragon, donde el objetivo del paquete es reducir la huella respecto a pesos sin cuantizar, aunque el propio autor indica que velocidad y memoria en ese hardware están sin medir.
- Evaluación de la cadena de cuantización: investigadores que estudien el efecto acumulado de abliteration más cuantización FITQ2 (3.5 bpw) más re-exportación Q8_0/F32 pueden reproducir la comprobación de integridad (SHA256SUMS) y comparar perplexidad y divergencia KL frente al checkpoint padre.
- Investigación de modelos sin filtros de rechazo: al tratarse de una variante abliterada, es adecuada para estudiar el comportamiento de los modelos antes y después de eliminar direcciones de rechazo, y para medir el coste en calidad asociado al proceso.
- Prototipado de asistentes conversacionales con llama.cpp como backend: si la aplicación ya usa llama.cpp, este paquete se integra sin capa de conversión adicional, a condición de compilar la versión con soporte `inkling2_loop`.
- Verificación de despliegue y distribución: los 8 shards y el archivo de checksums sirven como ejemplo de empaquetado reproducible para distribuir checkpoints grandes en entornos con ancho de banda limitado o con requisitos de integridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card tampoco aporta perplejidad, divergencia KL, latencia ni throughput; solo documenta una prueba funcional de carga en CPU x86-64 con la salida 62 para 37 + 25. El autor advierte de que las métricas del checkpoint padre no son trasladables a esta exportación.

## Requisitos de hardware

- VRAM/RAM para inferencia: el propio paquete ocupa 25.909 GiB en pesos nativos, sobre un repo de 27.8 GB; hay que sumar buffers de runtime y KV cache. Con ese tamaño, no cabe en GPU de consumo (24 GB o menos) ni en configuraciones de escritorio con 32 GB de RAM, salvo uso de memoria virtual o offload parcial muy agresivo.
- GPU recomendadas: no hay datos publicados; por volumen de pesos, un despliegue íntegro en GPU exige un acelerador con más de 28-32 GB de VRAM, como A100 40/80 GB, H100 o configuraciones multi-GPU. La model card describe la carga en CPU, no en GPU.
- GPU de consumo: no cabe en RTX 4090, RTX 3090 ni tarjetas de 16 GB; tampoco cabe en una CPU de escritorio convencional de 32 GB sin hacer offload de pesos a disco.
- Opciones de despliegue: llama.cpp (obligatorio, con soporte `inkling2_loop`), y utilidades que acepten GGUF derivadas de llama.cpp. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponible. La model card declara explícitamente que la velocidad y el margen de memoria en Snapdragon no están medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-abliterated-FITQ2-3.5bpw-SNAP-GGUF | ~26.000 M | no disponible | GGUF (8 shards) | no disponible | Exportación Q8_0/F32 para llama.cpp con `inkling2_loop` |
| Inkling-2-Mini-abliterated-FITQ2-3.5bpw (padre) | no disponible | no disponible | no disponible | no disponible | Checkpoint del que deriva este paquete; sus métricas de perplejidad y KL no aplican a esta exportación |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No hay datos en la información proporcionada para identificar modelos de la misma familia o tamaño |

No se dispone de información sobre modelos comparables de la misma categoría en los datos facilitados.

## Limitaciones y advertencias

- Ausencia total de licencia declarada: no se indica bajo qué términos se distribuye, lo que bloquea cualquier uso comercial o redifusión sin consultar al autor.
- La model card advierte de que la codificación nativa del paquete (478 tensores F32 y 226 Q8_0) puede alterar la calidad. Las métricas de perplejidad y KL del checkpoint padre no son válidas para esta exportación.
- El modelo proviene de una variante "abliterated": el proceso de eliminar direcciones de rechazo suele degradar la capacidad del modelo para negarse ante peticiones dañinas y puede reducir la calidad general. Aunque no se cuantifica aquí el impacto, debe asumirse riesgo de salidas inapropiadas en producción.
- Riesgo de alucinación del modelo base: no disponible, al no haber benchmarks ni evaluación documentada.
- Contexto, idiomas y tokenizador no disponibles; no se puede planificar una aplicación con requisitos de ventana larga o multilingüismo.
- Dependencia de una build específica de llama.cpp con soporte `inkling2_loop`: los shards no cargan en builds estándar, y deben mantenerse juntos; una descarga parcial rompe la carga.
- Rendimiento en Snapdragon sin medir, según la propia model card; el único test documentado es una carga en CPU x86-64 con una generación greedy de prueba.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que reduce la evidencia comunitaria de que los pesos carguen correctamente en otros entornos.
- Huella de memoria de ~26 GiB de pesos más runtime y KV cache: inviable en equipos de consumo habituales, con coste de inferencia en CPU alto y latencias no cuantificadas.

## Enlaces

- Hugging Face: https://huggingface.co/abliter8-ai/Inkling-2-Mini-abliterated-FITQ2-3.5bpw-SNAP-GGUF
- Modelo base: https://huggingface.co/abliter8-ai/Inkling-2-Mini-abliterated-FITQ2-3.5bpw
- Archivo del shard principal: `Inkling-2-Mini-abliterated-FITQ2-3.5bpw-SNAP-GGUF-00001-of-00008.gguf`
- Lista de verificación: `SHA256SUMS` en el repositorio
- No se han encontrado en la búsqueda web papers, blogs, repos ni demos adicionales.
