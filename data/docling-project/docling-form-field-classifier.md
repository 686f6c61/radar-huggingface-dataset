# docling-project/docling-form-field-classifier

## Resumen

El Docling form field classifier es un modelo auxiliar del ecosistema Docling, la herramienta de inteligencia documental de código abierto impulsada originalmente por IBM Research. Su función es concreta: asignar a cada campo de formulario de un PDF (un widget AcroForm) la etiqueta impresa que le corresponde, es decir, resolver el emparejamiento clave-valor entre el recuadro del campo y el texto que lo rotula en la página. Docling lo utiliza en la etapa `form_field` cuando se activa `form_field_keying="classifier"`.

No es un modelo neuronal ni un transformer: es un conjunto de 400 árboles de boosting de gradiente (hasta 63 hojas cada uno) que opera sobre 97 características geométricas y textuales. Se ejecuta en CPU con numpy en decenas de milisegundos por página, lo que lo hace adecuado para pipelines de extracción documental a gran escala donde el coste por página importa.

Su relevancia radica en que mejora de forma sustancial la heurística geométrica previa de Docling: la precisión de clave pasa del 58,8 % al 85,7 % en campos fuera de tablas sobre el conjunto de validación. La licencia Apache 2.0 y el formato de pesos en `model.npz` (carga con `allow_pickle=False`, sin ejecución de código) facilitan su integración en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Boosting de gradiente sobre árboles de decisión (400 árboles, hasta 63 hojas cada uno) |
| Parametros totales | no disponible (modelo de árboles, no red neuronal; no se publica recuento de parámetros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (trabaja por campo y página, no sobre secuencias de texto) |
| Tipos de cuantizacion | no disponible (no se aplica cuantización a modelos de árboles; los pesos son arrays numéricos) |
| Idiomas soportados | Mayoritariamente inglés (entrenado sobre páginas AcroForm, principalmente en inglés); no se declara lista oficial de idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.npz` (arrays numéricos numpy más una lista JSON de nombres de características) |

## Arquitectura y entrenamiento

El modelo no es una red neuronal sino un ensemble de boosting de gradiente con 400 árboles de decisión de hasta 63 hojas. Para cada campo de formulario fuera de tablas detectadas, Docling genera candidatos a clave: los de la keying geométrica y candidatos textuales extraídos de las palabras de la página (un fragmento de línea de texto, hasta tres líneas apiladas, un pie de figura en la fila del campo, o una cabecera situada encima en su columna). El modelo puntúa cada candidato con una probabilidad derivada de 97 características que combinan geometría, texto y la comparación del candidato con los demás candidatos del mismo campo. Cada campo se queda con el candidato más probable. El modelo no lee los nombres ni tooltips del AcroForm (`/T`, `/TU`).

El entrenamiento se realizó con 11.984 páginas AcroForm del split de entrenamiento de CommonForms, convertidas con Docling. La clave de referencia de cada campo se obtuvo por consenso: la clave en la que coinciden al menos dos de tres fuentes (keying geométrica de Docling, tooltip del AcroForm y un modelo visión-lenguaje), o la del modelo visión-lenguaje cuando no hay acuerdo. Los formularios de evaluación quedaron fuera del conjunto de entrenamiento.

## Capacidades

- Asignación de etiqueta (clave) a campos de formulario AcroForm en PDF, emparejando el recuadro del campo con el texto impreso que lo rotula.
- Puntuación probabilística de candidatos a clave mediante 97 características geométricas y textuales.
- Generación de candidatos textuales a partir de palabras de la página: fragmentos de línea, líneas apiladas, pies de figura y cabeceras de columna.
- Ejecución en CPU con numpy, sin GPU, en decenas de milisegundos por página.
- Integración nativa en el pipeline de Docling mediante la etapa `form_field` con `form_field_keying="classifier"`.
- Carga segura de pesos: `numpy.load(..., allow_pickle=False)` y validación de arrays y nombres de características al arrancar el pipeline.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto: su alcance es exclusivamente la keying de campos de formulario.

## Casos de uso

- Extracción de datos de formularios administrativos: en un pipeline Docling, activar `form_field_keying="classifier"` para obtener pares clave-valor correctos en declaraciones, solicitudes y formularios fiscales, reduciendo la revisión manual frente a la keying geométrica.
- Digitalización masiva de formularios en papel escaneados con capa de texto: el modelo procesa cada página en CPU en decenas de milisegundos, lo que permite lotes de miles de páginas sin coste de GPU.
- Automatización de onboarding documental: extraer campos como nombre, dirección o identificador fiscal de formularios de alta de clientes y volcarlos a un sistema de gestión, usando la etiqueta impresa como nombre de campo.
- Enriquecimiento de pipelines RAG sobre documentos estructurados: convertir formularios PDF en pares clave-valor legibles por el modelo de lenguaje, preservando la relación entre etiqueta y valor.
- Procesamiento de formularios regulatorios y de seguros: donde la correspondencia entre campo y etiqueta debe ser trazable, el modelo permite registrar la clave asignada y su probabilidad para auditoría.
- Preprocesado para OCR y extracción de tablas: al resolver la keying de campos fuera de tablas, libera a las etapas posteriores de tener que inferir etiquetas y concentra el esfuerzo en los valores.
- Migración de archivos PDF con AcroForm a bases de datos relacionales: el modelo identifica la etiqueta de cada widget y facilita el mapeo a columnas de destino.

## Benchmarks y rendimiento

La model card publica resultados de precisión de clave. Se considera correcta una clave cuando la intersección con el recuadro de referencia supone al menos el 50 % del recuadro de referencia y al menos el 40 % del recuadro predicho. La evaluación usa los recuadros de los widgets AcroForm como campos.

| Conjunto de evaluación | Keying geométrica | Este modelo |
|---|---|---|
| 100 páginas de validación, anotación independiente, campos fuera de tablas (1.912) | 58,8 % | 85,7 % |
| Mismas páginas, todos los campos (2.417) | 54,0 % | 75,2 % |
| 14 páginas etiquetadas a mano, campos fuera de tablas (534) | 75,8 % | 85,8 % |

Las 100 páginas de validación son formularios de CommonForms ausentes del entrenamiento, con claves de referencia anotadas sin ver la salida de ninguno de los dos sistemas. Los candidatos se diseñaron observando las 14 páginas etiquetadas a mano, por lo que ese resultado es algo optimista.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo se ejecuta en CPU con numpy.
- GPU recomendadas: ninguna; no aplica.
- Cabe en cualquier equipo consumer: el coste es de CPU y memoria RAM, con un fichero `model.npz` de tamaño reducido (el repositorio ocupa 0,0 GB).
- Despliegue: a través de la librería Docling (etapa `form_field` con `form_field_keying="classifier"`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: decenas de milisegundos por página según la model card; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Tipo | Función | Precisión de clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Docling form field classifier | Boosting de gradiente (400 árboles) | Keying de campos AcroForm | 85,7 % (fuera de tablas, validación) | Apache 2.0 | Hugging Face, integrado en Docling |
| Keying geométrica de Docling | Heurística geométrica | Keying de campos AcroForm | 58,8 % (mismo conjunto) | Apache 2.0 (parte de Docling) | Integrada en Docling |
| Modelo visión-lenguaje usado como fuente de referencia | no disponible | Etiquetado de campos de formulario | no disponible como sistema de keying evaluado | no disponible | no disponible |

No se dispone de datos publicados de otros clasificadores de campos de formulario comparables en la información proporcionada.

## Limitaciones y advertencias

- Los campos situados dentro de tablas detectadas conservan la keying de tabla del modo geométrico; el clasificador no interviene en ellos.
- Las páginas sin capa de texto, o que superan los límites de tamaño de la etapa, recurren a la keying geométrica.
- El modelo se entrenó con páginas AcroForm, mayoritariamente en inglés; su comportamiento en otros idiomas no está documentado.
- No lee los nombres ni tooltips del AcroForm (`/T`, `/TU`), de modo que no aprovecha metadatos que podrían resolver casos ambiguos.
- La etiqueta de referencia del entrenamiento proviene de un consenso entre heurística, tooltip y un modelo visión-lenguaje, lo que puede propagar errores de esas fuentes al clasificador.
- El resultado del 85,8 % en las 14 páginas etiquetadas a mano es algo optimista porque los candidatos se diseñaron observando esas páginas.
- La licencia Apache 2.0 permite uso comercial; no se declaran restricciones adicionales en la model card.
- No se han documentado sesgos específicos ni tasas de alucinación, aunque al ser un clasificador de etiquetas el riesgo se manifiesta como asignación incorrecta de clave, no como texto inventado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/docling-project/docling-form-field-classifier
- Docling (sitio oficial): https://docling.ai/
- Docling (repositorio GitHub): https://github.com/docling-project/docling
- Docling (guía y documentación): https://docling.org/
- Docling en PyPI: https://pypi.org/project/docling/
- Tutorial de Docling en DataCamp: https://www.datacamp.com/fr/tutorial/docling
