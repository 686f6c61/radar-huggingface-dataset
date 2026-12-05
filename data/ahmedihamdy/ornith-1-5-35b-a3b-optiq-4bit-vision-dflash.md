# ahmedihamdy/Ornith-1.5-35B-A3B-OptiQ-4bit-vision-DFLASH

## Resumen

Ornith-1.5-35B-A3B-OptiQ-4bit-vision-DFLASH es un paquete comunitario para Apple Silicon que combina tres piezas: los pesos de texto en cuantizacion mixta OptiQ 4/8 bits del modelo Ornith 1.5 35B-A3B, la torre de vision del mismo build y el modelo borrador DFlash de primera generacion del equipo Ornith, colocado en la carpeta `drafter`. Lo publica el usuario ahmedihamdy y esta empaquetado especificamente para la aplicacion Astronomical, una app de escritorio libre para ejecutar modelos abiertos en local en un Mac.

El modelo subyacente es un transformer de tipo mixture-of-experts (MoE) con 34.660.608.768 parametros totales y 3.000 millones de parametros activos por token (la designacion A3B del nombre), construido sobre la familia Qwen 3.5 segun la etiqueta `qwen3_5_moe`. El paquete anade decodificacion especulativa mediante un borrador de 6 capas que lee 8 de las 40 capas del modelo principal, de modo que el modelo grande verifica en un solo paso las propuestas del borrador y conserva unicamente los tokens que habria generado el mismo.

