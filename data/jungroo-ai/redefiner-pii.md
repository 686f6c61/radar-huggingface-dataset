# jungroo-ai/redefiner-pii

## Resumen

ReDefiNER PII es una configuración predefinida de detección y enmascarado de datos personales (PII) construida sobre el modelo base jungroo-ai/redefiner-0.8b, un modelo de 0,8 mil millones de parámetros desarrollado por Jungroo AI Labs. A diferencia de un detector de PII convencional, este paquete no incluye pesos propios: la página de Hugging Face contiene un libro de reglas en inglés sencillo y su configuración, mientras que los pesos se cargan desde el modelo base. El modelo marca los fragmentos de texto que el libro de reglas define, de modo que cambiar qué se enmascara (o qué se deja de enmascarar) consiste en editar el libro de reglas, sin reentrenamiento.

El problema que resuelve es la redacción de datos personales en texto en inglés con control explícito y auditable por parte del usuario: el libro de reglas por defecto cubre 20 tipos de datos personales, pero una política propia puede enmascarar menos tipos, conservar algunos (por ejemplo, nombres de personal sanitario pero no de pacientes) o añadir tipos nuevos. El modelo está pensado para ejecutarse en CPU convencional, sin GPU, sin clave de API y sin coste por uso, y funciona sin conexión una vez descargado, de forma que el texto no sale de la máquina.

