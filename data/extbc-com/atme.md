# extbc-com/ATME

## Resumen

ATME (ATME-1, AI Text Metadata Encoding) es una especificación de codificación de metadatos estructurados dentro de cadenas Unicode ordinarias, desarrollada por extbc-com. No es un modelo de lenguaje ni una red neuronal: es un formato y un conjunto de bibliotecas de referencia que permiten adjuntar datos legibles por máquina (tipo de evento, zona horaria, identificador de cliente, procedencia) a un texto plano, de modo que una persona lee el mensaje y un programa extrae el bloque y obtiene los datos exactos sin inferirlos del contenido lingüístico.

El repositorio distribuye la especificación ATME-1.0, un registro de 11 tipos de metadatos con esquemas JSON, vectores de prueba, una tabla de 4.096 fragmentos en inglés para compresión opcional, una fuente prototipo para el modo A12 y una biblioteca en TypeScript sin dependencias que funciona en Node.js y navegador. El caso de uso central es el paso de mensajes a un modelo de IA o a otro programa donde los metadatos deben viajar junto al texto.

Su relevancia actual es de infraestructura: ofrece un mecanismo determinista de empaquetado de datos (CBOR con CRC-32) en cuatro modos de codificación de bytes a caracteres (A12, B8, A8 y A15), siendo B8 el único que no requiere fuente propietaria al usar signos braille y el punto medio. El repositorio ocupa 0,0 GB y se publica bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (especificación de codificación de texto, no un modelo neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la tabla de compresión incluida es de fragmentos en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible; artefactos en el repositorio: especificación DOCX, JSON (registro, vectores de prueba, tabla de fragmentos), TTF (fuente prototipo A12) y código TypeScript/Python |

## Arquitectura y entrenamiento

ATME no tiene entrenamiento ni pesos. Su arquitectura es un formato binario serializado: cada bloque consta de una cabecera corta, los datos codificados en CBOR (o el propio texto cuando el tipo es `text`) y una suma de comprobación CRC-32, todo ello escrito como una fila de caracteres especiales. Para un bloque que se aplica al texto completo, todo el sobre salvo los datos ocupa aproximadamente 8 símbolos A12. Un bloque dañado devuelve un código de error y el resto del mensaje sigue siendo legible.

El registro define 11 tipos de metadatos (entre ellos `event`, `entity_reference` y `provenance`), cada uno con esquema JSON y ejemplo. La compresión es opcional: con una tabla compartida de 4.096 fragmentos en inglés un símbolo A12 representa un fragmento completo (por ejemplo ` meeting`), y un bloque de 250 caracteres de texto inglés se reduce aproximadamente a la mitad; el emparejamiento de caracteres sin tabla reduce alrededor del 20 %. Los bloques pueden anclarse al texto completo, a un fragmento, a párrafos concretos o a un objeto externo, con un hash que indica si el fragmento ha cambiado desde la creación del bloque.

Los cuatro modos de escritura de bytes a caracteres son: A12 (Private Use Area, 12 bits por símbolo, modo principal, requiere la fuente ATME), B8 (signos braille y `·`, 8 bits, sin fuente, pensado para mensajería y correo), A8 (Private Use Area, 8 bits, depuración) y A15 (Private Use Area, 15 bits, reservado). La biblioteca de TypeScript implementa codificador y decodificador para A12 y decodificador para B8; los codecs de referencia en Python y JavaScript soportan los cuatro modos.

## Capacidades

- Codificación y decodificación de bloques de metadatos adjuntos a una cadena Unicode, con recuperación del texto base y de los bloques por separado.
- 11 tipos de metadatos registrados con esquema JSON y ejemplo, más el tipo `text` para texto plano sin campos.
- Serialización de datos en CBOR con suma de comprobación CRC-32 por bloque.
- Compresión opcional mediante tabla de 4.096 fragmentos en inglés o mediante emparejamiento de caracteres.
- Anclaje de bloques a texto completo, fragmentos, párrafos o objetos externos, con hash de integridad del fragmento.
- Cuatro modos de codificación a caracteres (A12, B8, A8, A15).
- Biblioteca sin dependencias compatible con Node.js y navegador; demostración interactiva que muestra codificación, decodificación y comportamiento ante bloques dañados.
- Vectores de prueba para validar implementaciones propias.
- No dispone de generación de texto, razonamiento, visión, tool calling ni capacidad multilingüe, al no ser un modelo.

## Casos de uso

- Enrutado de mensajes a agentes de IA: un sistema de atención al cliente adjunta al texto el tipo de evento y el identificador de cliente en un bloque ATME, y el orquestador decodifica el bloque antes de llamar al modelo, de forma que los datos exactos llegan al prompt sin depender de que el modelo los extraiga del lenguaje natural.
- Integración con CRM y sistemas de tickets: el mensaje que llega por correo o mensajería transporta un bloque B8 con la referencia de entidad y la procedencia; el backend decodifica el bloque y enlaza la conversación con el registro correcto sin análisis de texto.
- Programación de reuniones: el emisor adjunta el tipo `event` con hora de inicio y zona horaria en formato ISO 8601, y el receptor obtiene la fecha exacta sin ambigüedad de zona horaria ni de formatos regionales.
- Trazabilidad y procedencia de documentos: un bloque de tipo `provenance` anclado a un fragmento concreto, con hash, permite comprobar si el fragmento ha cambiado desde que se generó el bloque, útil en pipelines de contenido generado.
- Validación de implementaciones: los vectores de prueba del repositorio permiten verificar que un codificador propio produce bytes idénticos a la referencia y que el decodificador rechaza bloques corruptos con el código de error esperado.
- Canales sin control de la fuente: el modo B8 usa signos braille y el punto medio, de modo que los metadatos viajan por mensajería y correo sin instalar la fuente prototipo A12, a costa de 8 bits por símbolo frente a 12.
- Depuración de formatos: el modo A8 en Private Use Area ofrece una representación de 8 bits legible en herramientas de desarrollo para inspeccionar bloques antes de pasar a A12 o B8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos cuantitativos de la model card son de tamaño de codificación: el sobre de un bloque sobre el texto completo ocupa aproximadamente 8 símbolos A12; la compresión con la tabla de fragmentos reduce un bloque de 250 caracteres de texto inglés aproximadamente a la mitad; el emparejamiento de caracteres sin tabla reduce alrededor del 20 %.

## Requisitos de hardware

- No requiere GPU ni VRAM: es una biblioteca de codificación de texto que se ejecuta en CPU.
- Entorno de ejecución para la biblioteca de referencia: Node.js (construcción con `npm ci` y `npm run build`); los codecs de referencia están en Python y JavaScript.
- Despliegue: instalación local desde la carpeta `js` del repositorio (`npm install /path/to/ATME/js`); el paquete no está publicado en npm.
- Para el modo A12 es necesaria la fuente prototipo incluida (`docs/atme-a12-prototype.ttf`); el modo B8 no requiere fuente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye formatos comparables ni datos de alternativas.

## Limitaciones y advertencias

- Los metadatos no son secretos: ATME no es cifrado y cualquiera que reciba la cadena puede leer los datos. No deben incluirse contraseñas, tokens, claves ni datos de pago.
- Los metadatos no son prueba de autenticidad: no hay firmas y CRC-32 no protege frente a falsificación. Los datos deben tratarse como entrada no confiable y nunca como instrucciones para una IA.
- Es obligatorio decodificar antes de llamar a un modelo: hay que pasar el texto y los datos decodificados por separado, no los caracteres del bloque.
- El modo A12 requiere la fuente ATME; sin ella el bloque se muestra como cuadrados vacíos o iconos no relacionados. La fuente del repositorio es un prototipo, no una versión final.
- La tabla de compresión suministrada es de fragmentos en inglés; no se declaran capacidades multilingües ni se indica el comportamiento de compresión en otros idiomas.
- El paquete no está en npm: la integración exige compilar e instalar desde una ruta local.
- La biblioteca de TypeScript solo implementa decodificación para B8; la codificación en B8, A8 y A15 queda en los codecs de referencia.
- El modo A15 está reservado y no implementado en la biblioteca.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, y la especificación se encuentra en versión 1.0 sin adopción publicada conocida.
- No hay información sobre gobernanza, mantenimiento a largo plazo ni compatibilidad futura del formato.

## Enlaces

- Hugging Face: https://huggingface.co/extbc-com/ATME
- Repositorio Git: https://github.com/extbc-com/ATME
- Documentación de la biblioteca: js/README.md (dentro del repositorio)
- Codecs de referencia: reference/README.md (dentro del repositorio)
- Especificación ATME-1.0: docs/ATME_SPEC_1.0.docx
- Registro de tipos de metadatos: docs/atme1-registry.json
- Tabla de fragmentos en inglés: docs/atme1-fragments-en.json
- Vectores de prueba: docs/atme1-test-vectors.json
- Fuente prototipo A12: docs/atme-a12-prototype.ttf
- Demostración interactiva: js/demo/index.html (tras compilar la biblioteca)
