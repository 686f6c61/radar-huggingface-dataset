# korat-org/Korat-SCAIL-2

## Resumen

Korat-SCAIL-2 es un repositorio de Hugging Face publicado por la organizacion korat-org que contiene los pesos del modelo SCAIL-2 de zai-org (a su vez derivado de Wan 2.1 del equipo Wan) recodificados en el formato propietario sin perdidas de Korat. No se trata de un modelo entrenado desde cero ni de un fine-tuning convencional: la model card indica que los tensores originales se han re-codificado para ocupar menos espacio sin redondeo ni descarte de informacion, de modo que Korat puede reconstruir cada byte del fichero de origen.

El unico artefacto descrito es `wan2.1_14B_SCAIL_2_int8_convrot.safetensors.korat`, que corresponde al fichero `wan2.1_14B_SCAIL_2_int8_convrot.safetensors` de Comfy-Org/SCAIL-2, de 16,65 GB y con un SHA-256 documentado. Por el nombre del fichero y la trazabilidad hacia Wan 2.1 cabe inferir que se trata de un modelo de difusion para generacion de video de aproximadamente 14B parametros en cuantizacion int8, aunque la model card no describe arquitectura, contexto ni capacidades.

Su relevancia es acotada y muy especifica: el repositorio solo es util si se va a usar la herramienta Korat, que descarga y descodifica estos ficheros automaticamente dentro de sus flujos de trabajo. Ningun otro programa lee el formato `.korat`. Las busquedas web asociadas al nombre devuelven exclusivamente referencias a la raza de gato korat, sin informacion tecnica adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para video (inferido del origen Wan 2.1 / SCAIL-2); no detallada en la model card |
| Parametros totales | No disponible (el fichero se denomina `14B`; no confirmado en la documentacion) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (`int8_convrot`), segun el nombre del fichero de origen |
| Idiomas soportados | No disponible |
| Licencia | MIT (modelo base SCAIL-2); el origen Wan 2.1 se distribuye bajo Apache 2.0 |
| Formato de pesos | `.korat` (recodificacion sin perdidas de un `.safetensors` de 16,65 GB) |

## Arquitectura y entrenamiento

La model card no aporta informacion sobre la arquitectura ni sobre el proceso de entrenamiento. Los unicos datos disponibles son indirectos: el repositorio deriva de `zai-org/SCAIL-2`, que a su vez se construye sobre Wan 2.1 del equipo Wan (licencia Apache 2.0), y el fichero convertido se corresponde con `wan2.1_14B_SCAIL_2_int8_convrot.safetensors`, publicado por Comfy-Org dentro de la coleccion diffusion_models de SCAIL-2. El sufijo `convrot` y la cuantizacion int8 sugieren una cuantizacion de pesos con rotacion para modelos de difusion, pero no hay documentacion que lo confirme.

Lo unico que describe con precision la model card es la transformacion aplicada: los numeros de los tensores originales se han re-codificado en el formato de Korat para reducir el tamano en disco. Se afirma explicitamente que no se ha redondeado ni eliminado nada y que la descodificacion devuelve la totalidad de los bytes originales, verificables mediante el SHA-256 `a2114c18a811243185f103765cd5004b61652141aa55a9016d3bdceebceb5ac0`. No se documentan datos de entrenamiento, tokens, dataset, RLHF ni DPO, ni innovaciones tecnicas propias del modelo.

## Capacidades

- Almacenamiento y distribucion comprimida sin perdidas de los pesos de SCAIL-2 en formato `.korat`.
- Descarga y descodificacion automatica por parte de la herramienta Korat cuando un flujo de trabajo la requiere.
- Verificacion de integridad mediante el SHA-256 del fichero original documentado en la model card.
- Capacidades de generacion de video del modelo subyacente: no disponibles en la informacion proporcionada.
- Soporte de tool calling, function calling o agentes: no disponible.
- Capacidades multilingues: no disponibles.
- Modos especiales (thinking, vision, audio): no disponibles.

## Casos de uso

