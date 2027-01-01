# ajensenwaud/Hy4.1-flash-EXL3-3.5

## Resumen

Hy4.1-flash-EXL3-3.5 es una cuantizacion comunitaria del modelo multimodal Hy4.1-flash de Tencent, publicada por el usuario ajensenwaud. El objetivo declarado es reducir el modelo original lo suficiente como para ejecutarlo en un unico Apple M5 Max con 128 GB de memoria unificada, manteniendo una ventana de contexto de 1M de tokens. No es un modelo nuevo ni un entrenamiento adicional: los pesos derivan del checkpoint original de Tencent y han sido recomprimidos con cuantizacion EXL3.

La arquitectura subyacente es un transformer de tipo Mixture of Experts (MoE) segun las etiquetas del repositorio. La cuantizacion aplica EXL3 a casi todas las matrices grandes: expertos a 3,5 bits de media (matrices de 3 y 4 bits), matrices de texto grandes y cabeza de salida a EXL3 de 4 bits, y tablas de busqueda a EXL3 de 5 bits. Embeddings, matrices pequenas, el drafter y la torre de imagen se conservan en bf16 tal como se publicaron.

Su relevancia es practica: demuestra una via para servir un MoE multimodal de gran tamano en hardware Apple Silicon con kernels EXL3 sobre las unidades tensor del M5, aunque el requisito de esa generacion de chip y de un fork no integrado de TensorFold limita fuertemente su portabilidad. El repositorio ocupa 114,0 GB, de los cuales 106 GiB son pesos efectivos y 38 GiB de tablas permanecen en SSD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base: tencent/Hy4.1-flash) con cuantizacion EXL3 |
| Parametros totales | no disponible (alcance del recuento sin verificar; no se infiere de los pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M de tokens (configurado y probado en el servidor) |
| Tipos de cuantizacion | EXL3 3,5 bits de media en expertos (matrices de 3 y 4 bits); EXL3 4 bits en matrices de texto grandes y cabeza de salida; EXL3 5 bits en tablas de busqueda; bf16 en embeddings, matrices pequenas, drafter y torre de imagen |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License 1.0 (terminos adicionales para servicios API comerciales a gran escala, seccion 10) |
| Formato de pesos | safetensors con codificacion EXL3; sin pesos MLX (existe una variante MLX4 separada) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Tencent que acepta entrada de imagen y texto (pipeline `image-text-to-text`) y genera conversacion. La model card de esta derivacion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esa informacion corresponderia a la ficha del modelo original.

La innovacion de esta version es exclusivamente de compresion. Los expertos se codifican en matrices EXL3 de 3 y 4 bits con una media de 3,5 bits; las tablas de busqueda asociadas las aporta el usuario 0xBakeer (derivadas de su paquete TandemLLM-Hy4.1-flash-EXL3-3.5) y se cuantizan a 5 bits. El resto de las matrices grandes va a 4 bits y los componentes sensibles (embeddings, cabezas de imagen, drafter) permanecen en bf16. Se incluye un drafter para decodificacion especulativa, cuya contribucion en velocidad se refleja en las mediciones del autor. Los kernels EXL3 de este paquete se ejecutan sobre las unidades tensor del M5 y requieren TensorFold 1.5.2 con un cambio no integrado en la rama `hy4-exl3-dense`.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo multimodal imagen-texto.
- Razonamiento y matematicas, con resultados medidos en GSM8K del 91 %.
- Generacion de codigo, con HumanEval del 96,2 % en la configuracion del autor.
- Comprension de imagenes en formato JPEG (requiere libjpeg-turbo 3.1.4.1) y WebP (requiere libwebp). Sin soporte de video.
- Modo "thinking" configurable; el autor advierte que con thinking desactivado y el TensorFold actual las respuestas degradan.
- Decodificacion especulativa mediante drafter incluido en el paquete.
- Ventana de contexto de 1M de tokens, con recuperacion de contexto medida (lectura de la extension hasta el 1M en 618 tok/s).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Codigo en local sobre Apple Silicon: un desarrollador con un MacBook Pro M5 Max de 128 GB puede mantener una sesion de generacion y edicion de codigo con hasta 1M de tokens de contexto, util para repositorios grandes, con 58-64 tok/s medidos hasta 512K y 62 tok/s a 1M.
- Preprocesado y analisis de documentos largos con imagenes: el pipeline imagen-texto permite extraer informacion de capturas, diagramas o PDF escaneados junto a texto extenso en una sola pasada de 1M de tokens.
- Sustitucion de API en un puesto de trabajo con requisitos de privacidad: al ejecutarse en local con pesos EXL3 no hay trafico a terceros, lo que encaja en flujos donde no se puede enviar codigo o datos a un servicio externo.
- Evaluacion comparativa de tecnicas de cuantizacion: el paquete sirve como referencia reproducible para medir la perdida de calidad de EXL3 3,5 bits frente a bf16 y a cuantizaciones MLX de 4 bits en los mismos conjuntos de prueba.
- Prototipado de agentes conversacionales multimodales: la ventana de 1M y el drafter permiten hacer pruebas de bucle agente con contexto acumulado mientras se mantienen 50-64 tok/s en respuestas cortas y generacion de codigo.
- Generacion de documentacion tecnica a partir de capturas de producto: el modelo redacta texto a partir de imagenes junto a ficheros de codigo, con 33-40 tok/s en prosa en el rango de 32K a 1M.
- Analisis de matematicas y ejercicios escolares con soporte de imagen (fotografias de enunciados), apoyandose en el 91 % de acierto en GSM8K.

## Benchmarks y rendimiento

El autor reporta resultados con thinking desactivado y decodificacion greedy, comparando su paquete con dos variantes de cuantizacion MLX del mismo modelo base. No se ha comparado contra el modelo a precision completa, que no cabe en la maquina de pruebas.

| Benchmark | Este paquete (EXL3 3,5 bits) | EXL3 expertos + MLX resto | MLX 4 bits completo |
|---|---|---|---|
| MMLU (600 preguntas) | 82,5 % | 81,8 % | 84,0 % |
| GSM8K (100) | 91 % | 94 % | 92 % |
| HumanEval (80) | 96,2 % | 95,0 % | 92,5 % |

El autor senala que las diferencias estan dentro del margen aleatorio de las muestras.

Rendimiento medido en un MacBook Pro con M5 Max (40 nucleos GPU) y 128 GB, greedy, una conversacion, thinking desactivado, servidor configurado a 1M:

| Contexto | Codigo | Respuesta corta | Prosa | Drafter desactivado | Lectura de la extension hasta ese punto |
|---|---|---|---|---|---|
| 32K | 64 tok/s | 51 tok/s | 36 tok/s | 27 tok/s | 772 tok/s |
| 128K | 64 | 47 | 40 | 26 | 728 |
| 256K | 59 | 48 | 36 | 27 | 683 |
| 512K | 58 | 40 | 34 | 26 | 654 |
| 1M | 62 | 50 | 33 | 27 | 618 |

Memoria tango al cargar: 85,9 GiB con imagenes activas y contexto de 1M.

## Requisitos de hardware

- Equipo recomendado y unico probado: MacBook Pro con Apple M5 Max de 40 nucleos GPU y 128 GB de memoria unificada.
- Procesador: requiere un M5, porque los kernels EXL3 se apoyan en sus unidades tensor. Otros chip no se han probado, y el autor no da datos para GPU NVIDIA.
- Memoria: 85,9 GiB de pico inmediatamente despues de la carga con imagenes y 1M de contexto. El repo declara 106 GiB de pesos, de los cuales 38 GiB de tablas permanecen en SSD y no se cargan enteramente en RAM.
- Almacenamiento: 114 GB de repositorio; la planificacion debe cubrir la descarga completa mas margen.
- Software: TensorFold 1.5.2 con el parche `hy4-exl3-dense` del fork de ajensenwaud (no integrado en la rama principal); libjpeg-turbo 3.1.4.1 para JPEG y libwebp para WebP.
- Despliegue: receta `hy41flash-m5` del autor, que compila el motor y arranca el modelo. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Throughput observado: 33-64 tok/s en generacion y 618-772 tok/s de lectura de contexto segun la longitud, con el drafter activo; 26-27 tok/s con el drafter desactivado.
- Contexto de 1M: viable segun las mediciones, con caida moderada de velocidad en prosa (36 a 33 tok/s y 36 a 40 tok/s segun el modo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Hy4.1-flash-EXL3-3.5 (este) | no disponible | 1M | Tencent Hy License 1.0 | EXL3 3,5 bits en expertos; solo M5 Max |
| Hy4.1-flash-EXL3-3.5-MLX4 | no disponible | 1M | Tencent Hy License 1.0 | Mismo base, MLX alrededor de los expertos; MMLU 81,8 %, GSM8K 94 %, HumanEval 95,0 % |
| Variante MLX 4 bits completa | no disponible | 1M | Tencent Hy License 1.0 | MMLU 84,0 %, GSM8K 92 %, HumanEval 92,5 % |
| tencent/Hy4.1-flash (original) | no disponible | no disponible en esta informacion | Tencent Hy License 1.0 | Modelo base sin cuantizar; no cabe en la maquina de pruebas |

Los tres paquetes cuantizados rinden de forma equivalente dentro del margen de los conjuntos de evaluacion usados. La comparacion con modelos de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Hardware restringido: los kernels EXL3 requieren Apple M5; el unico equipo probado es un MacBook Pro con M5 Max (40 nucleos GPU) y 128 GB. No hay datos de rendimiento en GPU NVIDIA ni en chip anteriores.
- Dependencia de un parche no integrado de TensorFold (`hy4-exl3-dense`); sin el, el flujo descrito no funciona.
- Modo thinking: con thinking desactivado, TensorFold sigue pidiendo razonamiento al modelo y las respuestas se degradan; el arreglo es el pull request #11640 de TensorFold, no fusionado.
- Sin soporte de video; las imagenes JPEG exigen libjpeg-turbo 3.1.4.1 y las WebP libwebp.
- Calidad no verificada frente al modelo a precision completa: el autor reconoce que no pudo ejecutar el bf16 en su maquina. Los benchmarks tienen muestras pequenas (MMLU 600, GSM8K 100, HumanEval 80), por lo que diferencias de 1-3 puntos no son significativas.
- Idiomas soportados no publicados: no hay informacion de multilingue.
- Licencia: Tencent Hy License 1.0, con terminos adicionales en la seccion 10 para servicios API comerciales a gran escala; revisar antes de uso comercial. El paquete no esta hecho ni respaldado por Tencent.
- Los pesos difieren de los originales; el fichero `NOTICE` documenta los cambios. Cualquier traza de auditoria debe apuntar a esta derivacion.
- Riesgo de alucinacion y sesgos: no hay evaluacion especifica publicada para esta cuantizacion; los sesgos del modelo base se heredan sin medicion.
- Repositorio recien creado, con 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ajensenwaud/Hy4.1-flash-EXL3-3.5
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Licencia del base: https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE
- Variante MLX4: https://huggingface.co/ajensenwaud/Hy4.1-flash-EXL3-3.5-MLX4
- Tablas EXL3 de 0xBakeer: https://huggingface.co/0xBakeer/TandemLLM-Hy4.1-flash-EXL3-3.5
- Receta de ejecucion: https://github.com/ajensenwaud/hy41flash-m5
- Fork de TensorFold con el parche: https://github.com/ajensenwaud/TensorFold/tree/hy4-exl3-dense
- Pull request de TensorFold para el modo thinking: https://github.com/ashhart/TensorFold/pull/11640
