# chadstthomas/MagicEightBall-ONNX

## Resumen

MagicEightBall ONNX es un artefacto de decision determinista empaquetado como grafo ONNX de 192 bytes. No es un modelo de lenguaje neuronal: implementa una politica de soporte fija que, dada una evidencia textual, devuelve un booleano (`may_route`), una categoria (por ejemplo `billing`) y una accion propuesta (por ejemplo `review_billing`). Lo desarrolla el usuario chadstthomas y se distribuye bajo una licencia combinada MIT y Apache-2.0.

El grafo exporta un `Gather` de radix portable que acepta 128 direcciones INT32 empaquetadas y devuelve 128 valores FP32 que representan exactamente las palabras de la tabla de busqueda. El runner incluido (`portable_runtime.py`) construye esas direcciones a partir de la evidencia del documento y decodifica los bits de decision en bruto. Es, por tanto, un motor de reglas con una interfaz tensorial, no un transformer.

Su relevancia es acotada pero concreta: sirve como ejemplo reproducible de politica de enrutamiento de tickets con verificacion CPU completa (128 asignaciones de hechos, 128 fixtures de texto corto, dos documentos en el limite exacto y rechazo a 131.073 tokens) y con un tokenizer compartido de tipo Needle 3. El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX de tipo `Gather` sobre tabla de busqueda de radix (no es un transformer) |
| Parametros totales | no disponible (el grafo pesa 192 bytes; no hay pesos neuronales) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 131.072 tokens de Needle 3 en el runner CPU incluido; rechazo verificado a 131.073 tokens |
| Tipos de cuantizacion | no aplica; el grafo opera con direcciones INT32 y salidas FP32 exactas |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT para reglas de decision y runner; Apache-2.0 para el tokenizer Needle 3 reempaquetado |
| Formato de pesos | ONNX (`model.onnx`); existen variantes GGUF (1.024 bytes) y FP32 densa (1.832 bytes) en repositorios hermanos |

## Arquitectura y entrenamiento

La arquitectura no es neuronal. El export consiste en una operacion `Gather` portable sobre una tabla de radix: el grafo recibe 128 direcciones INT32 empaquetadas y devuelve 128 valores FP32 que reproducen exactamente las palabras de la tabla de busqueda. El runner reconstruye las direcciones a partir de la evidencia textual del documento y decodifica los bits de decision resultantes. No hay atencion, ni capas lineales, ni parametros entrenables en el sentido habitual.

No se ha realizado entrenamiento con datos: la politica es fija y declarada. La unica pieza con procedencia externa es el tokenizer Needle 3, reempaquetado sin perdida desde Cactus Compute y distribuido bajo Apache-2.0, con trazabilidad documentada en `NOTICE.txt` y sumas de verificacion en `SHA256SUMS.txt`. La verificacion en CPU cubre 128 asignaciones de hechos, 128 fixtures de texto corto, dos documentos en el limite exacto de 131.072 tokens y el rechazo a 131.073 tokens, con informe en `verification.json`.

## Capacidades

