# hf-index-slots/fast-pii-tagger-iban-r61de170d

## Resumen

fast-pii-tagger-iban-r61de170d es una herramienta de etiquetado de entidades (span tagging) para datos personales identificables (PII) orientada a registros bancarios y de seguros de salud. Lo publica el usuario hf-index-slots bajo el identificador `hf-index-slots/fast-pii-tagger-iban-r61de170d` en Hugging Face, con fecha de creación y actualización el 24 de diciembre de 2026 y sin descargas ni "likes" registrados.

A pesar de su nombre y de estar alojado en Hugging Face, no es un modelo neuronal: la model card describe un pipeline determinista de detección por reglas implementado en Python 3.12 con la biblioteca estándar, sin pesos, sin red y sin claves de API. Detecta siete etiquetas: `PERSON`, `ADDRESS`, `EMAIL`, `PHONE`, `IBAN`, `NATIONAL_ID` y `DATE`, con soporte específico para formatos de España, Portugal e Italia, además de otros formatos europeos y latinoamericanos.

Su relevancia radica en el perfil de ejecución: unos 1,3 ms por registro en 2 núcleos de CPU, arranque inferior a 1 s y cero dependencias externas, lo que lo hace apto para anonimizar grandes volúmenes de transcripciones de chat, logs JSON, exportaciones CSV y notas de llamadas dentro de un presupuesto de 25 ms por registro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: pipeline determinista de reglas (detectores por etiqueta con resolvedor de solapamientos por prioridad); no es una red neuronal |
| Parametros totales | No disponible (0 parametros entrenados; no usa pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (procesa registro a registro, sin ventana de contexto modelada) |
| Tipos de cuantizacion | No aplica (no hay pesos que cuantizar) |
| Idiomas soportados | No disponible como lista formal; la model card menciona formatos de España, Portugal, Italia y otros países europeos y latinoamericanos. Palabras clave de direcciones en ES, PT, IT, FR, DE, NL, SE, PL y EN |
| Licencia | No disponible |
| Formato de pesos | No disponible (no hay pesos; la entrada es `records.jsonl` y la salida un fichero JSONL con spans `[start, end, label]`) |

## Arquitectura y entrenamiento

No hay entrenamiento ni modelo estadístico. El sistema es un pipeline determinista con detectores especializados por etiqueta: correo electrónico (incluidas formas escritas), teléfono (incluidas extensiones), IBAN (incluidas variantes con espacios y puntos), identificadores nacionales (DNI, NIE, NIF, CODICE FISCALE, SSN, PESEL, CURP, CPF, RUT, NIR y otros), fechas en múltiples formatos europeos, direcciones postales con palabras clave de tipo de vía en ES, PT, IT, FR, DE, NL, SE, PL y EN, y nombres de persona inferidos mediante pistas contextuales y bloques de firma.

Además, incorpora etiquetado de celdas consciente de cabeceras CSV y etiquetado de claves JSON. La salida se resuelve con un resolvedor de solapamientos basado en prioridades que protege números de pedido, factura o seguimiento para que no queden enmascarados por error. Los offsets devueltos son índices de cadena de Python sobre el texto de entrada, con el final exclusivo.

## Capacidades

- Detección de spans de siete etiquetas: `PERSON`, `ADDRESS`, `EMAIL`, `PHONE`, `IBAN`, `NATIONAL_ID` y `DATE`.
- Reconocimiento de IBAN en formato compacto, con espacios y con puntos.
- Reconocimiento de identificadores nacionales europeos y latinoamericanos: DNI, NIE, NIF, CODICE FISCALE, SSN, PESEL, CURP, CPF, RUT, NIR, entre otros.
- Teléfonos con extensiones y correos electrónicos, incluidas formas escritas.
- Fechas en múltiples formatos europeos.
- Direcciones postales con detección de palabras clave de tipo de vía en nueve idiomas.
- Nombres de persona mediante pistas de contexto y bloques de firma.
- Etiquetado consciente de cabeceras CSV y de claves JSON.
- Resolvedor de solapamientos por prioridad que evita enmascarar números de pedido, factura o seguimiento.
- Ejecución offline: sin modelos, sin red, sin claves de API y sin ruedas de dependencias (`wheels/` vacío de forma intencionada).
- Interfaz de línea de comandos: `python predict.py --input <dir> --output <file>`.

## Casos de uso

- Anonimización de exportaciones CSV de clientes bancarios: el etiquetado consciente de cabeceras permite identificar columnas de IBAN, DNI/NIF y fecha y sustituir sus celdas antes de compartir el fichero con terceros o entornos de analítica.
- Depuración de logs JSON de eventos: el etiquetado por claves JSON detecta valores con forma de correo, teléfono o IBAN dentro de estructuras anidadas, lo que facilita el enmascarado previo al envío a un sistema de observabilidad.
- Transcripciones de chat de atención al cliente: el procesado registro a registro a 1,3 ms permite limpiar conversaciones completas de forma síncrona antes de almacenarlas o de enviarlas a un modelo generativo, reduciendo el riesgo de fuga de datos.
- Notas de llamadas en seguros de salud: la detección de nombres, direcciones, fechas e identificadores nacionales permite construir conjuntos de datos pseudonimizados para entrenamiento o auditoría.
- Cumplimiento normativo en pipelines ETL: el resolvedor de solapamientos protege números de factura y de seguimiento, de modo que la máscara de PII no destruye identificadores operativos necesarios para conciliación.
- Procesado por lotes en entornos sin GPU: al requerir solo Python 3.12 y 2 núcleos de CPU, puede ejecutarse como paso previo en contenedores ligeros o en máquinas de desarrollo sin infraestructura de aceleración.
- Enmascarado previo a la inferencia con LLM: actúa como filtro determinista de entrada en aplicaciones que envían texto de clientes a modelos externos, con un coste de latencia despreciable frente al presupuesto de 25 ms por registro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento aportados por la model card son de tipo operativo, no de calidad: aproximadamente 1,3 ms por registro en 2 núcleos de CPU y un arranque inferior a 1 s, dentro de un presupuesto de 25 ms por registro.

## Requisitos de hardware

- VRAM: no aplica; el sistema no usa GPU ni pesos.
- CPU: perfil medido con 2 núcleos, con unos 1,3 ms por registro.
- Memoria: no disponible de forma explícita; al ser Python puro con la biblioteca estándar, el consumo depende del tamaño de `records.jsonl`.
- GPU recomendadas: ninguna; no hay aceleración por GPU descrita.
- Cabe en GPU de consumo: sí, pero es irrelevante porque la ejecución es en CPU.
- Opciones de despliegue: ejecución directa con Python 3.12 (`python predict.py --input <dir> --output <file>`); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de herramienta.
- Latencia y throughput: alrededor de 1,3 ms por registro en 2 núcleos de CPU y arranque por debajo de 1 s; el throughput exacto en registros por segundo no está publicado.

## Comparativa con modelos similares

| Herramienta | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hf-index-slots/fast-pii-tagger-iban-r61de170d | Reglas deterministas en Python 3.12 | 0 | No aplica | No disponible | Hugging Face (0 descargas, 0 likes) |
| Modelos NER neuronales tipo XLM-R para PII | Transformer encoder | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha |
| Bibliotecas de anonimizacion por regex (p. ej. Presidio) | Reglas y reconocedores | 0 (componentes basados en reglas) | No aplica | No disponible en esta ficha | No disponible en esta ficha |

No se dispone de datos verificados de terceros en la información proporcionada para establecer una comparación cuantitativa de precisión y exhaustividad frente a alternativas; los datos de los modelos comparables figuran como "no disponible".

## Limitaciones y advertencias

- Al ser un sistema de reglas, la cobertura depende de los patrones codificados: nombres de persona sin pistas contextuales claras o direcciones con formatos atípicos pueden no detectarse.
- No hay métricas publicadas de precisión, exhaustividad ni F1 por etiqueta, por lo que el riesgo de falsos positivos y falsos negativos no puede cuantificarse a partir de la información disponible.
- La licencia no está indicada en la model card ni en los metadatos de Hugging Face, de modo que no puede confirmarse si el uso comercial está permitido.
- No se especifica el conjunto de idiomas soportados de forma formal; la lista de idiomas aparece como "no disponible" y solo se citan palabras clave de direcciones en varios idiomas.
- El identificador del repositorio incluye un sufijo alfanumérico y el autor es `hf-index-slots`, con 0 descargas y 0 likes; conviene verificar procedencia y mantenimiento antes de integrarlo en producción.
- El formato de entrada está restringido a un directorio con `records.jsonl` y líneas `{"id": ..., "text": ...}`; los offsets de salida son índices de cadena de Python sobre el texto original, por lo que cualquier normalización previa del texto invalida las posiciones.
- No hay salvaguardas descritas frente a texto adversarial ni pruebas publicadas sobre degradación en documentos muy largos o mal codificados.

## Enlaces

- [Hugging Face: hf-index-slots/fast-pii-tagger-iban-r61de170d](https://huggingface.co/hf-index-slots/fast-pii-tagger-iban-r61de170d)
