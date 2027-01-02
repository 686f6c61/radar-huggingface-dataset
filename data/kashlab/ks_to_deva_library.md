# Kashlab/ks_to_deva_library

## Resumen

`Kashlab/ks_to_deva_library` es una librería de conversión (transliteración) de escritura kashmiri desde el alfabeto perso-arábigo al devanagari, publicada por el usuario Kashlab en Hugging Face. No se trata de un modelo de lenguaje con parámetros entrenados, sino de un recurso de tipo «other» basado en reglas que expone una librería de software (etiqueta `rule-based`, librería `ks-devanagari`) para realizar la conversión entre los dos sistemas de escritura empleados por el kashmiri (koshur).

El recurso es relevante porque el kashmiri se escribe tanto en perso-arábigo como en devanagari, y no existen muchas herramientas abiertas y con licencia permisiva que cubran esta conversión de forma directa. Su licencia Apache 2.0 y su etiquetado específico para la región y el idioma (`ks`, `region:us`) lo hacen apto para integrarse en pipelines de normalización lingüística o en aplicaciones de procesamiento de texto para kashmiri.

No se han publicado en la información disponible datos sobre arquitectura de red, número de parámetros, longitud de contexto ni datos de entrenamiento; la ficha los marca como no disponibles. Además, el acceso al repositorio está restringido (gated): requiere aceptar condiciones en Hugging Face antes de poder descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (recurso basado en reglas, no es un modelo de red neuronal) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Kashmiri (`ks`, koshur), entre escrituras devanagari y perso-arábiga |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (librería de software, no artefacto de pesos) |

## Arquitectura y entrenamiento

El recurso se identifica como una librería con enfoque basado en reglas para la transliteración entre el sistema de escritura devanagari y el perso-arábigo del kashmiri. La librería asociada en Hugging Face aparece como `ks-devanagari` y el pipeline se clasifica como `other`. No se proporcionan detalles sobre reglas de mapeo, tablas de conversión, cobertura de grafemas ni diccionarios de excepciones.

No hay información sobre datos de entrenamiento, procesos de ajuste (RLHF, DPO) ni innovaciones técnicas. Al no tratarse de un modelo con pesos neurales, la noción de entrenamiento no aplica según los datos disponibles.

## Capacidades

- Conversión (transliteración) entre la escritura devanagari y el perso-arábigo del kashmiri, con dirección documentada de kashmiri perso-arábigo a devanagari (`ks_to_deva`).
- Procesamiento de texto orientado al idioma kashmiri (`ks`).
- Integrable como librería de software en aplicaciones (librería `ks-devanagari`).
- No se dispone de información sobre generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes, modo de razonamiento, audio ni capacidades multilingües adicionales más allá del kashmiri.

## Casos de uso

- Normalización de corpus: convertir automáticamente textos kashmiri escritos en perso-arábigo a devanagari para unificar un corpus que mezcla ambas escrituras, lo que simplifica el entrenamiento de modelos posteriores de procesamiento de lenguaje natural.
- Indexación y búsqueda: transformar consultas y documentos kashmiri a una escritura común antes de indexarlos en un motor de búsqueda, de modo que resultados escritos en ambas escrituras sean recuperables.
- Digitalización de prensa y literatura: procesar textos escaneados con OCR en perso-arábigo y convertirlos a devanagari para publicarlos en plataformas que usan esa escritura.
- Educación y recursos didácticos: generar materiales escolares en devanagari a partir de fuentes en perso-arábigo (o viceversa), apoyando la enseñanza del kashmiri en ambos sistemas de escritura.
- Integración en herramientas de traducción o asistentes lingüísticos: como paso de preprocesado que unifica la escritura de entrada antes de pasar el texto a un traductor automático o a un modelo de lenguaje.
- Anotación y etiquetado de datos: facilitar que anotadores o revisores humanistas trabajen sobre un corpus en una única escritura, reduciendo errores de interpretación entre alfabetos.
- Aplicaciones de accesibilidad lingüística: mostrar al usuario kashmiri texto escrito en la escritura alternativa de su preferencia en interfaces, mensajes del sistema o formularios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Al tratarse de una librería basada en reglas y no de un modelo con pesos, no requiere VRAM para inferencia en el sentido habitual; el consumo de memoria vendrá del entorno de ejecución (CPU y RAM).
- No requiere GPU dedicada (A100, H100, RTX 4090 u otras); puede ejecutarse en CPU en ordenadores de consumo.
- No aplica el despliegue mediante servidores de inferencia de modelos (vLLM, TGI, Ollama, llama.cpp) al no existir artefacto de pesos.
- No se dispone de datos de latencia ni de throughput.
- Antes de descargar el recurso es necesario aceptar las condiciones del repositorio gated en Hugging Face y autenticarse con un token de acceso.

## Comparativa con modelos similares

No disponible: no se han proporcionado modelos comparables de transliteración kashmiri perso-arábigo–devanagari en la información disponible.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face y disponer de credenciales para descargar el recurso.
- Al ser un enfoque basado en reglas, la calidad de la transliteración puede verse afectada por casos ambiguos, palabras de préstamo o variaciones dialectales que no cubra el conjunto de reglas; no se proporcionan métricas de precisión que lo confirmen.
- El alcance lingüístico se limita al kashmiri (`ks`); no se documenta soporte para otras lenguas emparentadas ni para otros sistemas de escritura.
- La licencia Apache 2.0 permite uso comercial y modificación, pero, en caso de redistribución, debe mantenerse la atribución y el aviso de licencia correspondiente.
- No se dispone de información sobre mantenimiento, versionado ni soporte del autor; el recurso tiene un número bajo de descargas (4) y ninguna interacción (0 likes) en el momento de la consulta.
- No hay información sobre sesgos, riesgos de alucinación o limitaciones de contexto aplicables al sistema; en caso de integrarse en una aplicación mayor, conviene validar el resultado de la conversión con una muestra representativa de textos.

## Enlaces

- Hugging Face: https://huggingface.co/Kashlab/ks_to_deva_library
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
