# FaustianDeal/Hy4.1-flash-EXL3-2.5bpw-Protected-K8

## Resumen
Hy4.1-flash-EXL3-2.5bpw-Protected-K8 es una cuantizacion en formato EXL3 (ExLlamaV3) del modelo multimodal tencent/Hy4.1-flash, publicada por el usuario FaustianDeal. Se trata de un derivado de terceros, sin reentrenamiento ni modificaciones de alineacion a nivel de pesos: el autor solo convierte, cuantiza y repaqueta los pesos a partir de la revision BF16 e08355106a4203e212bc512c809912a28d2509ff del modelo original.

El modelo esta etiquetado como image-text-to-text, por lo que conserva la capacidad de vision del modelo base, con la vision cuantizada a 6 bits. La receta aplica 2.5 bits por peso (bpw) a los expertos enrutados y 3.5 bpw a la red protegida, atencion y expertos compartidos, con una cabeza de salida en H6 y una calibracion de 250 filas x 2048 tokens. El presupuesto efectivo solicitado de la receta es de 2.536 bpw (los metadatos compilados lo redondean a 2.54), lo que reduce de forma agresiva el peso del tronco a 48,68 GiB repartidos en siete shards.

Es relevante porque demuestra una cuantizacion muy agresiva (por debajo de 3 bpw) de un modelo de gran tamano con vision y una tabla Engram independiente, permitiendo ejecutarlo en GPUs de 96 GB como la RTX PRO 6000 Blackwell cuando el modelo en BF16 no cabria. No obstante, la evaluacion publicada por el autor se limita a pruebas de humo, no a una equivalencia completa con BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: tencent/Hy4.1-flash; el derivado conserva los metadatos arquitectonicos originales sin DFly2.1) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; la tabla Engram tiene 660.006.416 filas de 96 dimensiones) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 122.880 tokens probado con un unico slot y KV cache Q8 |
| Tipos de cuantizacion | EXL3 (exllamav3): 2.5 bpw en expertos enrutados, 3.5 bpw en red protegida/atencion/expertos compartidos, cabeza de salida H6, vision a 6 bits; Engram en variantes K8 y K6 |
| Idiomas soportados | No disponible |
| Licencia | Otra: tencent-hy-license (Tencent Hy License, Version 1.0, con terminos comerciales adicionales) |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

Peso en disco y memoria: tronco con vision 48,68 GiB (siete shards); Engram K8 de 60,24 GiB en la rama principal; pesos combinados 108,92 GiB. La rama K6 sustituye solo la tabla Engram por una de 45,49 GiB, ahorrando 14,75 GiB en RAM de sistema o almacenamiento. Tamano total del repositorio: 116,9 GB. Ambas tablas conservan las mismas 660.006.416 filas con 96 dimensiones.

## Arquitectura y entrenamiento
El modelo es una cuantizacion EXL3 de tencent/Hy4.1-flash. Segun la model card del derivado, los pesos proceden de una revision BF16 concreta, aplicando una receta diferenciada por bloques: los expertos enrutados se cuantizan a 2.5 bpw y la red protegida, la atencion y los expertos compartidos a 3.5 bpw, con la cabeza de salida en H6 y la torre de vision en 6 bits. La calibracion uso 250 filas de 2048 tokens.

La arquitectura base de Hy4.1-flash no se detalla en la informacion disponible (solo se confirma que conserva los metadatos arquitectonicos originales, incluye componentes de vision y una tabla Engram independiente de gran tamano). Se omiten los tensores DFly2.1 y no se incluyen pesos de drafter; el componente de borrador debe permanecer deshabilitado salvo que se aporte un drafter compatible verificado por separado. No se ha aplicado fine-tuning ni modificaciones de alineacion a nivel de pesos: es estrictamente una conversion y repaquetado.

