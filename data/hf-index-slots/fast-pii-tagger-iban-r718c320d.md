# hf-index-slots/fast-pii-tagger-iban-r718c320d

## Resumen

`fast-pii-tagger-iban-r718c320d` es un etiquetador de PII a nivel de span publicado por el usuario `hf-index-slots` en Hugging Face. Detecta las entidades PERSON, ADDRESS, EMAIL, PHONE, IBAN, NATIONAL_ID y DATE devolviendo offsets de caracter (fin exclusivo) sobre cada registro de texto. Está pensado para el pipeline de exportación y analítica del propio autor.

El repositorio no contiene un modelo neuronal ni pesos entrenados: la model card describe un motor de reglas basado en Python puro y expresiones regulares, apoyado en una lista de nombres multilingüe incluida (`names.json`). No requiere red, ni GPU, ni descarga de pesos, y declara una latencia de 1–2 ms por registro en un núcleo de CPU.

Su relevancia práctica está en el coste de despliegue: al no depender de inferencia neuronal, puede ejecutarse en cualquier entorno con Python y proporciona redacción de datos sensibles con la latencia de una regex. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y no incluye metadatos de licencia, idiomas ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de reglas en Python puro y expresiones regulares, con lista de nombres multilingüe incluida (`names.json`); sin modelo neuronal |
| Parametros totales | 0 (no hay pesos entrenados) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica (no hay pesos) |
| Idiomas soportados | No disponibles (la model card menciona una lista de nombres multilingüe, sin especificar idiomas) |
| Licencia | No disponible |
| Formato de pesos | No disponible; el repositorio se distribuye como código Python y fichero JSON |

## Arquitectura y entrenamiento

No hay una arquitectura de aprendizaje automático. El sistema es un motor de reglas implementado en Python puro que combina expresiones regulares y una lista de nombres multilingüe cargada desde `names.json`. No se ha realizado entrenamiento, ajuste fino ni alineación (RLHF/DPO); por tanto, no hay dataset, número de tokens ni técnica de entrenamiento que documentar.

La interfaz es de línea de comandos: `python predict.py --input <dir with records.jsonl> --output <out.jsonl>`. Cada línea de entrada tiene el formato `{"id": ..., "text": ...}` y cada línea de salida `{"id": ..., "spans": [[start, end, LABEL], ...]}`, con offsets de carácter y final exclusivo. Las etiquetas soportadas son PERSON, ADDRESS, EMAIL, PHONE, IBAN, NATIONAL_ID y DATE. La model card declara que la detección funciona sin red, sin GPU y con 1–2 ms por registro en un núcleo de CPU.

Tal como se ha extraído la model card, no se especifican detalles sobre los patrones de las expresiones regulares, el tamaño o la cobertura de `names.json`, ni el conjunto de validaciones aplicadas a IBAN o NATIONAL_ID.

## Capacidades

- Detección de spans de PII con siete etiquetas: PERSON, ADDRESS, EMAIL, PHONE, IBAN, NATIONAL_ID y DATE.
- Devolución de offsets de carácter con fin exclusivo, apta para redacción in situ sobre el texto original.
- Procesamiento por lotes de ficheros JSONL mediante `predict.py`.
- Reconocimiento de nombres apoyado en una lista multilingüe incluida en el repositorio.
- Funcionamiento offline: no requiere red, GPU ni descarga de pesos.
- Latencia declarada de 1–2 ms por registro en 1 núcleo de CPU.
- No consta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Redacción previa a la exportación analítica: el modelo etiqueta spans de IBAN, EMAIL, PHONE y NATIONAL_ID en cada registro antes de volcar los datos a un almacén de analítica, permitiendo sustituir o enmascarar los rangos `[start, end]` sin salir del pipeline.
- Anonimización de ficheros de clientes en lote: la interfaz de `predict.py` procesa directorios de `records.jsonl` y genera un `out.jsonl` con los offsets, de modo que la transformación posterior se puede aplicar de forma determinista y auditable.
- Detección de IBAN en documentación financiera: la etiqueta IBAN permite localizar cuentas bancarias en extractos o correos antes de compartirlos entre equipos.
- Filtrado de datos en flujos de soporte: al detectar PERSON y PHONE en transcripciones o correos, se puede redactar la información antes de almacenar los tickets en un sistema compartido.
- Limpieza de conjuntos de datos para investigación: al no requerir GPU ni pesos, la herramienta puede ejecutarse en nodos ligeros o en entornos aislados sin salida a red para preparar corpus antes de su publicación.
- Preprocesado en entornos con restricciones de cómputo o de conectividad: la model card indica que no hay red ni GPU, lo que la hace apta para contenedores pequeños o para ejecución local en máquinas de desarrollo.
- Etiquetado de fechas y direcciones en formularios: la detección de DATE y ADDRESS permite separar campos no estructurados antes de normalizarlos en una base de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica declarada en la model card es una latencia de 1–2 ms por registro en 1 núcleo de CPU.

## Requisitos de hardware

- VRAM: 0 GB; la model card indica expresamente que no requiere GPU ni pesos.
- CPU: 1 núcleo suficiente según la latencia declarada (1–2 ms por registro).
- GPU recomendadas: ninguna; no aplica.
- Cabe en cualquier consumer GPU y en equipos sin GPU, al no ejecutar inferencia neuronal.
- Opciones de despliegue: ejecución directa con `python predict.py --input <dir> --output <out.jsonl>`. No consta integración con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un motor de reglas.
- Latencia y throughput: 1–2 ms por registro en 1 núcleo de CPU, según la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fast-pii-tagger-iban-r718c320d | Reglas (Python + regex) | 0 | no disponible | no disponible | Hugging Face, sin descargas registradas |
| Modelos NER tipo spaCy para PII | Red neuronal / estadística | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |
| Modelos tipo Presidio o similares | Reglas + reconocedores | 0 | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos de benchmarks ni de fichas de los modelos alternativos en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Al basarse en expresiones regulares y en una lista de nombres, es previsible que no cubra variantes de escritura, errores tipográficos ni formatos no contemplados en los patrones; no se documenta el alcance exacto de los mismos.
- La cobertura de PERSON depende de `names.json`; la model card no detalla su tamaño ni los idiomas incluidos, por lo que los nombres fuera de esa lista pueden no detectarse.
- No se indica ningún mecanismo de validación de IBAN o de identificadores nacionales (dígito de control, país, etc.), por lo que pueden aparecer tanto falsos positivos como falsos negativos en cadenas con formato parecido.
- No hay información sobre sesgos, evaluación de precisión y exhaustividad ni sobre errores conocidos.
- La licencia no está declarada en el repositorio: no puede asumirse su uso comercial sin consultar al autor.
- No se especifican idiomas soportados, por lo que el comportamiento en textos en castellano o en otros idiomas distintos del listado de nombres no está documentado.
- El repositorio no presenta descargas ni likes, y la fecha de actualización es la misma que la de creación: no hay historial que indique mantenimiento.
- Los offsets son de carácter con fin exclusivo; el consumidor debe aplicar esa convención al redactar para no cortar un carácter de más o de menos.

## Enlaces

- Hugging Face: https://huggingface.co/hf-index-slots/fast-pii-tagger-iban-r718c320d
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