La relevancia actual reside en su enfoque de "seguimiento de reglas" sobre un modelo pequeño: según la model card, con el libro de reglas por defecto obtiene una F2 media de 87,2 en las cuatro tareas en inglés del PII Masking Benchmark, lo que lo situaría en octava posición entre 37 modelos, y supera a Privacy Filter de OpenAI (71,4) en cada tarea. La licencia es Apache 2.0, lo que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base jungroo-ai/redefiner-0.8b; la página contiene libro de reglas y configuración, no pesos) |
| Parametros totales | 0,8 mil millones (modelo base) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible; un fragmento enmascarado es como máximo de 64 tokens y los textos largos se leen por partes |
| Tipos de cuantizacion | Un archivo int8 de 0,77 GB (modelo base); no se detallan otras cuantizaciones |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos cargados desde jungroo-ai/redefiner-0.8b; formato de archivo no especificado (un archivo int8 de 0,77 GB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base jungroo-ai/redefiner-0.8b más allá de su tamaño (0,8B parámetros) y de que la tarea es token-classification orientada a la detección de spans de PII. El modelo se presenta como un "rule-following" tagger: marca los fragmentos que define un libro de reglas en inglés sencillo, y la configuración publicada en esta página (jungroo-ai/redefiner-pii) aporta el libro de reglas por defecto y sus ajustes, no un segundo conjunto de pesos.

No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card indica explícitamente que el modelo no se ha entrenado con ningún conjunto de datos de datos personales. La innovación destacable es el control mediante libro de reglas editable sin reentrenamiento, junto con la salida de un archivo de auditoría que registra cada span enmascarado con su tipo, confianza y desplazamientos de caracteres en el original.

## Capacidades

- Detección y enmascarado de datos personales en texto en inglés: 20 tipos de PII en el libro de reglas por defecto (persona, organización, correo electrónico, teléfono, fecha y hora, número de identificación, dirección, entre otros).
- Enmascarado controlado por política propia en inglés sencillo: permite enmascarar menos tipos, conservar algunos o añadir tipos nuevos sin reentrenar.
- Salida de texto enmascarado más un archivo de auditoría (`redefiner redact`) con cada span, su tipo, confianza y offsets de caracteres.
- Extracción de spans exactos con tipo y confianza mediante `Tagger.extract` en Python.
- Ejecución en CPU sin GPU, sin clave de API y sin coste por uso; funciona sin conexión tras la descarga.
- Interfaces: línea de comandos (`redefiner redact`), Python, servidor HTTP local (`redefiner serve`) y plugins para Presidio, spaCy, LangChain y LlamaIndex.
- Tarea de token-classification (pipeline_tag), orientada a clasificación de spans más que a generación de texto libre.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Redacción de notas clínicas: una clínica escribe una política que enmascara nombres de pacientes, fechas de nacimiento y números de tarjeta pero conserva nombres de personal y fechas de visita; el modelo aplica esa política sobre las notas antes de archivarlas o compartirlas, con auditoría de cada span.
- Cumplimiento y protección de datos en texto libre: enmascarar correos, teléfonos, direcciones e identificadores en documentos internos antes de enviarlos a terceros o de almacenarlos, usando el libro de reglas por defecto de 20 tipos.
- Preprocesado de datos para entrenamiento o analítica: eliminar PII de corpus en inglés antes de usarlos en pipelines de datos, con salida de offsets que permite revisar y validar manualmente los spans detectados.
- Integración en aplicaciones Python existentes: usar los plugins para Presidio, spaCy, LangChain y LlamaIndex con el fin de añadir una capa de redacción local en flujos de procesamiento de documentos o de recuperación aumentada.
- Servicio local de redacción por HTTP: desplegar `redefiner serve` en un servidor propio para que otras aplicaciones envíen texto y reciban la versión enmascarada y su auditoría, sin que el texto salga de la infraestructura.
- Despliegue en entornos con recursos limitados o sin conectividad: al ejecutarse en CPU con unos 3 GB de memoria en pico y funcionar sin conexión tras la descarga, es adecuado para portátiles, estaciones de trabajo sin GPU o entornos aislados.

## Benchmarks y rendimiento

Según la model card, con el libro de reglas por defecto el modelo obtiene una F2 media de 87,2 en las cuatro tareas en inglés del PII Masking Benchmark, lo que lo situaría en octava posición entre 37 modelos, y supera a Privacy Filter de OpenAI (71,4) en cada tarea. La información proporcionada no incluye el desglose por tarea ni los resultados de RedactionBench y PolicyMask, que la model card menciona pero no detalla en el texto disponible.

| Benchmark | Métrica | Resultado | Referencia |
|---|---|---|---|
| PII Masking Benchmark (4 tareas en inglés) | F2 media | 87,2 | 8.º de 37 modelos (según la model card) |
| Comparación con Privacy Filter (OpenAI) | F2 | Superior en cada tarea | Privacy Filter: 71,4 |
| RedactionBench | No disponible | No disponible | No disponible |
| PolicyMask | No disponible | No disponible | No disponible |

## Requisitos de hardware

- Memoria: unos 3 GB en pico, según la model card.
- CPU: funciona en CPU convencional; en un Apple M2 tarda 11 segundos en el primer texto (el libro de reglas se lee una vez y luego se cachea) y menos de un segundo en textos cortos posteriores.
- GPU: opcional; la model card indica que funciona también en GPU NVIDIA, sin especificar modelos concretos.
- GPU de consumo: no se detallan modelos concretos; al ejecutarse en CPU, no requiere GPU dedicada.
- Despliegue: línea de comandos (`redefiner redact`), Python (`Tagger.extract`), servidor HTTP local (`redefiner serve`) y plugins para Presidio, spaCy, LangChain y LlamaIndex.
- Latencia y throughput: no se proporcionan cifras de throughput; la única referencia de latencia es la del Apple M2 citada arriba.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReDefiNER PII (jungroo-ai) | 0,8B (modelo base) | No disponible; spans de hasta 64 tokens | Detección de PII guiada por libro de reglas editable, en CPU | Apache 2.0 | Hugging Face, paquete `redefiner>=1.0.9` |
| Privacy Filter (OpenAI) | No disponible | No disponible | Detección de PII | No disponible en la información | Referenciado en la model card; F2 de 71,4 en PIIMB |
| Resto de modelos del PII Masking Benchmark | No disponible | No disponible | Detección de PII | No disponible | 37 modelos evaluados; ReDefiNER PII quedaría 8.º |

La información proporcionada no incluye datos suficientes para comparar parámetros, contexto ni licencia de los modelos alternativos del benchmark.

## Limitaciones y advertencias

- Solo admite inglés; no se documenta soporte multilingüe.
- Un span enmascarado es como máximo de 64 tokens; los textos largos se procesan por partes, lo que puede afectar a entidades que crucen esos límites.
- Los registros (logs), el código y los registros de API obtienen puntuaciones muy inferiores al texto en prosa, según la propia model card.
- El modelo no se ha entrenado con ningún conjunto de datos de datos personales, lo que conviene tener en cuenta al evaluar su cobertura en dominios especializados.
- No se detallan sesgos conocidos ni tasas de alucinación en la información disponible; al ser un modelo de clasificación de spans, el riesgo principal es la omisión o el marcado incorrecto de entidades.
- La licencia Apache 2.0 permite uso comercial, modificación y distribución; no se indican restricciones adicionales.
- La página no contiene pesos: requiere cargar el modelo base jungroo-ai/redefiner-0.8b y la versión del paquete `redefiner` 1.0.9 o superior.
- El rendimiento citado (F2 de 87,2) corresponde al libro de reglas por defecto; una política propia puede alterar los resultados y debe probarse antes de usarla en producción.

## Enlaces

- Página del modelo: https://huggingface.co/jungroo-ai/redefiner-pii
- Modelo base: https://huggingface.co/jungroo-ai/redefiner-0.8b
- Guía de redacción de PII: https://jungroo.com/redefiner/pii-redaction
- Código: https://github.com/jungroo-ai/redefiner
- Sitio del desarrollador: https://jungroo.com/redefiner/
- Contacto: hello@jungroo.com