El autor verifico 255.354 tensores indexados en los siete shards del tronco y 20 tensores Engram independientes por variante, con comprobaciones de cabecera, forma, desfase e indice. La prueba de humo se realizo con la variante K6 en una RTX PRO 6000 Blackwell de 96 GB y 96 GB de RAM de sistema, con EXL3 1.7.5 y TabbyAPI, KV cache Q8, contexto unico de 122.880 tokens y el Engram en RAM.

## Capacidades
- Generacion de texto conversacional, con la plantilla de chat y configuracion de generacion originales incluidas.
- Razonamiento y generacion de codigo: no hay datos cuantitativos proporcionados, pero el modelo base es un modelo de chat/instruccion.
- Vision (pipeline image-text-to-text): la torre de vision se conserva cuantizada a 6 bits; paso una prueba visual de cuadrado rojo / circulo azul.
- Soporte de function calling / tool calling: paso una prueba de llamada a funcion en la verificacion del autor.
- Uso en modo contexto largo: soporta un unico slot de hasta 122.880 tokens con KV cache Q8.
- Componente Engram de memoria/conocimiento indexado (tabla de 660 millones de filas x 96 dimensiones) en variante K8 o K6.
- No se confirma soporte multilingue (idiomas no disponibles en la informacion).

## Casos de uso
- Atencion al cliente con vision: el modelo puede procesar capturas, fotos de soporte o documentos junto con texto para resolver incidencias multimodales, apoyandose en su ventana de hasta 122.880 tokens para mantener historicos largos.
- Analisis de documentos e imagenes en pipelines internos: al ser un modelo image-text-to-text, es adecuado para extraccion y resumen de contenido visual combinados con texto en tareas de backoffice.
- Generacion y revision de codigo con function calling: la capacidad de tool calling verificada permite integrarlo en flujos donde el modelo invoca funciones de build, busqueda o consulta en repositorios dentro de un pipeline CI/CD.
- Asistentes conversacionales de contexto largo: la ventana de 122.880 tokens con KV cache Q8 permite agentes multi-turno que manejan expedientes o sesiones extensas sin truncar.
- Investigacion sobre cuantizacion agresiva (2.5 bpw): es un caso de estudio practico para evaluar la degradacion de calidad de EXL3 por debajo de 3 bpw en modelos grandes con vision y Engram.
- Despliegue en servidores con GPU de 96 GB: escenarios donde el modelo BF16 no cabe pero la cuantizacion en EXL3 si, aunque sea con Engram en RAM (K6 reduce 14,75 GiB frente a K8).
- Prototipos de agentes con memoria indexada: la tabla Engram en variante K6 puede residir en RAM, permitiendo consultar conocimiento indexado sin ocupar VRAM.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

Unicos datos de rendimiento del autor (pruebas de humo, no benchmarks de calidad): la variante K6 en RTX PRO 6000 Blackwell de 96 GB con 96 GB de RAM, EXL3 1.7.5/TabbyAPI y KV cache Q8 alcanzo 40,6 tokens/s en prosa en caliente con 122.880 tokens de contexto y el Engram en RAM. Paso una prueba visual (cuadrado rojo / circulo azul) y una prueba de function calling. El autor advierte explicitamente de que estas pruebas no equivalen a la calidad del BF16 ni son mediciones en la variante K8.

