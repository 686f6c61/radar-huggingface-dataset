# fylume/yaob-n10k-mpn

## Resumen

Yaob N10K MPN es un repositorio de red de conocimiento estructurado (knowledge network) desarrollado por fylume, empaquetado en el formato FG-MPN (Modular Persistent Network). No es un modelo de lenguaje: contiene 10.007 nodos en uso (9.815 nodos de conocimiento, uno por artículo de Wikipedia en inglés con los hechos de su elemento de Wikidata, más 192 nodos de procedimiento), 160 nodos canario ficticios de diagnóstico y 105.888 relaciones tipadas. El repositorio incluye además un router entrenado que permite seleccionar nodos.

La relevancia de este paquete radica en que constituye el componente de red del modelo completo Yaob N10K-C4B 0.2.0 (publicado el 13 de noviembre de 2026 y convertido a FG-MPN el 22 de noviembre de 2026). Se distribuye de forma separada para permitir emparejar la red con un núcleo cognitivo y un encoder distintos. Sin esos componentes, los ficheros no pueden responder preguntas por sí solos.

El repositorio ocupa 0,2 GB (166.730.907 bytes en 35 ficheros) y se organiza en 19 módulos (18 módulos de dominio más un módulo de diagnóstico deshabilitado), con 12.263 pertenencias a módulos (10.167 primarias y 2.096 compartidas). Las licencias difieren por fichero: los datos de la red están bajo CC BY-SA 4.0 y el router entrenado bajo los términos de pesos de Fylume.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de conocimiento modular persistente (FG-MPN, formato `fgmpn` 0.2.2, `fgmpn-manifest/1`, generación 1) y almacén MPN Studio (SQLite, schema_version 1) |
| Parametros totales | No aplica (no es un modelo neuronal de lenguaje; no disponible como parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica (no es un modelo de pesos neuronales) |
| Idiomas soportados | No disponible (el contenido proviene de Wikipedia en inglés y Wikidata) |
| Licencia | Datos: CC BY-SA 4.0 (hechos de Wikidata CC0); router: Fylume Source-Available Terms 1.0 (weights) |
| Formato de pesos | FG-MPN (`store/`, `modules.json`), SQLite (`yaob-n10k.sqlite`), checkpoint de router MPN Studio (`ck-261111-200127-6f01ff`) |

## Arquitectura y entrenamiento

El paquete no contiene un transformer, un encoder ni un núcleo cognitivo. Se trata de una red de conocimiento almacenada en dos formatos equivalentes: un almacén FG-MPN de solo lectura (`store/`, 11.281.961 bytes) pensado para exploración, búsqueda y recorrido, y un almacén SQLite de MPN Studio (110.870.528 bytes) pensado para abrir, editar y emparejar con un núcleo. La red se organiza en 19 módulos (18 de dominio más el módulo `diagnostic-canary` deshabilitado) con 10.167 nodos almacenados y 105.888 relaciones (211.776 filas en el almacén FG-MPN, cada relación en ambos sentidos).

El contenido proviene de Wikipedia en inglés y Wikidata: 9.815 nodos de conocimiento (uno por artículo con los hechos de su elemento de Wikidata) y 192 nodos de procedimiento que describen una función con su fórmula, parámetros y un ejemplo resuelto, sin incluir el código que la ejecuta. Los 160 nodos canario son hechos inventados sobre entidades inexistentes, con módulo deshabilitado y estado en cuarentena, que nunca devuelve la búsqueda; sirven para verificar que un sistema toma sus hechos de la red. El router entrenado (`studio/network/checkpoint/`, 43.418.451 bytes) es el componente aprendido que una pareja de MPN Studio usa para seleccionar nodos. No se dispone de información sobre el proceso de entrenamiento del router ni sobre el dataset utilizado.

## Capacidades

- Almacenamiento y recuperación de conocimiento estructurado con 10.007 nodos en uso y 105.888 relaciones tipadas.
- Búsqueda y recorrido sobre el almacén FG-MPN de solo lectura.
- Edición y apertura mediante MPN Studio sobre el almacén SQLite.
- Selección de nodos mediante el router entrenado incluido.
- Organización modular en 18 dominios (arte, astronomía, biología, química, derecho, computación, tierra y medio ambiente, economía, ingeniería, vida cotidiana, geografía, historia, lingüística, matemáticas, medicina, filosofía, física, psicología).
- Nodos de procedimiento con fórmula, parámetros y ejemplo resuelto (sin código ejecutable).
- Nodos canario para pruebas de fidelidad de hechos (no son conocimiento y no tienen relaciones).
- No incluye generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades multilingües: requiere un núcleo y un encoder externos.

## Casos de uso

- Verificación de fidelidad de hechos en sistemas RAG: los 160 nodos canario permiten comprobar que un sistema emparejado responde a partir de la red y no inventa hechos, ya que la búsqueda nunca devuelve los canarios.
- Exploración y recorrido de conocimiento sin núcleo: el almacén FG-MPN de solo lectura permite búsquedas y recorridos sobre 10.007 nodos y 105.888 relaciones con un runtime compatible con `fgmpn` 0.2.2, sin necesidad de modelo de lenguaje.
- Emparejamiento con núcleos alternativos: al distribuirse la red separada del núcleo, se puede combinar con un núcleo cognitivo y un encoder distintos del original para experimentar con distintas configuraciones de respuesta.
- Edición y curaduría de la red en MPN Studio: el almacén SQLite permite abrir, editar y mantener los módulos de dominio (por ejemplo, corregir o ampliar los nodos de historia o geografía) antes de emparejarlos con un núcleo.
- Base de conocimiento por dominios para aplicaciones educativas: los 18 módulos de dominio con recuentos conocidos (por ejemplo, 982 nodos primarios en historia, 904 en geografía, 760 en biología) permiten acotar el alcance de una consulta a un área concreta.
- Integración de procedimientos estructurados: los 192 nodos de procedimiento, con fórmula, parámetros y ejemplo resuelto, sirven como referencia para sistemas que necesiten describir funciones matemáticas o científicas sin ejecutar código.
- Evaluación comparativa de routers: el checkpoint de router incluido (`ck-261111-200127-6f01ff`) permite comparar su selección de nodos frente a otros routers o estrategias de recuperación sobre la misma red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el paquete no contiene un modelo neuronal y no requiere GPU para su lectura o exploración.
- GPU recomendadas: no disponible (no se requiere GPU para usar los almacenes; el router es un checkpoint de 43.418.451 bytes cuyo coste de inferencia no está documentado).
- Cabe en cualquier equipo con 0,2 GB de almacenamiento libre para el repositorio completo; el almacén FG-MPN de solo lectura ocupa 11.281.961 bytes y el SQLite 110.870.528 bytes.
- Opciones de despliegue: runtime compatible con `fgmpn` 0.2.2 para el almacén FG-MPN; MPN Studio para el almacén SQLite y el router; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (redes de conocimiento empaquetadas para emparejar con un núcleo cognitivo). Como referencia interna, el propio autor remite al paquete completo Yaob N10K-C4B 0.2.0, que incluye núcleo, red y runtime en una sola descarga, frente a este repositorio que solo contiene la red y el router.

## Limitaciones y advertencias

- No es un modelo de lenguaje: los ficheros no pueden responder preguntas por sí solos; requieren un núcleo y un encoder externos.
- El contenido proviene de Wikipedia en inglés y Wikidata, por lo que hereda los sesgos y lagunas de esas fuentes; no se documentan idiomas soportados distintos del inglés.
- Los 160 nodos canario contienen hechos inventados sobre entidades inexistentes; están en cuarentena y la búsqueda nunca los devuelve, pero permanecen en el paquete.
- Los nodos de procedimiento describen funciones con fórmula y parámetros, pero no contienen el código que las ejecuta.
- Licencias distintas por fichero: los datos de la red son CC BY-SA 4.0 (con hechos de Wikidata CC0) y el router está bajo Fylume Source-Available Terms 1.0 (weights), no bajo una licencia de código abierto estándar; hay que revisar `LICENSE-ROUTER` y `ATTRIBUTION.md` antes de uso comercial.
- El repositorio corresponde a la revisión 0.2.0 de la red (añade 7 nodos y 31 relaciones y edita tres nodos respecto a 0.1.0); si se necesita exactamente el contenido 0.1.0 hay que usar el paquete original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se documenta pipeline ni idiomas en los metadatos de Hugging Face.
- El router es un checkpoint entrenado cuyo proceso de entrenamiento y evaluación no está documentado en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fylume/yaob-n10k-mpn
- Paquete completo Yaob N10K-C4B: https://huggingface.co/fylume/yaob-n10k-c4b
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Ficheros de documentación incluidos en el repositorio: `README.md`, `ATTRIBUTION.md`, `VERIFICATION.md`, `fylume-release.json`, `SHA256SUMS`
- Términos del router: `studio/network/checkpoint/LICENSE-ROUTER` (incluido en el repositorio)
