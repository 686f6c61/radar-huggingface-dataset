# caslca/quillfern-catalog

## Resumen

quillfern-catalog no es un modelo de inteligencia artificial, sino un repositorio de artefactos criptograficos publicado por el usuario caslca en Hugging Face. Contiene un fichero `catalog.json` que enumera repositorios, revisiones fijadas y hashes de ficheros, acompanado de `catalog.json.sig`, una firma Ed25519 calculada sobre los bytes exactos del catalogo. La aplicacion de escritorio que lo consume verifica esa firma con una clave publica embebida antes de aceptar el contenido.

El proposito del repositorio es servir como mecanismo de integridad y autenticidad para una aplicacion de escritorio que descarga modelos fijados a revisiones concretas. Al firmar el catalogo, el autor garantiza que la lista de revisiones y hashes no ha sido alterada en transito ni en reposo, lo que mitiga ataques de sustitucion de artefactos o de redireccion a revisiones maliciosas.

La relevancia de esta ficha es acotada: no hay pesos, no hay arquitectura, no hay tokenizador ni configuracion de inferencia. Cualquier evaluacion de capacidades, rendimiento o requisitos de hardware carece de sentido para este artefacto. Los datos disponibles se limitan a metadatos del repositorio (fechas de creacion y actualizacion, ausencia de descargas y likes) y a la descripcion textual de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo) |
| Parametros totales | no disponible (no es un modelo) |
| Parametros activos | no disponible (no es un modelo) |
| Longitud de contexto | no disponible (no es un modelo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible; el repositorio contiene `catalog.json` y `catalog.json.sig` |

## Arquitectura y entrenamiento

No aplica. El repositorio no contiene un modelo entrenado ni artefactos de aprendizaje automatico. Su "arquitectura" funcional es un par de ficheros: un catalogo JSON con repositorios, revisiones y hashes, y una firma Ed25519 sobre los bytes exactos de ese catalogo. La verificacion se realiza en la aplicacion cliente con una clave publica embebida, lo que implica un esquema de confianza de clave unica: la integridad depende de que esa clave publica no sea sustituida en el binario de la aplicacion.

No hay datos de entrenamiento, tokens procesados, composicion de dataset, RLHF, DPO ni innovaciones de inferencia como decodificacion especulativa o atencion lineal. El unico mecanismo criptografico citado es la firma Ed25519, que aporta autenticidad e integridad, no confidencialidad.

## Capacidades

- No genera texto, no razona, no escribe codigo ni resuelve matematicas.
- No soporta tool calling ni function calling en el sentido de un modelo de lenguaje.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues.
- No dispone de modo thinking, vision ni audio.
- Su unica funcion es actuar como lista firmada de revisiones y hashes para una aplicacion de escritorio.

## Casos de uso

- Verificacion de integridad en una aplicacion de escritorio: la app descarga `catalog.json` y `catalog.json.sig`, valida la firma Ed25519 con su clave publica embebida y solo entonces acepta la lista de revisiones y hashes.
- Fijado de revisiones de modelos: el catalogo permite que la aplicacion instale siempre la misma revision de cada repositorio, evitando que una actualizacion aguas arriba cambie el comportamiento sin control.
- Deteccion de sustitucion de artefactos: si un intermediario o un espejo altera un fichero, el hash del catalogo no coincide y la aplicacion rechaza la descarga.
- Distribucion de actualizaciones controladas: el autor puede publicar un nuevo catalogo firmado cuando quiera promover revisiones, y los clientes lo aceptan solo si la firma es valida.
- Auditoria de dependencias: un tercero puede inspeccionar el catalogo para conocer que revisiones y hashes consume la aplicacion, sin necesidad de ejecutarla.
- Reproducibilidad en entornos de investigacion: al fijar revisiones y hashes, se documenta exactamente que artefactos se usaron en un despliegue concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene un modelo evaluable.

## Requisitos de hardware

- VRAM para inferencia: no aplica; no hay modelo que cargar.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI. El consumo se limita a descargar y verificar dos ficheros de texto.
- Latencia y throughput: no disponibles; la unica operacion relevante es la verificacion de una firma Ed25519, cuyo coste es despreciable frente a cualquier inferencia.

## Comparativa con modelos similares

No disponible. No existen modelos comparables porque el artefacto no es un modelo. Como referencia conceptual, se aproxima a otros repositorios de catalogos firmados o manifiestos de dependencias, pero no se dispone de datos de comparacion en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo: no debe evaluarse ni desplegarse como tal.
- La licencia no esta declarada, lo que impide determinar si su uso comercial o su redistribucion estan permitidos.
- La seguridad depende de la clave publica embebida en la aplicacion cliente; si esa clave se compromete o se sustituye, la verificacion deja de aportar garantias.
- La firma cubre integridad y autenticidad del catalogo, no la seguridad de los artefactos referenciados: un hash correcto no implica que el contenido sea benigno.
- No hay informacion sobre el proceso de custodia de la clave privada de firma ni sobre rotacion de claves.
- El repositorio muestra 0 descargas y 0 likes, y no hay pipeline, idiomas ni licencia declarados; la trazabilidad externa es practicamente nula.
- Las fechas de creacion (2026-10-16) y actualizacion (2026-10-30) figuran en los metadatos; conviene tratarlas con cautela si se usan para auditoria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/caslca/quillfern-catalog
- No se han encontrado otros enlaces (papers, blogs, repositorios de codigo o demos) en la informacion disponible.
