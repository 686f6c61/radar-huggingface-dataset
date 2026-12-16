# ndrcsr/tarnkappe

## Resumen

Tarnkappe es un detector de datos personales (PII) desarrollado por BetterPrivacy (publicado bajo el usuario ndrcsr) orientado a tareas de cumplimiento del RGPD/DSGVO en textos en aleman, ingles, frances y espanol. A diferencia de la mayoria de modelos abiertos de PII, que se centran casi exclusivamente en ingles, Tarnkappe cubre formas societarias y formatos de identificacion de Alemania, Austria, Suiza, Francia, Belgica y Espana (GmbH, e.V., SARL, Sarl, SRL, ASBL, S.L., DNI/NIE, NIR frances, numero de registro nacional belga, AHV suizo).

Tecnicamente es un etiquetador BiGRU de 2,8 millones de parametros que se distribuye como ONNX int8 de 6 MB, acompanado de 52 MB de vectores de palabra para cuatro idiomas, con un consumo aproximado de 200 MB de memoria. No requiere GPU ni PyTorch en tiempo de ejecucion y procesa un texto en torno a 1,2 ms en CPU. El sistema es hibrido: la red neuronal se encarga de nombres, organizaciones y lugares, mientras que expresiones regulares, sumas de verificacion y la libreria libphonenumber de Google cubren los datos estructurados (telefonos, IBAN, tarjetas, IP, identificadores nacionales).

Su relevancia actual radica en que ofrece una alternativa ligera y ejecutable en local para anonimizacion y redaccion de documentos, con codigo Apache 2.0 y pesos CC BY-SA 4.0, entrenado unicamente con datos de licencia abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiGRU (etiquetador de secuencias) combinado con patrones, sumas de verificacion y libphonenumber |
| Parametros totales | 2,8 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | aleman, ingles, frances, espanol |
| Licencia | CC BY-SA 4.0 (pesos); Apache 2.0 (codigo) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es un etiquetador BiGRU de 2,8 millones de parametros que opera sobre representaciones de palabra preentrenadas (52 MB de vectores para los cuatro idiomas). La inferencia se realiza en ONNX int8, sin dependencias de PyTorch ni de GPU. El pipeline declarado es `token-classification` y el sistema completo combina el componente neuronal con reglas deterministas: patrones para datos estructurados, sumas de verificacion para identificadores nacionales (DNI/NIE espanol, NIR frances, registro nacional belga, AHV suizo) y libphonenumber para telefonos.

Los datos de entrenamiento declarados son `wikimedia/wikipedia` y `universalner/universal_ner`, ambos de licencia abierta. La model card indica que el modelo se entreno solo con datos de licencia abierta y que las metricas de evaluacion son precision y recall. No se especifica el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO. Como innovacion practica destacan dos mecanismos: una segunda comprobacion que filtra detecciones de organizaciones, y el perfil `pages` junto con `detect_scan`, que comparten nombres de empresa entre todas las paginas de un mismo escaneo de una persona.

## Capacidades

- Deteccion de personas, divididas en nombre (`FIRST_NAME`) y apellido (`LAST_NAME`).
- Deteccion de organizaciones, lugares, calles y codigos postales.
- Deteccion de correo electronico, telefono, IBAN, numero de tarjeta, direccion IP e identificadores nacionales con verificacion de checksum.
- Redaccion y anonimizacion mediante sustitucion por etiquetas (`[FIRST_NAME]`, `[ORGANIZATION]`, `[PHONE]`, etc.).
- Perfil `pages` optimizado para paginas web escaneadas y `detect_scan` para agregar resultados de multiples paginas de una misma persona.
- Cobertura multilingue en aleman, ingles, frances y espanol, con reglas especificas para Alemania, Austria, Suiza, Francia, Belgica y Espana.
- Ejecucion en CPU sin GPU y sin PyTorch en tiempo de ejecucion.
- No dispone de generacion de texto, tool calling, capacidades de agente ni vision.

## Casos de uso

- Redaccion de avisos legales y paginas de equipo: el modelo detecta nombres, organizaciones, direcciones y correos en textos legales en frances, aleman o espanol, sustituyendolos por etiquetas antes de publicar o compartir el documento.
- Cumplimiento del RGPD en documentacion interna: permite anonimizar expedientes, contratos o formularios antes de enviarlos a terceros o almacenarlos en entornos no certificados, con procesamiento local en CPU.
- Escaneo de exposicion de datos en la web: el perfil `pages` y `detect_scan` estan disenados para recorrer paginas sobre una persona concreta y localizar donde aparecen sus datos, compartiendo nombres de empresa entre paginas.
- Preprocesado para entrenamiento de modelos: eliminacion de PII de corpus antes de usar textos en pipelines de machine learning, reduciendo el riesgo de memorizacion de datos personales.
- Enmascarado en registros y logs: integracion en pipelines de ingestion para redactar telefonos, correos e IBAN en tiempo real gracias a la latencia de aproximadamente 1,2 ms por texto.
- Filtrado en atencion al cliente: anonimizacion de transcripciones de conversaciones antes de almacenarlas o analizarlas, cubriendo formatos telefonico y de identificacion de varios paises europeos.
- Validacion de documentos financieros: deteccion de IBAN y numeros de tarjeta con checksum para marcar datos sensibles en procesos de revision documental.

## Benchmarks y rendimiento

