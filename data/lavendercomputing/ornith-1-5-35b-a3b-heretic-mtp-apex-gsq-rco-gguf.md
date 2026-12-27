# lavendercomputing/Ornith-1.5-35B-A3B-Heretic-MTP-APEX-GSQ-RCO-GGUF

## Resumen

Ornith-1.5-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por ornith-ai, con aproximadamente 35 000 millones de parametros totales y unos 3000 millones activos por token, y una ventana de contexto de 262 144 tokens. Segun la model card, se construye sobre Qwen3.5/Gemma4 mediante preentrenamiento continuado y auto-mejora por refuerzo, y se comporta como modelo de razonamiento: sus turnos de asistente se abren con una cadena de pensamiento delimitada por etiquetas think y emite bloques de llamada a herramientas para function calling.

La ficha corresponde a una receta de cuantizacion comunitaria publicada por lavendercomputing, no al modelo original del proveedor. El punto de partida es una version "abliterated" (sin direccion de rechazo) generada con la herramienta automatica Heretic v1.4.0 y cuantizada a unos 5,29 bpw, sobre la que se aplica una escalera de precision mixta por tensor de estilo GSQ-RCO para llama.cpp. El resultado son cuatro builds GGUF de 2 y 3 bits (entre 2,33 y 3,50 bpw), un cabezal MTP de borrador separado para decodificacion especulativa y un proyector de vision en BF16 que habilita la entrada de imagenes.

Su relevancia practica es doble: permite ejecutar un MoE de 35B con contexto de 262K en hardware de consumo gracias a la compresion selectiva de los expertos enrutados, y ofrece una via de acceso a un modelo multimodal con comportamiento de rechazo atenuado, algo que el repositorio del proveedor no distribuye en BF16 ni abliterado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre Qwen3.5/Gemma4, con bloque MTP embebido |
| Parametros totales | ~35B (segun la model card; el recuento de parametros del repo no esta verificado) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 262 144 tokens |
| Tipos de cuantizacion | GGUF IQ2_XXS (2,33 bpw), IQ2_S (2,50 bpw), IQ3_XXS (3,01 bpw), IQ3_S (3,50 bpw); cabezal MTP en Q6_K (6,58 bpw); atencion Q5_K/Q6_K, embeddings y head Q5_K/Q6_K/Q8_0, expertos compartidos Q6_K/Q8_0, normas y sesgos en fp32 |
| Idiomas soportados | No disponible (el campo de idiomas del repo aparece vacio; la ascendencia Qwen3.5/Gemma4 apunta a cobertura multilingue, pero no se documenta) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF, con proyector multimodal `mmproj` en BF16 y borrador MTP separado |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas de mezcla de expertos: los expertos enrutados concentran el 93 % de los parametros y, por tanto, absorbieron la mayor parte de la compresion en la receta de cuantizacion, mientras que las matrices de atencion, los embeddings, el head y los expertos compartidos mantienen precisiones mas altas. El modelo incluye un bloque MTP (multi-token prediction) en `blk.40` que puede usarse como borrador para decodificacion especulativa, ya sea embebido en el propio GGUF o extraido a un archivo Q6_K independiente de 673 MiB. El proyector de vision es el componente que convierte el pipeline en `image-text-to-text`.

Segun la model card, el entrenamiento del modelo vendor combina preentrenamiento continuado sobre Qwen3.5/Gemma4 con auto-mejora por refuerzo; no se documenta el numero de tokens, la composicion del dataset ni si se empleo RLHF o DPO de forma explicita. La modificacion comunitaria es una abliteration sin entrenamiento: Heretic estima la direccion de rechazo en el espacio de activaciones y la proyecta fuera de determinadas matrices de pesos, validando el resultado con una bateria de pruebas de comportamiento; solo se altera una fraccion pequena de los pesos. La cuantizacion es de segunda generacion, porque el maestro abliterado solo existe a ~5,29 bpw y no en BF16, lo que introduce una perdida adicional de calidad frente a una hipotetica cuantizacion hecha directamente desde el maestro de precision completa. La matriz de importancia proviene de `gbuzhf/Ornith-1.5-35B-A3B-Abliterated-MTP-UD-APEX-GGUF` y cubre aproximadamente 733 matrices 2-D significativas; el bloque MTP no tiene filas en ella y se cuantiza por regla de tipo.

