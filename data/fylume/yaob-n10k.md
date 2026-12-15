# fylume/yaob-n10k

## Resumen

Yaob N10K 0.1.0 es una red de conocimiento estructurada para el ecosistema MPN (Modular Persistent Network) desarrollada por fylume, publicada como release archivada el 12 de noviembre de 2026 y convertida a formato FG-MPN el 22 de noviembre de 2026. No es un modelo de lenguaje: se trata de una base de datos de grafos con 10.000 nodos en uso (9.808 nodos de conocimiento, uno por articulo de Wikipedia en ingles con los hechos de su elemento de Wikidata, mas 192 nodos de procedimiento) y 105.857 relaciones tipadas, junto con 160 nodos canario ficticios para diagnostico.

El repositorio incluye la misma red en dos formatos (FG-MPN store de solo lectura y MPN Studio network store en SQLite) y el checkpoint del router entrenado que un emparejamiento de Studio usa para seleccionar nodos. Segun la propia model card, no hay modelo de lenguaje, ni encoder, ni core en el repositorio, por lo que los ficheros no pueden responder preguntas por si solos: se necesita un core y un encoder para formar un emparejamiento de respuesta.

Esta release esta archivada y sin mantenimiento, sustituida por Yaob N10K-C4B y Yaob N119M-C4B. La relevancia actual es como artefacto reproducible para investigacion sobre redes de conocimiento persistentes, enrutado de nodos y evaluacion de sistemas que deben extraer hechos de una red en lugar de generarlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de conocimiento modular persistente (MPN / FG-MPN); no es un transformer ni un modelo neuronal de lenguaje |
| Parametros totales | No disponible (no es un modelo de parametros; incluye un router entrenado de 43.418.451 bytes y un fichero de embeddings `node_emb.f16.npy` de 20.807.808 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto textual) |
| Tipos de cuantizacion | No disponible; embeddings en `float16` (`node_emb.f16.npy`) |
| Idiomas soportados | No disponibles en la ficha de Hugging Face; la model card indica nodos basados en articulos de Wikipedia en ingles y hechos de Wikidata |
| Licencia | Mixta por fichero: datos de red bajo CC BY-SA 4.0 (hechos de Wikidata CC0); router entrenado bajo Fylume Source-Available Terms 1.0 (`LICENSE-ROUTER`); etiqueta de licencia `cc-by-sa-4.0-data-and-fylume-router-terms` |
| Formato de pesos | FG-MPN (`fgmpn` 0.2.2, `fgmpn-manifest/1`, generacion 1), MPN Studio network store (SQLite, schema_version 1), checkpoint de router de MPN Studio (`ck-261111-200127-6f01ff`), `.npy` para embeddings |

## Arquitectura y entrenamiento

Yaob N10K 0.1.0 no sigue una arquitectura de red neuronal convencional. Es una red de conocimiento persistente modular: 10.160 nodos almacenados, de los cuales 10.000 estan en uso (validados y buscables), repartidos en 19 modulos MPN (18 modulos de dominio mas el modulo `diagnostic-canary` deshabilitado). Los nodos se organizan con 12.254 membresias de modulo (10.160 primarias y 2.094 compartidas) y 105.857 relaciones tipadas, almacenadas en el FG-MPN store en ambas direcciones (211.714 filas de relacion).

Los nodos de conocimiento corresponden a articulos de Wikipedia en ingles con los hechos de su elemento de Wikidata; los nodos de procedimiento describen una funcion con su formula, parametros y un ejemplo resuelto, pero no contienen el codigo que la ejecuta. Los 160 nodos canario contienen hechos inventados sobre entidades inexistentes, tienen el modulo deshabilitado y estado `quarantined` en el FG-MPN store, y nunca se devuelven en busquedas; sirven para verificar que un sistema toma sus hechos de la red. El router entrenado incluido (`studio/network/checkpoint/`) es el componente aprendido que un emparejamiento de MPN Studio usa para elegir nodos. No se detallan en la informacion disponible datos sobre el proceso de entrenamiento del router, el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Almacenamiento y recuperacion de hechos estructurados: 9.808 nodos de conocimiento con hechos de Wikidata y 105.857 relaciones tipadas.
- Navegacion y recorrido del grafo: relaciones bidireccionales almacenadas (211.714 filas) para exploracion y traversal.
- Busqueda indexada por titulos: indice `seg-000001.fgs.fti` en el FG-MPN store.
- Organizacion modular por dominio: 18 modulos de dominio (history, geography-geopolitics, biology, engineering-technology, arts-literature-music, physics, mathematics-statistics, medicine-health, philosophy-religion, computing-ai, chemistry, civics-law, earth-environment, economics-business, astronomy, language-linguistics, psychology-society, everyday-life).
- Nodos de procedimiento: 192 nodos con formula, parametros y ejemplo resuelto de una funcion.
- Enrutado de nodos mediante router entrenado: selecciona nodos para un emparejamiento de MPN Studio.
- Diagnostico de fidelidad a la red: 160 nodos canario con hechos inventados para comprobar que un sistema no los usa como conocimiento.
- Edicion de la red: el formato MPN Studio (SQLite) permite abrir, editar y emparejar la red con un core.
- No incluye generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues propias: segun la model card, no hay modelo de lenguaje, encoder ni core en el repositorio.

## Casos de uso

