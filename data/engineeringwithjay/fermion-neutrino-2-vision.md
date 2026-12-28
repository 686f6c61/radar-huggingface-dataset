# EngineeringWithJay/Fermion-Neutrino-2-Vision

## Resumen

Fermion Neutrino-2 Vision es una modificacion comunitaria del modelo de lenguaje FermionResearch/Neutrino-2 que le anade capacidad de vision mediante un injerto (graft) de la torre visual de Inkling-2-Mini, el modelo del que deriva Neutrino-2. No es un lanzamiento oficial de Fermion Research: lo publica el usuario EngineeringWithJay el 28 de diciembre de 2026 bajo la Fermion Community License 1.1, con 0 descargas y 0 likes en el momento de la consulta. El peso del modelo de lenguaje es identico byte a byte al original (fichero `neutrino-2-mac.weights`, 4.841.920.896 bytes, SHA-256 `08112f22...a92e1e2`), y toda la funcionalidad visual reside en un parche al paquete Python `fermion` 0.3.42 y en scripts auxiliares del repositorio.

La idea tecnica es reservar 8192 identificadores de token (8 bloques de 1024) dentro del vocabulario existente como "ventana" donde se escriben las caracteristicas de imagen. La torre visual procesa la imagen en parches de 40x40 y produce filas de caracteristicas de 2304 dimensiones, que se codifican en la fila de embedding de cuantizacion q4 correspondiente mediante `q4codec.py`. El modelo resultante es multimodal de tipo image-text-to-text, orientado a Apple Silicon y al runtime Metal, y requiere aplicar tres diffs manualmente sobre el paquete `fermion`.

Su relevancia es limitada pero ilustrativa: demuestra una tecnica de extension multimodal sin reentrenar el modelo base, reutilizando espacio de vocabulario y reescribiendo embeddings en una copia de trabajo de los pesos, con gestion de cache KV content-addressed por bloques de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de lenguaje (Neutrino-2) con torre visual acoplada tipo Vision Transformer pre-LN (23 bloques, 1024 de ancho, 16 cabezas, parches 40x40, merger a 2304 dimensiones) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la ventana multimodal reserva 8192 ids en 8 bloques de 1024; no se especifica la longitud de contexto del modelo de lenguaje) |
| Tipos de cuantizacion | pesos en formato q4-tier para embeddings (fila de codigo de 1152 bytes + 18 escalas fp16); mmproj convertido desde Q8_0 a safetensors |
| Idiomas soportados | no disponible |
| Licencia | Fermion Community License 1.1 (con aviso de licencia Apache 2.0 del upstream) |
| Formato de pesos | `neutrino-2-mac.weights` (formato propietario de fermion/Metal), `mmproj_q8.safetensors`, `mmproj-Q8_0.gguf`, safetensors |

## Arquitectura y entrenamiento

El modelo de lenguaje es Neutrino-2 sin cambios: el fichero `neutrino-2-mac.weights` es identico al de FermionResearch/Neutrino-2 y coincide con el manifiesto upstream. La componente visual es una reimplementacion en Python de la torre de Inkling-2-Mini: 23 bloques transformer con normalizacion previa, ancho 1024, 16 cabezas de atencion, parches de 40x40 y una etapa de merger que proyecta a 2304 dimensiones. El preprocesado rellena a la derecha y abajo con -1 hasta multiplos de 40, reescala a [-1, 1] y rasteriza en mosaicos de 40x40, de modo que una imagen de HxW produce `ceil(H/40) * ceil(W/40)` tokens de caracteristicas (4 tokens para 80x80, 256 tokens para 640x640).

El mecanismo de injerto reserva 8192 identificadores q4-tier del vocabulario como ventana dividida en 8 bloques de 1024 ids (`window_ids.json`). El tokenizador nunca emite esos ids para texto: si el texto ordinario alcanzaria uno, su tramo se recodifica como tokens de byte individuales de forma quirurgica tras la tokenizacion. Cada fila de caracteristicas se codifica con `q4codec.py` y se escribe en las filas de embedding de una copia de trabajo de los pesos; durante la generacion se enmascaran los ids de ventana en todos los puntos de eleccion (argmax, muestreo y verificadores). Los bloques estan direccionados por contenido (SHA-256 de sus 1024 filas), de modo que la misma imagen reutiliza bloques sin reescribir ni recrear el contexto, y cuando se agotan los 8 bloques la ventana da la vuelta y se limpia la cache viva. Como el motor carga los embeddings al crear el contexto, `runtime._vision_swap` recicla el contexto bajo bloqueo preservando el KV vivo y el slot de sistema mediante instantaneas (`work/tmp_*.fkvsnap`). La importacion de torch es perezosa: las peticiones solo texto no importan torch ni tocan la copia de pesos. No se han publicado datos sobre corpus de entrenamiento, numero de tokens ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto y procesamiento de conversaciones multi-turno en el modelo base Neutrino-2.
- Comprension de imagenes de tipo image-text-to-text mediante la torre visual acoplada.
- Razonamiento multimodal con un numero de tokens de imagen proporcional al area (`ceil(H/40) * ceil(W/40)`).
- Ejecucion en Apple Silicon con runtime Metal del paquete `fermion`.
- Activacion opcional de la vision: sin el flag `--vision` el servidor se comporta como `fermion` sin parchear y rechaza las partes de imagen.
- Sin soporte documentado de tool calling, function calling, agentes, audio ni modo thinking.

