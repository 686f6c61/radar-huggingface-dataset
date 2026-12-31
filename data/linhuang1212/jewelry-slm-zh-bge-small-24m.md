# linhuang1212/Jewelry-SLM-zh-BGE-Small-24M

## Resumen

Jewelry-SLM-zh-BGE-Small-24M es un modelo de lenguaje pequeno (SLM) en chino desarrollado por el usuario linhuang1212, afinado a partir del encoder BAAI/bge-small-zh-v1.5. No es un modelo generativo, sino un modelo de doble cabeza disenado para actuar como filtro previo en CPU delante de agentes basados en LLM en la nube: enruta intenciones de negocio y extrae ranuras (slots) de jerga del sector de la joyeria en oro.

El modelo resuelve dos problemas concretos: reducir el catalogo de herramientas que se envia al LLM de alrededor de 36 herramientas a unas 4,47 candidatas (un 87,57 % menos de tokens de esquema en el primer turno) y detectar sin contexto previo las preguntas aisladas del tipo "que paso antes de ayer?", devolviendo cero herramientas para forzar una aclaracion. Con solo 23,97 M de parametros y un paquete ONNX INT8 de 23,95 MB, la inferencia en CPU ronda los 5,84 ms de mediana (p95 de 11,91 ms) con cuatro hilos.

