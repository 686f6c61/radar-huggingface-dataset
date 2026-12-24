# hf-index-slots/contract-field-extract-r8e77d344

## Resumen

El repositorio `hf-index-slots/contract-field-extract-r8e77d344`, publicado por la cuenta `hf-index-slots` el 24 de diciembre de 2026, se presenta en su model card como un extractor determinista de 12 campos de registro contractuales definidos en un fichero `schema.json`. Pese a alojarse en Hugging Face y a su nombre de modelo, el autor indica explicitamente que no contiene pesos de modelo, no realiza llamadas de red y no depende de paquetes de terceros: es un conjunto de scripts Python basados en reglas.

El problema que aborda es la extraccion estructurada de terminos clave de contratos con enmiendas y cadenas de correo: separa el acuerdo base de los bloques posteriores (`AMENDMENT No. k ...` e hilos de correo), lee las clausulas relevantes y aplica los cambios en orden, de modo que la ultima modificacion aceptada de un campo prevalece. La derivacion de `notice_days` tiene en cuenta si la clausula de preaviso sigue vigente segun el regimen de renovacion.

La relevancia practica es acotada y muy concreta: sirve como linea base reproducible, auditable y sin coste de inferencia para tareas de extraccion de campos contractuales, y como referencia contra la que comparar sistemas basados en modelos. La informacion disponible no indica arquitectura de red neuronal, numero de parametros, contexto ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: extractor determinista basado en reglas (scripts Python); no hay pesos de modelo |
| Parametros totales | No disponible (la model card indica "no model weights") |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (procesa ficheros `docs.jsonl` completos por reglas, sin ventana de contexto de transformer) |
| Tipos de cuantizacion | No disponible (no hay pesos que cuantizar) |
| Idiomas soportados | No disponible; la model card solo describe el reconocimiento de numeros en palabras en ingles y formatos monetarios como `EUR 1,000.00`, `€1,000.00`, `1,000.00 EUR` |
| Licencia | No disponible |
| Formato de pesos | No aplica (sin pesos); la entrada es `docs.jsonl` con `{"id": ..., "text": ...}` y la salida es JSONL con `{"id": ..., "fields": {...}}` |

## Arquitectura y entrenamiento

No hay arquitectura neuronal ni entrenamiento. El pipeline descrito en `extractor.py` consta de cuatro etapas: (1) division del documento en acuerdo base y bloques posteriores (enmiendas `AMENDMENT No. k ...` e hilos de correo) en orden de aparicion; (2) lectura de las clausulas del acuerdo base (partes, fecha de entrada en vigor, termino inicial, renovacion, terminacion, tarifa con importe, moneda y periodo, dias de pago y ley aplicable), descartando como contexto las frases que citan un acuerdo anterior; (3) aplicacion ordenada de cambios, donde una enmienda cuenta una vez firmada y un correo solo cuando la respuesta lo acepta, ganando el ultimo cambio aceptado por campo; y (4) derivacion de `notice_days` segun la clausula de preaviso vigente.

El parseo numerico cubre digitos, pares `words (digits)` y numeros en palabras en ingles; los importes se extraen de formatos como `EUR 1,000.00`, `€1,000.00`, `1,000.00 EUR` o `one thousand euros (EUR 1,000.00)`, ademas de cantidades escritas en palabras. El repositorio incluye scripts de evaluacion sobre 300 ficheros de ejemplo (`eval_train.py`) y comprobaciones de parafraseo (`stress.py`, `stress2.py`, `stress3.py`, `stress4.py`), pero la informacion disponible no publica los resultados de esas pruebas.

## Capacidades

- Extraccion determinista de los 12 campos de registro definidos en `schema.json`, con tipado segun el esquema y `null` donde este lo permite.
- Segmentacion de contratos en acuerdo base, enmiendas numeradas e hilos de correo, respetando el orden documental.
- Aplicacion de cambios con reglas de aceptacion: enmienda efectiva al firmarse, correo efectivo solo si la respuesta lo acepta; las declinaciones y respuestas del tipo "we will come back to you" no modifican campos.
- Descarte de frases que citan acuerdos previos como contexto y no como terminos vigentes.
- Derivacion de `notice_days` condicionada al regimen de renovacion vigente, preservando preavisos modificados explicitamente.
- Lectura de numeros en digitos, en pares `words (digits)` y en palabras en ingles, y de importes en varios formatos monetarios.
- No soporta tool calling, function calling, razonamiento multi-paso generativo, vision, audio ni modo de pensamiento: no es un modelo generativo.

## Casos de uso

