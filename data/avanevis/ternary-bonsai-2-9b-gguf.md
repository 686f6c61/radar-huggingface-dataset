# avanevis/ternary-bonsai-2-9b-gguf

## Resumen

Ternary Bonsai 2 9B GGUF es una distribucion cuantizada en formato GGUF del modelo Qwen3.5-9B, producida por Prism ML, Inc. mediante su herramienta Bonsai y redistribuida por AvaNevis como copia sin modificaciones. El archivo concreto que aloja este repositorio es `Ternary-Bonsai-2-9B-Q2_0.gguf`, un unico fichero de 2.556.640.128 bytes (aproximadamente 2,38 GiB) con cuantizacion ternaria de 2 bits (Q2_0) sobre 8.953.803.264 parametros.

El modelo resuelve el problema de ejecutar un LLM de ~9.000 millones de parametros en dispositivos con memoria muy limitada, reduciendo el peso a 2,6 GB de repositorio frente a los ~18 GB que ocuparia un checkpoint en FP16. AvaNevis lo emplea en su aplicacion para resumir grabaciones y responder preguntas sobre ellas en local, sin conexion.

Su relevancia es practica: demuestra que un modelo base de Qwen, con licencia Apache 2.0 en toda la cadena (Qwen3.5-9B de Alibaba Cloud y la derivacion de Prism ML), puede distribuirse como GGUF Q2_0 verificable por SHA-256 y ejecutarse en hardware de consumo. No obstante, se trata de una copia de custodia, no de un desarrollo propio de AvaNevis, y el repositorio publica unicamente un fichero, no el repositorio original completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-9B), no se detalla la configuracion interna | 
| Parametros totales | 8.953.803.264 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria con cuantizacion Q2_0, en formato GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero unico `Ternary-Bonsai-2-9B-Q2_0.gguf`) |

## Arquitectura y entrenamiento

La model card de esta copia no documenta la arquitectura interna, los datos de entrenamiento ni el procedimiento de alineacion del modelo. Lo unico verificable es que la base es Qwen/Qwen3.5-9B, un modelo de ~8,95 mil millones de parametros, y que Prism ML ha aplicado su proceso "Bonsai" para producir una version cuantizada en ternario (Q2_0) empaquetada en GGUF.

La innovacion destacable es la compresion a 2 bits con valores ternarios, que se ha realizado sobre pesos de Qwen3.5-9B sin reentrenamiento declarado y que conserva la licencia Apache 2.0. No hay informacion sobre numero de tokens de entrenamiento, composicion del dataset, RLHF, DPO ni tecnicas de decodificacion especulativa; el `NOTICE.txt` original menciona un "draft model" que no forma parte de esta copia.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Resumen de grabaciones y respuesta a preguntas sobre el contenido, segun el uso declarado por AvaNevis.
- Ejecucion en dispositivo ("on the device"), es decir, inferencia local sin depender de la nube.
- Hereda las capacidades del modelo base Qwen3.5-9B, aunque la cuantizacion ternaria puede degradarlas; no se detallan.
- Soporte de tool calling, agentes, razonamiento multi-paso y capacidades multilingues: no disponible en la informacion proporcionada.
- Compatibilidad con endpoints (`endpoints_compatible` en los metadatos del Hub).

## Casos de uso