Su relevancia actual radica en la combinacion de coste casi nulo en CPU, licencia MIT y entrenamiento 100 % sintetico (16 270 muestras de entrenamiento y 1 709 de calibracion), lo que permite desplegarlo como capa de enrutado y etiquetado en entornos ERP multiinquilino sin depender de GPU ni exponer datos reales de comercios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (tipo BERT) de doble cabeza: head A (CLS ⊕ MeanPool + MLP) para enrutado de intencion y head B (capa lineal por token) para etiquetado BIO; modelo base BAAI/bge-small-zh-v1.5 |
| Parametros totales | 23 970 595 (23,97 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (ONNX), FP16 (safetensors para ajuste fino) |
| Idiomas soportados | Chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (45,73 MB, FP16) y ONNX INT8 (23,95 MB); tamano total del repo 0,1 GB |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder de BAAI/bge-small-zh-v1.5 con tokenizacion WordPiece a nivel de caracter, al que se le anaden dos cabezas. La head A combina la representacion CLS con un MeanPool y una MLP para clasificar en 12 clases de intencion del agente ERP de joyeria, con una salida calibrada que permite distinguir entre preguntas de seguimiento huerfanas y peticiones fuera de dominio. La head B es una capa lineal por token que produce 23 etiquetas BIO dentro de 11 clases de ranuras, pensada para entidades sin espacios como codigos de producto, medidas, quilates, purezas o numero de piezas.

El entrenamiento se realizo integramente sobre datos sinteticos generados por codigo: 16 270 ejemplos de entrenamiento y 1 709 de calibracion, con regularizacion de consistencia R-Drop en dos canales. No se emplearon registros reales de chat ni datos de comercios. El autor justifica la eleccion de un encoder de vocabulario chino clasico frente a tokenizadores Byte-BPE de vocabularios grandes: el Byte-BPE multiplicaba por 11,9 las colisiones en fronteras de entidad (5,93 % frente a 0,50 % con WordPiece) y hacia crecer el vocabulario hasta el 51,3 % de los parametros.

## Capacidades

- Enrutado de intencion en 12 clases de negocio para agentes ERP de joyeria (consulta de inventario, cotizacion, ventas, codigos de producto, etc.).
- Reduccion dinamica del catalogo de herramientas antes de llamar al LLM: de 36 a aproximadamente 4,47 herramientas.
- Interceptacion de preguntas huerfanas sin contexto y de peticiones fuera de dominio, con salida de cero herramientas para que el LLM pida aclaracion.
- Herencia de dominio mediante una marca de contexto firmada por el servidor (@CTX_DOM), que distingue entre consulta de ventas y consulta de inventario.
- Extraccion de ranuras BIO con 23 etiquetas y 11 clases, incluyendo productos sin espacio de separacion, unidades omitidas y homofonos.
- Procesamiento de listas de cotizacion por lotes de WeChat en varias lineas.
- Cobertura de jerga de oro macizo, oro de 18K, platino Pt950, diamantes con criterios 4C, gemas de color, jadeita y perlas.
- Inferencia pura en CPU con onnxruntime y numpy, sin PyTorch ni tokenizadores en Rust en el paquete de despliegue.
- Ajuste fino rapido de la cabeza de enrutado con model.replace_router_head([...]).

## Casos de uso

- Atencion al cliente en joyerias: el modelo clasifica la intencion del mensaje en milisegundos en CPU y entrega solo las herramientas relevantes al LLM, reduciendo el coste de tokens y la tasa de llamadas erroneas.
- Consulta de inventario por codigo o referencia: extrae codigos como SKU8802 junto con el almacen mencionado ("expositor de oro macizo numero uno") para resolver la consulta contra una API determinista.
- Cotizacion de diamantes y gemas: etiqueta caracteristicas 4C (peso en quilates, color, pureza, talla, fluorescencia) incluso cuando faltan unidades o espacios.
- Procesamiento de listas de precios mayoristas de WeChat: segmenta y anota listas multilinea con varias referencias y medidas para volcarlas automaticamente al ERP.
- Enrutado en ERP multiinquilino: al caber en 24 MB de ONNX y ejecutarse en CPU, se puede instanciar una copia por cliente o por proceso sin coste apreciable de VRAM.
- Control de conversaciones de agente: detecta intervenciones como "que paso antes de ayer?" cuando no hay contexto previo y bloquea el lanzamiento de herramientas hasta que el usuario aclare la consulta.
- Ajuste rapido por empresa: con la cabeza de enrutado reemplazable se adapta el catalogo de herramientas a un negocio concreto en segundos, conservando el encoder y el extractor de ranuras preentrenados.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Exactitud Top-1 de enrutado (240 preguntas) | 99,17 % |
| Top-3 de enrutado (240 preguntas) | No disponible (por pista en la model card: 100 % en cuatro de cinco pistas y 95,45 % en la pista de contexto) |
| Tasa de seguridad del menu de herramientas en el primer paso | 99,17 % |
| Herramientas medias cargadas (catalogo de 36) | 4,47 / 36 (ahorro del 87,57 %) |
| Micro-F1 de fronteras exactas en 11 clases de ranuras | 88,99 % |
| Recall de contencion sobre 838 ranuras | 99,76 % |
| Latencia en CPU p50 / p95 (4 hilos) | 5,84 ms / 11,91 ms |

Desglose por pista del benchmark publico de 240 preguntas:

| Pista | Elementos | Enrutado Top-1 | Seguridad del menu |
|---|---:|---:|---:|
| Oro macizo y jerga de Shuibei con SKU sin espacios | 48 | 100,00 % | 100,00 % |
| Diamantes 18K/Pt950 4C, gemas, jadeita y perlas | 48 | 100,00 % | 100,00 % |
| Cotizacion por lotes en WeChat y ruido de homofonos | 40 | 100,00 % | 100,00 % |
| Ancla de contexto multiturno frente a guardia sin herramientas | 44 | 95,45 % | 95,45 % |
| Taquigrafia sin unidades, jadeita pura, canjes y rechazo fuera de dominio | 60 | 100,00 % | 100,00 % |

## Requisitos de hardware

- VRAM: no requiere GPU; con ONNX INT8 ocupa 23,95 MB en memoria.
- Paquete de despliegue: onnxruntime y numpy para la version CPU (jewelry_slm_cpu_runtime.py); PyTorch para cargar los safetensors de 45,73 MB y ajustar.
- GPU recomendadas: ninguna imprescindible; si se quiere entrenar o ajustar, cualquier GPU con al menos 2-4 GB de VRAM es suficiente por el tamano del modelo.
- Latencia observada: p50 de 5,84 ms y p95 de 11,91 ms con cuatro hilos de CPU.
- Throughput: no disponible como cifra explicita; con p50 de 5,84 ms se puede estimar un orden de 170 peticiones por segundo por nucleo en condiciones ideales de un solo flujo, aunque el dato no esta publicado.
- Opciones de despliegue: onnxruntime (recomendado para CPU), libreria transformers con trust_remote_code para el uso con PyTorch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enrutado Top-1 | Micro-F1 de ranuras | Paquete CPU | Latencia CPU p50 | Licencia |
|---|---|---|---|---:|---:|---:|---|
| Jewelry-SLM-zh-BGE-Small-24M | 23,97 M | No disponible | 99,17 % | 88,99 % | 23,95 MB | 5,84 ms | MIT |
| Jewelry-SLM-zh-RoBERTa-102M | 102,09 M | No disponible | 99,58 % | 95,04 % | 99,64 MB | 30,16 ms | Apache-2.0 (base hfl/chinese-roberta-wwm-ext) |
| BAAI/bge-small-zh-v1.5 (base) | 23,97 M (aprox.) | No disponible | No aplica | No aplica | No disponible | No disponible | MIT |

La variante de 102 M ofrece entre 0,4 y 6 puntos mas de exactitud en las metricas de ranuras y enrutado a cambio de un paquete de 99,64 MB y una latencia 5,2 veces mayor. El modelo base BAAI/bge-small-zh-v1.5 no incorpora cabezas de enrutado ni de BIO y no es comparable directamente en estas tareas.

## Limitaciones y advertencias

- El modelo es exclusivamente en chino; no hay evaluacion ni soporte declarado para otro idioma.
- Es un modelo discriminativo (encoder con dos cabezas), no genera texto: no sirve como LLM conversacional por si solo.
- La longitud maxima de contexto no esta documentada en la model card; no se recomienda asumir secuencias largas.
- Entrenado al 100 % con datos sinteticos: su robustez frente a expresiones reales de comercios fuera de la distribucion sintetica no esta verificada.
- La pista de contexto multiturno es la de peor rendimiento (95,45 % en enrutado Top-1), es decir, unos 2 errores por cada 44 elementos, por lo que puede fallar en preguntas huerfanas o seguimientos con contexto ambiguo.
- El Micro-F1 de fronteras es de 88,99 %, inferior al 95,04 % del modelo de 102 M; conviene revisar los slots de bajo margen en produccion.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo base BAAI/bge-small-zh-v1.5 debe cumplir su propia licencia MIT (compatible).
- Las etiquetas de contexto (@CTX_DOM) deben firmarse en servidor; si se confian directamente desde el cliente existe riesgo de manipulacion.
- No hay resultados publicados de benchmarks fuera de los 240 elementos sinteticos del propio autor; no se ha validado frente a terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/linhuang1212/Jewelry-SLM-zh-BGE-Small-24M
- Playground interactivo: https://huggingface.co/spaces/linhuang1212/Jewelry-SLM-zh-Playground
- Variante de 102 M: https://huggingface.co/linhuang1212/Jewelry-SLM-zh-RoBERTa-102M
- Modelo base: https://huggingface.co/BAAI/bge-small-zh-v1.5
