# constructelligence/Keystone-AEC-27B-GGUF

## Resumen

Keystone AEC 27B es un modelo de lenguaje multimodal de 27.320.697.856 parámetros publicado por constructelligence, construido como una cuantización de 4 bits calibrada sobre texto del sector de la construcción a partir de los pesos originales de Qwen/Qwen3.8-27B. Se distribuye en formato GGUF para llama.cpp y está orientado a tareas de arquitectura, ingeniería y construcción (AEC): lectura de planos, documentos y hojas de cálculo, y resolución de problemas de estimación, planificación, contratos y control de costes mediante la escritura y ejecución de código Python en lugar de responder de memoria.

El modelo se presenta como la variante densa de la familia Keystone, complementaria a Keystone AEC 35B, y se acompaña de un runtime propio compatible con la API de OpenAI, utilidades para ficheros IFC, DXF y Excel, y un servidor MCP para clientes como Claude Desktop o Cursor. Su propuesta diferencial es la privacidad local: con unos 20 GB de memoria de GPU o unificada, los ficheros de proyecto no salen de la máquina.

La relevancia actual radica en que combina visión (proyector multimodal en F16), tool calling, soporte MCP y ejecución de código en un único paquete de pesos abiertos bajo licencia Apache 2.0, con resultados publicados tarea a tarea y transcripciones completas en su página de resultados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (base Qwen/Qwen3.8-27B) con proyector de visión |
| Parámetros totales | 27.320.697.856 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | IQ4_XS (4 bits, calibrada con imatrix sobre 527 KB de texto de construcción); proyector de visión en F16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de los pesos originales de Qwen/Qwen3.8-27B, un transformer denso de 27.320.697.856 parámetros, y no ha sido reentrenado: la adaptación al dominio AEC se realiza mediante una cuantización de 4 bits calibrada (IQ4_XS) en la que la precisión se asigna usando 527 KB de texto de construcción como conjunto de calibración con imatrix. El repositorio incluye además un proyector de visión en F16 (0,9 GB) que habilita la entrada de imágenes para planos, dibujos y fotos de obra.

El paquete se completa con un runtime propio: un proxy compatible con la API de OpenAI que reintenta llamadas a herramientas cortadas, repara importaciones y rompe bucles de error; `aec_tools.py`, con utilidades para IFC, DXF y Excel (áreas de dibujo con unidades y comprobador de ediciones); y `keystone_mcp.py`, un servidor MCP restringido a una carpeta elegida por el usuario. El modelo puede ejecutar Python (`run_python`) y enviar una respuesta estructurada, con hasta 12 turnos por tarea. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento técnico en dominio de construcción, ingeniería y arquitectura.
- Escritura y ejecución de código Python (`run_python`) para realizar cálculos de estimación y costes en lugar de aproximar.
- Lectura de documentos PDF (especificaciones, registros de RFI, órdenes de cambio).
- Auditoría de hojas de cálculo Excel (estimaciones).
- Control de calidad de modelos BIM en formato IFC.
- Interpretación de planos en formato DXF.
- Capacidad de visión mediante proyector F16 para planos, dibujos y fotos de obra (con limitaciones importantes, ver más abajo).
- Soporte de tool calling y function calling.
- Integración con agentes mediante servidor MCP para Claude Desktop y Cursor.
- Razonamiento multi-paso con hasta 12 turnos por tarea en el runtime de referencia.
- Conversación multi-turno.
- Soporte exclusivamente en inglés.

## Casos de uso

- Estimación y presupuestos de obra: el modelo abre hojas de cálculo y PDF de especificaciones, escribe Python para calcular cantidades y costes, y devuelve una estimación estructurada; la ejecución de código evita errores aritméticos en partidas con muchas líneas.
- Auditoría de estimaciones existentes: con las utilidades de Excel del runtime, revisa libros de presupuesto, detecta partidas incoherentes o importes mal calculados y propone correcciones verificables.
- Control de calidad de modelos BIM: lee ficheros IFC, comprueba coherencia de elementos y unidades, y responde preguntas sobre el modelo sin necesidad de exportar datos a servicios en la nube.
- Gestión de planos DXF: extrae información de planos de planta en DXF (áreas, recuentos, comprobaciones de unidades) usando `aec_tools.py`; el autor recomienda explícitamente dar el DXF o el IFC en lugar de una imagen del plano.
- Gestión de contratos y documentación: procesa registros de RFI, órdenes de cambio y especificaciones en PDF para responder consultas contractuales con trazabilidad al documento.
- Planificación y programación de obra: razona sobre secuencias de tareas y zonas de grúa a partir de datos estructurados, con soporte de multi-step reasoning en hasta 12 turnos.
- Asistente local para despachos de ingeniería: al ejecutarse en una sola máquina con unos 20 GB de memoria, permite trabajar con documentación confidencial de proyecto sin enviar ficheros a terceros.
- Integración en agentes de escritorio: mediante el servidor MCP, Claude Desktop o Cursor pueden leer IFC, DXF, Excel y PDF de una carpeta seleccionada, con el modelo actuando como motor de razonamiento local.

## Benchmarks y rendimiento

Resultados publicados por el autor en ConstructBench (tareas sintéticas propias, temperatura 0, una ejecución por configuración):

Tareas expertas (84 tareas nuevas, semilla 20261216, con el runtime de Keystone):

