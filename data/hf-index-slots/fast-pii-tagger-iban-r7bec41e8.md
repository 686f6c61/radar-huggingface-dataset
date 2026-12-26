# hf-index-slots/fast-pii-tagger-iban-r7bec41e8

## Resumen

`hf-index-slots/fast-pii-tagger-iban-r7bec41e8` es un etiquetador de datos personales (PII) de tipo basado en reglas y escrito en Python puro, publicado por el usuario `hf-index-slots` el 26 de diciembre de 2026. Detecta menciones de PERSON, ADDRESS, EMAIL, PHONE, IBAN, NATIONAL_ID y DATE en ficheros JSONL y devuelve, para cada registro, la lista de *spans* con desplazamientos de caracteres (`[start, end, LABEL]`) sobre el campo `text`.

A pesar del nombre (`fast-pii-tagger-iban`), no se trata de un modelo neuronal: la model card indica explicitamente que no hay descargas de modelos, ni acceso a red ni claves de API, y que se ejecuta en 2 núcleos de CPU. Su relevancia actual es, por tanto, la de una alternativa determinista y de coste nulo para tareas de anonimización y cumplimiento (RGPD, redacción de documentos) donde no se requiere inferencia con pesos.

La información publicada es muy escasa: no consta autoría institucional, licencia, idiomas soportados, número de descargas ni likes. La ficha recoge lo disponible y marca el resto como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basado en reglas (Python puro); no es un modelo neuronal |
| Parametros totales | No aplica (sin pesos); no disponible |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (procesa registro a registro en JSONL) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponible (la model card lo anuncia como "multilingual") |
| Licencia | No disponible |
| Formato de pesos | No disponible (incluye `predict.py`, `labels.json` y datos de ejemplo) |
| Etiquetas detectadas | PERSON, ADDRESS, EMAIL, PHONE, IBAN, NATIONAL_ID, DATE |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento: es un conjunto de reglas deterministas implementadas en Python sin dependencias declaradas ni descarga de modelos. La detección de cada tipo de PII (identificadores como IBAN o NATIONAL_ID, correos, teléfonos, fechas, direcciones y personas) se resuelve mediante reglas y heurísticas, según la propia descripción del autor.

La innovación relevante no es algorítmica sino operativa: independencia total de red y de claves, ejecución con 2 núcleos de CPU y salida determinista con desplazamientos de caracteres, lo que facilita auditoría, pruebas reproducibles e integración en entornos aislados.

## Capacidades

- Extracción de *spans* de PII con etiquetas concretas: PERSON, ADDRESS, EMAIL, PHONE, IBAN, NATIONAL_ID y DATE.
- Salida estructurada por registro: `{"id": ..., "spans": [[start, end, LABEL], ...]}` con *offsets* de carácter (fin exclusivo).
- Procesado por lotes de ficheros JSONL mediante `python predict.py --input <dir> --output <out.jsonl>`.
- Funcionamiento sin conexión de red, sin descarga de modelos y sin claves de API.
- Ejecución con 2 núcleos de CPU.
- Multilingüe según la model card (lista de idiomas no disponible).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni modo *thinking*.

## Casos de uso

- Anonimización previa a log u observabilidad: sustituir IBAN, correos y teléfonos en trazas y ficheros JSONL antes de enviarlos a un agregador; el procesado es local, sin red y con 2 núcleos, lo que reduce el riesgo de fuga por dependencia externa.
- Cumplimiento RGPD en pipelines ETL: redactar campos personales en exportaciones de clientes con reglas auditables y salida con *offsets*, lo que permite generar informes de redacción verificables.
- Redacción de documentos internos: marcar nombres, direcciones y fechas en ficheros de texto antes de compartirlos con terceros o de alimentar modelos generativos en refinamiento posterior.
- Preetiquetado para revisión humana: generar borradores de detección con etiquetas y posiciones exactas e incorporarlos a una herramienta de anotación para que un revisor valide solo los casos dudosos.
- Validación de bancos de pruebas de privacidad: comparar la salida determinista del etiquetador con un conjunto de referencia para medir cambios entre versiones de las reglas.
- Entornos aislados (air-gapped) o de borde: entornos sin salida a Internet ni bibliotecas de inferencia, donde un clasificador de PII con pesos no es viable por restricciones de despliegue.
- Enmascarado sensible previo a entrenamiento: preparar corpus internos eliminando identificadores (IBAN, NATIONAL_ID) antes de almacenarlos en repositorios de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU: no requiere GPU; la model card indica ejecución en 2 núcleos de CPU.
- VRAM: 0 GB; consumo de memoria RAM no cuantificado en la información disponible.
- Despliegue: script Python `predict.py` con entrada/salida JSONL; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican al no haber pesos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fast-pii-tagger-iban-r7bec41e8 | Reglas en Python puro | No aplica | No disponible | No disponible | Hugging Face (0 descargas) |
| Modelos NER tipo spaCy/Stanza para PII | Red neuronal (transformer/CNN) | Millones (según variante) | No compare aquí | MIT/Apache (según modelo) | PyPI/HF |
| Microsoft Presidio (analizadores regex + NER) | Híbrido reglas/NER | No aplica / modelos opcionales | No aplica | MIT (según componente) | GitHub |

Los datos concretos de estos modelos alternativos no están en la información proporcionada; la comparación se limita al enfoque arquitectónico.

## Limitaciones y advertencias

- No hay modelo de lenguaje ni pesos: la cobertura depende enteramente de las reglas del autor; la precisión y el recuerdo no están documentados.
- Riesgo de falsos negativos en variantes lingüísticas, formatos de IBAN internacionales o fechas informales no cubiertas por las reglas.
- La dirección (ADDRESS) y la persona (PERSON) suelen ser difíciles de acertar solo con reglas; es probable que requieran revisión humana, aunque no hay métricas publicadas.
- Licencia explícitamente no disponible: en producción comercial conviene verificar los términos antes de su incorporación.
- Idiomas: la model card lo declara multilingüe, pero no enumera idiomas; el comportamiento fuera de los formatos previstos no está garantizado.
- Disponibilidad mínima: 0 descargas y 0 likes; el repositorio presenta un sufijo aleatorio (`r7bec41e8`) que sugiere una instantánea de índice, sin mantenimiento formal conocido.
- El *output* usa *offsets* de carácter (fin exclusivo): hay que convertir posiciones si el consumidor trabaja en bytes o con normalización Unicode.

## Enlaces

- Hugging Face: https://huggingface.co/hf-index-slots/fast-pii-tagger-iban-r7bec41e8
- No se han encontrado más enlaces (papers, blogs, repositorios o demos) en la información disponible.
