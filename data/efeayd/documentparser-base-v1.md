# EfeAyd/DocumentParser-Base-v1

## Resumen

DocumentParser-Base-v1 es la publicacion de codigo fuente (arquitectura y pipeline de entrenamiento) de EfeAyd para un parser de hojas de calculo orientado a la extraccion estructurada de registros de producto en pedidos en Excel. No es un modelo entrenado: el repositorio no incluye pesos preentrenados, datos de entrenamiento, catalogos ERP ni checkpoints de clientes, y construir la red inicializa parametros aleatorios sin que el autor reclame ninguna metrica de precision o F1.

El diseno combina tres componentes: un codificador bidireccional de texto de celda, una red neuronal de grafos GATv2 sobre celdas vecinas y un Transformer sobre el contexto de la hoja. Con 3.095.229 parametros en su configuracion base, el objetivo es agrupar registros de producto e identificar cantidades, unidades, precios, monedas y atributos dentro de pedidos de hoja de calculo.

Su relevancia es acotada pero clara para equipos que quieran reproducir o adaptar un parser propio: la arquitectura, el pipeline de dos fases (aprendizaje de texto y entrenamiento documental) y el flujo de adaptacion a catalogos ERP estan documentados y ejecutables, aunque cualquier uso productivo exige entrenar con datos propios y validar sobre documentos reservados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: codificador bidireccional de texto de celda + GATv2 sobre celdas vecinas + Transformer sobre contexto de hoja |
| Parametros totales | 3.095.229 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (texto de celda de 96 bytes UTF-8 normalizados; 3 capas de contexto de hoja a 256 dimensiones) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | No disponible |
| Formato de pesos | No aplica: publicacion solo de codigo fuente, sin pesos preentrenados (custom_code, architecture-only) |

## Arquitectura y entrenamiento

El modelo consta de un encodificador de texto de celda de 2 capas y 128 dimensiones que procesa hasta 96 bytes UTF-8 normalizados; una pila de 2 capas GATv2 que modela relaciones entre celdas usando sus posiciones y spans combinados; y 3 capas de Transformer con 256 dimensiones y 8 cabezas de atencion sobre el contexto de la hoja. La salida son logits sobre 15 etiquetas de celda y 5 tipos de relacion, ademas de embeddings de dimension 512 por celda.

El entrenamiento nativo tiene dos fases. La fase textual combina modelado de lenguaje enmascarado, etiquetado BIO con supervision debil y emparejamiento contrastivo. La fase documental congela el encoder de texto y aprende las proyecciones, las capas de grafo y hoja, las predicciones de etiqueta y las puntuaciones de relacion. No hay datos de entrenamiento publicados ni numero de tokens, composicion de dataset, RLHF ni DPO descritos.

Un segundo flujo permite adaptar una base ya entrenada a un catalogo ERP definido por el cliente (`fine_tune.py --customer <id> --catalog-only`), que genera un fichero `catalog.pt` a partir de entradas de productos o materiales sin hojas anotadas.

## Capacidades

- Extraccion de entidades en hojas de calculo: etiquetado de celdas con 15 clases y prediccion de 5 tipos de relacion.
- Agrupacion de registros de producto e identificacion de cantidades, unidades, precios, monedas y atributos en pedidos en Excel.
- Aprovechamiento del layout de la hoja: combina valores de celda con posiciones y spans combinados mediante grafo.
- Integracion con un catalogo ERP externo para desambiguar identidad de producto y material.
- Inferencia sobre ficheros `.xlsx` mediante el script nativo `inference.py`, con salida en JSON.
- Idiomas: turco e ingles, segun los metadatos del repositorio.
- Generacion de texto libre y razonamiento general: no soportados; el modelo es de extraccion de caracteristicas y clasificacion de celdas.

## Casos de uso

