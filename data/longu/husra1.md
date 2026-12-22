# Longu/Husra1

## Resumen

Husra1 es un modelo especializado de etiquetado de tokens (token-classification) desarrollado por Longu (Fata Research Labs / FataLabs) para la deteccion y redaccion de secretos y datos personales estructurados en texto y codigo. No es un modelo de lenguaje generativo ni un chatbot: es un detector compacto disenado para ejecutarse en CPU, de forma totalmente offline, sin dependencias de terceros en inferencia.

El modelo cubre 36 categorias de entidades sensibles, entre ellas claves de API, tokens de acceso, contrasenas, claves privadas, correos electronicos, tarjetas de pago, IBAN, credenciales de AWS/GitHub/GitLab/Slack/Stripe/Google, JWT, URLs de base de datos, direcciones de criptomonedas, numeros de telefono, IPs, SSN, codigos OTP, UUID, frases semilla, pasaportes, cuentas bancarias, SWIFT/BIC, identificadores fiscales, IMEI, coordenadas y fechas de nacimiento.

Su relevancia radica en el enfoque hibrido: reglas de patron y contexto generan candidatos, validadores deterministas (Luhn para tarjetas, mod-97 para IBAN) confirman lo verificable matematicamente y un pequeno modelo de regresion logistica en JSON, ejecutado con la biblioteca estandar de Python, resuelve los casos ambiguos. El resultado es un detector de 147.812 bytes de pesos con latencia mediana inferior al milisegundo, pensado para integrarse en pipelines de saneamiento de datos antes de enviar contenido a servicios externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: reglas de patron y contexto + validadores deterministas + modelo de regresion logistica (pesos JSON) |
| Parametros totales | No disponible (pesos de 147.812 bytes en JSON) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica (pesos JSON sin cuantizar) |
| Idiomas soportados | en, es, fr, de, pt, id |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON (`husra1-weights.json`) |

## Arquitectura y entrenamiento

Husra1 no emplea una arquitectura transformer. El pipeline de inferencia consta de cuatro etapas: generacion de candidatos mediante reglas de patron y palabras clave de contexto; validacion determinista con comprobaciones matematicas (Luhn para tarjetas de pago, mod-97 para IBAN); clasificacion de candidatos ambiguos mediante un modelo de regresion logistica cuyos pesos se almacenan en JSON y se ejecutan con la biblioteca estandar de Python; y marcado de hallazgos inciertos como `review`, que se redactan igualmente.

El entrenamiento y la evaluacion se realizaron exclusivamente con datos sinteticos generados localmente; no se utilizaron secretos ni datos personales reales. No se especifica el numero de tokens de entrenamiento ni la composicion detallada del dataset. La evaluacion final se ejecuto una sola vez sobre 15.000 documentos sinteticos de una familia de plantillas separada de los conjuntos de entrenamiento y desarrollo, tras congelar el modelo y el umbral.

## Capacidades

- Deteccion de 36 categorias de secretos y datos personales estructurados en texto y codigo.
- Redaccion de hallazgos con categoria, posicion, confianza y accion, sin incluir nunca el valor original.
- Validacion matematica de tarjetas de pago (Luhn) e IBAN (mod-97).
- Reconocimiento de palabras clave de contexto en ingles, espanol, frances, aleman, portugues e indonesio.
- Distincion entre secretos probables y textos que solo lo parecen (placeholders, ejemplos de documentacion, hashes de Git, UUID, numeros de pedido).
- Ejecucion en CPU, offline, sin llamadas de red y sin paquetes de terceros en inferencia.
- Interfaz de biblioteca Python (`husra1.redact`) y CLI (`python3 -m husra1 redact`).
- Modo de salida JSON para integracion en pipelines.
- No soporta tool calling, agentes, generacion de texto, vision ni audio.

## Casos de uso

