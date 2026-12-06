# AarthiPalaniraja/apollo-clinical-ner-int8

## Resumen

Apollo Clinical NER INT8 es un modelo de reconocimiento de entidades nombradas (NER) clínico publicado por AarthiPalaniraja bajo el paraguas de la plataforma "Apollo Clinical Intelligence Platform" v2.1.0. Se distribuye como grafo ONNX cuantizado dinámicamente a INT8 y está diseñado para extraer menciones clínicas de notas de evolución, informes de alta hospitalaria y literatura biomédica, mapeándolas a terminologías estándar como SNOMED-CT, RxNorm, LOINC e ICD-10-CM.

El modelo resuelve un problema muy concreto en el procesado de historiales clínicos electrónicos (EHR): la extracción fiable de condiciones, medicamentos, pruebas de laboratorio, dosis, vías de administración y frecuencias, junto con su estado de aserción contextual (presente, ausente/negado, posible, condicional, familiar o histórico). Para ello combina un etiquetador de secuencias BiLSTM-CRF de dos capas con un motor de reglas ConText sensible a secciones, que determina el alcance de negaciones, incertidumbres y referencias temporales.

Su relevancia práctica radica en el perfil de despliegue: ejecución CPU-first con un techo de memoria RAM inferior a 500 MiB, latencia sub-milisegundo por token y procesamiento sin persistencia en disco (zero PHI persistence), lo que facilita su uso en entornos con requisitos estrictos de privacidad y cumplimiento. El tamaño del repositorio es de 0,0 GB, coherente con un artefacto ONNX cuantizado de pequeño tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiLSTM-CRF de 2 capas con cuantizacion dinamica INT8 sobre grafo ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (cuantizacion dinamica del grafo ONNX) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (INT8) |

## Arquitectura y entrenamiento

El modelo es un etiquetador de secuencias token-classification basado en una arquitectura BiLSTM-CRF de dos capas, exportada a ONNX y cuantizada dinámicamente a INT8. Incorpora una decodificación Viterbi restringida que enmascara matemáticamente (con valor -10000.0) los subtokens de continuación WordPiece (prefijo `##`) para que no puedan iniciar etiquetas `B-`, lo que elimina truncamientos de entidades a mitad de palabra. Además, garantiza un invariante de offsets exactos de carácter: para cada span extraído se cumple `raw_text[start_char:end_char] == entity.text`, sin deriva de caracteres incluso con Unicode, saltos de línea CRLF o límites de subtoken.

Los datos de entrenamiento declarados en la model card incluyen los conjuntos BC5CDR y NCBI Disease. No se especifica el número de tokens de entrenamiento, la composición completa del dataset ni si hubo fases de RLHF o DPO (no aplicable en un modelo discriminativo de etiquetado). La innovación técnica destacable es el motor ConText sensible a secciones (`apollo.context_engine`), que clasifica cada entidad en tres ejes independientes (certeza, temporalidad y experimentador) aplicando reglas de negación previa y posterior, pseudo-negación (por ejemplo, "no change in"), condicionales, históricos y alcance de familiar; los alcances terminan en límites de frase, palabras de contraste y verbos de aserción, nunca en una ventana fija de caracteres. El anclaje a ontologías es "fail-closed": solo se asigna un código estándar cuando la confianza y la similitud superan el umbral estricto de 0,85.

## Capacidades

- Extracción de entidades clínicas en seis categorías: CONDITION (SNOMED-CT/ICD-10-CM), MEDICATION (RxNorm, RxCUI), LAB_TEST (LOINC), DOSAGE, ROUTE y FREQUENCY (estas tres últimas con SNOMED-CT).
- Detección de aserciones contextuales con seis estados: PRESENT, ABSENT (negado), POSSIBLE (hipotético/sospechado), CONDITIONAL, FAMILY (historia familiar) e HISTORICAL.
- Clasificación multi-eje ConText: certeza (AFFIRMED, NEGATED, POSSIBLE, CONDITIONAL), temporalidad (CURRENT, HISTORICAL) y experimentador (paciente frente a familiar).
- Detección de negación y pseudo-negación sensible a secciones del documento.
- Extracción de relaciones de posología (dosis, vía y frecuencia asociadas a un medicamento).
- Anclaje a ontologías clínicas estándar con umbral de confianza estricto (>= 0,85).
- Invariante de offsets exactos de carácter para integración fiable en pipelines downstream.
- Salida compatible con FHIR R4 (según las etiquetas del repositorio).
- Procesamiento offline y air-gapped con verificación criptográfica SHA-256 y sin persistencia de PHI.
- No soporta tool calling, function calling, agentes ni generación de texto: es un modelo discriminativo de etiquetado, no un LLM generativo.

## Casos de uso