Evaluacion v0.8.2 sobre 60 paginas reales francesas, suizas, belgas y espanolas (888 elementos, nunca usadas en entrenamiento):

| Categoria | Encontrados | Umbral de release |
|---|---|---|
| Todos los elementos | 97,2% (v0.7: 89,6%) | - |
| Personas | 100% | 95% |
| Organizaciones | 93,1% | 80% |
| Lugares / calles / codigos postales | 98,3% / 98,4% / 94,9% | 85% / 90% / 90% |
| Telefonos / correo | 98,4% / 100% | 95% / 99% |
| Detecciones que son PII real | 86,0% (v0.7: 68,7%) | 85% |

Evaluacion v0.7 sobre paginas web en ingles y aleman etiquetadas manualmente (perfil `pages`, 45 fragmentos de escaneos de cinco personas, 141 organizaciones y 60 personas):

| Categoria | Encontrados | Detecciones correctas | Umbral de release |
|---|---|---|---|
| Personas | 100% | 92,1% | 95% encontrados, 85% correctos |
| Organizaciones | 87,9% | 89,9% | 80% encontrados, 85% correctos |

Benchmarks publicos, v0.8.2 (porcentaje de elementos encontrados, cualquier solapamiento cuenta):

| Test | Encontrados |
|---|---|
| Personas en texto web en ingles (UNER EWT test) | 96,2% |
| Personas en Wikipedia/noticias en aleman (GermEval 2014 test) | 96,0% |
| Personas en tweets (Broad Twitter Corpus test) | 86,3% |
| Personas en texto de redes sociales (WNUT 2017 test) | 88,6% |
| Toda la PII en frases de Microsoft Presidio (plantillas no vistas en entrenamiento) | 96,8% (95,1% de detecciones reales; v0.7: 97,4%) |
| Organizaciones en las mismas frases de Presidio | 98,5% (v0.7: 97,0%) |
| Personas en WikiNER frances / espanol test (F1 estricto) | 0,86 / 0,86 |

La model card senala que v0.8.0 y v0.8.1 fueron peores que v0.7 en organizaciones en ingles (Presidio 92,6%) y en noticias en aleman; v0.8.2 se reentreno y supera a v0.7 en ambos: F1 estricto 0,668 en texto web en ingles (v0.7: 0,646), 0,715 en GermEval (0,687) y 0,733 en German PUD (0,694).

## Requisitos de hardware

- Memoria aproximada de 200 MB en total, incluyendo el modelo ONNX int8 de 6 MB y los 52 MB de vectores de palabra.
- Ejecucion en CPU sin GPU; no requiere PyTorch en tiempo de ejecucion.
- Cabe en cualquier equipo de consumo, incluidos portatiles sin GPU dedicada.
- Despliegue mediante el paquete `tarnkappe` instalado desde GitHub y descarga de pesos con `huggingface_hub`; el formato ONNX permite integracion con runtimes ONNX.
- Latencia declarada de aproximadamente 1,2 ms por texto en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Tarnkappe | 2,8 M | no disponible | en, de, fr, es | CC BY-SA 4.0 (pesos), Apache 2.0 (codigo) | ONNX int8 |
| Microsoft Presidio (analizador por defecto) | no disponible | no disponible | principalmente en | MIT (codigo) | libreria Python con modelos externos |
| Modelos NER tipo spaCy / transformers (p. ej. XLM-R) | cientos de millones | no disponible | multilingue | variable segun modelo | safetensors / ONNX |

La model card utiliza frases de Microsoft Presidio como benchmark externo, lo que indica que Presidio es la referencia mas directa en el ambito de deteccion de PII. No se dispone de datos comparativos de parametros, contexto ni rendimiento de esos sistemas en la informacion proporcionada.

## Limitaciones y advertencias

- Las etiquetas de la evaluacion v0.8.2 se generaron con asistencia de IA y comprobacion regla por regla, y algunas reglas de frances y espanol se escribieron despues de leer las mismas paginas evaluadas; el autor lo califica como una primera prueba real.
- La evaluacion v0.7 en ingles y aleman no se ha vuelto a ejecutar con v0.8.
- El rendimiento baja en texto informal: 86,3% en tweets y 88,6% en redes sociales, frente a mas del 96% en texto web y Wikipedia.
- Precisión del 86,0% en la evaluacion multilingue: aproximadamente una de cada siete detecciones no es PII real, lo que puede generar falsos positivos en redaccion automatica.
- El modelo esta disenado para deteccion y enmascarado, no para generacion ni razonamiento; no sirve para tareas fuera de la clasificacion de entidades.
- La licencia CC BY-SA 4.0 de los pesos impone atribucion y compartir igual en obras derivadas, lo que condiciona el uso comercial de modelos ajustados a partir de estos pesos.
- No se especifican datos sobre sesgos, longitud maxima de contexto ni comportamiento fuera de los cuatro idiomas declarados.
- La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Enlaces

- Hugging Face: https://huggingface.co/ndrcsr/tarnkappe
- Repositorio GitHub: https://github.com/ncserny/betterprivacy-tarnkappe
- Licencia de codigo (Apache 2.0): https://github.com/ncserny/betterprivacy-tarnkappe/blob/main/LICENSE
- Licencia de pesos (CC BY-SA 4.0): https://creativecommons.org/licenses/by-sa/4.0/
- BetterPrivacy: https://betterprivacy.me
