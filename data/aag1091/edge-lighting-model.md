# aag1091/edge-lighting-model

## Resumen

`aag1091/edge-lighting-model` es un repositorio de Hugging Face que no contiene un modelo de aprendizaje automatico entrenado, sino un paquete de codigo fuente reproducible para un parser deterministico en ingles de peticiones de brillo. Lo publica el usuario `aag1091` y se distribuye como un ZIP de recetas de construccion con verificacion criptografica (SHA-256), sin pesos, sin predicciones y sin runtime ensamblado.

El sistema interpreta peticiones explicitas de brillo (por nombre de entidad, area, planta o contexto del usuario) apoyandose en un inventario y una jerarquia de areas proporcionados por quien llama. No opera luces fisicamente ni verifica efectos reales. La innovacion principal es la reproducibilidad: fija por URL y SHA-256 tres dependencias (HassIL 3.13.1, unicode-rbnf 2.4.1 y PyYAML 6.0.3) y 13 ficheros de produccion de OHF-Voice, y valida la integridad del propio ZIP antes de construir el artefacto.

Su relevancia es acotada pero clara: es una alternativa sin modelo neuronal para automatizacion de voz o domotica con requisitos de determinismo y auditabilidad, donde un LLM introduciria no determinismo y latencia innecesarios. El repositorio ocupa 0,0 GB, tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parser deterministico basado en reglas (no es una red neuronal) |
| Parametros totales | no disponible (no contiene pesos entrenados) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica; procesa una fila JSONL por peticion) |
| Tipos de cuantizacion | no disponible (no aplica: no hay pesos) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | no disponible (no hay pesos; el artefacto es un ZIP con codigo y ficheros de recursos) |
| Version | 3.0.0 (receta de origen 1.0.0) |
| Dependencias fijadas | HassIL 3.13.1, unicode-rbnf 2.4.1, PyYAML 6.0.3 |
| Entorno de referencia | Windows x64, CPython 3.12.10, zlib 1.3.1 |
| Entrada / salida | JSONL por stdin / JSONL por stdout |

## Arquitectura y entrenamiento

No hay arquitectura neuronal ni proceso de entrenamiento: el proyecto es una receta de construccion que ensambla un parser de intenciones determinista a partir de ficheros de intenciones de OHF-Voice y de tres paquetes Python fijados por hash. El flujo de construccion es explicito: descarga del ZIP de origen con comprobacion de digest, `tools/fetch.py` para obtener las entradas (unico paso que requiere red), `tools/assemble.py` para generar el runtime y `tools/smoke.py` para las comprobaciones locales.

La ejecucion en tiempo de inferencia es totalmente offline: `submit.py --check` verifica el runtime y `submit.py -` procesa lotes JSONL. Cada fila exige un identificador de cadena unico, el texto, un contexto con area y un inventario con entidades, areas y plantas. La evaluacion se delega en un protocolo externo (scoring protocol del repositorio `netconfig-stateful-bench`); el autor no reclama ninguna puntuacion independiente. Las siete pruebas de humo ficticias (cuatro interpretaciones y tres retenciones, en ambos ordenes) solo acreditan reproducibilidad local.

## Capacidades

- Interpretacion de peticiones de brillo explicitas: por nombre de entidad, por area, por planta y por contexto de quien llama.
- Generacion de resultados deterministas: la misma entrada produce la misma salida, sin muestreo ni variabilidad estocastica.
- Retencion (withhold) de peticiones no soportadas o ambiguas en lugar de forzar una interpretacion erratica.
- Procesamiento por lotes mediante JSONL en stdin y stdout, apto para integracion en canalizaciones.
- Verificacion de integridad de artefactos: comprobacion de SHA-256 del ZIP de origen y de los manifiestos generados.
- Ejecucion completamente offline tras el paso de fetch, con CPython en modo aislado (`-I -S -B`).
- No incluye: generacion de texto libre, razonamiento, codigo, matematicas, vision, audio, tool calling arbitrario, agentes multietapa ni capacidad multilingue (solo ingles).
- No opera dispositivos fisicos ni verifica el efecto real sobre las luces: se limita a interpretar la peticion.

## Casos de uso

- Automatizacion de domotica local: actuaria como capa de resolucion de intent en un asistente de voz que traduce "sube el brillo del salon al 70 por ciento" en una accion estructurada sobre una entidad del inventario, sin salida a la nube ni latencia de un modelo generativo.
- Integracion en Home Assistant o hubs de voz: al usar HassIL y ficheros de intenciones de OHF-Voice, encaja en el ecosistema de intents habituales y permite reemplazar expresiones regulares propias por un parser comun y versionado.
- Despliegue en dispositivos de borde con recursos minimos: el runtime no requiere GPU ni memoria de pesos, por lo que puede correr en un mini PC, Raspberry Pi o contenedor de decenas de megabytes junto al broker de domotica.
- Validacion de poblacion y jerarquia de entidades: en instalaciones con muchas areas y plantas, delega la resolucion en el inventario aportado, de modo que los cambios de inventario no obligan a reentrenar nada.
- Auditoria y trazabilidad de automatizaciones: los hashes SHA-256 de manifiestos y ZIP permiten demostrar que el binario desplegado corresponde a una fuente concreta, requisito habitual en entornos regulados y en instalaciones criticas.
- Pruebas de regresion en CI: gracias a las comprobaciones de humo y a la salida JSONL determinista, sirve como oraculo en una bateria de pruebas de intents que detecte regresiones de parseo tras editar ficheros de intenciones.
- Investigacion sobre parsing hibrido: puede usarse como linea base determinista frente a clasificadores neuronales de intenciones para medir cuanto aporta realmente un modelo a la tarea de resolucion de comandos cortos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica expresamente que no reclama ninguna puntuacion independiente y que las siete pruebas de humo solo acreditan reproducibilidad local, no calidad del parser.

