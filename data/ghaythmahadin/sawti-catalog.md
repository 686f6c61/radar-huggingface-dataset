# GhaythMahadin/sawti-catalog

## Resumen

`sawti-catalog` no es un modelo de aprendizaje automatico, sino un repositorio de datos que aloja el archivo `catalog.json` consumido por la aplicacion "Sawti" (صوتي) a partir de su version 1.17.0. El autor, GhaythMahadin, publica aqui la lista de modelos de transcripcion, modelos de IA local (formato Ollama) y voces TTS que la aplicacion muestra en su interfaz. La aplicacion descarga este catalogo una vez al dia y guarda una copia local; sin conexion usa la ultima version disponible y, si nunca se ha descargado, mantiene las listas embebidas en el binario.

El contenido es un JSON con un esquema fijo (`schema: 1`) y tres bloques principales: `hide` (identificadores que deben ocultarse en la interfaz), `ai` (entradas de modelos locales con metadatos como familia, version, tamano en disco, RAM recomendada, repositorio de Hugging Face y descripciones en arabe e ingles) y la lista de voces. Por tanto, no hay pesos, tokenizador ni configuracion de inferencia que evaluar: la relevancia tecnica esta en el formato del catalogo y en las restricciones de seguridad que impone el cliente.

Es relevante ahora unicamente para quien mantenga o audite la aplicacion Sawti, o para quien quiera entender como se distribuye la curacion de modelos de un cliente de escritorio. No aporta ninguna capacidad de generacion de texto, vision ni audio por si mismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de datos, no modelo neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el catalogo referencia modelos GGUF externos, p. ej. `Q4_K_M`) |
| Idiomas soportados | no disponible (las descripciones del catalogo estan en arabe e ingles) |
| Licencia | MIT |
| Formato de pesos | no disponible (el artefacto es un archivo `catalog.json`) |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene un modelo entrenado. El artefacto es un documento JSON con un esquema versionado (`schema: 1`) que describe entradas de catalogo. Cada entrada del bloque `ai` incluye los campos `value` (identificador de modelo en formato `hf.co/usuario/repo:etiqueta` o nombre simple de la libreria Ollama), `family`, `version`, `size` (tamano en disco, p. ej. `2.7 GB`), `ram` (requisito de memoria en GB), `hf` (repositorio de Hugging Face), `about_ar`, `about_en` y `tested` (booleano).

La logica de actualizacion descrita en la model card es una descarga diaria con cache local y fallback a la copia embebida. No hay datos de entrenamiento, RLHF ni innovaciones de inferencia que comentar.

## Capacidades

- Distribucion de un catalogo de modelos para la aplicacion Sawti: lista de modelos de transcripcion (por ejemplo, identificadores tipo `whisper-medium`), modelos de IA local en Ollama (por ejemplo, `qwen2.5:3b`) y voces TTS (por ejemplo, `voca:pm2` o `piper:ar_JO-kareem-medium`).
- Mecanismo de ocultacion selectiva mediante el campo `hide`: permite retirar entradas de la interfaz salvo que el modelo este descargado o seleccionado por el usuario.
- Metadatos por entrada de IA local: familia, version, tamano, RAM recomendada, repositorio de origen y descripcion bilingue (arabe e ingles).
- Restriccion de seguridad en el cliente: solo se aceptan entradas del bloque `ai` que apunten a la cuenta del autor (`hf.co/GhaythMahadin/...`) o a nombres simples de la libreria Ollama; el resto se ignora.
- Verificacion por huella de los modelos de transcripcion: la model card indica que los archivos de esos modelos se siguen comprobando con las huellas embebidas en el programa.
- No ofrece generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni modo thinking.

## Casos de uso

- Actualizacion remota del catalogo de Sawti: la aplicacion consulta este repositorio una vez al dia para incorporar nuevos modelos locales o voces sin publicar una nueva version del binario.
- Curacion de la lista de voces TTS: el campo `hide` permite retirar voces problematicas o descontinuadas de la interfaz de forma inmediata y reversible.
- Publicacion de modelos GGUF propios: el bloque `ai` enlaza variantes cuantizadas alojadas en la cuenta del autor (por ejemplo, `hf.co/GhaythMahadin/Qwen3.5-4B-GGUF:Q4_K_M`) con su requisito de RAM, de modo que el cliente puede advertir al usuario antes de la descarga.
- Operacion sin conectividad: el cliente conserva la ultima copia descargada y, si nunca hubo descarga, recurre a las listas embebidas, lo que garantiza que la aplicacion siga siendo funcional en entornos aislados.
- Auditoria de la cadena de suministro de modelos: un revisor puede inspeccionar que repositorios y etiquetas se ofrecen a los usuarios y verificar que todos pertenecen al autor o a la libreria Ollama.
- Pruebas de integracion del cliente: el campo `tested` permite marcar entradas verificadas y no verificadas, util para pipelines de QA que comprueben la descarga e inferencia de cada modelo listado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica al repositorio en si: es un archivo JSON de tamano reducido que no requiere GPU.
- El catalogo referencia modelos externos con requisitos propios; a modo de ejemplo, la entrada de muestra del README declara `2.7 GB` en disco y `8` GB de RAM para `hf.co/GhaythMahadin/Qwen3.5-4B-GGUF:Q4_K_M`.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: depende de cada modelo referenciado, no de este repositorio.
- Opciones de despliegue del catalogo: servirlo por HTTP estatico (GitHub Pages, CDN, servidor propio) o consumirlo desde el cliente Sawti; no se contemplan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen repositorios comparables de catalogo para clientes de escritorio con esquema y reglas de validacion equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo: no puede usarse para inferencia, generacion ni ninguna tarea de IA. Cualquier expectativa en ese sentido es un error de interpretacion.
- La model card esta redactada en arabe; no se declaran idiomas soportados en los metadatos de Hugging Face.
- Dependencia de un unico mantenedor y de un esquema fijo (`schema: 1`): cambios incompatibles requeririan coordinacion con las versiones del cliente.
- El campo `hide` puede ocultar entradas de la interfaz; conviene revisar su contenido en cada actualizacion para evitar retiradas no deseadas.
- La restriccion de seguridad del cliente (solo modelos del autor o de la libreria Ollama) limita la incorporacion de modelos de terceros y puede quedar desactualizada si cambian las politicas de nombres.
- Licencia MIT: permite uso comercial y modificacion, pero sin garantias; el autor no asume responsabilidad sobre los modelos de terceros referenciados en el catalogo.
- Riesgo de alucinacion: no aplica al repositorio; si aplica a los modelos que referencia, fuera del alcance de esta ficha.
- No hay datos de benchmarks, adopcion (0 descargas, 0 likes) ni historial de versiones que permitan evaluar su madurez.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GhaythMahadin/sawti-catalog
- Repositorio de ejemplo referenciado en el catalogo: https://huggingface.co/GhaythMahadin/Qwen3.5-4B-GGUF
- Libreria Ollama (origen permitido de nombres simples): https://ollama.com/library
- No se han encontrado papers, blogs, demos ni repositorios de codigo adicionales en la informacion disponible.
