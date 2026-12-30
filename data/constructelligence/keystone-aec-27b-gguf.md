# constructelligence/Keystone-AEC-27B-GGUF

## Resumen

Keystone AEC 27B GGUF es una cuantizacion de 4 bits, calibrada para el dominio de arquitectura, ingenieria y construccion (AEC), de los pesos originales de Qwen3.8-27B. Lo publica el proyecto Constructelligence y esta orientado a ejecucion local en un solo equipo, con aproximadamente 20 GB de memoria de GPU o memoria unificada. No es un modelo entrenado desde cero: es una conversion y compresion de los pesos de Qwen con 527 KB de texto tecnico de construccion como calibracion, sin entrenamiento adicional.

El modelo resuelve un problema concreto: responder preguntas de estimacion, planificacion, contratos, control de costes e ingenieria civil, pero calculando en codigo en lugar de aproximar. Con herramientas de codigo o las herramientas de ficheros del propio proyecto, lee PDF, Excel, IFC y DXF, ademas de planos y fotos de obra, y delega la aritmetica en Python. Se distribuye en formato GGUF para llama.cpp y Ollama, y es la version densa de la familia, complementaria a Keystone AEC 35B.

Su relevancia actual esta en el enfoque: un cuantizado RGB-aware no precisado por el autor, sino acompanado de un runtime abierto, un servidor MCP de herramientas de ficheros, un benchmark proprio (ConstructBench, 378 tareas publicas en 18 dominios y 248 reservadas) y las transcripciones completas de evaluacion. La ficha corresponde a una version v0.1 preview.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen3.8-27B (detalles internos no disponibles) |
| Parametros totales | 27.320.697.856 (27,3 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (GGUF de 4 bits calibrado con texto de construccion); otras variantes no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `gguf`) |

## Arquitectura y entrenamiento

La arquitectura base es la de Qwen3.8-27B, un transformer denso de 27,3 mil millones de parametros. Constructelligence no entrena el modelo: convierte los pesos originales de Qwen y los comprime a 4 bits con un proceso de cuantizacion calibrado por imatrix (la etiqueta `imatrix` aparece en el repo) usando 527 KB de texto tecnico de construccion como conjunto de calibracion. El script y la suma de comprobacion del proceso son publicos segun la model card.

No se indica el numero de tokens de entrenamiento ni la composicion del dataset, ya que no hay entrenamiento adicional sobre los pesos de Qwen. Tampoco consta el uso de RLHF o DPO en esta version. El componente diferenciador no es el modelo base, sino el denominado "Keystone runtime": un entorno de ejecucion abierto que, segun el autor, elevo a Keystone AEC 35B de 68 a 80 aciertos sobre 84 en tareas expertas sin cambiar los pesos, y que se ha probado con tres modelos basados en Qwen. La pipeline declarada es `image-text-to-text`, de modo que hereda capacidades de vision del modelo base.

## Capacidades

- Generacion de texto y razonamiento tecnico en dominios AEC: arquitectura, ingenieria estructural, mecanica, electrica y de fontaneria (MEP), ingenieria civil, gestion de construccion y control de costes.
- Calculo delegado en codigo: para estimaciones, dimensionado de elementos, cubicaciones y rutas criticas el modelo escribe Python para que lo ejecute la herramienta de codigo, en lugar de calcular de memoria.
- Lectura de ficheros de proyecto: PDF, Excel, IFC y DXF mediante las herramientas de ficheros del proyecto.
- Vision: interpretacion de planos y fotografias de obra (hereda la pipeline `image-text-to-text`). El autor advierte que los planos como imagen siguen siendo debiles.
- Tool calling y function calling, con servidor MCP (`keystone-aec-mcp`) compatible con Claude Desktop, Cursor y otros clientes MCP.
- Conversacion multi-turno: la model card incluye ejemplos tipo widget sobre programacion de areas, verificacion de planos, movimiento de tierras, ordenes de cambio y certificaciones de subcontratistas.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Estimacion y cubicaciones: a partir de un PDF o un IFC, el modelo usa las herramientas de ficheros para extraer cantidades y escribe el codigo de calculo que ejecuta el runtime, lo que reduce errores aritmeticos en presupuestos.
- Revision de planos de planta: carga la imagen del plano y plantea comprobaciones de programacion de areas, salidas o cotas contra la documentacion; util como primera revision asistida, no como sustituto del tecnico.
- Planificacion con ruta critica: genera Python que calcula holguras totales y ruta critica sobre tablas de tareas y duraciones, integrable en un flujo de planificacion con Excel.
- Gestion de contratos y ordenes de cambio: redacta listas de comprobacion antes de la aprobacion del propietario y revisa certificaciones de subcontratistas con retenciones.
- Ingenieria civil y movimiento de tierras: calculos de desmonte y terraplen a partir de una reticula de cotas, con el calculo implementado en Python ejecutable.
- Asistente on-premise para despachos: despliegue en llama.cpp u Ollama dentro de la red local, sin salida de datos de proyecto a la nube, encajando en una sola GPU de unos 20 GB.
- Integracion en clientes MCP: el modelo y sus herramientas de ficheros pueden conectarse a Claude Desktop o Cursor para consultar IFC, DXF, Excel y PDF desde el propio entorno de desarrollo.

