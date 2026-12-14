# gravion-ux/gravion-search

## Resumen

Gravion Search es un modulo de recuperacion (retrieval) publicado por el usuario gravion-ux dentro de la plataforma modular Gravion AI, atribuida a Priyanshu Kumar Thakur. Se presenta como un componente especializado en busqueda offline que se ejecuta en CPU, sin necesidad de red ni de clave de API, y que forma parte de un ecosistema declarado de 19 modelos propios. El artefacto publicado incluye pesos de un clasificador local de n-gramas dispersos con 39.404 parametros, entrenado exclusivamente sobre un corpus semilla propiedad del autor.

El modelo declara una ventana de contexto de 131.072 tokens y la capacidad de "retrieval", pero el componente efectivamente publicado es un clasificador de 48 clases de respuesta entrenado con 192 ejemplos, con un mecanismo de reserva determinista cuando no hay coincidencia fiable. No es un modelo generativo de lenguaje: es un modulo de enrutamiento y ranking de busqueda de muy bajo peso.

Su relevancia practica es limitada y debe evaluarse con cautela: la model card no aporta informacion sobre arquitectura detallada, datos de entrenamiento mas alla del corpus semilla, evaluacion o idiomas. La ficha siguiente refleja unicamente lo que la informacion disponible permite afirmar, marcando como "no disponible" todo aquello que el autor no documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador local de n-gramas dispersos (sparse n-gram classifier) con ranking por embeddings dispersos; no se documenta la arquitectura subyacente completa |
| Parametros totales | 39.404 (contados a partir de los pesos cuantizados almacenados) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 131.072 tokens (declarada) |
| Tipos de cuantizacion | Pesos cuantizados almacenados; no se especifica el esquema exacto |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (se mencionan pesos cuantizados almacenados, sin formato explicito) |

## Arquitectura y entrenamiento

La model card describe un clasificador local de n-gramas dispersos cuyos pesos cuantizados suman 39.404 parametros, acompanado de un modulo de ranking mediante embeddings dispersos que constituye la ruta de busqueda offline. El entrenamiento se realizo unicamente con el corpus semilla propio "Gravion Search seed corpus", compuesto por 192 ejemplos distribuidos en 48 clases de respuesta. Existe un mecanismo de reserva determinista que se activa cuando no hay una coincidencia entrenada con confianza suficiente.

No se documenta el numero de tokens de entrenamiento, la composicion del dataset mas alla del corpus semilla, ni si hubo etapas de RLHF, DPO o ajuste supervisado. Tampoco se detalla la innovacion tecnica del modulo de ranking ni como se combina con el clasificador de n-gramas. La ventana de 131.072 tokens declarada no viene acompanada de explicacion sobre como la gestiona un clasificador de este tamano.

## Capacidades

- Recuperacion y enrutamiento de peticiones de busqueda mediante un clasificador de n-gramas con 48 clases de respuesta.
- Ranking de resultados de busqueda offline mediante embeddings dispersos locales.
- Ejecucion en CPU, sin red y sin clave de API para el modulo local.
- Mecanismo de reserva determinista ante ausencia de coincidencia fiable.
- Generacion de texto: no documentada; el artefacto publicado no es un modelo generativo.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas.
- Capacidades especiales (modo thinking, vision, audio): no documentadas.

## Casos de uso

- Enrutamiento local de consultas de busqueda: el clasificador de 48 clases puede asignar una peticion entrante a una categoria de respuesta predefinida antes de invocar un motor de busqueda, lo que resulta adecuado por su ejecucion en CPU y su bajo coste.
- Busqueda offline en entornos sin conectividad: al no requerir red ni clave de API, el modulo puede desplegarse en dispositivos aislados o en el borde para resolver consultas contra un indice local.
- Filtrado previo en pipelines de recuperacion: el ranking por embeddings dispersos permite descartar candidatos irrelevantes antes de un reordenamiento mas costoso con un modelo mayor.
- Clasificacion de intenciones en asistentes conversacionales: las 48 clases de respuesta pueden mapearse a intenciones de usuario para dirigir el flujo de un asistente sin llamadas a servicios externos.
- Prototipado rapido de sistemas de busqueda: con 39.404 parametros, el modulo se integra en pruebas de concepto y entornos de desarrollo con recursos muy limitados.
- Componente de reserva en arquitecturas modulares: el fallback determinista permite mantener un comportamiento predecible cuando el clasificador no alcanza confianza, util en sistemas con requisitos de determinismo.
- Demostraciones educativas de recuperacion dispersa: su tamano reducido y su licencia MIT facilitan su uso en docencia e investigacion sobre ranking y clasificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modulo se ejecuta en CPU y sus pesos suman 39.404 parametros, por lo que el consumo de memoria es minimo (del orden de kilobytes a pocos megabytes segun el esquema de cuantizacion, no especificado).
- GPU recomendadas: no necesarias; el autor declara ejecucion en CPU.
- Compatibilidad con GPU de consumo: irrelevante para este componente por su tamano; cabe en cualquier equipo sin GPU dedicada.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el autor menciona acceso completo mediante la API de Gravion AI y ejecucion local offline del modulo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gravion Search | 39.404 | 131.072 (declarado) | Retrieval / clasificacion de busqueda | MIT | Pesos en Hugging Face; API de Gravion AI |
| Modelos de embeddings de recuperacion (p. ej. familia sentence-transformers) | No disponible en la informacion proporcionada | No disponible | Recuperacion densa | Variable | Hugging Face |
| Clasificadores ligeros de intenciones (TF-IDF / n-gramas) | Variable, tipicamente miles a millones | No aplica | Clasificacion de texto | Variable | Multiples repositorios |

No se dispone de datos de rendimiento del modelo ni de alternativas evaluadas en la misma informacion, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- El artefacto publicado no es un modelo generativo: es un clasificador de 48 clases entrenado con solo 192 ejemplos, lo que limita severamente su generalizacion.
- La ventana de contexto de 131.072 tokens esta declarada pero no se documenta como la gestiona un clasificador de 39.404 parametros; debe tratarse con escepticismo.
- No se documentan idiomas soportados, sesgos conocidos ni evaluacion de alucinacion; el riesgo de respuestas incorrectas fuera del corpus semilla es alto.
- El corpus de entrenamiento es propiedad del autor y no se publica, lo que impide auditar la cobertura de las 48 clases.
- El mecanismo de fallback determinista puede enmascarar casos sin cobertura, devolviendo resultados poco informativos.
- La licencia MIT permite uso comercial, pero la ausencia de documentacion tecnica y de evaluacion hace desaconsejable su uso en produccion sin validacion propia.
- El ecosistema Gravion AI se presenta como plataforma de 19 modelos, pero solo se enlazan dos hermanos de pesos abiertos (Gravion Canvas y Gravion Melody); el acceso completo requiere la API propietaria.
- No hay descargas ni likes registrados en el repositorio en el momento de la consulta, lo que impide inferir validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/gravion-ux/gravion-search
- Listado principal de Gravion AI: https://huggingface.co/gravion-ux/gravion-ai