- Evaluacion de fidelidad factual en sistemas RAG: los 160 nodos canario con hechos inventados permiten comprobar si un sistema de respuesta extrae sus hechos de la red o los inventa; si el sistema devuelve un hecho canario como valido, falla la prueba.
- Investigacion sobre enrutado de nodos: el checkpoint del router (`ck-261111-200127-6f01ff`) permite estudiar y reproducir como un emparejamiento de MPN Studio selecciona nodos para responder, con resultados publicados reproducibles gracias a que la release esta archivada sin cambios.
- Exploracion y traversal de grafos de conocimiento: el FG-MPN store de solo lectura (11,28 MB) con 105.857 relaciones bidireccionales sirve para analisis de redes, busqueda por titulo y recorrido de relaciones en otros runtimes.
- Edicion y curacion de conocimiento en MPN Studio: el formato SQLite (108,86 MB) permite abrir la red, editar nodos y relaciones, y emparejarla con un core para que un modelo responda a partir de ella.
- Benchmark de sistemas de respuesta basados en red: al estar archivada con todos los ficheros y revisiones, permite comparar resultados de distintos cores y encoders sobre exactamente el mismo contenido de red.
- Reproduccion de resultados publicados: la release 0.1.0 conserva cada fichero y revision para que los pins existentes y los resultados publicados sigan siendo reproducibles.
- Base para dominios especificos: los modulos por dominio (por ejemplo, history con 980 nodos primarios y 243 compartidos, o geography-geopolitics con 900 primarios y 782 compartidos) permiten acotar subconjuntos tematicos para experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No es un modelo de inferencia neuronal, por lo que no requiere VRAM de GPU para ejecutarse como red de conocimiento.
- Tamano en disco: 164.721.087 bytes en 35 ficheros (mas `fylume-release.json` y `SHA256SUMS`); el repositorio de Hugging Face ocupa 0,2 GB.
- Desglose por componente: FG-MPN store 11.283.574 bytes; MPN Studio network store (SQLite) 108.859.392 bytes; checkpoint del router 43.418.451 bytes; documentos 1.159.670 bytes.
- GPU recomendadas: no aplica para el almacenamiento y la busqueda en la red; para el core y el encoder que se emparejen con la red, los requisitos dependen de esos componentes, no de esta release.
- Cabe en cualquier equipo consumer: el store FG-MPN completo ocupa unos 11 MB y el SQLite unos 109 MB.
- Opciones de despliegue: runtime `fgmpn` 0.2.2 para el store de solo lectura; MPN Studio para el formato SQLite con edicion y emparejamiento con un core. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Yaob N10K 0.1.0 | Yaob N10K-C4B | Yaob N119M-C4B |
|---|---|---|---|
| Tipo | Red de conocimiento MPN archivada | Red de conocimiento MPN (sucesora) | Red de conocimiento MPN (sucesora) |
| Estado | Archivada, sin mantenimiento | Activa segun la model card | Activa segun la model card |
| Nodos en uso | 10.000 (9.808 conocimiento + 192 procedimiento) | No disponible | No disponible |
| Relaciones | 105.857 | No disponible | No disponible |
| Licencia | CC BY-SA 4.0 (datos) + Fylume Source-Available Terms 1.0 (router) | No disponible | No disponible |

La model card indica que Yaob Next N10K es la misma red en una revision posterior: conserva todos los nodos y relaciones de esta release sin cambios (salvo tres nodos editados) y anade 7 nodos y 31 relaciones (Canberra, los estados y territorio de Australia y hechos relacionados). Recomienda usar Yaob Next N10K salvo que se necesite exactamente el contenido de la 0.1.0. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: sin un core y un encoder emparejados, los ficheros no pueden responder preguntas por si solos.
- Release archivada y sin mantenimiento: sustituida por Yaob N10K-C4B y Yaob N119M-C4B; usar solo si se necesita el contenido exacto de la 0.1.0.
- Cobertura limitada: 9.808 nodos de conocimiento, uno por articulo de Wikipedia en ingles; el conocimiento fuera de esa seleccion no esta presente.
- Idioma: los nodos se basan en Wikipedia en ingles y hechos de Wikidata; no se declaran idiomas soportados en la ficha de Hugging Face.
- Contiene 160 nodos canario con hechos inventados sobre entidades inexistentes; estan en cuarentena y deshabilitados, pero un sistema mal integrado podria exponerlos si no respeta el estado `quarantined`.
- Los nodos de procedimiento no contienen el codigo que ejecuta la funcion, solo formula, parametros y ejemplo.
- Licencia mixta por fichero: los datos de red son CC BY-SA 4.0 (con hechos de Wikidata CC0) y el router esta bajo Fylume Source-Available Terms 1.0; hay que revisar `LICENSE-ROUTER`, `README` y `ATTRIBUTION.md` antes de cualquier uso comercial.
- El router es un componente aprendido: su comportamiento de seleccion de nodos no se detalla en la informacion disponible.
- Riesgo de alucinacion: no aplica al artefacto en si, pero si al sistema que lo empareje con un core; los canarios existen precisamente para detectarlo.

## Enlaces

- Hugging Face: https://huggingface.co/fylume/yaob-n10k
- Sucesora Yaob N10K-C4B: https://huggingface.co/fylume/yaob-n10k-c4b
- Sucesora Yaob N119M-C4B: https://huggingface.co/fylume/yaob-n119m-c4b
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
