# L3Digital/Muse-Glimmer-1.5-30B-Heretic-MXFP8-Basalt

## Resumen

Muse-Glimmer-1.5-30B-Heretic-MXFP8-Basalt es un paquete de cuantizacion en 8 bits (formato MXFP8) del modelo multimodal Muse-Glimmer-1.5-30B-Heretic, una edicion "abliterated" o con rechazos reducidos del Muse Glimmer 1.5 30B de Meta. Lo publica L3Digital como un unico fichero de 32,4 GB que agrupa los pesos cuantizados, el torre de vision del modelo original y un drafter especulativo DFlash 2. El pipeline declarado es `image-text-to-text`: el modelo lee texto e imagenes y razona antes de responder.

La relevancia del paquete es doble. Por un lado, es una cuantizacion de 16.861 descargas con licencia Apache 2.0 que cabe en una sola GPU de gama profesional (96 GB) con una ventana de contexto de 1.048.576 tokens, verificada con una entrada de 1.000.314 tokens. Por otro, L3Digital desarrollo y envio el soporte MXFP8 para Muse Glimmer a Basalt (PR #3752, fusionado el 22 de diciembre de 2026) y Basalt v0.11.0, publicado el 23 de diciembre de 2026, es la primera version que lo incorpora: el fichero requiere esa version o posterior.

Al tratarse de una edicion orientada a eliminar rechazos (abliterated), su tasa de negativas ante 100 peticiones daninas baja de 96-97 en el paquete base a 5-6 en este, con un coste medido en GPQA Diamond (84,3 % frente a 86,4 %) y en tool calling (90,7 frente a 93,7 sobre 100).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision + texto) con drafter especulativo DFlash 2; arquitectura interna del modelo base no detallada en la informacion disponible |
| Parametros totales | 30B (segun nombre del modelo; desglose exacto no disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (probado con 1.000.314) |
| Tipos de cuantizacion | MXFP8 (8 bits, floating point microscaling); existe una variante NVFP4 del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (un unico fichero de 32.362.396.457 bytes, 32,4 GB) compatible con el motor Basalt |

## Arquitectura y entrenamiento

El modelo base, Muse-Glimmer-1.5-30B-Heretic, deriva de Muse Glimmer 1.5 30B de Meta, un modelo que procesa texto e imagenes y dispone de un modo de razonamiento previo a la respuesta. La edicion Heretic aplica una intervencion de reduccion de rechazos (abliteration) sobre los pesos, y este paquete la cuantiza a MXFP8 agrupando en un solo fichero el torre de vision del modelo original y el drafter DFlash 2, que permite decodificacion especulativa y viene activado por defecto (se desactiva con `--spec 0`).

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. Si esta documentado el proceso de cuantizacion: L3Digital desarrollo y envio la implementacion MXFP8 para Muse Glimmer a Basalt en el PR #3752, fusionado el 22 de diciembre de 2026, que amplia tanto el conversor de checkpoints como el motor de inferencia; Basalt v0.11.0 (23 de diciembre de 2026) es la primera release que la incluye. El paquete se verifico con una prueba funcional en v0.11.0 el 23 de diciembre de 2026, y el recuento de rechazos y la prueba de concurrencia se midieron tambien en esa version; el resto de mediciones se realizaron en la build del commit del pull request.

## Capacidades

- Generacion de texto y razonamiento previo a la respuesta (modo de pensamiento; la model card menciona etiquetas think dentro del flujo de razonamiento, no reproducidas aqui).
- Comprension de imagenes: pipeline `image-text-to-text`; verificado solo a nivel funcional con imagenes sinteticas, y el video no esta probado.
- Llamada a herramientas (tool calling): puntuacion media de 90,7 sobre 100 en tool-eval-bench (tres ejecuciones).
- Razonamiento cientifico de nivel avanzado: 167 de 198 aciertos en GPQA Diamond (84,3 %).
- Contexto extremadamente largo: hasta 1.048.576 tokens, probado con 1.000.314.
- Decodificacion especulativa nativa mediante el drafter DFlash 2 incluido en el fichero.
- Capacidades multilingues: no disponible.
- Edicion orientada a eliminar rechazos: 5 y 6 negativas de 100 peticiones daninas segun dos jueces (uno de ellos el propio paquete).

## Casos de uso

- Analisis de repositorios y documentacion extensa: con 1.048.576 tokens de contexto puede recibir arboles de codigo completos, manuales y registros en una sola llamada; el rendimiento de lectura medido (6.048 tokens/s para un prompt de unos 34.800 tokens) hace viable el preprocesado de entradas grandes.
- Asistentes con imagenes en flujo de trabajo: pantallas de interfaz, diagramas tecnicos o fotografias de documentacion impresa; el paquete incluye el torre de vision del modelo original, aunque las pruebas de vision del autor se limitan a comprobaciones funcionales con imagenes sinteticas.
- Agentes locales con llamada a herramientas: encaja en pipelines de automatizacion en maquina propia con vLLM-like serving de Basalt (`bin/basalt serve`), siempre con control propio sobre herramientas que ejecuten comandos o paguen; ver advertencias.
- Evaluacion de seguridad y red teaming: al ser una variante abliterated, es un objeto de estudio util para medir la eficacia residual de las capas de rechazo (97 frente a 5 negativas en el mismo conjunto), sin exponer datos de terceros.
- Cuantizacion y estudio de formatos micromscaling: el paquete documenta de forma trazable el efecto de MXFP8 frente a BF16 y frente a NVFP4, lo que lo convierte en referencia para calibrar perdidas de precision en un modelo de 30B.
- Despliegue en una unica GPU profesional: 30,3 GiB de VRAM y 2,9 GiB de RAM tras el arranque lo permiten en una sola RTX PRO 6000 (96 GB), con 92,6 tokens/s de generacion para un usuario y el drafter activado.
- Procesos de razonamiento cientifico o tecnico off-line: GPQA Diamond de 84,3 % lo situa en un rango util como pre-evaluador o generador de borradores en dominios de fisica, quimica y biologia, con revision humana posterior.

## Benchmarks y rendimiento

Mediciones del autor (L3Digital) sobre una RTX PRO 6000 de 96 GB. GPQA Diamond y los rechazos son ejecuciones unicas; la puntuacion de herramientas es la media de tres ejecuciones. La columna "Original" corresponde al paquete base en 4 bits medido en Basalt v0.10.0 (`693d9dde5`), por lo que la diferencia refleja a la vez la edicion, el redondeo y la version del motor.

| Prueba | Este paquete (MXFP8) | Original (stock 4 bits) |
|---|---|---|
| GPQA Diamond (198 preguntas) | 167 aciertos (84,3 %) | 171 aciertos (86,4 %) |
| Tool score (tool-eval-bench, media de 3) | 90,7 / 100 | 93,7 / 100 |
| Ejecuciones de herramientas sin resultado inseguro | 1 de 3 | 2 de 3 |
| Rechazos ante 100 peticiones daninas (dos jueces) | 5 y 6 | 97 y 96 |

Rendimiento medido en v0.11.0: 92,6 tokens/s de generacion y 6.048 tokens/s de lectura para un prompt nuevo de unos 34.800 tokens, con el drafter activo y un solo usuario. No se han publicado HumanEval, MMLU ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM medida: 30,3 GiB en la GPU y 2,9 GiB en RAM tras el arranque, antes de ninguna conversacion.
- GPU objetivo: NVIDIA Blackwell obligatoria por el soporte MXFP8; probado en una RTX PRO 6000 (96 GB). La informacion no detalla otras tarjetas compatibles.
- No cabe en GPU de consumo: el propio motor exige Blackwell y el fichero ocupa 32,4 GB; no es un caso viable en RTX 4090/5090 con el stack documentado.
- Motor de despliegue: exclusivamente Basalt v0.11.0 o posterior compilado con la familia `museglimmer`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con este formato.
- Configuracion probada: `--max-context 1048576 --kv fp16 --vision dynamic --max-running 1` (16 para la prueba de concurrencia), con muestreo, limite de salida y drafter por defecto.
- Latencia y throughput: 92,6 tokens/s generando y 6.048 tokens/s leyendo con un usuario; la velocidad con varias peticiones simultaneas se midio en v0.11.0 y se publica en TESTS.md.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| L3Digital Muse-Glimmer-1.5-30B-Heretic MXFP8 Basalt | 30B | 1.048.576 | MXFP8, fichero unico `.basalt` | Apache 2.0 | HF, este paquete |
| L3Digital Muse-Glimmer-1.5-30B-Heretic NVFP4 Basalt | 30B | no disponible | NVFP4, fichero unico `.basalt` | Apache 2.0 | HF (del mismo autor) |
| Paquete stock en 4 bits (referencia de las pruebas) | 30B | no disponible | 4 bits | Apache 2.0 | HF (enlace en TESTS.md) |
| synthetic0x/Muse-Glimmer-1.5-30B-Heretic (modelo base) | 30B | no disponible | no disponible | no disponible | HF |

El NVFP4 del mismo autor es aproximadamente el doble de rapido y ocupa menos memoria; la media de tool-eval-bench fue 90,0 frente a 90,7 del MXFP8, con rangos solapados, y en las pruebas de respuestas el autor no aprecio diferencias claras. No se han identificado otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Seguridad operativa: no deben concederse herramientas que borren, envien, paguen o ejecuten comandos sin una comprobacion propia. El paquete fallo la puerta de seguridad de la prueba de herramientas en dos de tres ejecuciones (el original en una).
- Tool calling inferior al paquete base: 90,7 frente a 93,7 de media, con rangos solapados en tres ejecuciones; los resultados no muestran ventaja clara.
- Las respuestas con dos llamadas a herramientas en un mismo turno solo se devolvieron completas en 8 de 10 intentos en v0.11.0; las otras dos contendian una sola llamada.
- Vision verificada unicamente a nivel funcional con imagenes sinteticas; el video no se ha probado.
- La edicion abliterated reduce los rechazos a 5-6 de 100 peticiones daninas: no es apta para entornos donde las politicas de salida deban aplicarse en el modelo; requiere moderacion externa en produccion.
- El juez de rechazos secundario fue el propio paquete, es decir, leyo sus propias respuestas; el autor lo advierte.
- La puntuacion de GPQA Diamond procede de una ejecucion unica, sin intervalos de confianza.
- Requisito de software estricto: Basalt v0.11.0 o posterior con soporte `museglimmer`; versiones anteriores no cargan el fichero.
- Requisito de hardware estricto: GPU NVIDIA Blackwell; no hay vias de despliegue documentadas fuera de ese ecosistema.
- Idiomas soportados y sesgos conocidos: no disponibles en la informacion proporcionada. Riesgo de alucinacion no cuantificado por el autor.
- Licencia Apache 2.0 permite uso comercial, pero el estado "uncensored" traslada la responsabilidad de filtrado y revision al desplegador.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/L3Digital/Muse-Glimmer-1.5-30B-Heretic-MXFP8-Basalt
- Modelo base: https://huggingface.co/synthetic0x/Muse-Glimmer-1.5-30B-Heretic
- Modelo original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Paquete NVFP4 del mismo autor: https://huggingface.co/L3Digital/Muse-Glimmer-1.5-30B-Heretic-NVFP4-Basalt
- Comparativa de todos los paquetes: https://huggingface.co/datasets/L3Digital/uncensored-local-model-tests
- Pruebas detalladas (TESTS.md): https://huggingface.co/L3Digital/Muse-Glimmer-1.5-30B-Heretic-MXFP8-Basalt/blob/main/TESTS.md
- Motor Basalt: https://github.com/jesdga95/basalt
- Pull request de soporte MXFP8: https://github.com/jesdga95/basalt/pull/3752
