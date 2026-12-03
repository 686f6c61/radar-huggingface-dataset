# MarxistLeninist/agi-counts

## Resumen

agi-counts es un repositorio publicado en Hugging Face por el usuario MarxistLeninist bajo el identificador `MarxistLeninist/agi-counts`. La model card lo presenta como un "research report" acompanado de codigo de reproduccion y benchmarks, con un checkpoint descargable denominado CNT1 alojado en GitHub en lugar de en Hugging Face. No se trata, por tanto, de un modelo con pesos publicados directamente en el hub, sino de un paquete de investigacion cuyo artefacto principal (el checkpoint) reside en un repositorio externo.

La informacion disponible es extremadamente limitada: no se declara pipeline, licencia, idiomas, arquitectura, numero de parametros ni longitud de contexto. El repositorio no registra descargas ni likes en el momento de la consulta, y las unicas fechas disponibles son las de creacion y actualizacion (3 de diciembre de 2026), separadas por apenas 36 segundos, lo que sugiere una publicacion automatizada o de prueba.

Por todo ello, esta ficha debe interpretarse como una descripcion del artefacto tal y como se presenta publicamente, no como una evaluacion tecnica del modelo. Cualquier dato de arquitectura, entrenamiento o rendimiento requeriria consultar el informe de investigacion y el checkpoint referenciados, que no forman parte de la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (checkpoint CNT1 alojado en GitHub, formato no especificado) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en la model card ni en los metadatos de Hugging Face. El unico indicio es la referencia a un "research report" ubicado en `releases/attention-2026-12-03/README.md`, cuyo nombre sugiere una publicacion de investigacion sobre mecanismos de atencion, pero el contenido de dicho informe no forma parte de la informacion disponible.

Tampoco hay datos sobre el corpus de entrenamiento, el numero de tokens procesados, la composicion del dataset ni sobre tecnicas de alineacion como RLHF o DPO. El checkpoint se denomina CNT1 y se distribuye a traves de GitHub con checksums de verificacion, lo que indica cierto cuidado en la integridad de la distribucion, pero no aporta informacion sobre el proceso de entrenamiento.

## Capacidades

- No se han documentado capacidades especificas en la informacion disponible.
- No consta soporte de tool calling ni function calling.
- No consta soporte de agentes ni de razonamiento multi-paso.
- No consta informacion sobre capacidades multilingues.
- No consta la existencia de modos especiales (thinking, vision, audio u otros).
- El unico elemento funcional identificable es la existencia de un checkpoint descargable (CNT1) y codigo de reproduccion de benchmarks.

## Casos de uso

- Reproduccion de investigacion: el repositorio incluye codigo de reproduccion y benchmarks, por lo que su uso principal declarado es permitir a otros investigadores replicar los resultados del informe asociado.
- Auditoria de artefactos: la presencia de checksums en GitHub permite verificar la integridad del checkpoint CNT1 antes de su uso en entornos controlados.
- Estudio de mecanismos de atencion: el nombre del release (`attention-2026-12-03`) sugiere que el material puede servir para analizar variantes de atencion, aunque esto no se confirma en la informacion disponible.
- Docencia y formacion: el par informe + codigo puede emplearse como material de estudio de metodologia de evaluacion de modelos.
- Evaluacion comparativa interna: si el checkpoint resulta funcional, podria integrarse en pipelines internos de evaluacion, siempre que se verifique previamente su licencia y comportamiento.
- Archivado y preservacion: al estar los pesos fuera del hub y con verificacion criptografica, el repositorio puede usarse como ejemplo de practicas de distribucion reproducible de artefactos de investigacion.

En todos los casos, la ausencia de licencia, idiomas y especificaciones impide recomendar su uso en produccion o en aplicaciones orientadas a usuarios finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la existencia de benchmarks dentro del informe de investigacion, pero sus cifras no se incluyen en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (se desconoce el tamano del modelo).
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; no se especifica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La ausencia de parametros, contexto, licencia y benchmarks impide establecer una comparacion significativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de licencia declarada: no puede determinarse si el uso comercial esta permitido; debe considerarse no apto para produccion hasta aclararlo.
- Pesos no alojados en Hugging Face: el checkpoint CNT1 se distribuye desde GitHub, lo que anade un paso de verificacion manual y un riesgo de disponibilidad si el repositorio externo cambia.
- Falta de documentacion tecnica: sin arquitectura, parametros ni contexto, es imposible estimar requisitos de hardware o comportamiento esperado.
- Riesgo de integridad: aunque se ofrecen checksums, la verificacion depende de que el usuario los compruebe manualmente; no hay firma ni procedencia verificable en el hub.
- Actividad minima: cero descargas y cero likes, con creacion y actualizacion separadas por 36 segundos, lo que sugiere ausencia de validacion por parte de la comunidad.
- Riesgo de alucinacion y sesgos: no evaluable con la informacion disponible.
- Posible contenido de investigacion no auditado: el nombre del autor y del repositorio no implican respaldo institucional; debe tratarse como material de terceros sin revisar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MarxistLeninist/agi-counts
- Informe de investigacion y codigo de reproduccion (referenciado en la model card): `releases/attention-2026-12-03/README.md` dentro del repositorio
- Checkpoint CNT1 y checksums en GitHub: https://github.com/Marxist-Leninist/agi-counts/tree/49610d5e8aa69420460307c35367857bf2a47db4/releases/attention-2026-12-03/checkpoints