## Benchmarks y rendimiento

Resultados declarados por el autor, no verificados por terceros; todas las cifras corresponden a ConstructBench con el runtime de Keystone:

| Prueba | Resultado | Notas |
|---|---|---|
| ConstructBench expert (84 tareas nuevas) | 84/84 (100 %) | Dos pasadas: 72 y despues las 12 restantes. Keystone AEC 35B y el 27B estandar de fichero obtuvieron 80/84; el autor senala que a este tamano la diferencia no es estadisticamente significativa |
| ConstructBench files (48 tareas nuevas de PDF, Excel, IFC y DXF) | 46/48 (95,8 %) | Una pasada por configuracion |
| Tareas de imagen | 15/42 frente a 7/42 del 35B (p = 0,021) | Medido sobre el fichero QQwen3.8-27B estandar segun la model card |

No hay datos publicados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 20 GB de GPU o memoria unificada para inferencia segun el autor. El repo pesa 16,5 GB, coherente con pesos de 4 bits de un modelo de 27,3 mil millones de parametros.
- GPU recomendadas: no se especifican en la informacion disponible. Por cuantia de memoria, encaja con GPU de 24 GB o mas (A10G, L4, RTX 4090, A100 40/80 GB) o con Apple Silicon de memoria unificada alta.
- Cabe en GPU de consumo: si, en unidades de 24 GB o mas con cuantizacion de 4 bits; no se aportan mediciones.
- Opciones de despliegue: llama.cpp y Ollama directamente por ser GGUF; el servidor MCP propio (`keystone-aec-mcp`) para acceso a ficheros. No se menciona compatibilidad con vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Keystone AEC 27B GGUF | 27,3 mil millones, denso | No disponible | 84/84 tareas expertas y 46/48 tareas de ficheros (ConstructBench, autor) | Apache 2.0 | Hugging Face, GGUF |
| Keystone AEC 35B GGUF | No disponible | No disponible | 80/84 expertas y 7/42 en imagen con runtime Keystone (autor) | Apache 2.0 | Hugging Face, GGUF |
| Qwen3.8-27B (base) | 27 mil millones | No disponible | 80/84 expertas en el mismo benchmark segun el autor | Apache 2.0 | Hugging Face |

El autor indica que la diferencia entre 27B y 35B en su propio benchmark no es significativa, por lo que la eleccion entre ambos dependeria de la memoria disponible y de las tareas de imagen, donde el 27B obtiene mejores resultados en sus pruebas. No disponemos de comparativas con otros modelos especializados en construccion.

## Limitaciones y advertencias

- Version v0.1 preview: el propio autor advierte de que los resultados son sobre tareas sinteticas propias, con una sola ejecucion por configuracion y sin validacion independiente.
- Vision debil: 15/42 en tareas de imagen y los planos como imagen siguen siendo flojos segun la model card.
- Unico idioma admitido: ingles. No hay soporte declarado de castellano.
- Sin entrenamiento adicional: las capacidades AEC dependen de la cuantizacion calibrada y del runtime; fuera del runtime las cifras pueden degradarse.
- Riesgo de alucinacion en cifras e interpretaciones normativas: el autor insiste en delegar la aritmetica en codigo; no conviene usar el modelo como fuente de verdad en calculos criticos sin verificacion.
- La ausencia de datos de contexto, composicion del dataset y conversiones de cuantizacion adicionales complica elegir la variante adecuada para produccion.
- La licencia Apache 2.0 permite uso comercial, pero el conjunto de datos IFC de entrada del usuario sigue sujeto a sus propias obligaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/constructelligence/Keystone-AEC-27B-GGUF
- Keystone AEC 35B: https://huggingface.co/constructelligence/Keystone-AEC-35B-GGUF
- Herramientas MCP: https://github.com/constructelligence-lab/keystone-aec-mcp
- ConstructBench: https://huggingface.co/datasets/constructelligence/ConstructBench
- Evidencias y transcripciones: https://huggingface.co/constructelligence/Keystone-AEC-27B-GGUF/blob/main/results/README.md
- Web del proyecto: https://constructelligence.co/keystone/