- Flujos de trabajo con Korat para generacion de video: el fichero se descarga y descodifica de forma automatica al ejecutar un workflow que necesite el modelo de difusion SCAIL-2, sin intervencion manual.
- Ahorro de espacio en disco y de ancho de banda: al almacenar el equivalente a 16,65 GB en un formato recodificado sin perdidas, se reduce el espacio ocupado manteniendo la reconstruccion exacta del original.
- Replicacion reproducible de inferencia: la descodificacion devuelve los bytes originales, por lo que los resultados obtenidos con el fichero `.korat` deben coincidir con los del `.safetensors` de Comfy-Org, verificables por SHA-256.
- Archivado a largo plazo de pesos de modelos de difusion: la naturaleza sin perdidas del formato permite conservar una copia compacta y auditable del modelo de origen.
- Distribucion interna de modelos en equipos con Korat: un unico artefacto en el repositorio de Hugging Face sirve como fuente para todos los nodos que ejecuten la herramienta.
- Integracion en pipelines con verificacion de integridad: el hash del original publicado en la model card permite automatizar comprobaciones de que el fichero descodificado es identico al de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El fichero de origen ocupa 16,65 GB en int8, por lo que cabe esperar requisitos de VRAM del orden de esa cifra para cargarlo en memoria, aunque no esta confirmado.
- GPU recomendadas: no disponibles. Por el tamano del artefacto, GPUs de gama alta con 24 GB o mas (RTX 4090, A100, H100) serian las candidatas habituales para modelos de este tamano, sin confirmacion documental.
- Ajuste en GPU de consumo: no disponible.
- Opciones de despliegue: la model card indica que solo Korat lee este formato; no se mencionan vLLM, llama.cpp, Ollama ni TGI. Los flujos de trabajo de Korat descargan el fichero por si mismos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Korat-SCAIL-2 | No disponible (fichero etiquetado 14B) | No disponible | `.korat` (solo Korat) | MIT | Hugging Face, 0 descargas |
| SCAIL-2 (zai-org) | No disponible | No disponible | No disponible | MIT | Hugging Face |
| wan2.1_14B_SCAIL_2_int8_convrot (Comfy-Org) | No disponible (etiqueta 14B) | No disponible | `.safetensors` | Apache 2.0 (Wan 2.1) / MIT (SCAIL-2) | Hugging Face, 16,65 GB |
| Wan 2.1 (equipo Wan) | No disponible | No disponible | No disponible | Apache 2.0 | No disponible en la informacion proporcionada |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El formato `.korat` solo lo lee la herramienta Korat: no es compatible con ComfyUI, diffusers ni otros programas de inferencia sin conversion previa.
- La model card no documenta arquitectura, idiomas, contexto ni rendimiento; cualquier evaluacion tecnica del modelo subyacente debe hacerse a partir de la documentacion de SCAIL-2 y de Wan 2.1.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso ni validacion por parte de la comunidad.
- Las busquedas web sobre el nombre devuelven solo referencias a la raza de gato korat; no hay articulos tecnicos, papers ni demos asociados.
- La licencia declarada es MIT, pero el modelo de origen Wan 2.1 esta bajo Apache 2.0: conviene revisar ambas condiciones antes de un uso comercial, especialmente las del componente Wan 2.1.
- No se puede garantizar que el fichero proporcione resultados identicos a los del repositorio de Comfy-Org mas alla de la afirmacion del autor sobre la reconstruccion exacta; la verificacion debe hacerse comprobando el SHA-256 publicado.
- Al ser un modelo de difusion para video derivado de Wan 2.1, hereda los sesgos y riesgos propios de generacion generativa de imagenes y video, aunque no estan documentados en esta model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/korat-org/Korat-SCAIL-2
- Modelo base SCAIL-2: https://huggingface.co/zai-org/SCAIL-2
- Fichero de origen en Comfy-Org: https://huggingface.co/Comfy-Org/SCAIL-2/resolve/main/diffusion_models/wan2.1_14B_SCAIL_2_int8_convrot.safetensors
- Repositorio de la herramienta Korat: https://github.com/catblob-hash/Korat
