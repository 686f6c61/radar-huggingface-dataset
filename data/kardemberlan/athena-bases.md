# KardEmberlan/athena-bases

## Resumen

KardEmberlan/athena-bases no es un modelo de lenguaje, sino un repositorio de datos versionados y firmados criptográficamente que actúa como canal de distribución de registros de conocimiento para ATHÉNA, una aplicación Android de seguridad y privacidad creada por Alexandre Morosini en Pau (Francia). El repositorio contiene un manifiesto firmado (`manifeste.json`) y una lista de firmas de rastreadores (`traqueurs.txt`) derivada de la base de Exodus Privacy.

La relevancia técnica del repositorio radica en su modelo de confianza: la aplicación Android solo acepta un registro si la firma ECDSA (P-256, SHA-256) del manifiesto verifica con una clave pública fijada en el binario, y si el hash SHA-256 del fichero coincide con el declarado. Si cualquiera de las dos comprobaciones falla, la aplicación rechaza el registro y mantiene la versión anterior o la base embebida de respaldo.

El repositorio se declara explícitamente como un canal de datos, no de código, y no contiene pesos, tokenizadores ni artefactos de inferencia. Los idiomas etiquetados se limitan al francés y la licencia es "other", con obligaciones derivadas de la ODbL 1.0 para el fichero de rastreadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de registros de datos firmados, sin arquitectura de modelo |
| Parametros totales | No disponible (no contiene pesos) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Frances (etiqueta `language: fr` en el repositorio) |
| Licencia | Other (con contenido de terceros bajo ODbL 1.0 / DbCL 1.0 para los datos de Exodus Privacy) |
| Formato de pesos | No disponible: el contenido son ficheros JSON y TXT (`manifeste.json`, `manifeste.json.sig`, `traqueurs.txt`) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento. El receptor es una aplicación Android nativa que consume datos estructurados: un manifiesto JSON que enumera registros (nombre, versión, fecha, tamaño, huella SHA-256, fuente y licencia) y un fichero de firmas de rastreadores con el formato `nombre|patrón`.

El mecanismo de integridad es la parte técnicamente destacable: firma ECDSA sobre curva P-256 con SHA-256 por cada manifiesto (`manifeste.json.sig`), con la clave pública fijada en la aplicación (pinning). La verificación es doble: coherencia de la huella SHA-256 del registro frente al manifiesto y validez de la firma del manifiesto. Ante cualquier discrepancia se produce un rechazo explícito y se conserva el registro previo o la base embebida de origen, lo que convierte al repositorio en una actualización opcional y no en una dependencia crítica.

## Capacidades

- Distribución firmada de registros de datos para consumo por una aplicación Android.
- Publificación de firmas de rastreadores en formato `nombre|patrón`, compatible con la base embebida de la aplicación.
- Verificación de integridad mediante huellas SHA-256 declaradas en el manifiesto.
- Autenticación de origen mediante firma ECDSA P-256 sobre SHA-256 con clave pública fijada en el cliente.
- Mecanismo de rechazo con retroceso a la versión anterior o a la base embebida ante fallo de firma o de huella.
- Extensibilidad prevista a otros registros: vulnerabilidades (a partir de boletines oficiales de seguridad Android) y alertas del CERT-FR, cada uno con su fuente y licencia declaradas en el manifiesto.
- No incluye generación de texto, razonamiento, código, visión, tool calling, agentes ni capacidades multilingües: no es un modelo.

## Casos de uso

