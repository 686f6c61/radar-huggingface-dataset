# KumoriAI/Sci-Dive

## Resumen
Sci-Dive es un repositorio de Hugging Face publicado por KumoriAI (tambien referida en la model card como Blue Labs) el 25 de diciembre de 2026. No contiene pesos ni ficheros de modelo: la model card describe un proyecto embrionario de herramienta de "computer use" local y el nombre del harness (Sci-Dive) que ejecutaria modelos compatibles de una hipotetica familia propia denominada "Atmosphere".
La propuesta tecnica menciona cinco niveles (Troposphere, Stratosphere, Mesosphere, Thermosphere y Exosphere) segmentados por requisitos de memoria (desde 8 GB de VRAM hasta estaciones de trabajo de gama alta), con Stratosphere planteado inicialmente sobre "Mini-CPM-Omni" de tamano indeterminado. Toda esta informacion es declarativa: no hay arquitectura publicada, datos de entrenamiento, tokenizador, configuracion ni artefactos descargables.
Su relevancia actual es, por tanto, nula desde el punto de vista de ingenieria: es un anuncio de intenciones con una licencia CC BY-SA 4.0 y una descripcion que incluye afirmaciones ironicas sobre disponibilidad geografica. No debe evaluarse como modelo utilizable en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card no describe arquitectura; sugiere ejecutar modelos externos tipo "Mini-CPM-Omni") |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | CC BY-SA 4.0 (segun etiqueta y frontmatter de la model card) |
| Formato de pesos | No disponible (no se han publicado pesos) |

## Arquitectura y entrenamiento
No se ha publicado informacion tecnica sobre arquitectura, datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de alineacion (RLHF, DPO o similares). La model card unicamente enumera planes de entrenamiento sobre "proprietary internal computer use data" para una futura clase de modelos llamada "Atmosphere", sin detallar metodos.
El unico elemento arquitectonico mencionado es un posible soporte sobre un modelo base de terceros ("Mini-CPM-Omni-somethingB") del que no se concreta version, parametros ni contexto. No hay innovaciones tecnicas documentadas: ni decodificacion especulativa, ni atencion lineal, ni modo thinking, ni detalles de tokenizacion.

## Capacidades
- No hay capacidades verificables: el repositorio no contiene pesos, configuracion ni scripts de inferencia.
- La model card declara de forma prospectiva un enfoque de "computer use" local (control de aplicaciones y escritorio) operando en tiempo real mientras el usuario habla.
- Se menciona soporte futuro de entrada/salida de voz ("works while you speak") como objetivo del producto, sin especificacion tecnica.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No se publica informacion sobre modo thinking, vision, audio o capacidades multimodales reales.

## Casos de uso
- Evaluacion preliminar de un proyecto emergent: el repositorio puede consultarse para seguir el estado de la iniciativa Blue Labs/KumoriAI, dado que la model card promete publicar actualizaciones, hallazgos y eventualmente pesos; hoy no permite ejecutar nada.
- Seguimiento de requisitos de memoria planificados: la segmentacion por niveles (8 GB / 12-16 GB / estacion de trabajo) sirve como referencia de diseno para quienes planifiquen despliegues locales de agentes de computer use, aunque no existan artefactos.
- Integracion futura en harness de automatizacion de escritorio: el nombre Sci-Dive identifica el harness que supuestamente ejecutaria los modelos "Atmosphere"; un equipo podria vigilar el repositorio para evaluar su adopcion si se publican pesos.
- Prototipado de interfaces de voz sobre modelos abiertos: la idea descrita (asistente que actua mientras se habla) puede replicarse hoy con modelos open source distintos, usando este repositorio solo como inspiracion conceptual.
- Analisis de licencias en pipelines de datos: al declararse CC BY-SA 4.0, cualquier derivado compartido obligaria a mantener la misma licencia, lo que conviene verificar antes de considerar el proyecto en un producto comercial.
- Seguimiento de publicaciones de terceros sobre "Mini-CPM-Omni": el unico modelo base mencionado podria ser relevante, aunque el repositorio no aporta informacion adicional sobre el mismo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- No hay requisitos reales medibles: al no existir pesos, no puede estimarse VRAM de inferencia ni throughput.
- La model card declara, a nivel de planificacion, los siguientes tramos de memoria:
  - Troposphere: 8 GB de GPU o RAM de PCs de gama baja.
  - Stratosphere: 12-16 GB de GPU.
  - Mesosphere: estacion de trabajo con offload a RAM.
  - Thermosphere: estacion de trabajo de gama alta (dudosa su existencia, segun el propio autor).
  - Exosphere: declarado como no publicable.
- GPU recomendadas: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles, no hay artefactos que cargar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible: el repositorio no contiene un modelo comparable. Como referencia de categoria, los modelos abiertos de agentes de computer use o de voz en tiempo real con pesos publicos son la alternativa real, pero la informacion proporcionada no incluye datos de ninguno de ellos para hacer una comparativa cuantitativa.

## Limitaciones y advertencias
- El repositorio no contiene pesos ni ficheros ejecutables; no es un modelo utilizable hoy.
- La model card incluye afirmaciones no verificables y de tono ironico, como disponibilidad restringida a determinados paises "segun tu ISP" y acceso para usuarios de EE. UU. "hacia 2030"; no deben tomarse como informacion tecnica o legal.
- No hay datos de entrenamiento, evaluacion, sesgos ni tasas de alucinacion, por lo que no puede realizarse una evaluacion de riesgos tecnicos.
- La licencia CC BY-SA 4.0 es copyleft por derivadas: implica atribucion y mantener la misma licencia en obras derivadas, lo que puede ser incompatible con flujos de produccion propietarios.
- La autoria aparece como KumoriAI en Hugging Face y como "Blue Labs" en la model card; no hay identificacion corporativa verificable ni registro de contactos.
- No existe informacion sobre seguridad, filtrado de contenido, privacidad ni telemetria, cuestiones criticas en herramientas de computer use que controlan el escritorio del usuario.
- Recomendacion operativa: no incorporar este repositorio en entornos de produccion ni en procesos de evaluacion formales hasta que existan pesos, configuracion, licencia clarificada y documentacion tecnica.

## Enlaces
- Hugging Face: https://huggingface.co/KumoriAI/Sci-Dive
- No se han encontrado en la informacion disponible otros enlaces a papers, blog, repositorio de codigo o demostraciones.
