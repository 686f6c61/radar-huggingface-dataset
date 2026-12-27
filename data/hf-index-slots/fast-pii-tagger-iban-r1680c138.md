# hf-index-slots/fast-pii-tagger-iban-r1680c138

## Resumen

`hf-index-slots/fast-pii-tagger-iban-r1680c138` es un etiquetador de entidades personales (PII) basado en reglas, publicado por la cuenta `hf-index-slots` el 27 de diciembre de 2026. No se trata de una red neuronal ni de un modelo con pesos entrenados: segun la model card, es un script en Python puro que utiliza el modulo `re` para detectar y delimitar fragmentos sensibles en texto no estructurado o semiestructurado. Su proposito declarado es servir de filtro de PII en un job de exportacion a un almacen de datos analitico.

El sistema cubre siete etiquetas: PERSON, ADDRESS, EMAIL, PHONE, IBAN, NATIONAL_ID y DATE. La deteccion se apoya en expresiones regulares, validacion de longitud y de digitos de control (caso de IBAN), palabras clave de contexto y listas de vocabulario auxiliares (`names.json`), ademas de palabras clave negativas para evitar enmascarar numeros de pedido, factura o seguimiento. Funciona sin red, sin claves de API y sin GPU, con un coste aproximado de 1 ms por registro en CPU.

Su relevancia practica no viene de capacidades generativas, sino de su perfil de despliegue: cero dependencias pesadas, latencia minima y trazabilidad completa de las reglas, lo que facilita auditar por que un fragmento se ha etiquetado como PII. Es un componente acotado y no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: sistema basado en reglas (Python + modulo `re`), sin pesos ni red neuronal |
| Parametros totales | No disponible (0 parametros; no hay modelo entrenado) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica (no hay pesos que cuantizar) |
| Idiomas soportados | No disponible de forma explicita; las reglas cubren vocabulario y formatos en EN, ES, PT, IT, DE, FR, NL, idiomas escandinavos, PL y CS |
| Licencia | No disponible |
| Formato de pesos | No aplica; se distribuye como codigo Python y ficheros JSON auxiliares (`names.json`, `data/labels.json`) |

## Arquitectura y entrenamiento

El componente no tiene entrenamiento supervisado en sentido estricto. La model card describe una cascada de siete detectores que se ejecutan en orden fijo y cuyos solapamientos se resuelven por prioridad: EMAIL > IBAN > identificadores nacionales "fuertes" > ADDRESS > identificadores debiles y PHONE > DATE > PERSON. Cada detector combina expresiones regulares con validaciones adicionales: comprobacion de longitud y digitos de control en IBAN, formas especificas de documento en NATIONAL_ID (codice fiscale italiano, DNI/NIE espanol, CURP mexicana, SSN o personnummer con forma `NNN-NN-NNNN`), formatos de fecha ISO, DMY/MDY, YYYYMMDD y textuales con abreviaturas mensuales en diez familias linguisticas, y numeros de telefono con prefijos internacionales, extensiones y agrupaciones con puntos, espacios o guiones.

El unico material derivado de datos es `names.json`, un pequeno vocabulario de nombres y apellidos extraido de 500 registros etiquetados a mano, que se usa unicamente como desempate para campos con un nombre aislado. Para PERSON se emplean ademas palabras clave multilingues (Name, Nom, Contact, Kunde, Ansprechpartner, Agent), tratamientos, bloques de firma tras `--` o formulas de despedida, formatos `Apellido, Nombre` y `F. Apellido`, nombres en mayusculas y nombres aislados en campos delimitados por CSV, barra vertical o tabulador. La model card no menciona RLHF, DPO ni ningun otro proceso de ajuste.

## Capacidades

- Deteccion de direcciones de correo, incluidas formas ofuscadas con `[at]`, `(at)`, ` at `, `#` y `dot`.
- Deteccion de IBAN con y sin espacios, con validacion de longitud y digitos de control.
- Deteccion de identificadores nacionales: codice fiscale italiano, DNI/NIE espanol, CURP mexicana, SSN y personnummer, condicionada por pistas de contexto.
- Deteccion de fechas en formatos ISO, numerico DMY/MDY, compacto YYYYMMDD y textual, con o sin ano, con nombres o abreviaturas de mes en EN, ES, PT, IT, DE, FR, NL, escandinavas, PL y CS.
- Deteccion de telefonos con prefijos de pais, grupos `(0xx)`, separadores variados y extensiones; los numeros sin formato solo se aceptan con prefijo telefónico o pista explicita.
- Deteccion de direcciones mediante palabras clave de via en ES, PT, IT, DE, FR, NL, PL, CS, EN y variantes latinoamericanas, con continuacion multinea calle a codigo postal o ciudad.
- Deteccion de personas con pistas multilingues, tratamientos, bloques de firma y nombres aislados en campos delimitados.
- Listas de palabras clave negativas (order, invoice, parcel, tracking, lot, batch y similares) para no enmascarar numeros empresariales.
- Ejecucion sin red, sin claves de API y en CPU, con un regimen aproximado de 1 ms por registro.
- No disponible: generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling, soporte de agentes o modo de razonamiento.

## Casos de uso