- Resumen de grabaciones en dispositivo: es el caso explicitamente previsto por el autor redistribuidor; el modelo ocupa ~2,4 GiB, lo que permite cargarlo en portatiles o equipos de sobremesa junto a la aplicacion de transcripcion y resumir actas o reuniones sin subir audio a un servidor.
- Preguntas y respuestas sobre un corpus propio: indexar transcripciones o documentos y consultarlos en local con un modelo de ~9.000 millones de parametros, manteniendo los datos en la maquina.
- Asistentes personales offline: agentes conversacionales que deben funcionar sin red y con presupuesto de memoria bajo (por ejemplo, portatiles con 8 GB de RAM).
- Prototipado rapido con llama.cpp: al ser GGUF, permite evaluar un modelo de 9B en una estacion de trabajo antes de invertir en despliegues con cuantizacion menor o mayor precision.
- Distribucion verificable en entornos regulados: el repositorio publica tamano y SHA-256 del fichero, de modo que un equipo puede auditar que el binario descargado coincide exactamente con el publicado.
- Generacion de texto en aplicaciones de escritorio o moviles con recursos limitados: la cuantizacion ternaria Q2_0 reduce el espacio en disco y el ancho de banda de lectura, lo que ayuda en arranques en frio y en almacenamiento escaso.
- Custodia de dependencias: al ser una copia replicada del repositorio de Prism ML, sirve como espejo para pipelines que no pueden depender de un unico origen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra medicion, ni del modelo ternario ni de su base Qwen3.5-9B.

## Requisitos de hardware

- VRAM/RAM para inferencia: el fichero GGUF pesa 2.556.640.128 bytes (~2,38 GiB); se debe anadir la memoria de la cache KV, que no se puede calcular sin la longitud de contexto y el numero de capas, datos no disponibles.
- GPU recomendadas: no disponible. Con ~2,4 GiB de pesos, cualquier GPU con 4 GB o mas de VRAM deberia poder alojar los parametros, aunque el rendimiento no se documenta.
- GPU de consumo: si cabe en tarjetas consumer con 4-8 GB de VRAM (por ejemplo, RTX 3050, RTX 3060, RTX 4060); no hay confirmacion del autor.
- Despliegue: al ser GGUF, es compatible con llama.cpp, Ollama y servidores basados en GGUF; los tags del Hub indican `endpoints_compatible`. No se menciona soporte de vLLM ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| avanevis/ternary-bonsai-2-9b-gguf | 8.953.803.264 | no disponible | Apache 2.0 | GGUF Q2_0 (ternario) | Copia sin cambios de prism-ml/Ternary-Bonsai-2-9B-gguf |
| prism-ml/Ternary-Bonsai-2-9B-gguf | 9B (derivado de Qwen3.5-9B) | no disponible | Apache 2.0 | GGUF | Repositorio original, con `NOTICE.txt` y modelo draft mencionado; no se detalla su contenido |
| Qwen/Qwen3.5-9B | ~9B | no disponible | Apache 2.0 | no disponible | Modelo base de Alibaba Cloud; sin cuantizar |

No se dispone de datos de rendimiento comparado entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion ternaria Q2_0 (2 bits) puede degradar la calidad frente al modelo base Qwen3.5-9B; no se publican evaluaciones que cuantifiquen esa perdida.
- No hay informacion sobre sesgos, idiomas soportados ni longitud de contexto, por lo que no se puede valorar su comportamiento multilingue.
- Riesgo de alucinacion inherente a los modelos de generacion de texto; no se documentan mitigaciones.
- El repositorio contiene un unico fichero, no el repositorio original completo; el `NOTICE.txt` menciona un draft model ausente en esta copia.
- El modelo pertenece a Prism ML y Qwen; AvaNevis no lo respalda ni lo mantiene, y solo lo replica. Para nuevas versiones hay que acudir al repositorio original.
- Licencia Apache 2.0: permite uso comercial, pero exige conservar `LICENSE` y `NOTICE.txt` y atribuir correctamente a Prism ML y Alibaba Cloud.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia: no hay historial de uso ni validacion comunitaria.
- Existen dos commits de diferencia en las fechas de creacion y actualizacion (2026-12-30T03:05:05Z y 03:05:14Z), por lo que la copia es muy reciente y no ha sido contrastada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/avanevis/ternary-bonsai-2-9b-gguf
- Repositorio original: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf
- Commit copiado: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf/tree/82265ccc78ddaac4700286a35e9badcc32376dd9
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Sitio del redistribuidor: https://avanevis.com
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
