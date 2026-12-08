# mradermacher/Slate-Small-v0.1-GGUF

## Resumen

Slate-Small-v0.1 es un modelo de lenguaje desarrollado por baranyalcin, orientado especificamente a tareas de extraccion de informacion y generacion de salida estructurada conforme a esquemas JSON. Esta ficha cubre la version cuantizada en formato GGUF publicada por mradermacher, que facilita su despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles. El modelo base cuenta con aproximadamente 494 millones de parametros, lo que lo situa en la categoria de modelos pequenos optimizados para tareas concretas en lugar de proposito general.

La relevancia de esta publicacion radica en su especializacion: frente a modelos generalistas, Slate-Small-v0.1 esta disenado para transformar texto no estructurado en datos estructurados validables contra un esquema, un caso de uso frecuente en pipelines de ingesta de datos, automatizacion documental y sistemas de agentes que requieren respuestas parseables. La disponibilidad de cuantizaciones estaticas desde Q2_K hasta f16 permite ejecutarlo en hardware de consumo.

La informacion publica disponible es limitada: la model card del repositorio GGUF es una plantilla generica de mradermacher y no incluye detalles sobre arquitectura interna, datos de entrenamiento ni resultados de benchmarks. Esta ficha refleja unicamente los datos verificables y marca explicitamente como "no disponible" todo aquello que no se ha podido confirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, segun la libreria transformers) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base baranyalcin/Slate-Small-v0.1. Los metadatos indican que se trata de un modelo de tipo transformer (libreria transformers) con 494 millones de parametros. No se ha publicado informacion sobre el numero de capas, dimensiones ocultas, mecanismos de atencion ni sobre el corpus de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO).

La especializacion declarada en las etiquetas del modelo (information-extraction, structured-output, json-schema) sugiere que el entrenamiento se ha orientado, mediante ajuste fino o instrucciones, hacia la produccion de JSON valido conforme a esquemas. No obstante, no se han publicado detalles sobre la metodologia de alineacion ni sobre innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Extraccion de informacion: transformacion de texto no estructurado en campos estructurados segun un esquema definido.
- Generacion de salida estructurada: produccion de JSON conforme a json-schema, orientada a validacion automatica.
- Generacion de texto conversacional: el tag "conversational" indica soporte para dialogos de multiples turnos, aunque sin detalles sobre formato de plantilla.
- Procesamiento en ingles: unico idioma declarado en los metadatos.
- No hay evidencia publicada de soporte de tool calling, function calling, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Extraccion de datos de documentos: procesar facturas, contratos o correos y devolver un JSON con campos definidos (importe, fecha, contraparte), validable contra un esquema. El tamano reducido del modelo permite ejecutarlo en local con baja latencia.
- Enriquecimiento de pipelines de ingesta: integrar el modelo como paso de normalizacion que convierte texto libre en registros estructurados antes de insertarlos en una base de datos, reduciendo la necesidad de reglas heuristicas fragiles.
- Preprocesamiento para sistemas de agentes: generar salidas parseables que alimenten orquestadores o funciones downstream, gracias a su orientacion a structured-output.
- Automatizacion de formularios: rellenar campos de formularios administrativos a partir de texto de entrada, con validacion por esquema para descartar respuestas malformadas.
- Clasificacion y etiquetado estructurado: asignar categorias y metadatos a grandes volumenes de texto en lotes, aprovechando las cuantizaciones Q4_K_S o Q4_K_M (0,5 GB) para despliegue masivo en CPU.
- Prototipado en entornos con recursos limitados: validar rapidamente un flujo de extraccion en un portatil o en una maquina sin GPU dedicada, usando cuantizaciones Q3 o Q4 con llama.cpp u Ollama.
- Extraccion en el borde (edge): desplegar en dispositivos con poca memoria gracias a que la version f16 ocupa aproximadamente 1,1 GB y las cuantizadas alrededor de 0,5 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,5 GB para cuantizaciones Q4_K_S/Q4_K_M, 0,6 GB para Q6_K/Q8_0 y 1,1 GB para f16 (tamano de fichero; el consumo real de memoria anade overhead del runtime y de la cache KV, cuyo tamano depende del contexto, no disponible).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM puede alojar las cuantizaciones Q4; para f16 se recomienda 2-3 GB. No se requiere A100 ni H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1050 Ti en adelante) e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El modelo base usa transformers; la version cuantizada esta pensada para llama.cpp y derivados.
- Latencia y throughput: no disponibles. Por el tamano (494 M parametros) se espera una latencia baja en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia estructural, modelos pequenos de extraccion estructurada en el rango de 0,3-1 B parametros suelen ofrecer ventajas de latencia y coste frente a modelos generalistas de mayor tamano, pero no se han podido verificar comparaciones concretas ni resultados de rendimiento para Slate-Small-v0.1.

## Limitaciones y advertencias

- Idiomas: solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta verificado y probablemente sea deficiente.
- Alucinacion: al ser un modelo pequeno, el riesgo de generar campos o valores inventados es elevado; se recomienda validar siempre la salida contra el esquema JSON y aplicar comprobaciones semanticas.
- Sesgos: no se ha publicado informacion sobre sesgos conocidos ni sobre el corpus de entrenamiento, por lo que no es posible evaluar su comportamiento en dominios sensibles.
- Contexto: la longitud de contexto no esta disponible, lo que impide garantizar el procesamiento de documentos largos.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y las obligaciones de atribucion.
- Produccion: la ausencia de benchmarks y de documentacion tecnica detallada hace recomendable un piloto con datos propios antes de desplegarlo en produccion.
- Cuantizaciones de baja calidad: las variantes Q2_K y Q3_K_S pueden degradar notablemente la validez del JSON generado; para tareas de extraccion se recomienda Q4_K_M o superior.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Slate-Small-v0.1-GGUF
- Modelo base: https://huggingface.co/baranyalcin/Slate-Small-v0.1
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Slate-Small-v0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
