# mecattaf/Maple-Preview-Bonaire-Prepared

## Resumen

Maple Preview Bonaire Prepared es un artefacto de preservacion de pesos, no un modelo listo para inferencia. Lo publica el usuario mecattaf y deriva del checkpoint cuantizado deepgrove/maple-preview-GGUF, concretamente de la variante `maple-preview-TQ1_0-head-Q4_K.gguf` (4.984.016.416 bytes, SHA256 `54016e4d...93872`). El repositorio empaqueta el GGUF original completo en un formato reversible propio denominado `BONAIRE-PREPARED-WEIGHTS-1`, pensado para la GPU Liverpool de la PlayStation 4 original de 2013 y para la cadena de herramientas gfx704 de la arquitectura Bonaire.

El objetivo declarado es la conservacion bit a bit: la preparacion verifica la reconstruccion de cada tensor, la cabecera y metadatos originales, los huecos de alineacion y el ultimo byte del fichero fuente. No se trata de un reentrenamiento ni de una nueva cuantizacion. La model card es explicita: `contains_weights: true`, `inference_supported: false` y `console_qualified: false`. No se aporta ningun comando de inferencia ejecutable en PS4.

Su relevancia es, por tanto, archivistica e investigadora: documenta la procedencia exacta de un modelo cuantizado y su empaquetado para una plataforma de consola concreta, con manifiestos, indices y sumas de verificacion. Para un desarrollador que busque un modelo desplegable, este repositorio no es el punto de partida; para quien estudie formatos de pesos o la portabilidad a hardware de consola, si lo es.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el artefacto preserva tensores de un GGUF; la model card no describe la arquitectura del modelo subyacente) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (la model card menciona enrutamiento MoE en el modelo subyacente, sin cifras) |
| Longitud de contexto | no disponible (se cita un "16K validation floor" como criterio de admision en tiempo de ejecucion, no como contexto del modelo) |
| Tipos de cuantizacion | TQ1_0 (codec propio de Maple, distinto de PTQ1_0 de Prism); la variante incluye cabecera Q4_K; se preservan los codecs publicados sin recuantizar |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos del modelo, declarada por DeepGrove); el codigo de ingenieria de Bonaire es GPL-3.0 y se mantiene separado |
| Formato de pesos | `BONAIRE-PREPARED-WEIGHTS-1` (`weights.bin`, `weights.index.json` con indice `BNR-WEIGHT-IDX-1`, `source.header.bin`, `source.padding.bin`, `manifest.json`); origen GGUF |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo Maple Preview subyacente mas alla de dos indicios: la model card menciona enrutamiento MoE y atencion como componentes que requieren su propio proveedor y validacion numerica, y el nombre del fichero fuente incluye una cabecera Q4_K junto al codec TQ1_0. No se detallan numero de capas, dimensiones ocultas, cabezas de atencion ni composicion del dataset de entrenamiento.

Lo que si esta documentado es el proceso de preparacion. Cada variante se genera desde un commit fijado del repositorio fuente (`f5466f918e0c50cdb9d4d47a6f35813509a42a30`) y se verifica reconstruyendo el GGUF completo: todos los tensores, metadatos y cabecera originales, huecos de alineacion y byte final. Las matrices PTQ1_0 pueden usar un layout de preparacion de 64 filas ya comprobado, mientras que el codec TQ1_0 de Maple tiene su propio interleave. Cualquier importacion de convencion o de fila de cabecera se aplica solo si esta explicitamente ligada en el indice. Cada variante incluye un `verification.json` con el resultado real de reconstruccion y los hashes de las herramientas empleadas. El commit exacto de la fuente Bonaire y el cierre de herramientas se registran en `engine-source.json`.

## Capacidades

- Preservacion reversible de pesos: reconstruccion verificada del GGUF original completo, byte a byte, incluidos metadatos y padding.
- Trazabilidad de procedencia: hashes SHA256 por variante, manifiestos que ligan los cuatro payloads y `checksums.json` en la raiz que cubre todos los ficheros subidos excepto el mismo.
- Verificacion en el host de preparacion mediante `python3 packages/prepare_weights.py verify /ruta/absoluta/a/variante`.
- Integracion prevista (no incluida) de grafo ejecutable, tokenizer y plantilla de chat: la model card indica que siguen siendo necesarios.
- Compatibilidad declarada con la cadena gfx704 de Bonaire y la GPU Liverpool de PS4 de 2013, sin afirmaciones de ejecucion real.
- No soporta inferencia tal cual: `inference_supported: false`.
- No incluye implementacion de tokenizer: los bytes retenidos del tokenizer no constituyen una implementacion.
- No soporta tool calling, agentes ni capacidades multimodales en este paquete.

## Casos de uso

