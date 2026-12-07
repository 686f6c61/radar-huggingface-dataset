# bineric/Heimdal

## Resumen

Heimdal es un modelo de deteccion de datos personales (PII) desarrollado por Bineric, disenado para actuar como filtro de privacidad entre el usuario y cualquier LLM. Su funcion es identificar informacion personal en texto (nombres, tarjetas, telefonos, documentos de identidad nacionales, direcciones, IBAN, correos electronicos, secretos) y sustituirla por marcadores de posicion antes de que el texto llegue al modelo de lenguaje. El usuario conserva el mapeo y puede restaurar los valores reales en la respuesta, incluso durante el streaming.

El modelo se distribuye exclusivamente a traves de la API de Bineric: los pesos no se publican y no hay archivos descargables en el repositorio de Hugging Face (tamano del repo: 0.0 GB). Esta orientado a casos de cumplimiento del RGPD y despliegue en la Union Europea, con procesamiento en la UE y sin almacenamiento ni registro de textos, valores o mapeos.

Cubre 25 idiomas europeos, incluidos el espanol, y reconoce formatos de identificacion nacional especificos de cada pais (DNI espanol, PESEL polaco, BSN neerlandes, codice fiscale italiano, CPF/CNP rumano, personnummer sueco, entre otros). Su relevancia actual reside en la creciente necesidad de anonimizar datos antes de enviarlos a modelos de terceros, un requisito habitual en entornos sanitarios, financieros y de atencion al cliente regulados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tarea de token-classification; arquitectura interna no publicada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | 25 idiomas europeos: bulgaro, croata, checo, danes, neerlandes, ingles, estonio, finlandes, frances, aleman, griego, hungaro, italiano, leton, lituano, noruego bokmal, noruego nynorsk, polaco, portugues, rumano, serbio, eslovaco, esloveno, espanol y sueco |
| Licencia | bineric-terms (licencia propia, enlace: https://bineric.com/legal/terms-of-use) |
| Formato de pesos | no disponible (solo API; sin pesos publicados) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo (tipo de transformer, numero de capas, dimensiones ocultas o mecanismo de atencion). La model card lo presenta como un modelo de token-classification orientado a la deteccion de entidades PII, pero no detalla la arquitectura subyacente ni el proceso de entrenamiento.

Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. La unica informacion tecnica disponible es funcional: el modelo reconoce formatos de identificacion nacional por pais, opera en 25 idiomas europeos, procesa archivos PDF (con capa de texto), Word, PowerPoint, Excel, OpenDocument y texto plano, y aplica un comportamiento de fallo seguro (si un texto no se puede enmascarar, devuelve un error en lugar del texto sin enmascarar).

## Capacidades

- Deteccion y enmascaramiento de entidades PII: personas, tarjetas de credito, telefonos, direcciones, correos electronicos, IBAN/cuentas, documentos de identidad nacionales, fechas de nacimiento y secretos (contrasenas).
- Reconocimiento de formatos de identificacion especificos por pais en su idioma nativo (DNI espanol, PESEL polaco, BSN neerlandes, codice fiscale italiano, CNP rumano, personnummer sueco, AMKA griego, rodne cislo checo, NIF portugues, henkilotunnus finlandes, entre otros).
- Pseudonimizacion con marcadores de posicion numerados (por ejemplo [PERSON_1], [CARD_1], [PHONE_1]) y mapeo reversible para restaurar los valores originales.
- Restauracion de valores reales en la respuesta del LLM, incluido durante el streaming.
- Procesamiento de documentos: PDF con capa de texto, Word, PowerPoint, Excel, OpenDocument y archivos de texto.
- Independencia del LLM: funciona como capa previa a OpenAI, Azure, Anthropic, Gemini, Mistral, modelos abiertos o modelos propios.
- Multilingue: 25 idiomas europeos.
- Fallo seguro: ante un fallo de enmascaramiento devuelve error, nunca el texto sin proteger.

## Casos de uso

- Atencion al cliente con LLM de terceros: Heimdal enmascara nombres, tarjetas y telefonos antes de enviar la consulta a un proveedor como OpenAI o Anthropic, de modo que el proveedor nunca recibe datos personales; la respuesta se restaura con el mapeo antes de mostrarla al cliente.
- Cumplimiento del RGPD en entornos regulados: organizaciones que deben demostrar minimizacion de datos pueden insertar Heimdal como guardrail previo a cualquier llamada a un modelo, con procesamiento en la UE y sin registro de textos ni mapeos.
- Sector sanitario: anonimizacion de historiales o notas clinicas antes de enviarlas a un LLM para resumen o extraccion de informacion, sustituyendo identificadores de paciente por marcadores.
- Sector financiero: deteccion de IBAN, numeros de tarjeta y documentos de identidad en comunicaciones de clientes antes de procesarlas con modelos generativos para clasificacion o respuesta automatica.
- Procesamiento por lotes de documentos: enmascaramiento de PDF, Word, Excel y OpenDocument en flujos internos de analisis documental, manteniendo el mapeo para reconstruir los resultados.
- Construccion de pipelines de agentes seguros: uso de Heimdal como primer paso de un agente que llama a herramientas externas, garantizando que los datos personales no salgan del perimetro controlado.
- Registro y auditoria: generacion de versiones pseudonimizadas de conversaciones o documentos para analitica interna sin exponer PII.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Al ser un servicio exclusivamente de API, no se requiere hardware propio para la inferencia del modelo.
- No hay pesos descargables, por lo que no es posible desplegarlo en vLLM, llama.cpp, Ollama, TGI ni en GPU locales.
- El coste se factura por volumen de texto: 1,00 USD por millon de caracteres (aproximadamente 0,006 USD por un documento de 1.000 palabras); la restauracion es gratuita.
- El procesamiento se realiza en la UE, con compromiso de no almacenar ni registrar textos, valores ni mapeos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo de acceso | Idiomas | Deteccion de ID nacional por pais | Licencia | Precio |
|---|---|---|---|---|---|
| Bineric Heimdal | Solo API | 25 europeos | Si, formatos por pais | bineric-terms | 1,00 USD/millon de caracteres |
| Microsoft Presidio | Codigo abierto, autoalojado | Multiples (depende de modelos) | Parcial, mediante reconocedores configurables | MIT | Gratuito (coste de infraestructura) |
| spaCy NER + reglas personalizadas | Codigo abierto, autoalojado | Multiples | Requiere desarrollo propio | MIT | Gratuito (coste de infraestructura) |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos no se publican: el modelo solo puede usarse a traves de la API de Bineric, lo que impide auditoria del modelo, despliegue on-premise o uso offline.
- La licencia es propia (bineric-terms) y no es una licencia de codigo abierto; es necesario revisar las condiciones en https://bineric.com/legal/terms-of-use antes de un uso comercial.
- No se dispone de informacion sobre sesgos, tasas de error por idioma ni riesgo de alucinacion en la deteccion (falsos positivos o falsos negativos).
- El reconocimiento de formatos de identificacion esta ligado a los 25 idiomas europeos soportados; otros idiomas o formatos regionales pueden no cubrirse.
- El procesamiento de PDF requiere que el documento tenga capa de texto; los PDF escaneados sin OCR no se procesarian correctamente.
- La dependencia de un proveedor externo (API) introduce un punto unico de fallo y un coste variable segun el volumen de texto.
- No se especifican limites de longitud de contexto ni de tamano de documento en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bineric/Heimdal
- Pagina del producto: https://bineric.com/heimdal
- Registro y clave de API: https://platform.bineric.com/signup
- Documentacion de la API: https://bineric.com/platform/docs#privacy
- Ejemplos en GitHub: https://github.com/binericai/heimdal-examples
- Terminos de uso: https://bineric.com/legal/terms-of-use
