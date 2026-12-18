# jiacheng1234/NanoKV

## Resumen

NanoKV es un conjunto de checkpoints y codecs de compresion de la cache KV (KV cache) para generacion de video autoregresiva, desarrollado por jiacheng1234. No es un modelo de lenguaje generativo autonomo, sino un componente auxiliar que se acopla a tres backbones de generacion de video: HY-WorldPlay, LingBot-World 2.0 y Matrix-Game 3.5. Su proposito es reducir el coste de memoria y computo de la atencion durante la inferencia autoregresiva de video mediante un codec de cuantizacion INT4 con una relacion de compresion nominal de 32x.

El repositorio ocupa 2,0 GB e incluye, para cada backbone, pesos del codec con distinto rango (rank 256, 640 y 384 respectivamente) y lectores de atencion denominados NanoKV-Fast, con 41, 40 y 30 lectores por backbone. Se ofrecen dos perfiles: uno estandar para atencion de dimension completa y uno Fast con configuracion de dimension mixta. La relevancia actual reside en que la cache KV crece linealmente con la longitud de la secuencia, lo que limita la duracion y resolucion de los videos generados; NanoKV ataca directamente ese cuello de botella.

La licencia es especifica por checkpoint (model-specific-checkpoint-licenses) y cada backbone conserva su propia licencia, por lo que el uso comercial debe verificarse archivo por archivo. No se dispone de informacion sobre idiomas, parametros totales ni contexto, ya que el artefacto no es un modelo de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codec de compresion de cache KV y lectores de atencion (NanoKV-Fast) sobre backbones de generacion de video autoregresiva |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Codec nominal 32x INT4 |
| Idiomas soportados | no disponible |
| Licencia | model-specific-checkpoint-licenses (licencia propia por backbone) |
| Formato de pesos | no disponible (repo de 2,0 GB con subdirectorios por backbone y ficheros SHA256SUMS) |

## Arquitectura y entrenamiento

NanoKV no es un transformer completo, sino un mecanismo de compresion de la cache KV pensado para modelos de generacion de video autoregresiva. El componente central es un codec que cuantiza las claves y valores almacenados en la cache a INT4 con una relacion de compresion nominal de 32x, reduciendo el espacio ocupado por la atencion a lo largo de la secuencia. Sobre ese codec se construyen los lectores NanoKV-Fast, que realizan la atencion directamente sobre la representacion comprimida sin descomprimir por completo la cache.

El repositorio proporciona checkpoints especificos para tres backbones con rangos de codec distintos: HY-WorldPlay (rank 256, 41 lectores Fast), LingBot-World 2.0 (rank 640, 40 lectores Fast) y Matrix-Game 3.5 (rank 384, 30 lectores Fast). Para cada backbone existen dos perfiles: uno estandar para atencion de dimension completa y un perfil Fast con configuracion de dimension mixta. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Compresion de cache KV para generacion de video autoregresiva con cuantizacion INT4 y relacion nominal de 32x.
- Atencion sobre cache comprimida mediante los lectores NanoKV-Fast, en perfil estandar o de dimension mixta.
- Integracion con tres backbones concretos: HY-WorldPlay, LingBot-World 2.0 y Matrix-Game 3.5.
- Preparacion de artefactos mediante el comando `nanokv.prepare_artifacts`, que genera un manifiesto (`manifest.json`) consumido por NanoKV-Fast.
- Verificacion de integridad de pesos mediante ficheros SHA256SUMS.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues, al no tratarse de un modelo de lenguaje generalista.

## Casos de uso

- Generacion de video autoregresiva de mayor duracion: al comprimir la cache KV 32x en INT4, el modelo base puede mantener secuencias mas largas sin agotar la memoria de la GPU, lo que permite clips mas extensos que con la cache sin comprimir.
- Despliegue de HY-WorldPlay en GPU de menor VRAM: el perfil Fast con 41 lectores y dimension mixta reduce el coste de atencion, haciendo viable la inferencia en tarjetas donde el backbone completo no cabria con cache densa.
- Investigacion sobre compresion de cache KV: el repositorio expone el codec y los perfiles de forma modular, lo que permite sustituir o comparar configuraciones (rank 256 frente a 640 frente a 384) en experimentos controlados.
- Prototipado de mundos interactivos con LingBot-World 2.0: los 40 lectores Fast permiten atencion eficiente en escenarios de generacion condicionada por acciones, donde la cache crece rapidamente con cada paso.
- Evaluacion comparativa de backbones de video: al compartir el mismo codec nominal 32x INT4, se pueden comparar HY-WorldPlay, LingBot-World 2.0 y Matrix-Game 3.5 bajo condiciones de compresion equivalentes.
- Integracion en pipelines de inferencia existentes: el manifiesto generado por `prepare_artifacts` y los perfiles `nanokv.json` y `fast.json` permiten enchufar NanoKV en los comandos de inferencia documentados en el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; el repo ocupa 2,0 GB en disco, pero la VRAM depende del backbone de video y de la longitud de secuencia generada.
- GPU recomendadas: no disponible; el proyecto no especifica modelos de GPU concretos.
- Compatibilidad con GPU de consumo: no disponible; depende del backbone (HY-WorldPlay, LingBot-World 2.0 o Matrix-Game 3.5) y del perfil elegido.
- Opciones de despliegue: inferencia via el paquete `nanokv` del repositorio de GitHub, con comandos documentados en `infer/README.md`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de compresion de cache KV para generacion de video.

## Limitaciones y advertencias

- La licencia es especifica por checkpoint (`model-specific-checkpoint-licenses`) y cada backbone conserva su propia licencia; es obligatorio revisar `LICENSES.md` y los ficheros de licencia de cada subdirectorio antes de cualquier uso comercial.
- No es un modelo autonomo: requiere instalar el backbone correspondiente (HY-WorldPlay, LingBot-World 2.0 o Matrix-Game 3.5) siguiendo la guia de setup del repositorio.
- La cuantizacion INT4 con relacion 32x introduce perdida de informacion en la cache KV; no se documentan en la informacion disponible metricas de degradacion de calidad del video resultante.
- No se dispone de datos sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia publica de validacion por la comunidad.
- Los perfiles estandar y Fast no son intercambiables sin ajustar los comandos de inferencia; usar el perfil equivocado puede provocar errores de dimension en la atencion.

## Enlaces

- Hugging Face: https://huggingface.co/jiacheng1234/NanoKV
- Pagina del proyecto: https://jiacheng-lu03.github.io/NanoKV/
- Codigo: https://github.com/jiacheng-lu03/NanoKV
- Guia de inferencia: https://github.com/jiacheng-lu03/NanoKV/blob/main/infer/README.md
- Guia de setup: https://github.com/jiacheng-lu03/NanoKV/blob/main/docs/SETUP.md
- Licencias: https://huggingface.co/jiacheng1234/NanoKV/blob/main/LICENSES.md