- Saneamiento previo al envio a LLM externos: antes de pasar logs, tickets o fragmentos de codigo a una API de terceros, Husra1 redacta claves, tokens y datos personales en menos de 2 ms por documento, reduciendo la exposicion de credenciales.
- Revision de repositorios y commits: integrado como pre-commit hook o paso de CI, detecta `api_key`, `github_token`, `aws_secret_access_key`, `private_key` y `database_url` en diffs y archivos de texto, con validacion de tarjetas e IBAN para evitar falsos positivos en fixtures.
- Analisis de logs de produccion: procesa lineas de log en streaming y redacta correos, IPs, JWT, cookies de sesion y credenciales basic auth antes de almacenarlos o compartirlos con soporte.
- Cumplimiento y proteccion de datos (RGPD): en pipelines de exportacion o anonimizacion de conjuntos de datos, redacta SSN, pasaportes, cuentas bancarias, SWIFT/BIC, identificadores fiscales, IMEI y fechas de nacimiento con hallazgos auditables.
- Soporte al cliente y ticketing: redacta automaticamente correos, telefonos, numeros de tarjeta e IBAN en conversaciones antes de que los agentes las consulten o las reenvien a sistemas externos.
- Deteccion de secretos en entornos air-gapped: al no requerir red ni dependencias externas, es adecuado para maquinas sin acceso a internet donde no se pueden instalar detectores que dependan de servicios remotos.
- Filtrado de contenido generado o capturado en formularios: redacta OTP, coordenadas, direcciones de criptomonedas y frases semilla en entradas de usuario antes de persistirlas.

## Benchmarks y rendimiento

Resultados del test bloqueado sintetico (15.000 documentos, 36 categorias, ejecucion unica tras congelar modelo y umbral):

| Metrica | Valor |
|---|---|
| Precision | 0,9947 |
| Recall | 1,0000 |
| F1 | 0,9973 |
| Valores originales filtrados | 0 |
| Documentos limpios redactados por error | 0,44 % |
| Latencia mediana | 0,59 ms |
| Latencia p95 | 1,56 ms |
| Tamano de pesos | 147.812 bytes |

Estos resultados corresponden exclusivamente a datos sinteticos y no miden el rendimiento en datos reales.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo se ejecuta en CPU con pesos JSON de 147.812 bytes.
- GPU recomendadas: no aplica.
- Cabe en cualquier CPU moderna, incluidos entornos de contenedor con recursos minimos.
- Despliegue: biblioteca Python (`src/husra1/`) y CLI (`python3 -m husra1 redact`), sin paquetes de terceros. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia: mediana de 0,59 ms y p95 de 1,56 ms por documento en el test sintetico; el throughput no se ha publicado.

## Comparativa con modelos similares

| Modelo | Enfoque | Categorias | Ejecucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Husra1 | Reglas + validadores + regresion logistica | 36 | CPU, offline, sin dependencias | Apache 2.0 | Hugging Face (Longu/Husra1) |
| Detectores basados en regex (p. ej. gitleaks, trufflehog) | Reglas y entropia | Variable segun herramienta | CPU, offline | Variable | Repositorios publicos |
| Modelos NER transformer para PII (p. ej. familia Presidio/spaCy) | Transformer o CRF | Depende del modelo | CPU/GPU | Variable | Hugging Face / repositorios |
| Modelos generativos para redaccion | LLM | Abierto | GPU recomendada | Variable | Hugging Face |

No se dispone de datos comparativos de benchmarks entre Husra1 y estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No garantiza que el texto redactado quede limpio; ningun detector puede hacerlo.
- No detecta nombres en texto libre, direcciones postales ni organizaciones en prosa.
- No procesa imagenes, PDFs ni capturas de pantalla.
- No verifica si una credencial detectada sigue activa y nunca contacta con el proveedor.
- La redaccion es unidireccional: no existe boveda reversible para recuperar los valores originales.
- Los resultados de evaluacion son exclusivamente sinteticos; el rendimiento en datos reales no esta medido.
- Se recomienda revisar manualmente cualquier salida sensible antes de compartirla.
- El modelo tiene 0 descargas y 1 like en Hugging Face en el momento de la consulta, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Longu/Husra1
- Repositorio y archivos del modelo: https://huggingface.co/Longu/Husra1/tree/main
- Informe de evaluacion: `eval/locked18-report.json` (en el repositorio del modelo)
- Pruebas unitarias: `tests/test_husra1.py` (en el repositorio del modelo)