- Digitalizacion de pedidos en Excel para equipos de compras: el modelo clasifica cada celda de la hoja y devuelve relaciones entre producto, cantidad y precio, lo que permite convertir hojas heterogeneas en registros estructurados sin plantillas rigidas.
- Integracion con ERP mediante adaptacion a catalogo: usando `fine_tune.py` con un `profile.json` de cliente y una lista de productos o materiales, se genera un `catalog.pt` que resuelve identidad de producto contra el ERP del cliente.
- Extraccion de precios y monedas en presupuestos: las 15 etiquetas de celda y 5 relaciones permiten separar importe, divisa y unidad en hojas de oferta con estructura variable.
- Normalizacion de unidades en pedidos de materiales: el ejemplo incluido ("3x2.5 mm² NYM Kablo 100 Metre") apunta a cantidades combinadas con unidad de medida, un caso comun en pedidos de cableado y suministros industriales.
- Base para fine-tuning supervisado en nuevos tipos documentales: el flujo documental permite entrenar sobre hojas anotadas propias en `Data/Train`, `Data/Val` y `Data/Test` cuando las clases documentales existentes no son suficientes.
- Investigacion sobre parsing tabular con GNN: la combinacion de encoder de texto, GATv2 y Transformer de hoja sirve como punto de partida reproducible para experimentar con modelos grafos sobre celdas.
- Auditoria de datos sin entrenar: el modo `program.py --check` audita los datos etiquetados y cuenta ejemplos debiles por tipo de entidad, util antes de inversiones de etiquetado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente que no reclama ninguna metrica de precision o F1, ya que la publicacion no incluye pesos entrenados.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma oficial; con 3,1 millones de parametros, el modelo cabe holgadamente en cualquier GPU consumer incluso en FP32 (del orden de decenas de MB de pesos, estimacion orientativa a partir del numero de parametros).
- GPU recomendadas: el script de entrenamiento por defecto usa NVIDIA CUDA; no se especifican modelos concretos.
- Cabida en GPU consumer: si, por tamano del modelo; la limitacion practica es el entrenamiento con datos propios, no la inferencia.
- Opciones de despliegue: uso nativo mediante `python inference.py` o `python -m Scripts.predict`; la interfaz de Transformers es opcional y requiere `trust_remote_code=True` y `AutoModel.from_config`. No hay soporte anunciado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Pesos publicados | Licencia |
|---|---|---|---|---|
| DocumentParser-Base-v1 | GNN + Transformer sobre celdas de hoja | 3.095.229 | No (solo codigo) | No disponible |
| Otros parsers tabulares de la misma categoria | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de modelos alternativos en la informacion disponible.

## Limitaciones y advertencias

- La publicacion es solo de codigo: no contiene pesos, datos de entrenamiento, catalogos ERP ni checkpoints de clientes. `AutoModel.from_pretrained` no funciona porque falta el fichero de pesos; hay que usar `AutoModel.from_config` y entrenar por cuenta propia.
- Sin entrenamiento no hay rendimiento utilizable: los parametros se inicializan aleatoriamente y no se reclama ninguna metrica.
- La identidad de producto y material depende del catalogo suministrado; los candidatos semanticos requieren revision y no sustituyen a la evidencia exacta del ERP.
- Las etiquetas debiles pueden ser incompletas o incorrectas; hay que validar sobre documentos reservados antes de usar predicciones en un proceso de negocio.
- Las descripciones largas pueden truncarse (96 bytes UTF-8 normalizados por celda) y el parser no interpreta imagenes incrustadas.
- Licencia no declarada: no hay permiso explicito de uso comercial ni condiciones conocidas. Es un riesgo relevante para produccion.
- Requiere `trust_remote_code=True`, por lo que conviene revisar los ficheros Python personalizados antes de habilitar codigo remoto y fijar los commits en ambas llamadas.
- Las capacidades multilingues se limitan a turco e ingles segun los metadatos, sin evaluacion publicada.
- Los datos y salidas del cliente deben mantenerse fuera del control de versiones publico, segun indica el propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/EfeAyd/DocumentParser-Base-v1