- Evaluacion de una politica de soporte fija y devolucion de un booleano `may_route`.
- Clasificacion en categorias declaradas (por ejemplo `billing`) y propuesta de accion (por ejemplo `review_billing`).
- Deteccion de frases declaradas en la politica, incluida la negacion explicita: anadir `Do not route.` cambia la respuesta a falsa y deja la accion vacia, manteniendo la categoria.
- Procesamiento de documentos de hasta 131.072 tokens Needle 3 con rechazo determinista por encima del limite.
- Ejecucion en CPU con `onnxruntime` y `numpy`, sin GPU.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Enrutamiento de tickets de facturacion: el runner detecta la frase de duplicidad de cargo y devuelve `category=billing` con `action=review_billing`, lo que permite derivar el ticket a la cola correcta sin intervencion manual.
- Filtro previo a un LLM: usar `may_route=false` como puerta de descarte para entradas que no cumplen la politica, reduciendo coste de inferencia en el resto del pipeline.
- Validacion de negaciones en formularios: comprobar que una solicitud con `Do not route.` no se enruta aunque contenga la frase positiva, evitando falsos positivos en automatizaciones.
- Pruebas de regresion de politicas: el informe `verification.json` y los 128 fixtures permiten verificar que un cambio en las reglas no altera el comportamiento esperado en CPU.
- Despliegue en entornos sin GPU: al ejecutarse con `onnxruntime` sobre CPU y ocupar 192 bytes el grafo, cabe en contenedores minimos o dispositivos embebidos.
- Referencia educativa de export ONNX: sirve para ilustrar como empaquetar un motor de reglas como grafo `Gather` con entradas y salidas tensoriales bien tipadas.
- Control de admision por longitud: el rechazo verificado a 131.073 tokens permite usar el runner como validador de tamano antes de enviar documentos a otros sistemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evidencia de rendimiento es la verificacion funcional en CPU: 128 asignaciones de hechos, 128 fixtures de texto corto, dos documentos en el limite exacto y rechazo a 131.073 tokens, todos superados segun el autor. Existe una comparativa de tiempos de ejecucion enlazada desde la model card (CPU y NCS1), pero sus cifras no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM: no aplica; la ejecucion es en CPU.
- GPU recomendadas: ninguna; no se requiere acelerador.
- Cabe en cualquier CPU consumer: el grafo ONNX ocupa 192 bytes y el runner depende de `numpy`, `sentencepiece` y `onnxruntime`.
- Opciones de despliegue: `onnxruntime` en CPU mediante `portable_runtime.py`; existen variantes GGUF (1.024 bytes) y FP32 densa (1.832 bytes) en repositorios hermanos, y el autor menciona ejecucion nativa en Intel NCS1.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del tokenizer Needle 3 y del coste de construir las direcciones sobre documentos de hasta 131.072 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MagicEightBall ONNX (este) | no disponible (grafo de 192 bytes) | 131.072 tokens Needle 3 | Motor de reglas ONNX determinista | MIT + Apache-2.0 | Hugging Face, 0 descargas |
| MagicEightBall FP32 | no disponible (1.832 bytes) | no disponible | Variante densa FP32 del mismo motor | MIT + Apache-2.0 | Hugging Face (repositorio hermano) |
| MagicEightBall GGUF | no disponible (1.024 bytes) | no disponible | Variante GGUF del mismo motor | MIT + Apache-2.0 | Hugging Face (repositorio hermano) |
| Modelos de clasificacion neuronal (categoria general) | millones a miles de millones | variable | Transformer encoder fine-tuneado | variable | amplia |

No se dispone de datos de rendimiento comparables entre estas opciones en la informacion proporcionada; la comparativa se limita a formato, tamano y licencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto libre, no razona y no responde a preguntas abiertas; solo evalua la politica declarada.
- Solo ingles; cualquier entrada en otro idioma queda fuera del alcance declarado.
- La categoria y la accion propuestas se entregan como datos para revision, no como decision final; el autor lo indica explicitamente.
- Riesgo de alucinacion: no aplica en el sentido habitual, pero la deteccion depende de frases declaradas, por lo que parafrasis no cubiertas pueden producir falsos negativos.
- Limite duro de 131.072 tokens: el runner rechaza entradas de 131.073 tokens o superiores, lo que exige trocear documentos largos.
- Licencia combinada: las reglas y el runner son MIT, pero el tokenizer Needle 3 es Apache-2.0; hay que respetar ambas al redistribuir.
- Sin descargas ni likes registrados y con pipeline no disponible; no hay evidencia de uso en produccion por terceros.
- El repositorio ocupa 0,0 GB y el grafo es de 192 bytes, por lo que cualquier comportamiento observado proviene del runner y del tokenizer, no del ONNX en si.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chadstthomas/MagicEightBall-ONNX
- Modelo nativo y packs de industria (NCS1): https://huggingface.co/tablinum/MagicEightBall
- Variante FP32: https://huggingface.co/tablinum/MagicEightBall-FP32
- Variante GGUF: https://huggingface.co/tablinum/MagicEightBall-GGUF
- Comparativa de tiempos de ejecucion CPU y NCS1: https://huggingface.co/tablinum/MagicEightBall#runtime-comparison
- Comparativa de tamanos: https://huggingface.co/tablinum/MagicEightBall#size-comparisons
