# Fran363/miu-alma-core-q4km

## Resumen

miu-alma-core-q4km es un repositorio de Hugging Face publicado por el usuario Fran363 que contiene un unico archivo de pesos en formato GGUF, denominado `alma_core_q4km.gguf`, de 2.318.919.264 bytes (aproximadamente 2,3 GB). Segun la model card, se trata de un respaldo verificado de un modelo llamado ALMA, con fecha de junio de 2026, migrado desde Google Drive el 16 de diciembre de 2026, e incluye hashes md5 y sha256 para verificacion de integridad.

Los metadatos del Hub indican 3.821.079.552 parametros de pesos completos, lo que situa al modelo en la categoria de aproximadamente 3,8 mil millones de parametros, con cuantizacion Q4_K_M segun el nombre del archivo. La model card no describe arquitectura, datos de entrenamiento, capacidades ni licencia, por lo que la mayor parte de la informacion tecnica necesaria para evaluar el modelo no esta disponible.

Su relevancia es limitada: el repositorio no registra descargas ni likes, no incluye documentacion tecnica y no especifica licencia ni idiomas. Se trata, por tanto, de un artefacto de respaldo personal mas que de una publicacion de modelo lista para evaluacion o uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 3.821.079.552 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (inferido del nombre del archivo `alma_core_q4km.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (`alma_core_q4km.gguf`, 2.318.919.264 bytes) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en la model card ni en los metadatos del Hub. El unico dato estructural disponible es el numero de parametros (3.821.079.552) y el formato de distribucion (GGUF cuantizado en Q4_K_M), lo que sugiere un modelo denso de aproximadamente 3,8B de parametros, aunque no se confirma que no sea una arquitectura MoE ni se detalla el tipo de bloque (transformer, SSM o hibrido).

Tampoco hay datos sobre el corpus de entrenamiento, el numero de tokens procesados, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La model card se limita a documentar el proceso de respaldo (fecha de origen junio de 2026, migracion desde Drive el 2026-12-16) y los hashes de verificacion: md5 `5bb29ef2beca9c67cb871e0c9cb333f4` y sha256 `08949c45e10037cad253f7855f8702b3375229fe803c9d70b0810d8739151d03`.

## Capacidades

- Generacion de texto conversacional: la etiqueta `conversational` del Hub sugiere un uso orientado a dialogo, aunque no se documentan detalles.
- Razonamiento, codigo, matematicas, vision o audio: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas no esta informado).
- Modo de razonamiento extendido (etiquetas think) u otras capacidades especiales: no disponible.

## Casos de uso

- Evaluacion local de un modelo GGUF de ~3,8B en Q4_K_M: el archivo puede cargarse con llama.cpp u Ollama para probar generacion de texto en un equipo de sobremesa, dado su tamano de 2,3 GB.
- Pruebas de integracion con endpoints compatibles: la etiqueta `endpoints_compatible` indica que el repositorio esta pensado para servirse mediante una API compatible con el esquema de endpoints del Hub, util para validar pipelines de inferencia.
- Verificacion de integridad de artefactos: los hashes md5 y sha256 publicados permiten comprobar que una copia local coincide con el respaldo original, un caso de uso de gestion de artefactos mas que de inferencia.
- Experimentacion conversacional en entornos aislados: la etiqueta `conversational` permite usarlo como base para prototipos de chat, siempre que se valide manualmente la calidad de las respuestas.
- Benchmarking comparativo de cuantizaciones: al disponer de un unico archivo Q4_K_M, puede servir como referencia para medir latencia y consumo de VRAM en GPU consumer frente a otras cuantizaciones del mismo modelo base, si se obtuvieran.
- Archivo y preservacion: el proposito declarado en la model card es el respaldo verificado de un modelo de junio de 2026, por lo que su uso principal documentado es la conservacion del artefacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con la cuantizacion Q4_K_M de 2,3 GB, mas overhead de contexto y buffers de ejecucion (estimacion basada en el tamano del archivo, no en datos publicados).
- GPU recomendadas: no disponible. Por tamano, el modelo cabe en GPU consumer con 4 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060), aunque no hay datos oficiales que lo confirmen.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 4 GB de VRAM; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama y servidores compatibles con GGUF; la etiqueta `endpoints_compatible` sugiere soporte para endpoints del Hub. No se documenta soporte de vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| miu-alma-core-q4km | 3.821.079.552 | no disponible | no disponible | GGUF (Q4_K_M) | Repositorio de respaldo personal, 0 descargas |
| Alternativas de ~3-4B en GGUF | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa fiable con modelos de la misma categoria: faltan datos de contexto, licencia, rendimiento y documentacion tecnica del modelo evaluado, y no se ha proporcionado informacion sobre alternativas concretas.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: no se especifican arquitectura, datos de entrenamiento, contexto ni capacidades, lo que impide evaluar su calidad de forma rigurosa.
- Licencia no disponible: no puede determinarse si el uso comercial esta permitido; en la practica, debe tratarse como no apto para produccion hasta que el autor aclare la licencia.
- Idiomas no informados: se desconoce que lenguas soporta y con que calidad.
- Riesgo de alucinacion: no cuantificado; sin benchmarks ni evaluaciones publicadas no hay evidencia de fiabilidad.
- Sesgos conocidos: no disponible.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin senales de mantenimiento ni soporte de la comunidad.
- Origen personal: la model card indica que es un respaldo migrado desde Drive, no una publicacion oficial de un laboratorio, por lo que la procedencia del modelo base no esta verificada mas alla de los hashes.
- Uso en produccion: desaconsejado sin una evaluacion previa propia y sin aclaracion de licencia y procedencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Fran363/miu-alma-core-q4km
- Archivo de pesos: `alma_core_q4km.gguf` (2.318.919.264 bytes), disponible en el repositorio anterior
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
