# desert-ant-labs/schemer

## Resumen

Schemer es un modelo de extraccion estructurada de informacion desarrollado por Desert Ant Labs. A diferencia de los modelos generativos, no produce texto libre: recibe un texto y un esquema JSON definido por el llamador, y devuelve un objeto JSON tipado que cumple ese esquema. Cada campo se decodifica segun su tipo (cadena, etiqueta, numero, fecha-hora, booleano o array), lo que garantiza por construccion que las etiquetas pertenecen al conjunto declarado, los numeros respetan los rangos indicados y las fechas siguen el formato ISO 8601.

El modelo esta disenado para ejecucion en dispositivo (on-device): ocupa aproximadamente 230 MB por plataforma y funciona sin conexion, usando el Neural Engine en dispositivos Apple y la CPU en el resto. Soporta 13 idiomas con una dispersion de precision entre idiomas de solo 0,075, y procesa documentos de hasta unos 1.100 tokens de texto dentro de una ventana compartida de 1216 tokens entre esquema y entrada.

Su relevancia actual radica en tres garantias que los extractores generativos no ofrecen: tipado por construccion, deteccion de ausencia (los campos no mencionados devuelven null, con una puntuacion de 0,91 frente a 0,18-0,43 de los LLM evaluados) y verbatim (las cadenas extraidas son subcadenas literales de la entrada, lo que permite auditar alucinaciones con una simple comprobacion de subcadena). El repositorio ocupa 0,4 GB y acumula 145 descargas y 15 likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo especializado de extraccion estructurada; encoder + decodificador + modulo de etiquetas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1216 tokens compartidos entre esquema y texto (aproximadamente 1.100 tokens de texto util) |
| Tipos de cuantizacion | int8 (TFLite/LiteRT), 8 bits (Core ML compilado) |
| Idiomas soportados | da, de, en, es, fr, it, ja, nl, no, pl, pt, sv, zh (13 idiomas) |
| Licencia | desert-ant-labs-source-available (source-available, no open source) |
| Formato de pesos | Core ML compilado (.mlmodelc), LiteRT/TFLite (.tflite), ONNX (segun tags) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de describir un pipeline compuesto por tres modulos: un encoder (`schemer-encoder`, 114 MB en Core ML, 117 MB en TFLite), un decodificador (`schemer-decode`, 20 MB) y un modulo de etiquetas (`schemer-label`, 3 MB). El modelo ejecuta una pasada por campo declarado en el esquema, de modo que el coste computacional escala con el numero de campos y no solo con la longitud del documento. Los pesos estan cuantizados a 8 bits tanto en Core ML como en TFLite.

No se especifican en la informacion disponible el numero de parametros, el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica destacable es el enfoque de decodificacion restringida por tipo: el esquema es la entrada del modelo, no una sugerencia en el prompt, y cada campo se decodifica para su tipo concreto (valores de etiqueta acotados, numeros con recorte a rango, fechas resueltas contra la hora del dispositivo, incluida la resolucion de expresiones relativas como "tomorrow at 3pm" o "i morgen kl 15" y tolerancia a erratas).

## Capacidades

- Extraccion de JSON tipado a partir de texto libre segun un esquema definido por el llamador.
- Tipos de campo soportados: `string`, `label` (hasta 16 valores), `number` (con `min`, `max` y `unit` opcionales), `datetime`, `boolean`, `array` de cadenas y `array` de objetos con propiedades planas.
- Deteccion de ausencia: los campos no mencionados en el texto devuelven null (o array vacio), con puntuacion de 0,91 en esta tarea.
- Garantia verbatim: las cadenas y elementos de array extraidos son subcadenas literales de la entrada.
- Resolucion de fechas relativas contra la hora del dispositivo (configurable por el llamador) y conversion de unidades ("an hour" a 60 minutos).
- Tolerancia a erratas en la entrada.
- Multilingue: 13 idiomas con dispersion de precision de 0,075 entre ellos.
- Ejecucion offline en dispositivo: Neural Engine en Apple, CPU en otras plataformas.
- SDKs en Swift (Apple, Linux, Windows), Kotlin (Android) y JavaScript (navegador y Node).
- No genera texto libre ni soporta tool calling generativo, agentes ni razonamiento multi-paso en el sentido de los LLM.

## Casos de uso

