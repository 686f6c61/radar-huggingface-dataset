# contrastivelabs/Nenya-1-Metal-8bit

## Resumen

Nenya-1-Metal-8bit es una distribucion de pesos del modelo Nenya-1 de Contrastive Labs, empaquetada en el formato propietario del motor `nenya-mac` para ejecucion sobre GPU de Apple silicon. No se trata de un modelo nuevo, sino de una conversion del checkpoint base `contrastivelabs/Nenya-1` (revision `45dc847992`) a un unico fichero de 3.469.197.312 bytes con pesos de 8 bits, pensado para que el motor nativo cargue el modelo en la GPU del Mac sin capas de compatibilidad adicionales.

El modelo base es un transformer de tipo mixture-of-experts (MoE) orientado a generacion de texto y, segun las etiquetas del repositorio, con soporte especifico de function calling y tool use. El paquete se instala via `pip install "nenya[mac]"` y expone una API `nenya.chat()` que acepta mensajes en formato chat y una lista de herramientas; cuando se pasan `tools`, la generacion es greedy.

La relevancia de esta ficha es acotada: el repositorio no publica parametros totales, numero de expertos, longitud de contexto, idiomas ni resultados de benchmarks. La informacion disponible se limita al formato de empaquetado, el tamano del fichero, los requisitos de plataforma y el ejemplo de uso con tool calling. Todo lo demas se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), segun etiquetas del repositorio; detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (formato propietario `.oe` del motor `nenya-mac`); no se documentan otros formatos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.oe` (fichero unico de 3.469.197.312 bytes, sha256 `bffe03c5975122153725076508f69e744556a0acfa11ebe0fb71f0f889ff0eb3`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Nenya-1 mas alla de la etiqueta `mixture-of-experts`. No se documentan el numero de capas, la dimension oculta, el numero de expertos, el mecanismo de enrutamiento ni la atencion utilizada. Tampoco se publican el volumen de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF, DPO o ajuste supervisado.

Lo unico verificable es el proceso de conversion: el fichero `Nenya-1.oe` se genero a partir del checkpoint `contrastivelabs/Nenya-1` en la revision `45dc847992`, y el repositorio incluye `Nenya-1.oe.json` con la procedencia (sha256 de entrada y salida y version del conversor). El resultado son pesos de 8 bits en un unico fichero de 3,47 GB, cargables directamente por el motor `nenya-mac`.

## Capacidades

- Generacion de texto en formato conversacional mediante `nenya.chat(messages)`.
- Function calling / tool use: acepta una lista de herramientas en formato JSON Schema (`type: function`, `name`, `description`, `parameters`) y devuelve `tool_calls` con nombre y argumentos estructurados.
- Generacion greedy cuando se proporcionan herramientas, lo que favorece la reproducibilidad de las llamadas.
- Ejecucion en GPU de Apple silicon a traves del motor nativo `nenya-mac`.
- Capacidades multilingues: no disponibles.
- Razonamiento multi-paso, modo thinking, vision o audio: no documentados.

## Casos de uso

- Automatizacion de agentes locales en macOS: el modelo puede emitir `tool_calls` estructurados para invocar APIs internas (clima, calendario, busqueda) sin salir del equipo, aprovechando la ejecucion en la GPU del Mac.
- Asistentes de escritorio para desarrolladores: integracion en herramientas CLI o apps nativas de macOS que necesiten un modelo de chat con function calling y sin dependencia de la nube.
- Prototipado rapido de pipelines de herramientas: la API `nenya.chat(messages, tools=tools)` permite validar esquemas de funciones y flujos de agente en local antes de desplegar en produccion.
- Generacion de texto offline: redaccion de borradores, resumenes o respuestas en entornos sin conectividad, dado que el peso se descarga una vez y se cachea con `huggingface_hub`.
- Privacidad de datos en sectores regulados: al ejecutarse en el propio Mac, el contenido de las conversaciones no abandona el dispositivo, lo que facilita el cumplimiento en entornos con requisitos de residencia de datos.
- Evaluacion comparativa de motores de inferencia en Apple silicon: util para medir latencia y consumo del motor `nenya-mac` frente a alternativas como llama.cpp o MLX en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Plataforma: Mac con Apple silicon (M1 o posterior); no se soportan Intel Macs ni GPUs NVIDIA/AMD segun la model card.
- Python 3.12.
- Espacio en disco: 3,47 GB para el fichero de pesos, mas la cache de `huggingface_hub`.
- VRAM/memoria unificada: no se especifica un minimo; el fichero de 3,47 GB debe caber en la memoria unificada disponible para la GPU. No se documenta el overhead del motor.
- Despliegue: exclusivamente mediante el paquete `nenya-mac` (`pip install "nenya[mac]"`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- La model card no documenta sesgos, tasas de alucinacion ni evaluaciones de calidad; no hay garantias empiricas sobre su comportamiento en produccion.
- Ausencia total de datos sobre idiomas soportados: no se puede asumir un rendimiento correcto en castellano sin validacion previa.
- Longitud de contexto desconocida, lo que impide planificar casos de uso con conversaciones largas o documentos extensos.
- Dependencia de un motor propietario (`nenya-mac`) y de un formato de pesos no estandar (`.oe`): no es portable a otros runtimes ni a hardware no Apple.
- Requiere Apple silicon y Python 3.12; sin soporte declarado para otras plataformas.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validacion por parte de la comunidad.
- Aunque la licencia es Apache 2.0, conviene revisar `NOTICE` por si el modelo base incorpora componentes con atribuciones adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/contrastivelabs/Nenya-1-Metal-8bit
- Modelo base: https://huggingface.co/contrastivelabs/Nenya-1
- Web de Contrastive Labs: https://contrastivelabs.ai
- Paquete PyPI del motor: https://pypi.org/project/nenya-mac/
- Licencia: https://huggingface.co/contrastivelabs/Nenya-1-Metal-8bit/blob/main/LICENSE
