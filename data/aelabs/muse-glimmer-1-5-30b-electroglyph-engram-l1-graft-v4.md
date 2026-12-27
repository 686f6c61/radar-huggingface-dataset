# aelabs/Muse-Glimmer-1.5-30B-Electroglyph-Engram-L1-Graft-v4

## Resumen
Muse-Glimmer-1.5-30B-Electroglyph-Engram-L1-Graft-v4 es un adaptador de tipo Engram desarrollado por aelabs para los modelos Muse-Glimmer-1.5-30B INT4 (no censurados) de electroglyph. Su funcion es permitir que el modelo consulte hechos sobre nombres propios en una tabla Engram de la capa 1 de DeepSeek-V4.1, un mecanismo de recuperacion externo que el modelo original no incorpora de forma nativa.

Se trata de un ajuste fino realizado sobre el Graft V3 de nxtlvltech en cuatro rondas de entrenamiento, que combina datos de Wikidata (45.146 nombres con un hecho cada uno) y parrafos de WikiText-103. El resultado es un adaptador de 0,2 GB que se aplica sobre los pesos INT4 del modelo base sin modificar sus pesos: solo mejora el recuerdo de nombres poco frecuentes (del 25 % al 52 % en el conjunto de nombres no vistos) y no altera de forma significativa el rendimiento en conjuntos generales.

Su relevancia actual radica en que demuestra un patron de recuperacion hibrida entre parametros y base de datos (Engram) ejecutable en hardware de consumo profesional, como una Intel Arc Pro B70, a costa de una penalizacion de velocidad del 13-18 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador Engram (graft de capa 1) sobre un modelo base Muse-Glimmer-1.5-30B en cuantizacion INT4 |
| Parametros totales | No disponible (el repositorio contiene solo el adaptador; los pesos del modelo base y la tabla DeepSeek no se incluyen) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 (pesos del modelo base); el adaptador se distribuye en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador); el modelo base se distribuye en INT4 |

## Arquitectura y entrenamiento
El adaptador implementa un mecanismo Engram de tipo graft: durante la inferencia, el modelo puede consultar una tabla externa (la tabla Engram de capa 1 de DeepSeek-V4.1, que no se incluye en el repositorio) para recuperar hechos asociados a los nombres que aparecen en el prompt. El graft se inserta en la capa 1 del transformer base y se activa mediante los parametros de ejecucion de B-Line (`--engram-graft`, `--engram-tables` y `--engram-graft-alpha`).

El entrenamiento partio del Graft V3 de nxtlvltech y se sometio a cuatro rondas de ajuste fino, tomando como checkpoint final el paso 600 de la cuarta. El objetivo era que el modelo con adaptador respondiera igual que el mismo modelo con el hecho insertado directamente en el prompt, manteniendo sin cambios el comportamiento sobre texto corriente de Wikipedia. Los datos fueron 45.146 nombres de Wikidata (CC0), cada uno con un hecho y en multiples formulaciones de pregunta, junto con parrafos de WikiText-103 (CC BY-SA). Los 7.568 nombres de prueba no aparecen en el conjunto de entrenamiento. El ajuste se realizo con el Muse INT4 sobre una sola Intel Arc Pro B70 y con umbral `tau` de 0,4.

## Capacidades
- Generacion de texto y respuesta a preguntas factuales sobre nombres propios (futbolistas, personas de EE. UU., generos biologicos, municipios de EE. UU.).
- Recuperacion aumentada mediante consulta a la tabla Engram de DeepSeek-V4.1 para hechos asociados a entidades.
- Razonamiento matematico (GSM8K, 98,0 % con y sin adaptador).
- Soporte de tool calling / function calling (100 % en el conjunto de 120 preguntas de prueba).
- Conocimiento general de trivia (83,1 % sin adaptador, 81,6 % con adaptador) y SimpleQA (9,2 % frente a 10,8 %).
- Capacidad multilingue: no, solo ingles.
- Como el modelo base es una version no censurada, el adaptador no anade comportamiento de seguridad adicional.

## Casos de uso
- Desambiguacion de entidades en pipelines de extraccion de informacion: el modelo puede resolver de que pais es un futbolista o en que estado de EE. UU. se encuentra una localidad consultando la tabla Engram, con una mejora del 47 % al 73 % en futbolistas y del 18 % al 23 % en municipios.
- Atencion al cliente con nombres propios poco frecuentes: en consultas sobre personas o entidades raras, el adaptador reduce la necesidad de incluir el contexto en el prompt y ahorra tokens de contexto, aunque cuesta un 13-18 % de velocidad.
- Generacion de fichas biograficas para catalogos internos: se puede usar para completar campos de un registro a partir del nombre de la entidad, aceptando la limitacion de que los hechos provienen de una tabla con posible ruido.
- Analisis cientifico de taxonomia: el 65 % de acierto en el grupo de un genero hace del adaptador una ayuda util en tareas de clasificacion biologica de nombres poco comunes.
- Evaluacion de arquitecturas de recuperacion hibrida en investigacion: el repositorio sirve como referencia reproducible para comparar rendimiento con y sin adaptador en Intel Arc Pro B70 con pesos INT4.
- Integracion en asistentes con tool calling: el 100 % de exito en el conjunto de tool calls permite usarlo en agentes que consultan funciones externas sin degradar la tarea, siempre que no se requieran hechos nuevos sobre personas.
- Pruebas de regresion en conjuntos generales: sirve para validar que un adaptador Engram no introduce regresiones estadisticamente significativas en Trivia, SimpleQA, codigo y GSM8K.