## Requisitos de hardware

- VRAM estimada: ninguna; el sistema es CPU-only y no contiene pesos.
- GPU recomendadas: no aplica.
- GPU de consumo: no aplica; funciona en cualquier CPU con CPython 3.12.
- Memoria RAM: no disponible cifra exacta; al no cargar red neuronal, el consumo se limita al interprete Python y a los datos del inventario.
- Despliegue: ejecucion directa con `submit.py` tras ensamblar el runtime; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI porque no existe modelo de pesos.
- Latencia y throughput: no disponibles. Al ser un parser de reglas sin inferencia neuronal, la latencia practica vendria dominada por la lectura y escritura de JSONL y por el tamano del inventario.
- Requisito operativo: el paso de fetch necesita acceso a red; la ejecucion posterior es offline. El entorno de referencia es Windows x64 con PowerShell, aunque el codigo es Python y el autor no documenta otros sistemas.

## Comparativa con modelos similares

| Aspecto | aag1091/edge-lighting-model | Asistentes basados en LLM (p. ej. modelos pequenos de intencion) | Parsers de intencion tipo Rasa / HassIL puros |
|---|---|---|---|
| Naturaleza | Parser deterministico por reglas con cadena de construccion verificada | Modelo generativo con pesos entrenados | Motores de intencion y entidades basados en reglas |
| Parametros | Ninguno | Cientos de millones a decenas de miles de millones | Ninguno |
| Contexto | Una peticion JSONL por fila | Ventana de miles a cientos de miles de tokens | No aplica |
| Determino | Si, por diseno | No, salvo temperatura cero y aun asi puede variar | Si |
| Idiomas | Solo ingles | Generalmente multilingues | Segun ficheros de intenciones |
| Licencia | no disponible | Diversas (Apache 2.0, MIT, Llama, etc.) | Diversas (Apache 2.0, MIT) |
| Hardware | CPU, sin GPU | GPU o CPU con alto consumo de RAM | CPU |
| Disponibilidad | Repositorio de 0,0 GB, 0 descargas, sin runtime publicado | Amplia en Hugging Face | Amplia |

La comparativa es estructural, ya que no hay datos de rendimiento publicados para este repositorio ni un conjunto de benchmarks comun. Cualquier comparacion numerica de precision quedaria fuera del material disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no responde a peticiones abiertas; solo interpreta peticiones de brillo explicitas.
- Alcance funcional reducido a brillo, con cuatro tipos de referencia (nombre, area, planta, contexto de quien llama); el resto de peticiones se retiene o se rechaza.
- Confia plenamente en el inventario suministrado: entidades, areas o plantas mal formadas producen resultados incorrectos o retenciones, no correcciones.
- Solo ingles; no hay soporte declarado de otros idiomas, a pesar de que el proyecto orbitan ficheros de OHF-Voice que pueden tener alcance mayor.
- No interactua con dispositivos fisicos ni verifica el estado real de las luces; integrarlo en produccion exige una capa de actuacion y verificacion propia.
- Licencia no especificada en la ficha de Hugging Face: no hay autorizacion explicita de uso comercial, por lo que debe tratarse como restringida hasta obtener aclaracion del autor.
- Los lotes malformados pueden terminar con codigo de salida 2, lo que exige gestion de errores en la integracion.
- Las pruebas de humo incluidas son ficticias y no sustituyen una evaluacion sobre datos reales; el autor remite a un protocolo externo de puntuacion.
- Requiere fijar exactamente los hashes de origen y de los manifiestos: cualquier cambio de compresion o de version de dependencia rompe la construccion, lo que complica actualizaciones.
- Repositorio sin historial de uso (0 descargas, 0 likes) y creado en diciembre de 2026: madurez y soporte comunitario no demostrados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aag1091/edge-lighting-model
- Ficheros de intenciones de OHF-Voice referenciados en la receta: https://github.com/OHF-Voice/intents/tree/7fa3f7306fd69852612c0e4d5f400bacad5a27ea
- Protocolo de evaluacion externo: https://github.com/aag1091-alt/netconfig-stateful-bench/blob/292ca253956aa6d72b4d672baa03eb7a30c6adad/tools/ohf-brightness-v1/PROTOCOL.md
- Paquetes fijados por la receta: HassIL 3.13.1, unicode-rbnf 2.4.1, PyYAML 6.0.3