## Casos de uso

- Descripcion de imagenes en local sobre Apple Silicon: el modelo recibe una imagen rasterizada en mosaicos de 40x40 y genera una descripcion textual en el mismo flujo de chat, sin depender de APIs externas.
- Experimentacion academica con injertos multimodales: los scripts `verify_reference.py`, `verify_oracle.py`, `mtmd_dump.cpp` y `selftest_vision_graft.py` permiten reproducir y comparar las caracteristicas visuales frente a la referencia.
- Pruebas de integracion de un servidor multimodal: el repositorio incluye `server_unit_test.py` y un servidor parcheado con `server.py.diff`, util para validar rutas de peticion con partes de imagen.
- Evaluacion de viabilidad de ampliar un modelo de texto a vision sin reentrenar: el diseno reserva espacio de vocabulario y reescribe embeddings, lo que sirve de plantilla para otros modelos con el mismo runtime.
- Analisis de imagenes pequenas de bajo coste (80x80, 4 tokens) en entornos con memoria limitada: el numero de tokens crece con el area, por lo que imagenes pequenas implican poco contexto consumido.
- Prototipado de cache multimodal: la direccion por contenido de bloques de imagen permite estudiar reutilizacion de KV entre peticiones con la misma imagen sin recrear el contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El recuento de parametros no esta verificado y el autor advierte expresamente de no inferir tamano de pesos ni VRAM a partir del recuento del repositorio; como referencia, el repo ocupa 5,5 GB (incluye pesos y mmproj).
- GPU recomendadas: no disponible. El modelo esta orientado a Apple Silicon con el runtime Metal del paquete `fermion` 0.3.42 en macOS; no se mencionan GPU NVIDIA ni ROCm.
- Compatibilidad con GPU de consumo: solo se documenta Apple Silicon; no hay datos sobre otras tarjetas.
- Opciones de despliegue: paquete `fermion` 0.3.42 parcheado con los diffs `cli.py.diff`, `server.py.diff` y `runtime.py.diff`, mas los ficheros `vision_graft.py`, `vision_tower.py` y `q4codec.py` en `fermion/_neutrino2/`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que las peticiones solo texto no importan torch ni recrean el contexto, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EngineeringWithJay/Fermion-Neutrino-2-Vision | no disponible | no disponible | Si (image-text-to-text) | Fermion Community License 1.1 | Hugging Face, 0 descargas |
| FermionResearch/Neutrino-2 | no disponible | no disponible | No | no disponible en la informacion | Hugging Face (upstream) |
| Inkling-2-Mini | no disponible | no disponible | Si (origen de la torre visual) | no disponible en la informacion | no disponible |

No se dispone de datos de rendimiento ni de parametros para comparar mas alla de la relacion de linaje: Neutrino-2 es el modelo base textual y de Inkling-2-Mini proviene la torre visual reimplementada.

## Limitaciones y advertencias

- Es una modificacion comunitaria experimental, no una version oficial de Fermion Research; el autor lo declara explicitamente.
- Requiere aplicar parches manuales al paquete `fermion` 0.3.42 con `patch -p1` y copiar ficheros en `site-packages`; no hay instalacion automatizada.
- Depende de Apple Silicon, macOS y el runtime Metal; no hay ruta documentada para Linux ni GPU NVIDIA.
- La torre visual es una reimplementacion en Python y puede divergir de la referencia; existe `verify_reference.py` para comprobarlo, pero no se publican resultados.
- La ventana multimodal es finita: 8192 ids en 8 bloques de 1024; al agotarse se da la vuelta, se limpia la cache viva y se reciclan bloques, lo que puede invalidar cache previo.
- La recodificacion de texto que colisiona con ids de ventana como tokens de byte individuales puede degradar la tokenizacion de texto ordinario en esos casos.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero heredados del modelo base, del que no se aportan datos.
- Licencia Fermion Community License 1.1: no se conocen los terminos exactos de uso comercial; hay que revisar `LICENSE.md` del repositorio antes de desplegar en produccion.
- Sin datos de benchmarks, idiomas soportados ni contexto maximo, la evaluacion de calidad y de encaje en produccion no es posible con la informacion disponible.
- El repositorio registra 0 descargas y 0 likes y fue creado el mismo dia de la consulta, por lo que no hay validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/EngineeringWithJay/Fermion-Neutrino-2-Vision
- Modelo base: https://huggingface.co/FermionResearch/Neutrino-2
- Fichero de manifiesto de pesos: `WEIGHTS_MANIFEST.json` (en el repositorio)
- Licencia: `LICENSE.md` (Fermion Community License 1.1, en el repositorio)
- Licencia upstream: `LICENSE-APACHE-2.0.txt` (en el repositorio)
- Documentacion tecnica: `vision/DESIGN.md` y `vision/NOTES.md` (en el repositorio)
- Pasos de aplicacion del parche: `patch/README.md` (en el repositorio)