| Modelo | Correctas |
|---|---|
| Keystone AEC 35B | 80 / 84 |
| Qwen3.8-27B, fichero estándar | 80 / 84 |
| Keystone AEC 27B (esta build) | 84 / 84 (72 + 12 en segunda ejecución) |
| Flywheel construction 35B | 69 / 84 |

Ficheros PDF, Excel, IFC y DXF (48 tareas nuevas, semilla 20261217):

| Tipo de fichero | Keystone AEC 27B | Qwen3.8-27B estándar | Keystone AEC 35B |
|---|---|---|---|
| PDF | 11 / 12 | 9 / 12 | 12 / 12 |
| Excel | 12 / 12 | 10 / 12 | 12 / 12 |
| IFC | 12 / 12 | 12 / 12 | 11 / 12 |
| DXF | 11 / 12 | 11 / 12 | 10 / 12 |
| Total | 46 / 48 | 42 / 48 | 45 / 48 |

Imágenes (42 tareas nuevas, semilla 20261218, medidas sobre el fichero estándar de Qwen3.8-27B con el mismo proyector de visión):

| Tarea | Keystone AEC 35B | Qwen3.8-27B |
|---|---|---|
| Recuento de símbolos | 1 / 6 | 5 / 6 |
| Zonas de grúa | 0 / 6 | 4 / 6 |
| Planos de planta, escaleras, planificación de rutas | 0 / 18 | 0 / 18 |
| Otras tareas de imagen | 6 / 12 | 6 / 12 |
| Total imágenes | 7 / 42 | 15 / 42 |

Advertencias del propio autor: una sola ejecución por configuración, tareas sintéticas de su propio benchmark, sin validación de terceros; el runtime se ajustó sobre fallos propios de Keystone. Las diferencias frente al fichero estándar (p = 0,22 en ficheros; McNemar p = 0,125 en tareas expertas) no son estadísticamente concluyentes, y esta build es unos 1 GB mayor que el fichero estándar, por lo que la mejora no puede atribuirse solo a la calibración. Las puntuaciones de imagen se midieron sobre el fichero estándar, no sobre esta build calibrada.

## Requisitos de hardware

- VRAM estimada: unos 20 GB de memoria de GPU o unificada según el autor (fichero IQ4_XS de 15,5 GB más proyector F16 de 0,9 GB, más overhead de contexto y runtime).
- GPU recomendadas: no se especifican modelos concretos en la información disponible; por tamaño de memoria encajan GPUs de 24 GB o más (por ejemplo, RTX 4090, A100 40 GB, H100) o sistemas con memoria unificada de 24 GB o superior.
- GPU de consumo: cabe en GPUs consumer de 24 GB (RTX 4090, RTX 3090) en cuantización IQ4_XS; en GPUs de 16 GB no cabe el modelo completo con el proyector.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), runtime propio de Keystone compatible con la API de OpenAI, servidor MCP incluido; no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|
| Keystone AEC 27B (esta build) | 27,3 B (denso) | No disponible | Apache 2.0 | GGUF en Hugging Face | 84/84 expertas; 46/48 ficheros |
| Keystone AEC 35B | No disponible | No disponible | Apache 2.0 | GGUF en Hugging Face | 80/84 expertas; 45/48 ficheros; 7/42 imágenes |
| Qwen3.8-27B (fichero estándar) | 27,3 B (denso) | No disponible | No disponible en la información | Fichero estándar | 80/84 expertas; 42/48 ficheros; 15/42 imágenes |
| Flywheel construction 35B | 35 B (según nombre) | No disponible | No disponible | No disponible | 69/84 expertas |

## Limitaciones y advertencias

- Solo soporta inglés; no hay datos de rendimiento en castellano ni en otros idiomas.
- La lectura de planos como imagen es el punto débil: ningún modelo resolvió las 18 tareas de planos de planta, escaleras y planificación de rutas; el autor recomienda usar DXF o IFC en lugar de imágenes.
- Las puntuaciones de imagen publicadas corresponden al fichero estándar de Qwen3.8-27B, no a esta build calibrada, que no se ha vuelto a evaluar en imágenes.
- Evaluación con una sola ejecución por configuración sobre tareas sintéticas del propio benchmark del autor, sin validación independiente; las diferencias frente a la base no son estadísticamente significativas.
- El runtime se ajustó sobre fallos propios del modelo, lo que puede inflar los resultados en tareas parecidas.
- Riesgo de alucinación en cálculos si el modelo no invoca la ejecución de Python; el diseño mitiga este riesgo, pero depende de que el runtime y el tool calling funcionen correctamente.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de la licencia del modelo base Qwen/Qwen3.8-27B, no detalladas en la información disponible.
- Versión v0.1 preview: la API, los ficheros y el runtime pueden cambiar.
- No se dispone de información sobre sesgos, longitud de contexto máxima ni latencia en producción.

## Enlaces

- Hugging Face: https://huggingface.co/constructelligence/Keystone-AEC-27B-GGUF
- Modelo hermano Keystone AEC 35B: https://huggingface.co/constructelligence/Keystone-AEC-35B-GGUF
- Página de resultados (alojada con el 35B): https://huggingface.co/constructelligence/Keystone-AEC-35B-GGUF/blob/main/results/README.md
- Servidor MCP: https://github.com/constructelligence-lab/keystone-aec-mcp
- Dataset ConstructBench: https://huggingface.co/datasets/constructelligence/ConstructBench
- Modelo base: Qwen/Qwen3.8-27B (referenciado en los metadatos del repositorio)