- Extracción de entidades en informes de alta hospitalaria: el modelo procesa notas de alta y devuelve condiciones, medicamentos y pruebas de laboratorio con offsets de carácter exactos, lo que permite resaltar menciones en la interfaz clínica sin desalineaciones.
- Codificación clínica asistida: al anclar medicaciones a RxNorm (RxCUI) y analitos a LOINC, facilita la generación de códigos para facturación y registros de calidad, reduciendo la codificación manual.
- Detección de negaciones en notas de evolución: el motor ConText resuelve frases como "Patient denies chest pain" y marca la entidad como ABSENT, evitando falsos positivos en sistemas de alerta clínica.
- Gestión de medicación y posología: la extracción conjunta de MED, DOSE, RTE y FRQ permite reconstruir regímenes terapéuticos ("Metformin 500 mg PO BID") para reconciliación medicamentosa.
- Procesamiento de literatura biomédica: con entrenamiento sobre BC5CDR y NCBI Disease, es adecuado para minar entidades químicas y enfermedades en abstracts y artículos, apoyando revisiones sistemáticas.
- Despliegue en entornos con restricciones de privacidad: su ejecución CPU-first con menos de 500 MiB de RSS y sin escritura en disco permite procesar PHI en máquinas aisladas o air-gapped, con verificación SHA-256 del artefacto.
- Preanotación para revisión humana: al generar spans con offsets exactos y aserciones contextuales, sirve como primera pasada en flujos de anotación clínica supervisada, acelerando el etiquetado manual.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Clinical NER | BC5CDR (test held-out) | Strict Span Micro F1 | 0,9887 |
| Clinical NER | BC5CDR (test held-out) | Strict Span Micro Precision | 0,9835 |
| Clinical NER | BC5CDR (test held-out) | Strict Span Micro Recall | 0,9939 |
| Generalizacion EHR fuera de dominio | i2b2 / n2c2 Clinical Discharge Summary (test) | Cross-Domain Strict Span F1 (6 categorias) | 0,6000 |
| Generalizacion EHR fuera de dominio | i2b2 / n2c2 Clinical Discharge Summary (test) | Cross-Domain Strict Span Precision | 1,0000 |
| Generalizacion EHR fuera de dominio | i2b2 / n2c2 Clinical Discharge Summary (test) | Clinical Assertion Accuracy | 1,0000 |

La diferencia entre el rendimiento en dominio (F1 de 0,9887 en BC5CDR) y fuera de dominio (F1 de 0,6000 en i2b2/n2c2) es el dato más relevante para evaluar su robustez en producción sobre notas clínicas reales.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica de forma directa; el modelo está optimizado para CPU con un techo de memoria RSS inferior a 500 MiB.
- GPU recomendadas: no disponibles; el perfil de ejecución declarado es CPU-first.
- Cabe en cualquier equipo consumer: al ser un artefacto ONNX INT8 de tamaño mínimo (repositorio de 0,0 GB) y con menos de 500 MiB de RSS, se ejecuta en portátiles y servidores modestos sin GPU.
- Opciones de despliegue: ONNX Runtime (formato nativo del modelo); integración offline mediante `HF_HUB_OFFLINE=1` con verificación SHA-256. No se documentan integraciones con vLLM, TGI ni llama.cpp, que no son aplicables a este tipo de modelo.
- Latencia y throughput: el autor declara latencia sub-milisegundo por token en CPU; no se proporcionan cifras de throughput agregado ni de latencia extremo a extremo por documento.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| apollo-clinical-ner-int8 | BiLSTM-CRF INT8 ONNX | no disponible | F1 0,9887 en BC5CDR; F1 0,6000 en i2b2/n2c2 | Apache 2.0 | Hugging Face (ONNX) |
| Modelos NER clinicos tipo BERT (p. ej. variantes BioBERT/PubMedBERT) | Transformer encoder | 512 tokens tipico | no disponible en esta ficha | variable segun variante | Hugging Face |
| Modelos NER clinicos tipo RoBERTa (p. ej. variantes sobre MIMIC) | Transformer encoder | 512 tokens tipico | no disponible en esta ficha | variable segun variante | Hugging Face |

No se dispone de resultados de benchmarks comparables de terceros en la información proporcionada; la comparación se limita a la categoría y al perfil de despliegue. La ventaja diferencial de este modelo frente a encoders transformer de tamaño similar es su huella de memoria (menos de 500 MiB) y su ejecución en CPU, a costa de una arquitectura recurrente más antigua y de un rendimiento fuera de dominio limitado (F1 de 0,6000).

## Limitaciones y advertencias

- Solo soporta inglés; no se ha validado para castellano ni otros idiomas.
- Brecha notable de generalización: el F1 cae de 0,9887 en BC5CDR a 0,6000 en el benchmark i2b2/n2c2 fuera de dominio, por lo que el rendimiento en notas clínicas reales puede ser sustancialmente inferior al reportado en dominio.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente (campo `verified: false` en el model-index).
- No se documentan sesgos demográficos ni clínicos específicos; al entrenarse sobre BC5CDR y NCBI Disease, puede estar sesgado hacia el vocabulario de literatura biomédica frente al de notas clínicas reales.
- Riesgo de alucinación de anclajes: aunque el anclaje es fail-closed con umbral de 0,85, una mención puede mapearse a un código de ontología incorrecto si la similitud supera el umbral; requiere validación en producción.
- El motor ConText basado en reglas puede fallar en construcciones lingüísticas atípicas, abreviaturas locales o notas mal estructuradas.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue sobre PHI exige cumplimiento normativo (HIPAA, RGPD) independientemente de la licencia del modelo.
- No es un modelo generativo: no admite tool calling, agentes ni razonamiento multi-paso; su uso está acotado al etiquetado de secuencias.
- No se especifican la longitud máxima de contexto ni el número de parámetros, lo que dificulta estimar límites operativos por documento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AarthiPalaniraja/apollo-clinical-ner-int8
- Dataset BC5CDR: https://huggingface.co/datasets/bc5cdr
- Dataset NCBI Disease: https://huggingface.co/datasets/ncbi_disease
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código o demos adicionales.