- Archivo y preservacion a largo plazo: el repositorio permite reconstruir el GGUF fuente de forma verificable pasados los anos, con hashes y manifiestos que detectan cualquier corrupcion o alteracion del artefacto.
- Auditoria de cadena de suministro de modelos: un equipo puede comprobar que un checkpoint cuantizado publicado corresponde exactamente a los bytes declarados por el autor original, usando `verification.json` y `checksums.json`.
- Investigacion de formatos de pesos: sirve como caso de estudio de un formato de empaquetado disenado para separar payload de pesos, cabecera, padding y metadatos en ficheros independientes.
- Desarrollo de proveedores de inferencia para codecs propietarios: quien implemente soporte para TQ1_0 o para el enrutamiento MoE del modelo subyacente dispone aqui de los tensores exactos y del layout documentado para validar numericamente su kernel.
- Portabilidad a hardware de consola: util como referencia para ingenieros que trabajen en la cadena gfx704 de Bonaire y necesiten los pesos en el layout de preparacion, sabiendo que la calificacion por consola queda pendiente.
- Docencia sobre cuantizacion: el contraste explicito entre TQ1_0 y PTQ1_0, y entre preservar codecs publicados y recuantizar, es material didactico concreto sobre las decisiones de empaquetado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card renuncia expresamente a cualquier afirmacion de throughput, comportamiento termico, ajuste de memoria o ejecucion en consola original. Solo se cita, como criterio de admision en tiempo de ejecucion, un umbral de validacion de 16K, KV en FP16 y estado recurrente en FP32, junto con las puertas de refrigeracion, memoria y recuperacion de cada unidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el paquete no soporta inferencia.
- GPU objetivo declarada: GPU Liverpool de la PlayStation 4 original (2013) mediante la cadena de herramientas gfx704 de Bonaire.
- GPU recomendadas para el flujo de preparacion y verificacion: no se especifican; la verificacion se ejecuta en el host de preparacion con Python 3.
- Ajuste en GPU de consumo: no disponible.
- Opciones de despliegue: ninguna incluida. La model card indica que faltan grafo ejecutable, tokenizer, plantilla de chat, comprobaciones numericas de extremo a extremo y calificacion por consola. El indice offline `BNR-WEIGHT-IDX-1` no sustituye al indice ejecutable `BNR-MODEL-IDX-1`.
- Latencia y throughput: no disponibles; no se emite ninguna afirmacion al respecto.
- Almacenamiento: el repositorio ocupa 5.0 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maple Preview Bonaire Prepared (este) | no disponible | no disponible | BONAIRE-PREPARED-WEIGHTS-1 (origen GGUF) | MIT (pesos) | Repositorio de preservacion, sin inferencia |
| deepgrove/maple-preview-GGUF (fuente) | no disponible | no disponible | GGUF (TQ1_0, cabecera Q4_K) | MIT | Pesos cuantizados publicados |
| Prism (codec PTQ1_0) | no disponible | no disponible | PTQ1_0 | no disponible | Citado solo como referencia de codec distinto |

No se dispone de datos de rendimiento ni de parametros del modelo subyacente para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es ejecutable: `inference_supported: false`; no se incluye ningun comando de inferencia listo para usar en PS4.
- No esta calificado por consola: `console_qualified: false`; la calificacion por consola sigue pendiente.
- Faltan componentes esenciales: grafo ejecutable completo, implementacion de tokenizer, integracion de plantilla de chat y comprobaciones numericas de extremo a extremo.
- El codec TQ1_0 de Maple es distinto de PTQ1_0 de Prism; su enrutamiento MoE, atencion y grafo ejecutable requieren proveedor propio y validacion numerica independiente.
- Los candidatos a kernel offline son artefactos separados; las auditorias de recursos rechazadas no se convierten en kernels ejecutables dentro de este paquete.
- El indice offline no puede sustituir al indice ejecutable `BNR-MODEL-IDX-1`.
- Los bytes retenidos del tokenizer no constituyen una implementacion de tokenizer.
- Riesgo de confusion: el nombre puede sugerir un modelo desplegable cuando es un artefacto de preparacion offline.
- Licencia: los pesos conservan la MIT de DeepGrove, con la licencia exacta de la revision `ac1ddd79d2b5cb4406f5d2bebdf95406ce505a07` retenida como `LICENSE.model.txt`; el codigo de ingenieria de Bonaire es GPL-3.0 y se mantiene separado, lo que condiciona la redistribucion conjunta.
- Sesgos, alucinacion y limitaciones idiomaticas del modelo subyacente: no documentados en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mecattaf/Maple-Preview-Bonaire-Prepared
- Modelo base (GGUF): https://huggingface.co/deepgrove/maple-preview-GGUF/tree/f5466f918e0c50cdb9d4d47a6f35813509a42a30
- Codigo de Bonaire: https://github.com/mecattaf/bonaire-engine