- Actualización remota de la lista de rastreadores de una aplicación Android de privacidad: la app descarga `traqueurs.txt` y su manifiesto, verifica la firma ECDSA y la huella SHA-256 y solo entonces sustituye la base local. Es adecuado porque toda la confianza se concentra en la firma, sin necesidad de TLS como única garantía.
- Distribución de listas de indicadores de compromiso (IOC) firmadas para clientes móviles: el mismo patrón de manifiesto más huella más firma permite publicar actualizaciones sin habilitar ejecución de código en el cliente.
- Verificación de procedencia en auditorías de privacidad: un analista puede comprobar de forma reproducible que el fichero de rastreadores publicado deriva de la base de Exodus Privacy y bajo qué licencia, gracias al campo de fuente y licencia del manifiesto.
- Integración con boletines de seguridad Android: el repositorio prevé registros de vulnerabilidades con su propia fuente y licencia, consumibles por la app para alertar sobre CVEs que afecten al dispositivo.
- Consumo de alertas CERT-FR para usuarios en Francia: el modelo de manifiesto permite añadir un registro de alertas con atribución y licencia propias, manteniendo la verificación criptográfica única.
- Canal de datos seguro en entornos con conectividad intermitente: la aplicación sigue siendo funcional si el repositorio no está accesible, ya que la base embebida es el repliegue permanente, lo que lo hace apto para despliegues offline-first.
- Publicación reproducible de registros en un repositorio Git: los ficheros de datos planos y el manifiesto versionado permiten replicar el repositorio completo y auditar el historial de cambios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No aplica: el repositorio no es un modelo de lenguaje y no presenta evaluaciones de calidad ni de rendimiento de inferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, no hay pesos ni inferencia.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue: descarga directa de ficheros desde el repositorio de Hugging Face y consumo desde la aplicación Android; no procede vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El coste computacional en el cliente se limita a la verificación de una firma ECDSA P-256 y de hashes SHA-256 sobre ficheros de texto de tamaño reducido (el autor no publica cifras concretas de tamaño).
- Requisitos de almacenamiento: los ficheros son JSON y TXT de texto plano, por lo que la huella en disco en el cliente es mínima en comparación con artefactos de modelos.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables, ya que este repositorio no es un modelo de lenguaje sino un canal de distribución de registros firmados. Como referencia de la categoría funcional, cabría compararlo con otros repositorios firmados de listas de rastreadores o de indicadores, pero no se dispone de datos sobre ellos en la información consultada.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no razona, no ejecuta instrucciones ni dispone de ventana de contexto. Cualquier intento de usarlo como modelo fallará.
- La confianza depende íntegramente de la clave privada del autor: si se compromete, un atacante puede firmar manifiestos válidos. El pinning de la clave pública en la aplicación agrava el impacto si la clave se filtra, ya que no hay rotación documentada.
- El contenido de rastreadores deriva de Exodus Privacy bajo ODbL 1.0 y DbCL 1.0: su reutilización exige atribución y el reparto de obras derivadas bajo la misma licencia. La licencia "other" del repositorio no sustituye esas obligaciones.
- El campo de licencia en Hugging Face aparece como "other" sin texto de licencia explícito en la información disponible, lo que dificulta evaluar los términos de uso comercial del manifiesto y de los ficheros propios del autor.
- Idioma declarado únicamente francés; no hay indicación de soporte de otros idiomas en la documentación.
- No se especifican versiones de esquema del manifiesto, política de revocación de registros ni mecanismo de rotación de claves, aspectos relevantes para producción.
- El repositorio no publica datos de descargas ni de adopción (0 descargas, 0 likes en la fecha de creación), por lo que no existe evidencia de uso ni de madurez del proyecto.
- Cualquier consumidor debe validar explícitamente tanto la firma del manifiesto como la huella SHA-256 de cada registro; omitir una de las dos comprobaciones invalida el modelo de seguridad descrito.

## Enlaces

- Hugging Face: https://huggingface.co/KardEmberlan/athena-bases
- Exodus Privacy (fuente de los datos de rastreadores): https://exodus-privacy.eu.org
- Licencia ODbL 1.0 (referenciada para los datos de Exodus Privacy): https://opendatacommons.org/licenses/odbl/1-0/
- Licencia DbCL 1.0 (contenidos, referenciada en la model card): https://opendatacommons.org/licenses/dbcl/1-0/
- CERT-FR (fuente citada para futuros registros de alertas): no se enlaza en la información proporcionada