- Extraccion de datos de contactos y citas: a partir de correos o notas, obtener titulo, invitado, fecha de inicio, duracion y recurrencia como JSON tipado, con resolucion de expresiones temporales relativas contra la hora del dispositivo.
- Procesamiento de formularios y documentos en el movil: extraer campos estructurados de documentos de hasta tres paginas sin conexion, usando el Neural Engine en iPhone o la CPU en Android, sin enviar datos a la nube.
- Clasificacion con etiquetas controladas: usar el tipo `label` (hasta 16 valores) para categorizar tickets, correos o resenas garantizando que la salida pertenece siempre al conjunto declarado, lo que elimina etiquetas inventadas.
- Enriquecimiento de registros en pipelines backend: integrar el SDK de Node o Linux para convertir texto no estructurado en objetos JSON validados antes de insertarlos en una base de datos, con coste proporcional al numero de campos del esquema.
- Auditoria de alucinaciones: al ser las cadenas extraidas subcadenas literales de la entrada, un sistema de validacion puede verificar cada valor con una comprobacion de subcadena, lo que simplifica el cumplimiento en entornos regulados.
- Aplicaciones de privacidad estricta: procesar datos sensibles (salud, legal, finanzas) en el propio dispositivo sin salida de red, aprovechando que el modelo funciona offline y ocupa unos 230 MB.
- Extraccion multilingue en productos internacionales: un unico modelo cubre 13 idiomas con dispersion de precision de 0,075, lo que evita mantener extractores separados por idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si aporta metricas propias de la tarea:

| Metrica | Schemer | LLM y extractores de spans evaluados |
|---|---|---|
| Precision en deteccion de ausencia | 0,91 | 0,18 - 0,43 |
| Dispersion de precision entre idiomas | 0,075 | no disponible |
| Latencia en M1 (registro corto de 4 campos) | ~85 ms | no disponible |
| Latencia en M1 (documento largo) | ~1,2 s | no disponible |

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 230 MB por plataforma (114 MB encoder Core ML + 20 MB decodificador + 3 MB etiquetas; 117 MB encoder TFLite en otras plataformas).
- Cabe holgadamente en cualquier GPU de consumo e incluso en moviles; no requiere GPU dedicada.
- Apple: se ejecuta en el Neural Engine de los dispositivos Apple (via Core ML y SDK Swift).
- Otras plataformas: CPU en Android, Linux, Windows, navegador y Node.
- Opciones de despliegue: SDKs oficiales (Swift, Kotlin, JavaScript) que descargan los ficheros del repositorio en un tag fijado; formatos Core ML y LiteRT/TFLite; tag ONNX presente en los metadatos.
- Latencia: ~85 ms para un registro corto de cuatro campos y ~1,2 s para un documento largo en un M1; el coste escala con el numero de campos del esquema.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Ejecucion | Notas |
|---|---|---|---|---|---|
| Schemer | Extraccion estructurada tipada | 1216 tokens | Source-available | On-device | Tipado por construccion, ausencia 0,91, verbatim |
| LLM generativos con salida JSON (p. ej. modelos de 7B-70B) | Generacion de texto | Variable (miles de tokens) | Variable | Servidor o local | Flexibles pero propensos a alucinacion; ausencia 0,18-0,43 segun la model card |
| Extractores de spans clasicos | Extraccion de entidades | No aplica | Variable | CPU | Sin tipado por construccion ni resolucion de fechas relativas |

No se dispone de datos comparativos de parametros ni de rendimiento frente a alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni sirve para tareas de razonamiento, codigo o conversacion.
- Ventana compartida de 1216 tokens entre esquema y texto; las entradas mas largas se truncan, por lo que el texto util ronda los 1.100 tokens (unas tres paginas).
- Los arrays de objetos solo admiten propiedades planas (sin anidamiento).
- Las etiquetas estan limitadas a 16 valores por campo.
- En campos numericos opcionales es necesario declarar `nullable: true`; de lo contrario el modelo compone un valor.
- El coste crece con el numero de campos del esquema, ya que se ejecuta una pasada por campo.
- Licencia source-available (desert-ant-labs-source-available): no es open source; es necesario revisar los terminos en https://license.desertant.com/ antes de un uso comercial.
- No se detallan sesgos conocidos ni tasas de error por idioma mas alla de la dispersion agregada de 0,075.
- La resolucion de fechas relativas depende de la hora del dispositivo, que el llamador puede fijar; un reloj mal configurado produce resultados incorrectos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/schemer
- Demo en vivo: https://huggingface.co/spaces/desert-ant-labs/schemer-demo
- GitHub de Desert Ant Labs: https://github.com/Desert-Ant-Labs
- Documentacion del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/models/schemer.md
- Web del modelo: https://desertant.com/models/schemer/
- Licencia: https://license.desertant.com/
