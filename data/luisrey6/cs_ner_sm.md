# LuisRey6/cs_ner_sm

## Resumen

cs_ner_sm es un pipeline de spaCy para el reconocimiento de entidades nombradas (NER) en checo, desarrollado por Luis Reyes Aldaco (legalatlas.io). Detecta tres tipos de entidades estadísticas (PER, ORG, LOC) mediante un modelo CNN de transición, y complementa la predicción con un componente de reglas (`cs_pii_rules`) que identifica identificadores checos (rodné číslo, IČO, DIČ, cuentas bancarias, IBAN) y datos de contacto (teléfono, email, web). El paquete incluye un tokenizador específico para checo alineado con los treebanks de Universal Dependencies.

El modelo está pensado para entornos con recursos limitados: es pequeño, funciona en CPU y se distribuye como wheel instalable con pip. Su caso de uso principal es la anonimización y el procesamiento de documentos legales, administrativos y periodísticos en checo, donde la detección fiable de identificadores fiscales y datos personales es crítica.

La versión 0.3.1 mantiene las predicciones de 0.3.0 e incorpora mejoras en el tratamiento de texto en mayúsculas, resultados deportivos y nombres extranjeros con partículas. Se distribuye bajo licencia MIT, lo que permite uso comercial sin restricciones. El entrenamiento se realizó con anotación automática mediante Claude Haiku 5.5, sin corrección humana, sobre aproximadamente 60.600 frases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline spaCy: tok2vec + NER CNN transition-based (`TransitionBasedParser.v2`) + componente de reglas |
| Parametros totales | no disponible (modelo "sm" de spaCy, tamaño de repo 0,3 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa documentos por frases con el sentence splitter de spaCy) |
| Tipos de cuantizacion | no aplica (pesos nativos de spaCy; no se distribuyen variantes GGUF) |
| Idiomas soportados | checo (cs) |
| Licencia | MIT |
| Formato de pesos | wheel de Python (`cs_ner_sm-0.3.1-py3-none-any.whl`) con pesos spaCy |
| Version | 0.3.1 |
| Compatibilidad spaCy | >=3.8.18,<3.9.0 |
| Componentes del pipeline | `tok2vec`, `ner`, `cs_pii_rules` |
| Etiquetas estadisticas | PER, ORG, LOC |
| Etiquetas por reglas | BIRTH_NUMBER, COMPANY_ID, VAT_ID, BANK_ACCOUNT, PHONE, EMAIL, WEB |
| Vectores | ninguno (tok2vec preentrenado con `spacy pretrain` sobre Wikinews/Wikipedia checo) |

## Arquitectura y entrenamiento

El pipeline combina dos capas. La primera es estadística: un tokenizador específico para checo (`spacy_cs.ud_tokenizer.v1`) alineado con los treebanks de Universal Dependencies, un tok2vec preentrenado sobre texto de Wikinews y Wikipedia en checo mediante `spacy pretrain`, y un NER basado en CNN de transición (`TransitionBasedParser.v2`). La segunda capa es determinista: el componente `cs_pii_rules` aplica expresiones regulares con validación de checksum donde existe (rodné číslo, IČO, cuentas bancarias, IBAN). Los identificadores detectados por reglas prevalecen sobre los spans solapados del modelo estadístico.

Los datos de entrenamiento provienen de tres fuentes: Wikinews checo (CC BY 4.0), Wikipedia checa (CC BY-SA 4.0) y decisiones judiciales checas (obras oficiales no protegidas por copyright según la Ley 121/2000). En total, unas 60.600 frases con 95.741 entidades, anotadas automáticamente con Claude Haiku 5.5 siguiendo una guía de anotación fija, sin corrección humana. Se añadieron 600 líneas generadas de resultados deportivos y copias en mayúsculas del 6 % de las frases (3 % del texto completo y 3 % solo con las entidades en mayúsculas) para robustecer el modelo ante titulares y apellidos en versalitas. CNEC 2.0 se usó exclusivamente para evaluación, nunca para entrenamiento.