## Requisitos de hardware
- VRAM estimada: tronco (con vision) 48,68 GiB en GPU; los 108,92 GiB combinados incluyen el Engram de 60,24 GiB (K8) o 45,49 GiB (K6) que puede mantenerse en RAM de sistema. Con la variante K6 y Engram en RAM, el autor uso una GPU de 96 GB.
- GPU recomendadas: RTX PRO 6000 Blackwell 96 GB (contexto de prueba del autor); GPUs de 80 GB como A100 80 GB o H100 80 GB son compatibles con el tronco de 48,68 GiB mas KV cache, aunque no estan verificadas en la model card.
- GPU de consumo: los 48,68 GiB del tronco exceden la VRAM de las consumer habituales (RTX 4090 24 GB, 5090 32 GB); no cabe en consumer GPU de forma completa. Seria necesaria una configuracion multi-GPU o reducir contexto/streaming, no verificado por el autor.
- RAM de sistema: el Engram K8 requiere 60,24 GiB y el K6 45,49 GiB si se carga en RAM; el ejemplo del autor uso 96 GB totales de RAM. Como alternativa, el autor menciona streaming del Engram desde SSD.
- Opciones de despliegue: EXL3 1.7.5 con TabbyAPI (verificado); se recomienda una version compatible de ExLlamaV3/TabbyAPI. Configuracion sugerida: vision activada, modo draft deshabilitado, KV cache Q8, un unico slot de contexto y ngram_ram activado si hay RAM suficiente.
- Latencia y throughput: 40,6 tokens/s en prosa en caliente (K6, RTX PRO 6000, contexto 122.880, Engram en RAM). Latencia no disponible. Una version nativa 1.7.6 mostro mejoria de velocidad con drafter, pero sin paridad greedy exacta demostrada.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Tamano de pesos | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Hy4.1-flash EXL3 2.5bpw Protected K8 (este) | EXL3 2.5/3.5 bpw | 108,92 GiB (K8) / 94,17 GiB (K6) | Probado 122.880 tokens | Si (6 bits) | Tencent Hy License 1.0 | Hugging Face, libreria exllamav3 |
| Hy4.1-flash EXL3 2.5bpw Protected K6 (misma repo, rama K6) | EXL3, tronco identico | 94,17 GiB combinados | Probado 122.880 tokens | Si (6 bits) | Tencent Hy License 1.0 | Rama K6 de la misma repo |
| tencent/Hy4.1-flash (base) | BF16 | No disponible | No disponible | Si | Tencent Hy License 1.0 | Hugging Face revision e0835510... |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos sobre otros modelos de la misma categoria (mismos parametros o misma tarea) en la informacion proporcionada; la comparativa se limita al modelo base y a las variantes de esta cuantizacion.

## Limitaciones y advertencias
- La evaluacion se limita a pruebas de humo; no hay equivalencia documentada con BF16 ni benchmark amplio de calidad. La cuantizacion a 2.5 bpw puede degradar el rendimiento en tareas complejas.
- La tabla Engram es independiente y de gran tamano (60,24 GiB K8 / 45,49 GiB K6); sin RAM suficiente puede necesitar contexto reducido o streaming desde SSD.
- Las mediciones de throughput publicadas son de la variante K6 con 96 GB de RAM; no hay mediciones de la variante K8 de la rama principal.
- El componente de borrador DFly2.1 no esta incluido: debe permanecer deshabilitado salvo que se aporte un drafter compatible verificado; no esta demostrada la paridad greedy exacta con el drafter piloto.
- No mezclar ficheros de distintas revisiones al descargar; hay que bajar la revision completa seleccionada.
- No se tienen datos de sesgos, idiomas ni alucinaciones; al ser una cuantizacion derivada y sin alineacion adicional, todos los sesgos del modelo base se heredan.
- Riesgo de alucinacion presente como en cualquier modelo de lenguaje; en tareas con vision y contexto muy largo no hay datos de fiabilidad.
- Restricciones de licencia: Tencent Hy License, Version 1.0, con terminos comerciales adicionales; deben revisarse LICENSE y NOTICE antes de cualquier uso comercial. El modelo base es de Tencent y el checkpoint original permanece sin cambios.
- El modelo no ha sido fine-tuneado ni re-alineado por el autor de la cuantizacion; cualquier cambio de comportamiento respecto al base se limita al efecto de la cuantizacion.

## Enlaces
- Hugging Face: https://huggingface.co/FaustianDeal/Hy4.1-flash-EXL3-2.5bpw-Protected-K8
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash (revision BF16 e08355106a4203e212bc512c809912a28d2509ff)
- Licencia: archivo LICENSE y NOTICE dentro de la repo (Tencent Hy License, Version 1.0)
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
