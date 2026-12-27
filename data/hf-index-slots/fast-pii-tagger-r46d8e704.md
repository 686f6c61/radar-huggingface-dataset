# hf-index-slots/fast-pii-tagger-r46d8e704

## Resumen

`fast-pii-tagger` es un etiquetador de spans de datos personales (PII) para registros de atencion al cliente, publicado por el usuario `hf-index-slots` bajo el identificador `hf-index-slots/fast-pii-tagger-r46d8e704`. A pesar de su nombre y de alojarse en Hugging Face, no es un modelo neuronal: la model card describe un sistema determinista basado en Python puro, reglas regex y un lexico multilingue empaquetado (`data/lex.json`), sin pesos, sin red y sin dependencias de terceros.

El problema que resuelve es la deteccion de entidades sensibles (PERSON, ADDRESS, EMAIL, PHONE, ID, DATE) en ficheros `records.jsonl` con campos `id` y `text`, generando como salida una linea JSON por registro con la lista de spans `[start, end, label]`. Su relevancia practica radica en la simplicidad operativa y el coste de ejecucion: al ser determinista y offline, no requiere GPU, no depende de descargas de modelos y reporta aproximadamente 1,5 ms por registro.

No hay informacion publicada sobre arquitectura neuronal, numero de parametros, ventana de contexto, proceso de entrenamiento ni resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No neuronal: reglas regex y lexico multilingue en Python puro |
| Parametros totales | no disponible (sin pesos de modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (la model card menciona un lexico multilingue sin detallar idiomas) |
| Licencia | no disponible |
| Formato de pesos | no disponible (sin pesos; requiere `data/lex.json` y `predict.py`) |

## Arquitectura y entrenamiento

El sistema no utiliza una arquitectura de red neuronal. La model card indica explicitamente que se trata de Python puro con reglas regex y un lexico multilingue incluido (`data/lex.json`), sin acceso a red, sin pesos de modelo y sin paquetes de terceros. El flujo es una CLI: `python predict.py --input <dir> --output <file>`, donde `<dir>` contiene `records.jsonl` con objetos `{"id", "text"}` por linea, y la salida es una linea JSON por registro con `{"id", "spans": [[start, end, label], ...]}`.

Las etiquetas previstas son PERSON, ADDRESS, EMAIL, PHONE, ID y DATE, segun `data/labels.json` del conjunto de entrenamiento mencionado en la model card. No se documenta ningun proceso de entrenamiento, composicion de dataset, tokens consumidos ni tecnicas de ajuste como RLHF o DPO; la referencia al conjunto de entrenamiento parece limitarse al fichero de etiquetas y al lexico. Tampoco se describe ninguna innovacion tecnica mas alla del determinismo, la ausencia de dependencias y el rendimiento reportado de alrededor de 1,5 ms por registro.

## Capacidades

- Deteccion de spans de PII en texto: PERSON, ADDRESS, EMAIL, PHONE, ID y DATE, con posiciones de inicio y fin.
- Procesamiento por lotes de ficheros JSONL con `id` y `text`, con salida JSONL alineada por identificador.
- Ejecucion completamente offline: sin llamadas de red.
- Determinismo: al basarse en reglas y lexico fijo, la salida es reproducible para la misma entrada.
- Multilingue segun la model card ("bundled multilingual lexicon"), sin listado de idiomas disponibles.
- No hay evidencia de soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Anonimizacion previa al almacenamiento de transcripciones de atencion al cliente: se ejecuta `predict.py` sobre el `records.jsonl` exportado y se sustituyen los spans detectados por marcadores antes de persistir en el data lake, con la ventaja de que no sale ningun dato del entorno.
- Redaccion en pipelines de tickets de soporte: como preprocesado en un job batch antes de enviar los textos a un sistema de analitica o a un modelo generativo, eliminando correos, telefonos e identificadores.
- Cumplimiento y auditoria de registros: generar un inventario de campos PII detectados por registro (con etiquetas y offsets) para revisiones de privacidad o verificacion de minimizacion de datos.
- Enmascarado en entornos sin GPU ni conectividad: despliegue en contenedores ligeros o entornos air-gapped donde no se pueden descargar pesos ni instalar dependencias de terceros.
- Preetiquetado para construir datasets supervisados: generar etiquetas iniciales de spans sobre corpus historicos que luego se revisan manualmente para entrenar un etiquetador neuronal.
- Filtrado de salidas de formularios o correos en procesos ETL: deteccion rapida de EMAIL, PHONE, ID y DATE en lotes grandes gracias al coste reportado de aproximadamente 1,5 ms por registro.
- Validacion en preproduccion de logs: comprobar que registros sinteticos o de staging no contienen PII antes de compartirlos con terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento proporcionado por la model card es el coste de ejecucion aproximado: 1,5 ms por registro. No hay cifras de precision, recall ni F1 para las etiquetas PERSON, ADDRESS, EMAIL, PHONE, ID y DATE.

## Requisitos de hardware

- VRAM estimada: 0 GB. No hay pesos de modelo; se ejecuta en CPU.
- GPU recomendadas: no procede; el sistema es CPU-only.
- Cabe en cualquier equipo consumidor: al ser Python puro sin dependencias de terceros, el requisito fundamental es un interprete de Python y el fichero `data/lex.json`.
- Opciones de despliegue: ejecucion directa como script (`python predict.py --input <dir> --output <file>`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no existen pesos ni formato GGUF/safetensors.
- Latencia y throughput: latencia reportada de aproximadamente 1,5 ms por registro; el throughput agregado no esta disponible y dependera del hardware y del numero de procesos paralelos.

## Comparativa con modelos similares

| Sistema | Tipo | Etiquetas PII | Dependencias | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fast-pii-tagger` (hf-index-slots) | Reglas regex y lexico | PERSON, ADDRESS, EMAIL, PHONE, ID, DATE | Python puro, sin terceros | no disponible | Hugging Face, 0 descargas y 0 likes en la fecha de la ficha |
| Modelos NER tipo BERT en Hugging Face | Transformer encoder | Variable segun modelo | PyTorch/Transformers y pesos | Variable | No disponible en la informacion proporcionada |
| Presidio (Microsoft) | Motor de reconocimiento con reglas y NER | Variable | Python y dependencias | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada |

No se dispone de datos comparativos de precision, recall, contexto ni rendimiento entre `fast-pii-tagger` y alternativas, porque la informacion proporcionada no incluye benchmarks ni descripcion de modelos comparables.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al basarse en reglas y lexico, la cobertura dependera de los patrones y entradas del lexico, pero no se documenta su composicion.
- Riesgo de alucinacion: bajo por diseno al ser determinista, aunque puede producir falsos positivos y falsos negativos en funcion de las regex y el lexico incluido.
- Limitaciones de contexto e idioma: la model card menciona un lexico multilingue pero no enumera los idiomas soportados; no hay informacion sobre longitud maxima de texto por registro ni sobre el tratamiento de textos muy largos.
- Restricciones de licencia: la licencia es "no disponible", por lo que no se puede confirmar si el uso comercial esta permitido; conviene verificarla antes de integrarlo en produccion.
- Caveats para produccion: el repositorio no presenta pipeline declarado, no tiene descargas ni likes, y su unico tag es `region:us`. La salida depende de la presencia de `data/lex.json` y de la lista de etiquetas del conjunto de entrenamiento, que deberian fijarse por version.
- No se documenta manejo de errores, versionado del lexico ni compatibilidad con versiones concretas de Python.

## Enlaces

- Hugging Face: https://huggingface.co/hf-index-slots/fast-pii-tagger-r46d8e704