## Benchmarks y rendimiento
Datos medidos en B-Line sobre una Intel Arc Pro B70, pesos INT4 con overlay QAT, `alpha` 1,0.

**Nombres no vistos en entrenamiento** (3.200 preguntas: 4 tipos de hecho, 4 formulaciones, 2 formulaciones nunca entrenadas):

| Tarea | Sin adaptador | Con adaptador |
|---|---|---|
| Pais de un futbolista | 47 % | 73 % |
| Campo de una persona estadounidense | 12 % | 46 % |
| Grupo de un genero biologico | 24 % | 65 % |
| Estado de EE. UU. de una localidad | 18 % | 23 % |
| **Total** | **25 % (811)** | **52 % (1.661)** |

**Conjuntos generales** (sin diferencias significativas; prueba de signos emparejada):

| Conjunto | Preguntas | Sin adaptador | Con adaptador | p |
|---|---|---|---|---|
| Trivia | 800 | 83,1 % | 81,6 % | 0,10 |
| SimpleQA | 500 | 9,2 % | 10,8 % | 0,27 |
| Hechos de bibliotecas/APIs | 400 | 76,8 % | 74,2 % | 0,12 |
| GSM8K | 200 | 98,0 % | 98,0 % | 1 |
| Tool calls | 120 | 100 % | 100 % | 1 |

Coste de velocidad: aproximadamente un 17 % mas lento en lectura de prompts de 20.000 tokens y un 13-18 % mas lento en escritura con 8 peticiones simultaneas.

## Requisitos de hardware
- El adaptador en si ocupa 0,2 GB y se suma a los pesos INT4 del modelo base (30B), cuyo peso real en memoria no se detalla en la model card.
- GPU probada: una Intel Arc Pro B70 con pesos INT4 y overlay QAT.
- No se documenta compatibilidad con otras GPU (RTX 4090, A100, H100); la model card indique que no se ha probado en mas de una tarjeta.
- Opciones de despliegue: la model card referencia unicamente B-Line (repositorio github.com/nxtlvlyt/b-line), con los flags `--engram-graft`, `--engram-tables` y `--engram-graft-alpha`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se aportan cifras absolutas; solo la penalizacion relativa de velocidad mencionada en la seccion de benchmarks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Adaptador | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Electroglyph-Engram-L1-Graft-v4 | Adaptador 0,2 GB sobre base 30B | No disponible | Engram L1 | Apache-2.0 | Hugging Face (este repo) |
| nxtlvltech/Muse-Glimmer-1.5-Engram-L1-Graft-V3 | Adaptador sobre base 30B | No disponible | Engram L1 | Apache-2.0 | Hugging Face |
| electroglyph/Muse-Glimmer-1.5-30B-INT4-uncensored | 30B (INT4) | No disponible | No | No disponible | Hugging Face |

No se dispone de informacion suficiente para comparar con modelos de la misma categoria fuera de la familia Muse-Glimmer.

## Limitaciones y advertencias
- Los hechos anadidos proceden de una tabla de consulta y pueden ser incorrectos; la model card advierte explicitamente de no confiar en ellos para hechos sobre personas.
- No se ha probado con otras versiones de Muse ni en mas de una GPU; la generalizacion fuera del entorno Intel Arc Pro B70 es desconocida.
- El modelo base es una version no censurada: el adaptador no introduce ninguna capa de seguridad, por lo que la salida puede contener contenido no filtrado.
- Solo soporta ingles; no se documenta comportamiento en otros idiomas.
- La longitud de contexto no esta disponible, lo que impide estimar el coste real en prompts largos mas alla del ejemplo de 20.000 tokens.
- No existen benchmarks publicados en el repositorio que comparen este adaptador con el Graft V3 combinando los mismos conjuntos.
- El repositorio contiene solo el adaptador: sin los pesos del modelo base y la tabla Engram de DeepSeek-V4.1 no es funcional.
- La licencia Apache-2.0 cubre el adaptador; las condiciones del modelo base deben verificarse por separado.

## Enlaces
- Hugging Face: https://huggingface.co/aelabs/Muse-Glimmer-1.5-30B-Electroglyph-Engram-L1-Graft-v4
- Modelo base (Electroglyph): https://huggingface.co/electroglyph/Muse-Glimmer-1.5-30B-INT4-uncensored
- Modelo base del adaptador (Graft V3): https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-Engram-L1-Graft-V3
- B-Line (GitHub): https://github.com/nxtlvlyt/b-line
- Dataset WikiText-103 (Salesforce): https://huggingface.co/datasets/Salesforce/wikitext
- SHA-256 del adaptador: `16c56fbe3d31e050a049ef6729cf0c32c703a463b3418d3338231dac36dd03d8`
