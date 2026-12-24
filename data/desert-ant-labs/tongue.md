# desert-ant-labs/tongue

## Resumen

Tongue es un modelo de identificacion de idioma (language identification) desarrollado por Desert-Ant-Labs, disenado especificamente para inferencia en dispositivo (on-device) con entradas muy cortas: detecta el idioma a partir de tan solo tres palabras. Cubre 84 idiomas y se distribuye como un paquete de pesos int8 de 2 MB sin tokenizador ni fichero de vocabulario asociado, lo que elimina la dependencia de un runtime de inferencia externo y permite detecciones en decenas de microsegundos.

Su relevancia radica en el nicho que ocupa: la deteccion de idioma en escenarios donde el texto es minimo (cajas de busqueda, mensajes de chat, entrada de teclado) y donde no hay conectividad. El modelo se integra mediante SDKs oficiales para Swift (iOS, macOS, tvOS, visionOS), Kotlin (Android) y JavaScript/TypeScript (navegador y Node), ejecutando el mismo nucleo escrito en Swift o en WebAssembly segun la plataforma.

Un rasgo diferencial es su tratamiento explicito de la ambiguedad: cuando la entrada es genuinamente ambigua, el modelo devuelve la condicion `isTooCloseToCall` en lugar de forzar una prediccion unica, exponiendo tambien una lista de candidatos con probabilidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de clasificacion de texto; pesos en ONNX) |
| Parametros totales | No disponible (pesos int8 de 2 MB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (disenado para entradas de ~3 palabras) |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | 84 |
| Licencia | desert-ant-labs-source-available (source-available, no open source) |
| Formato de pesos | ONNX / binario int8 (`tongue_int8.bin`) + metadatos (`tongue_meta.json`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (tipo de red, numero de capas, dimensiones de embedding ni regimen de entrenamiento). Lo que si se especifica es el formato de despliegue: pesos cuantizados a int8 almacenados en un fichero binario de 2 MB, acompanados de un fichero de metadatos JSON. No se menciona tokenizador ni vocabulario, lo que sugiere un esquema de procesamiento de entrada propio integrado en el SDK.

Tampoco se han publicado datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO. El modelo se orienta a una tarea de clasificacion supervisada (pipeline `text-classification`) con 84 clases de idioma. Los SDKs de Swift, Kotlin y JavaScript ejecutan el mismo codigo Swift o un nucleo WebAssembly de 1,3 MB (con brotli), lo que garantiza comportamiento consistente entre plataformas.

## Capacidades

- Identificacion de idioma en 84 idiomas a partir de entradas muy cortas (desde tres palabras).
- Clasificacion de texto con salida estructurada: idioma, nivel de fiabilidad (`reliability`), lista de candidatos con probabilidades y bandera `isTooCloseToCall`.
- Deteccion explicita de ambiguedad: devuelve multiples candidatos cuando la frase es igualmente valida en varios idiomas.
- Inferencia sincronica sin runtime externo: `detect` no requiere `await` una vez cargado el modelo.
- Ejecucion 100% en dispositivo, sin descarga de red ni conexion a internet para la inferencia.
- Soporte multiplataforma: iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.
- Integracion con sistema de licencias y API key mediante el objeto `DesertAnt` compartido entre modelos del SDK.
- No soporta tool calling, agentes, vision, audio ni generacion de texto; es exclusivamente un clasificador.

## Casos de uso

- Autocompletado y correccion de teclado en movil: el modelo clasifica en microsegundos las primeras palabras tecleadas para seleccionar el diccionario y el modelo de lenguaje adecuados antes de que el usuario complete la frase.
- Enrutamiento de mensajes de chat: en una aplicacion de mensajeria, identificar el idioma de mensajes muy cortos permite dirigir la conversacion al agente o cola de atencion correctos sin esperar a texto mas largo.
- Busqueda multilingue en dispositivo: en cajas de busqueda offline, detectar el idioma de la consulta (a menudo de dos o tres palabras) habilita recuperacion y ranking adaptados al idioma sin enviar la consulta a un servidor.
- Moderacion y filtrado previo en el borde: clasificar el idioma de comentarios entrantes en el cliente para aplicar politicas de contenido o modelos de moderacion especificos por idioma antes de transmitir el dato.
- Internacionalizacion de interfaces: deteccion automatica del idioma de campos de texto libres (formularios, notas) para ofrecer traduccion o sugerencias de formato regional.
- Procesamiento de documentos y formularios offline: etiquetar el idioma de fragmentos cortos en aplicaciones de escritorio o moviles sin conectividad, por ejemplo en escaneo de recibos o etiquetas.
- Clasificacion de datos en el borde para pipelines de analitica: enriquecer eventos con el idioma detectado localmente, evitando envios innecesarios de texto sensible a la nube.
- Aplicaciones en navegador sin backend: gracias al nucleo WebAssembly de 1,3 MB, puede ejecutarse en el cliente para detectar el idioma de la entrada del usuario en herramientas web offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento explicitos son cualitativos: deteccion en "decenas de microsegundos" y pesos de 2 MB en int8. No se proporcionan metricas de precision, recall, F1 ni comparativas numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo ocupa 2 MB en int8 y no requiere acelerador grafico.
- GPU recomendadas: no requiere GPU; esta pensado para CPU en dispositivos moviles, escritorio y navegador.
- Compatibilidad con GPU de consumo: irrelevante; el modelo cabe en cualquier dispositivo con unos pocos megabytes de memoria libre.
- Opciones de despliegue: SDK oficial de Swift (iOS, macOS, tvOS, visionOS), SDK de Kotlin (Android, con librerias nativas arm64-v8a y x86_64), SDK de JavaScript/TypeScript con nucleo WebAssembly (navegador y Node). No se menciona soporte directo para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia de decenas de microsegundos por deteccion segun la documentacion del autor; no se publica throughput agregado.
- Requisitos adicionales en Android: permiso `INTERNET` y paso de un `Context` para la gestion de licencias. El SDK de Kotlin no funciona en JVM de escritorio ni en tests unitarios de host.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada (ni resultados de benchmarks propios ni de alternativas). A modo de referencia estructural, los modelos habituales de identificacion de idioma en el ecosistema abierto (como los basados en fastText o CLD3) suelen requerir vocabularios o modelos mayores, pero no se dispone de cifras verificadas para establecer una comparacion cuantitativa con Tongue.

| Modelo | Parametros | Contexto | Licencia | Formato | Benchmarks |
|---|---|---|---|---|---|
| Tongue (desert-ant-labs) | no disponible (2 MB int8) | no disponible | source-available | ONNX/int8 | no publicados |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia source-available (`desert-ant-labs-source-available`): no es una licencia open source aprobada por OSI; el uso comercial y la redistribucion estan sujetos a los terminos del enlace de licencia del autor, que deben revisarse antes de integrar el modelo en produccion.
- Sistema de licencias en tiempo de ejecucion: las aplicaciones en produccion deben configurar una API key mediante `DesertAnt.configure` y, en servidor, un `deviceIdSecret` y el `deviceId` del usuario final. En Android se exige el permiso `INTERNET`, lo que contradice parcialmente el caracter offline del modelo en el plano de la gestion de licencias.
- Ambiguedad inherente a entradas cortas: con tres palabras, frases como "la casa" son igualmente validas en varios idiomas; el modelo lo senala con `isTooCloseToCall`, pero el consumidor debe gestionar explicitamente ese caso.
- Cobertura limitada a 84 idiomas: no cubre todos los idiomas del mundo ni variantes dialectales; no hay datos sobre precision por idioma ni sobre idiomas con alfabetos poco representados.
- Ausencia de benchmarks publicados: no hay metricas de precision, recall o F1, lo que dificulta evaluar su calidad frente a alternativas.
- Alcance funcional restringido: es un clasificador de idioma, no un modelo generativo; no sirve para traduccion, generacion, razonamiento ni otras tareas.
- Dependencia del SDK: la distribucion de los pesos esta ligada al SDK de Desert-Ant-Labs (v7.1.1 en la documentacion), lo que introduce acoplamiento con el ecosistema del proveedor.
- En navegador, los dos ficheros del modelo (`tongue_int8.bin` y `tongue_meta.json`) deben servirse manualmente; un bundler no los sirve desde `node_modules` por defecto.
- El SDK de Kotlin es una libreria Android y no funciona en JVM de escritorio, servidor ni tests unitarios de host.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea en entradas muy cortas o ruidosas, sin garantia de calibracion publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/tongue
- Pesos version v1.0.0: https://huggingface.co/desert-ant-labs/tongue/tree/v1.0.0
- Demo: https://desertant.com/models/tongue/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
- Guia de servidor: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/notes/server.md
- Licencia: https://license.desertant.com/