## Capacidades

- Reconocimiento de entidades nombradas en checo: personas (PER), organizaciones (ORG) y localizaciones (LOC).
- Detección por reglas de identificadores checos: rodné číslo (BIRTH_NUMBER), IČO (COMPANY_ID), DIČ (VAT_ID), cuentas bancarias e IBAN (BANK_ACCOUNT), con validación de checksum cuando el formato lo permite.
- Detección de datos de contacto: teléfonos (PHONE), correos electrónicos (EMAIL) y direcciones web (WEB).
- Tokenización específica para checo con separación correcta de abreviaturas e iniciales respecto al punto.
- Manejo de nombres con iniciales ("J. Novák", "T. G. Masaryk") y nombres extranjeros con partículas ("Konstantin von Neurath").
- Tratamiento de texto en mayúsculas (titulares, apellidos en versalitas) con robustez parcial.
- Separación de equipos en resultados deportivos ("Sokol Svádov - Černovice 2:1") como entidades ORG independientes.
- No soporta tool calling, agentes, visión, audio ni generación de texto: es exclusivamente un modelo de etiquetado de tokens.
- No soporta otros idiomas distintos del checo.

## Casos de uso

- Anonimización de documentos legales: el pipeline detecta nombres de personas, organizaciones e identificadores fiscales (IČO, DIČ) en contratos y resoluciones judiciales checas, permitiendo sustituir o enmascarar datos personales antes de compartir el documento. La combinación de NER estadístico y reglas con checksum reduce falsos positivos en identificadores.
- Cumplimiento del RGPD en procesamiento de expedientes: al ejecutarse en CPU y sin dependencias de API externa, puede integrarse en flujos internos de tratamiento de datos donde el texto no debe salir de la infraestructura de la organización.
- Extracción de metadatos en gestoría y contabilidad: identificación automática de IČO, DIČ, números de cuenta e IBAN en facturas y documentos fiscales checos, con validación de checksum para descartar números mal formados.
- Enriquecimiento de archivos periodísticos: etiquetado de personas, organizaciones y lugares en corpus de noticias checas (Wikinews, Wikipedia) para construir índices de entidades, grafos de relaciones o sistemas de búsqueda facetada.
- Preprocesamiento para pipelines de NLP en checo: como primer paso antes de resolución de correferencia, extracción de relaciones o clasificación documental, aprovechando la tokenización alineada con Universal Dependencies.
- Detección de datos de contacto en formularios y correos: extracción de teléfonos, emails y webs en comunicaciones de clientes para enrutamiento o limpieza de bases de datos, con reglas que evitan falsos positivos como números de expediente con guiones.
- Moderación y revisión de documentos en mayúsculas: titulares y textos en versalitas siguen procesándose, aunque con menor fiabilidad, lo que permite un primer filtrado automático antes de la revisión humana.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test de CNEC 2.0, mapeado a PER/ORG/LOC (entidad mapeada más externa). CNEC se usó solo para evaluación.

| Sistema | PER F1 | ORG F1 | LOC F1 | Micro F1 |
|---|---|---|---|---|
| cs_ner_sm 0.3.0 | 0,746 | 0,469 | 0,640 | 0,641 |
| cs_ner_sm 0.2.0 | 0,702 | 0,436 | 0,632 | 0,610 |
| cs_ner_sm 0.1.0 | 0,696 | 0,416 | 0,624 | 0,599 |
| cs-core-news-sm 0.2.1 (CC BY-NC-SA) | 0,642 | 0,255 | 0,562 | 0,515 |
| Claude Haiku 5.5 vía API (anotador de referencia, no local) | 0,895 | 0,664 | 0,771 | no disponible |

