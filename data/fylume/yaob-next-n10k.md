# fylume/yaob-next-n10k

## Resumen

Yaob Next N10K es un repositorio de datos y artefactos de conocimiento para el sistema MPN (Modular Persistent Network) desarrollado por fylume, no un modelo de lenguaje. Contiene una red de conocimiento de 10.007 nodos en uso (9.815 nodos de conocimiento, uno por articulo de Wikipedia en ingles con los hechos de su elemento de Wikidata, mas 192 nodos de procedimiento) y 105.888 relaciones tipadas, junto con 160 nodos canario ficticios para diagnostico. Se distribuye en dos formatos: un almacen FG-MPN de solo lectura (11,3 MB) y un almacen SQLite para MPN Studio (110,9 MB), ademas de un checkpoint de router entrenado (43,4 MB).

El repositorio no incluye modelo de lenguaje, encoder ni nucleo cognitivo, por lo que los ficheros no pueden responder preguntas por si solos: requieren emparejarse con un core y un encoder. Es la red del release Yaob N10K-C4B 0.2.0 (13 de noviembre de 2026), convertida a FG-MPN el 22 de noviembre de 2026, y anade 7 nodos y 31 relaciones respecto a la version 0.1.0.

Su relevancia radica en que propone un enfoque de conocimiento estructurado y trazable (hechos con fuente, relaciones tipadas, modulos por dominio) como alternativa o complemento a la memoria parametrica de los LLM, con un router aprendido que selecciona nodos en tiempo de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de conocimiento MPN (Modular Persistent Network) con router aprendido; no es un transformer ni un modelo de lenguaje |
| Parametros totales | No disponible (no es un modelo neuronal de parametros; el router es un checkpoint entrenado de 43,4 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponibles (el contenido de conocimiento proviene de Wikipedia en ingles y Wikidata) |
| Licencia | Mixta: datos bajo CC BY-SA 4.0 (hechos de Wikidata CC0); router bajo Fylume Source-Available Terms 1.0; licencia declarada en el repo: cc-by-sa-4.0-data-and-fylume-router-terms |
| Formato de pesos | FG-MPN (`fgmpn` 0.2.2, `fgmpn-manifest/1`, generacion 1), almacen SQLite de MPN Studio (schema_version 1), checkpoint de router de MPN Studio (`ck-261111-200127-6f01ff`) |

Datos adicionales del repositorio: 10.167 nodos almacenados, 10.007 en uso (9.815 de conocimiento + 192 de procedimiento), 160 nodos canario, 105.888 relaciones (211.776 filas almacenadas en ambos sentidos), 19 modulos (18 de dominio + modulo `diagnostic-canary` deshabilitado), 12.263 pertenencias a modulos (10.167 primarias + 2.096 compartidas). Tamano total: 166.730.907 bytes en 35 ficheros.

## Arquitectura y entrenamiento

El sistema se organiza en tres capas: un nucleo cognitivo (core), una red de conocimiento (network) y un runtime. Este repositorio contiene unicamente la red y el router entrenado. La red se estructura en modulos por dominio (arts-literature-music, astronomy, biology, chemistry, civics-law, computing-ai, earth-environment, economics-business, engineering-technology, everyday-life, geography-geopolitics, history, language-linguistics, mathematics-statistics, medicine-health, philosophy-religion, physics, psychology-society), con pertenencias primarias y compartidas. Los nodos de conocimiento corresponden a articulos de Wikipedia en ingles con los hechos de su elemento de Wikidata; los nodos de procedimiento describen una funcion con su formula, parametros y un ejemplo resuelto, sin incluir el codigo que la ejecuta.

El router es un checkpoint entrenado (`studio/network/checkpoint/`, identificador `ck-261111-200127-6f01ff`) que un emparejamiento de MPN Studio usa para seleccionar nodos. El almacen FG-MPN es de solo lectura y soporta exploracion, busqueda y recorrido; el almacen SQLite permite abrir, editar y emparejar con un core. No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento del router ni sobre el uso de RLHF o DPO.

## Capacidades

- Almacenamiento y recuperacion de hechos estructurados con fuente (Wikipedia/Wikidata) y relaciones tipadas.
- Busqueda y recorrido de la red mediante el almacen FG-MPN de solo lectura.
- Seleccion de nodos mediante un router aprendido en emparejamientos con un core.
- Organizacion modular por dominio con pertenencias primarias y compartidas.
- Nodos de procedimiento con formula, parametros y ejemplo resuelto (sin codigo ejecutable).
- Nodos canario ficticios para verificar que un sistema toma sus hechos de la red y no los inventa.
- No incluye generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues por si mismo: estas dependen del core y del encoder con los que se empareje.

## Casos de uso

- Recuperacion aumentada de hechos con trazabilidad: un sistema emparejado con un core y un encoder puede consultar la red para obtener hechos con fuente (Wikipedia/Wikidata) y relaciones tipadas, reduciendo alucinaciones al anclar las respuestas en nodos verificados.
- Verificacion de sistemas de IA: los 160 nodos canario ("The Effaneilt Institute was founded in 1800.") permiten comprobar que un sistema toma sus hechos de la red y no los inventa, ya que nunca se devuelven en busquedas.
- Exploracion y analisis de conocimiento por dominio: el almacen FG-MPN de solo lectura y los 18 modulos de dominio permiten recorrer y analizar subgrafos tematicos (historia, geografia, fisica, etc.) en pipelines de investigacion.
- Edicion y curacion de conocimiento: el almacen SQLite de MPN Studio (schema_version 1) permite abrir, editar y mantener la red antes de emparejarla con un core.
- Evaluacion de routers: el checkpoint del router (`ck-261111-200127-6f01ff`) permite medir y comparar estrategias de seleccion de nodos en emparejamientos con distintos cores.
- Prototipado de agentes con memoria estructurada: un core emparejado con la red puede usar los nodos de procedimiento (formula, parametros, ejemplo) como plantillas para tareas de calculo o razonamiento guiado.
- Desarrollo de runtimes alternativos: el formato FG-MPN (`fgmpn` 0.2.2, `fgmpn-manifest/1`, generacion 1) esta pensado para otros runtimes que quieran leer, buscar y recorrer la red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No es un modelo de lenguaje: no requiere VRAM para inferencia en el sentido habitual. El almacen FG-MPN ocupa 11.281.961 bytes y el almacen SQLite 110.870.528 bytes; el router 43.418.451 bytes.
- El consumo de memoria depende del core y del encoder con los que se empareje, no de este repositorio.
- GPU recomendadas: no disponible (depende del core y del encoder).
- Cabe en cualquier equipo consumer para almacenar y explorar los datos (menos de 170 MB en total); la inferencia depende del core.
- Opciones de despliegue: MPN Studio (para abrir, editar y emparejar con un core) y runtimes compatibles con FG-MPN (`fgmpn` 0.2.2); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Yaob Next N10K | Yaob N10K-C4B | Modelos de lenguaje de ~10K nodos de conocimiento |
|---|---|---|---|
| Tipo | Red de conocimiento + router | Paquete completo (core + red + runtime) | Memoria parametrica en pesos |
| Tamano | 166,7 MB en 35 ficheros | No disponible | Depende del modelo |
| Contexto | No aplica | No disponible | No disponible |
| Licencia | Mixta (CC BY-SA 4.0 datos + Fylume Source-Available Terms 1.0 router) | No disponible | No disponible |
| Disponibilidad | Repositorio Hugging Face `fylume/yaob-next-n10k` | Repositorio Hugging Face `fylume/yaob-n10k-c4b` | No disponible |

No se dispone de datos de rendimiento para establecer comparativas cuantitativas con modelos de lenguaje.

## Limitaciones y advertencias

- No es un modelo de lenguaje: sin core y encoder no puede responder preguntas; los ficheros son datos y un router.
- El contenido de conocimiento proviene de Wikipedia en ingles y Wikidata, por lo que hereda sus sesgos y lagunas; no se declaran idiomas soportados.
- Los 160 nodos canario son hechos inventados y estan deshabilitados (modulo `diagnostic-canary`, estado `quarantined`, nunca devueltos por busqueda); no deben tratarse como conocimiento.
- Los nodos de procedimiento no contienen el codigo que ejecuta la funcion, solo la descripcion, formula, parametros y ejemplo.
- Licencia mixta por fichero: los datos son CC BY-SA 4.0 (con atribucion y compartir igual) y el router se rige por Fylume Source-Available Terms 1.0; es necesario revisar `LICENSE-ROUTER` y `ATTRIBUTION.md` antes de uso comercial.
- La red corresponde a la revision 0.2.0 (7 nodos y 31 relaciones anadidos respecto a 0.1.0, con tres nodos editados: Sydney, Melbourne, Australia); usar el paquete original solo si se necesita exactamente el contenido 0.1.0.
- El almacen FG-MPN es de solo lectura; para editar es necesario el almacen SQLite de MPN Studio.
- No se han publicado benchmarks ni datos de latencia o throughput.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fylume/yaob-next-n10k
- Paquete completo Yaob N10K-C4B: https://huggingface.co/fylume/yaob-n10k-c4b
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Resultado de busqueda web (sin relacion con el modelo): https://discords.com/templates/id/7bDXa4FzSmhJ