## Capacidades

- Generacion de texto con cadena de razonamiento explicita (etiquetas think) en los turnos del asistente.
- Razonamiento de varios pasos y auto-mejora iterativa dentro de una misma respuesta.
- Llamada a herramientas y funciones mediante bloques de llamada a herramientas.
- Entrada multimodal de imagen y texto a traves del proyector `mmproj` en BF16.
- Ventana de contexto de 262 144 tokens, adecuada para documentos largos y conversaciones multi-turno extensas.
- Decodificacion especulativa con el cabezal MTP, embebido o en archivo separado.
- Comportamiento de rechazo atenuado por abliteration, segun la model card.
- Generacion de codigo y matematicas: no disponible de forma explicita en la informacion proporcionada, aunque es esperable por la ascendencia Qwen3.5/Gemma4.

## Casos de uso

- Analisis de repositorios y documentos extensos: la ventana de 262 144 tokens permite cargar ficheros de configuracion, logs o especificaciones completas en una sola pasada sin troceado agresivo, algo poco frecuente en modelos de 35B.
- Asistentes de programacion en local: con function calling nativo y el modo de razonamiento activado, el modelo puede invocar herramientas de edicion, ejecucion de pruebas o consulta de documentacion desde un IDE sin enviar codigo a la nube.
- Automatizacion de agentes multi-paso: la emision de bloques de llamada a herramientas y la cadena de razonamiento permiten orquestar tareas encadenadas, por ejemplo extraer datos de una imagen, consultar una API y redactar un informe.
- Atencion al cliente con politicas personalizadas: la abliteration elimina la direccion de rechazo, de modo que el operador define las restricciones mediante prompt de sistema en lugar de depender de los filtros del proveedor, util en dominios regulados donde hay que controlar el texto exacto de las respuestas.
- Procesamiento de documentos escaneados o capturas: el proyector de vision en BF16 admite entradas de imagen, por lo que el modelo puede transcribir, resumir o extraer campos de facturas, formularios y pantallas.
- Inferencia en estaciones de trabajo sin GPU de datacenter: los builds de 2 y 3 bits (9,43 a 14,87 GiB) caben en tarjetas de consumo de 16-24 GB, lo que permite desplegar un MoE de 35B con contexto largo en equipos de desarrollo.
- Generacion asistida con decodificacion especulativa: usando el borrador Q6_K de 673 MiB junto con el build IQ2_XXS, que elimina el bloque MTP embebido, se reduce el coste por token en escenarios de generacion larga.
- Evaluacion comparativa de modelos abliterated: util para investigadores que miden el impacto de la abliteration y de la cuantizacion de segunda generacion sobre el rendimiento del razonamiento, al existir el repositorio del proveedor sin modificar como referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache): IQ2_XXS 9,43 GiB, IQ2_S 10,34 GiB, IQ3_XXS 12,76 GiB, IQ3_S 14,87 GiB; el cabezal MTP separado suma 673 MiB y el proyector de vision 861 MiB.
- El KV cache a 262 144 tokens puede superar ampliamente el tamano de los pesos; no se dispone de cifras oficiales de memoria por token de contexto.
- GPU recomendadas: no disponibles en la informacion proporcionada. La model card menciona H100/H200 como hardware de referencia de los motores GSQ/RCO originales, no de estos equivalentes GGUF.
- Cabe en GPU de consumo: por tamano de pesos, los builds de 2 y 3 bits encajan en tarjetas de 16 GB (IQ2_XXS y IQ2_S) y de 24 GB (los cuatro, con margen para contexto moderado). No se especifican modelos concretos.
- Opciones de despliegue: llama.cpp es el destino declarado; el formato GGUF es compatible con derivados habituales como Ollama o servidores compatibles con llama.cpp. No se mencionan vLLM ni TGI, que no consumen GGUF de forma nativa.
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion especulativa con el borrador MTP Q6_K esta soportada por diseno, pero sin cifras publicadas.
- El build IQ2_XXS requiere el archivo `Q6_K-MTP-draft.gguf` para usar decodificacion especulativa; el IQ2_S conserva el bloque MTP embebido en Q8_0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-Heretic-MTP-APEX-GSQ-RCO (esta ficha) | ~35B totales / ~3B activos | 262 144 | Sin benchmarks publicados | Apache-2.0 | GGUF 2-3 bits, cuantizacion de segunda generacion |
| ornith-ai/Ornith-1.5-35B-A3B | ~35B totales / ~3B activos | 262 144 | Sin benchmarks publicados | Apache-2.0 | Peso original del proveedor, sin abliteration |
| SC117/Ornith-1.5-35B-A3B-Heretic-MTP-APEX-GGUF | ~35B totales / ~3B activos | 262 144 | Sin benchmarks publicados | Apache-2.0 | GGUF abliterado a ~5,29 bpw, mayor fidelidad |
| gbuzhf/Ornith-1.5-35B-A3B-Abliterated-MTP-UD-APEX-GGUF | ~35B totales / ~3B activos | 262 144 | Sin benchmarks publicados | Apache-2.0 | GGUF abliterado con matriz de importancia |

