# hf-index-slots/fast-pii-tagger-r92b1b46b

## Resumen

`fast-pii-tagger-r92b1b46b` es un etiquetador de datos personales (PII) publicado por la cuenta `hf-index-slots` en Hugging Face. Segun su model card, no es un modelo neuronal: se trata de un motor basado en reglas escrito en Python puro (solo biblioteca estandar) que detecta las categorias PERSON, ADDRESS, EMAIL, PHONE, ID y DATE y devuelve los desplazamientos de caracteres (`start`, `end`) de cada entidad encontrada.

Su propuesta de valor es la simplicidad operativa: no requiere GPU, ni descarga de pesos, ni acceso a red, y declara un rendimiento de aproximadamente 1 ms por registro sobre 2 nucleos de CPU. El repositorio incluye tres artefactos que constituyen la totalidad del sistema: `engine.py`, `lexicon.py` y el directorio `data/`. La interfaz se reduce a un script `predict.py` que lee `records.jsonl` y escribe un JSONL con los spans detectados.

Es relevante como opcion de bajo coste para tareas de anonimizacion o preetiquetado masivo donde no se justifica un modelo neuronal. Hay que tener en cuenta que la ficha oficial no aporta informacion sobre licencia, idiomas soportados, parametros ni benchmarks, y que la cuenta tiene 0 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motores basados en reglas en Python puro (sin red neuronal) |
| Parametros totales | No aplica (no es un modelo neuronal; no disponible) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (procesa registros `text` de longitud arbitraria; sin limite documentado) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponible (la model card se declara multilingue) |
| Licencia | No disponible |
| Formato de pesos | No disponible (sin pesos; el paquete son ficheros Python y datos en `data/`) |

## Arquitectura y entrenamiento

No hay arquitectura neuronal ni fase de entrenamiento documentada. El sistema se compone de un motor (`engine.py`) que aplica reglas de extraccion sobre el texto de entrada y de un lexico (`lexicon.py`) junto con recursos en `data/`, presumiblemente listas de nombres, patrones y sufijos de direcciones y telefonos. La salida son spans `[start, end, label]` con desplazamientos de cadena de Python, con `end` exclusivo, compatibles con el formato usado por librerias de etiquetado tipo NER.

El pipeline se ejecuta desde la raiz del repositorio con `python predict.py --input <dir> --output <file>`, consumiendo un `records.jsonl` con objetos `{"id": ..., "text": ...}`. No se documenta ningun proceso de entrenamiento, ajuste fino, RLHF, DPO ni datos de corpus, lo cual es coherente con un motor determinista de reglas.

## Capacidades

- Deteccion de entidades PII en seis categorias: PERSON, ADDRESS, EMAIL, PHONE, ID y DATE.
- Salida estructurada por span con desplazamientos `[start, end, label]` en offsets de cadena de Python (`end` exclusivo), aptos para anonimizacion sustituta o enmascarado.
- Procesamiento por lotes en formato JSONL, con un registro por linea de entrada y de salida.
- Ejecucion completamente local: solo biblioteca estandar, sin descargas, sin red y sin GPU.
- Rendimiento declarado de aproximadamente 1 ms por registro sobre 2 nucleos de CPU.
- Autocontenido: el repositorio incluye `engine.py`, `lexicon.py` y `data/`.
- No se documentan capacidades de razonamiento, generacion de texto, codigo, tool calling, agentes ni vision.

## Casos de uso

- Anonimizacion previa a la ingesta de logs: se ejecuta el etiquetador sobre `records.jsonl` de lineas de aplicacion y se usan los spans para redactar nombres, correos y telefonos antes de archivarlos en un almacen de observabilidad.
- Cumplimiento de RGPD en conjuntos de datos de soporte: se pasan transcripciones de tickets o correos y se sustituyen PERSON, EMAIL y PHONE por marcadores, dejando un registro auditable de los spans detectados.
- Etiquetado previo (preetiquetado) para entrenar un NER neuronal: los spans de `fast-pii-tagger` sirven como etiquetas debiles o iniciales que luego se revisan y se usan para entrenar un modelo supervisado.
- Enmascarado en pipelines de exportacion de datos hacia terceros: como no requiere red ni GPU, puede ejecutarse dentro de un contenedor restringido o en un entorno air-gapped en el momento de la exportacion.
- Procesamiento masivo en entornos sin aceleradores: con ~1 ms por registro en 2 CPU, un millon de registros se estima en unos 17 minutos de CPU en un unico proceso, lo que permite ejecutarlo en maquinas modestas o en funciones serverless.
- Deteccion rapida en formularios o colas de revision: se puede llamar al motor sobre el texto de cada envio para marcar posibles datos personales antes de que un humano los valide, reduciendo el volumen de revision manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento publicado por el autor es la latencia: aproximadamente 1 ms por registro sobre 2 nucleos de CPU, sin red y sin GPU. No hay cifras de precision, recall ni F1 por categoria.