- Inventario de contratos de proveedores: ejecutar `python predict.py --input <dir> --output <file.jsonl>` sobre un directorio de contratos exportados a `docs.jsonl` para obtener los 12 campos por documento en el mismo orden de entrada, sin coste de inferencia.
- Conciliacion de enmiendas y correos: reconstruir el estado final de tarifa, termino y ley aplicable cuando un contrato ha sido modificado por enmiendas firmadas y aprobaciones por correo, gracias a la regla de "gana el ultimo cambio aceptado".
- Revision previa de preavisos: obtener `notice_days` ya condicionado a si el contrato se renueva automaticamente o si aplica el preaviso de terminacion por conveniencia, para revisiones de renovacion de suscripciones y licencias.
- Linea base de evaluacion para equipos de IA: usar los scripts `eval_train.py` y los cuatro `stress*.py` como referencia determinista frente a la que medir un extractor basado en LLM, con 300 ficheros de ejemplo y comprobaciones de parafraseo.
- Entornos sin red ni dependencias: al no requerir paquetes de terceros ni llamadas de red, el extractor puede ejecutarse en entornos aislados o con requisitos de cumplimiento estrictos donde no se permite enviar datos contractuales a servicios externos.
- Normalizacion de importes y periodos de pago: convertir a importe, moneda y periodo estandarizados expresiones tan dispares como `€1,000.00`, `1,000.00 EUR` o `one thousand euros (EUR 1,000.00)` antes de alimentar un sistema de facturacion.
- Pruebas de regresion en un pipeline de ingesta documental: integrar el JSONL de salida en un control de versiones o en un proceso de CI para detectar cambios inesperados en el comportamiento del extractor tras modificar las reglas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio menciona `eval_train.py` sobre 300 ficheros de ejemplo y cuatro scripts de comprobacion de parafraseo (`stress.py`, `stress2.py`, `stress3.py`, `stress4.py`), pero la model card no reporta puntuaciones ni metricas.

## Requisitos de hardware

- VRAM: no aplica; no hay pesos de modelo, por lo que el requisito de memoria GPU es cero.
- GPU recomendadas: no aplica; el procesamiento es de CPU en scripts Python.
- GPU de consumo: no aplica; puede ejecutarse en cualquier maquina con Python, incluidos equipos de escritorio o contenedores pequenos.
- Opciones de despliegue: ejecucion directa con `python predict.py --input <dir> --output <file.jsonl>`. No se describe soporte para vLLM, llama.cpp, Ollama, TGI ni formatos GGUF o safetensors.
- Latencia y throughput: no disponibles. La model card no publica tiempos de ejecucion; el coste depende del numero y tamano de los documentos de `docs.jsonl` y de las expresiones regulares aplicadas.
- Dependencias: ninguna de terceros segun el autor; entrada en `docs.jsonl` con una linea `{"id": ..., "text": ...}` por documento.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables publicados en la busqueda. Como referencia conceptual de categoria, este artefacto se situa frente a extractores de campos basados en LLM, pero no hay datos de parametros, contexto, rendimiento ni licencia del presente repositorio que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- No es un modelo de aprendizaje automatico: la model card afirma "no model weights", de modo que no debe seleccionarse como LLM, no admite prompts ni cuantizacion y no puede afinarse.
- Depende de reglas y de expresiones linguisticas concretas: la cobertura del reconocimiento numerico y monetario descrita se limita al ingles y a formatos como `EUR 1,000.00`, `€1,000.00`, `1,000.00 EUR` y `one thousand euros (EUR 1,000.00)`; los contratos en otros idiomas o con redacciones atipicas quedan fuera de lo documentado.
- Riesgo de extraccion erronea por casos no previstos en las reglas: no existe probabilidad calibrada ni mecanismo de abstencion generativa, por lo que los errores pueden pasar inadvertidos si el campo no es `null`.
- La regla de aceptacion de correos es heuristica: solo cuentan los correos cuya respuesta acepta el cambio, y las declinaciones o "we will come back to you" no modifican nada; cualquier matiz de negociacion intermedia o aceptacion implicita no se menciona en la documentacion.
- Unicidad de campos: el modelo aplica "gana el ultimo cambio aceptado", lo que puede ocultar el historial intermedio de modificaciones si el consumidor necesita la trazabilidad completa.
- Licencia no disponible: no se declara licencia, por lo que no puede asumirse permiso para uso comercial o redistribucion en produccion sin consultar al autor.
- Idiomas no declarados en los metadatos del repositorio y pipeline no especificado; tampoco hay datos de descargas ni de uso que permitan inferir validacion por terceros.
- La cuenta y el identificador tienen apariencia de indice o slot (`hf-index-slots`, sufijo `r8e77d344`), con 0 descargas y 0 likes; conviene verificar la procedencia y la integridad del codigo antes de incorporarlo a un proceso de negocio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hf-index-slots/contract-field-extract-r8e77d344
- No se han encontrado otros enlaces (paper, blog, repositorio de codigo o demo) en la informacion disponible.