Su relevancia es practica: permite ejecutar un modelo multimodal de ~35B con vision en un Mac con unos 22 GB de memoria de modelo, sin conexion y con aceleracion de decodificacion en hardware M5. Es un paquete de comunidad, no una release oficial de Ornith ni de OptiQ, y no modifica ningun peso: cada fichero coincide con el SHA-256 de su origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + vision), familia Qwen 3.5 (`qwen3_5_moe`) |
| Parametros totales | 34.660.608.768 |
| Parametros activos | 3.000 millones (aproximado, segun la designacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | OptiQ mixed-precision 4/8 bits, cuantizacion afin con group size 64; plan de bits por capa en `optiq/metadata.json` |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 para el build OptiQ; modelo base y borrador MIT |
| Formato de pesos | safetensors (5 shards), libreria MLX; incluye `model.safetensors.index.json`, tokenizer y chat template |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos: 34.660 millones de parametros totales de los que solo unos 3.000 millones se activan por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. La parte de texto se distribuye en 40 capas y se acompana de una torre de vision que habilita la pipeline `image-text-to-text`. Los pesos de texto se han cuantizado con el esquema OptiQ de precision mixta (4 y 8 bits, afin, group size 64), con un plan de bits por capa definido en `optiq/metadata.json`; la torre de vision se conserva en su formato original dentro de `optiq/optiq_vision.safetensors`.

La innovacion principal del paquete es la decodificacion especulativa con DFlash: un borrador de 6 capas que lee 8 de las 40 capas del modelo principal propone varios tokens y el modelo grande los verifica en un unico paso, aceptando solo los que el mismo habria escrito. El paquete elimina la cabeza de prediccion multi-token del build OptiQ (`optiq/mtp.safetensors`) porque el borrador ocupa su lugar, lo que lo hace unos 0,7 GB mas pequeno que el paquete DFlash2 equivalente. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles con modo chat mediante chat template incluido.
- Comprension de imagenes: respuesta a preguntas sobre imagenes y descripcion de contenido visual (verificado por el autor sobre una imagen real, con lectura exacta de texto en la imagen).
- Generacion de codigo, incluido codigo Python a partir de instrucciones en lenguaje natural.
- Razonamiento multi-turno dentro de la ventana de contexto del modelo base.
- Decodificacion especulativa automatica con el borrador DFlash incluido, sin configuracion adicional en Astronomical.
- Ejecucion completamente local y privada: nada de lo que se introduce o se muestra al modelo sale del Mac.
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Asistente de vision en local: analizar capturas de pantalla, fotografias o documentos escaneados y responder preguntas sobre ellos sin enviar imagenes a la nube, gracias a la torre de vision incluida y a la ejecucion offline de Astronomical.
- Extraccion de texto de imagenes: transcribir el contenido textual de capturas o fotos, una capacidad validada por el autor al citar exactamente las tres lineas de texto de una imagen de previsualizacion.
- Generacion de codigo en el escritorio: pedir funciones, scripts o refactorizaciones desde la linea de comandos de Astronomical, adecuado para desarrolladores que trabajan en Mac y prefieren no enviar codigo propietario a servicios externos.
- Prototipado y evaluacion de modelos MoE multimodales: investigadores que necesitan probar un MoE de ~35B con vision en hardware de consumo Apple sin aprovisionar GPUs dedicadas.
- Procesamiento por lotes de imagenes y texto: automatizar descripciones, clasificaciones o resumenes de lotes de imagenes mediante la CLI, con la ventaja de que el modelo cabe en memoria unificada de un solo equipo.
- Demostraciones y docencia: ejecutar un modelo grande multimodal en un portatil o equipo de sobremesa Apple para talleres, sin dependencia de red ni de infraestructura de servidor.
- Decodificacion acelerada en produccion local: aprovechar el borrador DFlash en equipos M5 para reducir la latencia por token en flujos interactivos, manteniendo la calidad del modelo principal porque cada token aceptado es su propia eleccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Espacio en disco: aproximadamente 22,2 GB (el repositorio ocupa 23,8 GB).
- Memoria de modelo: aproximadamente 22 GB medidos durante la decodificacion especulativa.
- Aceleracion: las kernels del borrador usan las unidades matriciales de la GPU M5; en un Mac de la familia M5 se obtiene decodificacion acelerada.
- Sin GPU M5 o con menos memoria: el modelo sigue funcionando, pero decodifica un token por vez (sin especulacion).
- Plataforma: Apple Silicon exclusivamente, mediante la libreria MLX y la aplicacion Astronomical.
- Despliegue: aplicacion Astronomical para macOS (descarga desde GitHub Releases); se invoca por CLI con `astronomical respond` y `astronomical status`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras concretas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Formato / plataforma | Licencia |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-OptiQ-4bit-vision-DFLASH (este) | 34,66B totales, ~3B activos | no disponible | Si | safetensors MLX, Apple Silicon | Apache-2.0 (build), MIT (base y borrador) |
| mlx-community/Ornith-1.5-35B-A3B-OptiQ-4bit | 34,66B totales, ~3B activos | no disponible | Si | safetensors MLX, Apple Silicon | Apache-2.0 |
| Ornith-1.5-35B-A3B-DFlash (equipo Ornith) | 34,66B totales, ~3B activos | no disponible | no disponible | no disponible | MIT |
| Paquete DFlash2 de los mismos pesos | 34,66B totales, ~3B activos | no disponible | Si | safetensors MLX, Apple Silicon | Apache-2.0 (build), MIT (base y borrador) |

La diferencia frente al build OptiQ original es la presencia del borrador DFlash y la ausencia de la cabeza de prediccion multi-token; frente al paquete DFlash2, este ocupa unos 0,7 GB menos en disco por usar un borrador mas pequeno. No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- La longitud de contexto no se especifica en la informacion disponible.
- Es un paquete de comunidad, no una release oficial de Ornith ni de OptiQ; la reproducibilidad depende de los SHA-256 listados en `astronomical-build.json`.
- Requiere Apple Silicon y la aplicacion Astronomical; no es portable a CUDA ni a otros runtimes sin conversion adicional.
- La aceleracion por decodificacion especulativa depende de hardware M5; en otros Mac la latencia sera mayor al decodificar token a token.
- La licencia Apache-2.0 aplica al build OptiQ, mientras que el modelo base y el borrador son MIT; conviene revisar `NOTICE` para el uso comercial y la atribucion de cada componente.
- No se documentan evaluaciones de sesgo, alucinacion ni robustez del modelo base en la informacion proporcionada.
- El paquete omite la cabeza de prediccion multi-token, por lo que funcionalidades que dependan de ella no estaran disponibles en esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmedihamdy/Ornith-1.5-35B-A3B-OptiQ-4bit-vision-DFLASH
- Build OptiQ de origen: https://huggingface.co/mlx-community/Ornith-1.5-35B-A3B-OptiQ-4bit
- Modelo borrador DFlash del equipo Ornith: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-DFlash
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Astronomical (web): https://getastronomical.com/
- Astronomical (releases): https://github.com/aosama/astronomical/releases/latest