## Requisitos de hardware

- VRAM: no aplica; el sistema no usa GPU ni memoria de modelo.
- GPU recomendadas: ninguna; la ejecucion es exclusivamente en CPU.
- Cabe en cualquier equipo: el autor declara unos 1 ms por registro con 2 nucleos de CPU, por lo que funciona en portatiles, contenedores pequenos y entornos sin acelerador.
- Opciones de despliegue: ejecucion directa con `python predict.py --input <dir> --output <file>`; al usar solo la biblioteca estandar de Python, es empaquetable en cualquier imagen con Python y sin dependencias externas. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a un motor de reglas.
- Latencia y throughput: ~1 ms/registro en 2 nucleos de CPU (dato del autor); el throughput agregado depende del paralelismo a nivel de proceso y del numero de nucleos disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Categorias | Requiere GPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fast-pii-tagger-r92b1b46b | Reglas en Python puro | PERSON, ADDRESS, EMAIL, PHONE, ID, DATE | No | No disponible | Hugging Face (repo del autor) |
| Modelos NER neuronales tipo BERT | Transformer encoder | Variable segun modelo | Recomendable | Habitualmente disponibles, no verificada aqui | No disponible en esta busqueda |
| Deteccion por expresiones regulares propia | Codigo a medida | Limitada a patrones definidos | No | Depende del proyecto | Interna |

La comparacion con alternativas neuronales no puede cuantificarse porque esta ficha no dispone de datos de benchmarks ni de especificaciones de modelos comparables verificados en la fuente. La eleccion entre ambos enfoques depende de la tolerancia a falsos positivos, ya que el motor de reglas es deterministico y auditable, mientras que un NER neuronal generaliza a variantes no cubiertas por el lexico.

## Limitaciones y advertencias

- No hay datos publicados de precision, recall ni F1 por categoria; el rendimiento en datos reales no esta verificado en la informacion disponible.
- Al ser un sistema de reglas y lexico, la cobertura depende de `lexicon.py` y `data/`: nombres, direcciones o formatos de telefono e identificadores fuera del lexico no se detectaran.
- No se documenta la licencia, por lo que no puede confirmarse si el uso comercial esta permitido; es un bloqueo potencial para produccion.
- No se documentan los idiomas cubiertos ni la calidad por idioma; la model card afirma que es multilingue, pero sin detalle de cobertura.
- Fuga de PII: los spans devueltos son offsets de cadena, por lo que cualquier truncado, normalizacion o reescritura del texto antes de aplicar los spans invalida las posiciones.
- Falsos positivos en entidades cortas o ambiguas (fechas, identificadores numericos, nombres de lugar) pueden forzar revision humana; no se documenta umbral de confianza porque no hay puntuaciones, solo etiquetas.
- No se documenta el esquema de `data/` ni como se actualiza el lexico, lo que dificulta auditar la calidad de las listas.
- Sin control de versiones semantico ni changelog en la informacion disponible; el identificador `r92b1b46b` sugiere una instantanea concreta, no una version estable.
- Proyecto sin traccion observable: 0 descargas y 0 likes en el momento de la ficha, y creado y actualizado el 24 de diciembre de 2026.
- No debe usarse como unica defensa de cumplimiento normativo: es una capa de preetiquetado o filtrado, no una garantia de deteccion completa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hf-index-slots/fast-pii-tagger-r92b1b46b
- Ficheros referenciados en la model card: `predict.py`, `engine.py`, `lexicon.py`, `data/` (en el propio repositorio)
- Paper, blog, demo y repositorio de codigo adicionales: no disponible
