# LUNAR-LLM/LUNAR-LLM

## Resumen

LUNAR-LLM es un repositorio de la organizacion LUNAR-LLM en Hugging Face que actua como presentacion de una linea de investigacion independiente centrada en hacer observable la red feed-forward (FFN) de los transformers. El repositorio no contiene pesos ni una model card tecnica de un modelo concreto: describe una familia de series (STAR, LUNA, NOVA y SUPERNOVA) clasificadas segun cuanto se reescribe del transformer, no segun el tamano del modelo, y con estados que van de "planned" a "in progress" o "exploratory".

El enfoque declarado consiste en dividir la FFN en bloques conmutables, dotar al modelo de una senal para asignar ancho (width) y medir el efecto de eliminar partes del bloque. El autor afirma explicitamente que no reclama un modelo mejor, sino uno medible, y que publica resultados negativos y correcciones. En el momento de la consulta no hay descargas, likes, licencia, idiomas ni pipeline declarados, por lo que no es posible evaluar un modelo entrenado concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con FFN dividida en bloques conmutables (serie NOVA: bloques FFN con compuerta); el resto de series se describe como "planned" o "exploratory" |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La model card indica que el objeto de estudio es la red feed-forward, que concentra la mayor parte de los parametros de un transformer y, segun el autor, la menor parte de su "entendimiento". La propuesta tecnica es partir esa FFN en bloques conmutables, proporcionar al modelo una senal para asignar ancho y medir el comportamiento al retirar componentes. La serie NOVA se describe como hibrida con bloques FFN con compuerta y figura como "in progress"; LUNA se presenta como arquitectura convencional ("mainstream architecture") en estado "planned"; STAR como ultra-pequena, omni y orientada a edge, tambien "planned"; y SUPERNOVA como reconstruccion completa en fase "exploratory".

No se proporcionan datos de entrenamiento: ni numero de tokens, ni composicion del dataset, ni si hubo RLHF, DPO u otra fase de alineamiento. Tampoco se detallan innovaciones de inferencia como decodificacion especulativa o atencion lineal. El autor declara que cada numero proviene de una ejecucion real con logs adjuntos y que el trabajo se reproduce en una unica GPU de consumo, pero no se incluyen esos logs ni resultados en la informacion disponible.

## Capacidades

- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas o vision para ningun modelo concreto.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta soporte multilingue.
- No se documenta ninguna capacidad especial (modo de razonamiento con etiquetas think, vision, audio).
- La unica capacidad descrita es metodologica: inspeccion y ablacion de bloques de la FFN para medir el efecto de retirar componentes.

## Casos de uso

- Investigacion sobre interpretabilidad de la FFN: el repositorio propone dividir la FFN en bloques conmutables para estudiar que representa cada bloque; seria util en laboratorios que analizan mecanismos internos de transformers, aunque no hay artefactos publicados para ejecutarlo.
- Experimentos de ablacion controlada: la propuesta de medir que ocurre al eliminar partes del modelo encaja en estudios academicos de robustez y redundancia de parametros, siempre que se publiquen los pesos y los logs prometidos.
- Analisis de asignacion dinamica de ancho: la senal de asignacion de ancho descrita podria emplearse en lineas de investigacion sobre computo condicional, comparable a mecanismos de tipo MoE, pero sin implementacion disponible.
- Reproduccion en GPU de consumo: el autor declara que todo se reproduce en una sola GPU de consumo, lo que haria viable replicar experimentos en equipos modestos una vez liberados los modelos.
- Docencia y formacion: la estructura de series (STAR, LUNA, NOVA, SUPERNOVA) ordenada por grado de reescritura del transformer puede servir como material conceptual para explicar variantes arquitectonicas.
- Seguimiento de resultados negativos: el compromiso de publicar resultados negativos y correcciones es relevante para equipos que quieran contrastar hipotesis sobre FFN sin sesgo de publicacion, si bien aun no hay informes disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no existir pesos ni tamano de modelo declarado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: el autor afirma que el trabajo se reproduce en una unica GPU de consumo, pero no especifica modelo ni VRAM.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; no hay formatos de pesos publicados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no publica un modelo entrenado con parametros, contexto ni resultados que permitan compararlo con alternativas de la misma categoria. Los resultados de la busqueda web encontrados corresponden a productos no relacionados (Lunar Client para Minecraft y Lunar.gg), por lo que no son comparables.

## Limitaciones y advertencias

- El repositorio no contiene pesos, licencia, idiomas ni pipeline declarados; no es un modelo utilizable en produccion en su estado actual.
- Las series STAR, LUNA y NOVA figuran como "planned" o "in progress", y SUPERNOVA como "exploratory": no hay artefactos finales.
- La licencia no esta disponible, por lo que no puede asumirse ningun permiso de uso comercial.
- No hay informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o idioma, porque no existe modelo evaluado.
- El autor declara que no reclama un modelo mejor, solo uno medible; cualquier expectativa de rendimiento frente a modelos establecidos carece de respaldo en la informacion disponible.
- Los resultados de busqueda web sobre "Lunar" corresponden a productos ajenos al proyecto y no deben asociarse a LUNAR-LLM.

## Enlaces

- Hugging Face: https://huggingface.co/LUNAR-LLM/LUNAR-LLM
- Serie STAR: https://huggingface.co/LUNAR-LLM/STAR
- Serie LUNA: https://huggingface.co/LUNAR-LLM/LUNA
- Serie NOVA: https://huggingface.co/LUNAR-LLM/NOVA
- Serie SUPERNOVA: https://huggingface.co/LUNAR-LLM/SUPERNOVA
