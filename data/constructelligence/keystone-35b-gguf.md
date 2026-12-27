# constructelligence/Keystone-35B-GGUF

## Resumen

Keystone AEC 35B es un modelo de lenguaje de pesos abiertos especializado en arquitectura, ingeniería y construcción (AEC), desarrollado por constructelligence y distribuido en formato GGUF. Se trata de una cuantización del modelo base Qwen/Qwen3.6-35B-A3B, adaptado para tareas de estimación de costes, planificación de obra, control de costes, contratos, cálculos civiles y lectura de ficheros PDF, Excel, IFC y DXF.

El modelo está pensado para ejecutarse en una sola máquina con unos 20 GB de VRAM o memoria unificada, y combina capacidades de visión (image-text-to-text) con tool calling y soporte para el protocolo MCP. Su relevancia actual radica en que ofrece un modelo especializado en un dominio vertical (construcción) con licencia Apache 2.0, desplegable en local mediante llama.cpp u Ollama, y con resultados públicos y verificables en su propio benchmark ConstructBench.

La versión publicada es una vista previa v0.1, con 34.660.610.688 parámetros en los pesos completos según los metadatos del Hub, y una ventana de contexto de 32.768 tokens según el ejemplo de arranque de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen/Qwen3.6-35B-A3B (no se detalla si MoE en la informacion disponible) |
| Parametros totales | 34.660.610.688 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (segun el ejemplo de arranque con `-c 32768`) |
| Tipos de cuantizacion | GGUF con cuantizacion IQ4_XS mencionada en los ejemplos; imatrix |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria llama.cpp) |

## Arquitectura y entrenamiento

Keystone AEC 35B es una cuantizacion GGUF del modelo Qwen/Qwen3.6-35B-A3B, segun los metadatos de relacion con el modelo base (`base_model_relation: quantized`). La model card no detalla la arquitectura interna del modelo base ni el proceso de entrenamiento o ajuste fino aplicado por constructelligence, por lo que no se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

La innovacion destacable del modelo no esta en la arquitectura sino en el ecosistema que lo acompania: un runtime propio ("Keystone runtime") y un conjunto de herramientas MCP (`keystone-aec-mcp`) que permiten leer ficheros PDF, Excel, IFC y DXF y ejecutar codigo Python generado por el modelo. Segun la model card, el modelo escribe Python para que la herramienta de codigo lo ejecute y realice la aritmetica en lugar de estimarla, lo que reduce errores en calculos de cantidades y costes.

## Capacidades

- Generacion de texto especializada en dominio AEC: estimacion de costes, planificacion, contratos, control de costes y calculos civiles.
- Capacidades de vision (pipeline image-text-to-text) para lectura de planos y dibujos arquitectonicos.
- Lectura de ficheros PDF, Excel, IFC y DXF mediante el runtime Keystone o las herramientas MCP.
- Tool calling y function calling, con integracion en clientes MCP como Claude Desktop o Cursor.
- Generacion de codigo Python para ejecutar calculos (por ejemplo, ruta critica de una planificacion o comprobaciones estructurales de vigas).
- Razonamiento multi-paso orientado a tareas de construccion.
- Capacidades conversacionales multi-turno.
- Soporte de despliegue local y on-premise mediante llama.cpp y Ollama.

## Casos de uso

- QA de modelos BIM: el modelo puede leer ficheros IFC y responder consultas como que puertas cortafuegos de una planta carecen de clasificacion de resistencia al fuego, gracias a su capacidad de vision y lectura de IFC.
- Mediciones (quantity takeoff) desde DXF: puede totalizar areas de habitaciones por capa y nombre de habitacion a partir de dibujos DXF, usando el runtime para extraer datos del fichero.
- Auditoria de presupuestos desde Excel: puede detectar lineas en las que cantidad por precio no coincide con el total, leyendo directamente el fichero Excel.
- Revision de pliegos y contratos desde PDF: puede localizar clausulas (por ejemplo, retencion) y citarlas con su numero de pagina.
- Planificacion y analisis de retrasos: puede calcular la ruta critica y el margen (float) de actividades a partir de texto o una tabla.
- Control de costes y certificaciones: puede comprobar una solicitud de pago de subcontratista frente al schedule of values.
- Generacion de scripts Python para calculos de ingenieria civil: puede escribir codigo para calcular volumenes de desmonte y terraplen a partir de una malla de cotas.
- Asistente conversacional local para equipos de obra: al ejecutarse en local con unos 20 GB de memoria, permite consultas sobre documentacion sensible sin enviar datos a la nube.

## Benchmarks y rendimiento

Los datos siguientes son resultados declarados por el autor (no verificados) sobre ConstructBench:

| Tarea | Dataset | Metrica | Resultado | Verificado |
|---|---|---|---|---|
| Tareas expertas de construccion | ConstructBench expert, 84 tareas nuevas, con Keystone runtime | accuracy | 95.2% (80 de 84) | no |
| Tareas de ficheros PDF, Excel, IFC y DXF | ConstructBench files, 48 tareas nuevas, con Keystone runtime | accuracy | 93.8% (45 de 48) | no |

Datos adicionales declarados en la model card (tambien del autor):

| Evaluacion | Resultado |
|---|---|
| 84 tareas expertas con un bucle de herramientas simple | 81% |
| Comparativa cara a cara contra Flywheel (otro modelo abierto de construccion, mismo base) con ambos en Keystone runtime | 80 frente a 69 sobre 84 |
| Conjunto antiguo de 84 tareas | 93% (78 de 84) frente a 98% de DeepSeek Flash y 100% de Claude Haiku 5.5 en las mismas tareas |
| Tareas de ficheros nuevas (PDF, Excel, IFC, DXF) | 45 de 48 |
| Tareas de ficheros anteriores (antes del arreglo de acceso a ficheros del runtime) | 34 de 48; 7 de 48 para un modelo de 4B en esas mismas tareas |

## Requisitos de hardware

- VRAM: aproximadamente 20 GB de VRAM o memoria unificada segun la model card.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por el requisito de unos 20 GB, encaja en GPU con 24 GB o mas de VRAM (como RTX 3090, RTX 4090 o aceleradores de datacenter de gama superior), aunque el autor no lo confirma.
- Cabe en GPU de consumo: si, segun el requisito de unos 20 GB de memoria unificada o VRAM, seria posible en tarjetas consumer de 24 GB con cuantizacion IQ4_XS, siempre que se disponga de ese margen.
- Despliegue: llama.cpp (`llama-server -hf constructelligence/Keystone-AEC-35B-GGUF:IQ4_XS --jinja -c 32768`) y Ollama (`ollama run hf.co/constructelligence/Keystone-AEC-35B-GGUF:IQ4_XS`). La model card indica que Ollama ejecuta el modelo sin el runtime de Keystone, lo que reduce las capacidades de lectura de ficheros.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado ConstructBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Keystone AEC 35B (GGUF) | 34.660.610.688 | 32.768 tokens | 95,2% expertas (84 tareas), 93,8% ficheros (48 tareas), con Keystone runtime | Apache 2.0 | Hugging Face, GGUF, llama.cpp, Ollama |
| Flywheel | no disponible | no disponible | 69 de 84 en Keystone runtime (cara a cara declarada por el autor) | no disponible | Modelo abierto de construccion sobre el mismo base, segun la model card |
| DeepSeek Flash | no disponible | no disponible | 98% en conjunto antiguo de 84 tareas | no disponible | Modelo hospedado |
| Claude Haiku 5.5 | no disponible | no disponible | 100% en conjunto antiguo de 84 tareas | no disponible | Modelo hospedado |

## Limitaciones y advertencias

- La model card indica explicitamente que la calidad de diseno y el cumplimiento de normativa de edificacion no estan probados; las pruebas de arquitectura se limitan a tareas de ficheros IFC y DXF.
- Version v0.1 preview: las cuantizaciones y caracteristicas pueden cambiar.
- Idioma: solo se declara soporte de ingles; no hay datos de rendimiento en castellano.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente.
- Muchas capacidades de lectura de ficheros (PDF, Excel, IFC, DXF) dependen del Keystone runtime o de las herramientas MCP; sin ellas (por ejemplo, en Ollama directo) el modelo pierde esas funciones.
- Riesgo de alucinacion propio de los modelos de lenguaje, especialmente en calculos y normativa; el propio autor mitiga esto delegando la aritmetica en Python.
- Parametros activos no disponibles: no se puede estimar el coste computacional real por tokens si el base es MoE.
- Licencia Apache 2.0 permite uso comercial, pero no hay datos sobre sesgos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/constructelligence/Keystone-35B-GGUF
- Resultados y transcripciones publicas: https://huggingface.co/constructelligence/Keystone-AEC-35B-GGUF/blob/main/results/README.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Herramientas MCP de ficheros: https://github.com/constructelligence-lab/keystone-aec-mcp
- Dataset ConstructBench: https://huggingface.co/datasets/constructelligence/ConstructBench
- Web del proyecto: https://constructelligence.co/keystone/?utm_source=huggingface&utm_medium=model_card&utm_campaign=keystone
- Modelo hermano (27B): https://huggingface.co/constructelligence/Keystone-AEC-27B-GGUF