- Redaccion de PII antes de exportar a un almacen analitico: el sistema procesa ficheros `records.jsonl` y devuelve, por cada registro, la lista de intervalos `[start, end, label]` que deben enmascararse o excluirse antes de la carga.
- Pipeline ETL de datos de clientes: al ser Python puro con `re`, se integra en un paso del propio job sin servicio adicional, sin GPU y con impacto de latencia cercano a 1 ms por registro.
- Cumplimiento y auditoria de RGPD: la resolucion por prioridad explicita y las reglas legibles permiten justificar por que un fragmento concreto se ha marcado como IBAN, DNI o direccion, algo mas dificil con un clasificador neuronal.
- Limpieza de registros de CRM o tickets de soporte: los campos de texto libre con nombres, telefonos, correos y direcciones se etiquetan aunque los formatos mezclen idiomas y separadores (CSV, barra vertical, tabulador).
- Procesamiento de documentos financieros y administrativos: el reconocimiento de IBAN con validacion de digitos de control y la deteccion de DNI/NIE y codice fiscale permiten localizar datos de pago y de identidad en texto extraido.
- Despliegue en entornos restringidos: la ausencia de red, de claves de API y de pesos hace viable ejecutar el etiquetado dentro de un entorno aislado sin acceso a servicios externos ni descargas de modelos.
- Normalizacion de fechas correccionadas con PII: la amplia cobertura de formatos de fecha y de idiomas permite marcar fechas de nacimiento o de alta junto con otros identificadores en la misma pasada.
- Prefiltrado de conjuntos de datos antes de un etiquetado LLM: al ser muy rapido y explicable, puede actuar como primera etapa para reducir el volumen que llega a un modelo mas costoso.

## Benchmarks y rendimiento

La model card informa de una puntuacion sobre los datos de entrenamiento (500 registros etiquetados a mano, span micro-F1), no sobre un conjunto de evaluacion independiente:

| Metrica | Valor |
|---|---|
| Span micro-F1 global (500 registros de entrenamiento) | 0.948 |
| IBAN / EMAIL / NATIONAL_ID / PHONE | aproximadamente 0.98 o superior |
| PERSON | 0.94 |
| DATE | 0.91 |
| ADDRESS | 0.87 |

No se han publicado resultados sobre MMLU, HumanEval, GSM8K ni sobre conjuntos de evaluacion de PII independientes. Al medirse sobre el mismo conjunto usado para construir el vocabulario, estos valores deben tratarse como un techo optimista y no como rendimiento esperable en produccion.

## Requisitos de hardware

- VRAM: 0 GB; el sistema se ejecuta en CPU.
- GPU: ninguna requerida. Funciona en cualquier maquina con interprete de Python.
- Tarifa de ejecucion declarada: aproximadamente 1 ms por registro en CPU.
- Opciones de despliegue: ejecucion directa mediante `python predict.py --input <dir> --output <file>`, con un `records.jsonl` de entrada (`{"id": ..., "text": ...}`) y salida en JSONL con intervalos `[start, end, label]` expresados como indices de cadena de Python (fin exclusivo). No aplican vLLM, llama.cpp, Ollama ni TGI porque no existen pesos.
- Throughput y latencia: no se publican cifras de throughput mas alla del orden de 1 ms por registro; no hay mediciones en GPU porque el componente no la utiliza.

## Comparativa con modelos similares

| Componente | Tipo | Idiomas | Coste de ejecucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hf-index-slots/fast-pii-tagger-iban-r1680c138` | Reglas en Python (`re`) | Vocabulario y formatos en varias lenguas europeas | CPU, aproximadamente 1 ms por registro, sin red | No disponible | Hugging Face (0 descargas, 0 likes) |
| Modelos de NER para PII basados en transformers (por ejemplo, variantes tipo bardsai/pii-distilbert), si se compara por tarea | Red neuronal ajustada | No disponible en esta informacion | Requiere pesos y, segun tamano, GPU o CPU con mas latencia | No disponible en esta informacion | No disponible en esta informacion |
| Bibliotecas de redaccion basadas en reglas por pais (por ejemplo, Presidio con reconocedores personalizados), si se compara por enfoque | Reglas y validadores | Configurable por idioma | CPU | No disponible en esta informacion | No disponible en esta informacion |

No se dispone de datos de los elementos comparativos en la informacion proporcionada; las dos filas restantes se incluyen solo como referencia de categoria, sin valores verificados.

## Limitaciones y advertencias

- Los resultados (0.948 de micro-F1) se han medido sobre el mismo conjunto de 500 registros del que se extrajo `names.json`; no hay evaluacion en un conjunto independiente, por lo que el rendimiento real en produccion sera previsiblemente inferior.
- ADDRESS es la etiqueta mas debil (0.87), seguida de DATE (0.91); deben revisarse manualmente en flujos con volumen alto de direcciones o fechas.
- El sistema depende de patrones y de palabras clave de contexto. Nombres sin pista, telefonos sin prefijo ni marcador, direcciones sin palabra clave de via o identificadores con formatos regionales no contemplados pueden quedar sin etiquetar (falsos negativos).
- Las palabras clave negativas (order, invoice, parcel, tracking, lot, batch) reducen falsos positivos en numeros empresariales, pero pueden suprimir identificadores autenticos que aparezcan junto a esos terminos.
- La deteccion de PERSON se apoya en un vocabulario de nombres extraido de una muestra pequena y de origen no documentado; su cobertura fuera de esa distribucion no esta garantizada.
- La licencia no esta declarada, por lo que no puede asumirse su redistribucion ni su uso comercial sin contactar con el autor.
- La model card solo documenta los formatos con los que se evalua (entrada `records.jsonl`, salida JSONL con indices de cadena de Python). No se describe comportamiento con texto muy largo, codificacion distinta de UTF-8 ni registros mal formados.
- El componente no sustituye una revision humana en flujos con obligacion legal de proteccion de datos: el etiquetado por reglas es auditable, pero no exhaustivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hf-index-slots/fast-pii-tagger-iban-r1680c138