No se han identificado modelos de otra familia comparables en la informacion proporcionada; las alternativas listadas son cuantizaciones del mismo modelo original. La comparacion de rendimiento frente a otros MoE de tamano similar (por ejemplo, modelos de ~30-35B con ~3B activos) no esta disponible.

## Limitaciones y advertencias

- La abliteration elimina la direccion de rechazo: el modelo puede producir contenido que antes bloqueaba, sin filtros de seguridad del proveedor. En produccion requiere politicas de moderacion propias.
- La cuantizacion es de segunda generacion (abliteration sobre maestro de ~5,29 bpw, y luego 2-3 bits): la model card reconoce perdida de calidad frente a una cuantizacion hecha desde BF16.
- Los builds de 2 bits comprimen el 93 % de los parametros (expertos enrutados) a IQ2_XXS/IQ2_XS/IQ2_S; se espera degradacion en tareas sensibles a precision, sin mediciones publicadas.
- Riesgo de alucinacion: no disponible en la informacion proporcionada, aunque es un modelo de razonamiento con cadena de pensamiento, lo que no elimina fabricaciones.
- El bloque MTP embebido se elimina en IQ2_XXS, por lo que la decodificacion especulativa exige cargar un archivo adicional; su omision degrada el throughput pero no la correccion.
- El bloque MTP no tiene filas en la matriz de importancia y se cuantiza por regla de tipo, no por importancia.
- Idiomas soportados no documentados: no hay garantia de calidad multilingue fuera de los idiomas de la ascendencia Qwen3.5/Gemma4.
- La vision depende de cargar el `mmproj` BF16 de 861 MiB; sin el, el modelo funciona solo como texto.
- Licencia Apache-2.0 declarada, pero la model card enlaza la licencia del modelo original: conviene verificar los terminos del proveedor antes de un uso comercial.
- El alcance del recuento de parametros del repositorio no esta verificado; no deben inferirse tamanos de pesos ni VRAM a partir del mismo.
- Los motores GSQ/RCO originales no son reproducibles bit a bit en GGUF (solo emiten `compressed-tensors` para HF y requieren kernels sm_90+); estos builds son equivalentes, no clones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lavendercomputing/Ornith-1.5-35B-A3B-Heretic-MTP-APEX-GSQ-RCO-GGUF
- Modelo original del proveedor: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Repositorio GGUF del proveedor: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-GGUF
- Fuente abliterada (SC117, tier I-Quality): https://huggingface.co/SC117/Ornith-1.5-35B-A3B-Heretic-MTP-APEX-GGUF
- Matriz de importancia: https://huggingface.co/gbuzhf/Ornith-1.5-35B-A3B-Abliterated-MTP-UD-APEX-GGUF
- Herramienta Heretic: https://github.com/p-e-w/heretic
- Licencia: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B/blob/main/LICENSE
- Papers referenciados en los tags del repositorio: arxiv:2604.18556 y arxiv:2605.00649 (enlaces a arXiv no disponibles en la informacion proporcionada)