En el conjunto de desarrollo propio (692 frases, mismo esquema de anotación que el entrenamiento), el autor reporta F 0,833. La diferencia entre este dato y los resultados en CNEC se atribuye a que las guías de anotación de CNEC difieren de las del modelo (por ejemplo, medios de comunicación y productos), lo que penaliza la etiqueta ORG en todos los sistemas evaluados.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está diseñado para ejecutarse en CPU.
- GPU recomendadas: no necesarias. Cualquier GPU compatible con PyTorch/spaCy puede usarse, pero no aporta ventajas significativas para un modelo "sm".
- Cabe en cualquier equipo consumer: el wheel ocupa aproximadamente 0,3 GB en disco y la inferencia en CPU es viable en portátiles convencionales.
- Opciones de despliegue: instalación directa con pip del wheel (`pip install https://huggingface.co/LuisRey6/cs_ner_sm/resolve/main/cs_ner_sm-0.3.1-py3-none-any.whl`) y carga con `spacy.load("cs_ner_sm")`. No se distribuyen variantes para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles en la información proporcionada. El autor lo describe como "CPU-friendly", sin cifras concretas.
- Se puede excluir el componente de reglas con `spacy.load("cs_ner_sm", exclude=["cs_pii_rules"])` si solo se necesita el NER estadístico.

## Comparativa con modelos similares

| Modelo | Tipo | Etiquetas | Micro F1 (CNEC 2.0 test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cs_ner_sm 0.3.0 | spaCy CNN + reglas | PER, ORG, LOC + 7 etiquetas PII | 0,641 | MIT | Hugging Face (wheel) |
| cs-core-news-sm 0.2.1 | spaCy CNN (modelo oficial checo) | Entidades estándar de spaCy | 0,515 | CC BY-NC-SA | Hugging Face / spaCy models |
| Claude Haiku 5.5 (API) | LLM generativo vía API | PER, ORG, LOC (como anotador) | no disponible (PER 0,895, ORG 0,664, LOC 0,771) | Propietaria | API de Anthropic |

La ventaja principal de cs_ner_sm frente a cs-core-news-sm es la licencia MIT (frente a CC BY-NC-SA, que restringe el uso comercial) y la incorporación de detección de identificadores checos con validación de checksum. Frente a un LLM vía API como Claude Haiku 5.5, la precisión es inferior, pero el modelo es local, no envía datos a terceros y no tiene coste por token. No se dispone de información sobre otros modelos NER checos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- ORG es la etiqueta más débil (F1 0,469 en CNEC): los nombres largos de instituciones suelen quedar truncados, y medios de comunicación, productos y eventos no se etiquetan como ORG.
- Las anotaciones de entrenamiento son automáticas (Claude Haiku 5.5) y no fueron corregidas por humanos; el modelo aprende los errores sistemáticos del anotador.
- Las reglas de identificadores cubren únicamente formatos checos; no detectan identificadores de otros países.
- El texto escrito íntegramente en mayúsculas sigue siendo menos fiable: pueden perderse nombres.
- Un apellido que también es topónimo ("Brody", "Louny") o un apodo en mayúsculas puede no detectarse.
- El modelo solo procesa checo; no hay soporte multilingüe.
- No es un modelo generativo: no admite tool calling, agentes ni razonamiento multi-paso.
- La diferencia entre el F 0,833 del conjunto de desarrollo propio y el 0,641 de CNEC refleja divergencias en las guías de anotación; conviene validar el modelo sobre datos propios antes de usarlo en producción.
- El pipeline no contiene ni redistribuye el texto de entrenamiento; desde 0.3.1 el almacén de cadenas del vocabulario está vacío.

## Enlaces

- Hugging Face: https://huggingface.co/LuisRey6/cs_ner_sm
- Sitio del autor: https://www.legalatlas.io
- Pull request de tokenización checa en spaCy: https://github.com/explosion/spaCy/pull/14079
- Czech Wikinews: https://cs.wikinews.org
- Wikipedia en checo: https://cs.wikipedia.org
- Decisiones judiciales checas: https://rozhodnuti.justice.cz
