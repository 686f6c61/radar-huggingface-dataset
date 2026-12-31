# killameep/Qwen4-35B-A3B-OBLITERATED-GSQ-RCO-Q4_K_S-GGUF

## Resumen

Qwen4-35B-A3B-OBLITERATED-GSQ-RCO-Q4_K_S-GGUF es una cuantizacion GGUF de 4 bits (Q4_K_S, 20,9 GB) de Qwen4-35B-A3B-OBLITERATED, la variante "abliterated" (sin rechazos) de Qwen4-35B-A3B creada por OBLITERATUS. El modelo base es un transformer de tipo Mixture of Experts (MoE) de 35.000 millones de parametros totales con 3.000 millones activos por token, y conserva las capacidades multimodales (entrada de imagen), el tool calling y la decodificacion especulativa MTP del modelo original.

La particularidad de esta publicacion de killameep es el metodo de construccion: parte del archivo Q4_K_S de ISTA-DASLab (layout GSQ-RCO) y solo sustituye los 93 tensores que OBLITERATUS modifico respecto al modelo original (911 tensores en total), manteniendo los otros 818 byte a byte identicos al archivo de ISTA. Los 93 tensores modificados se recuantizan desde los pesos BF16 con matriz de importancia de Unsloth, no con calibracion GSQ completa.

Es relevante porque permite ejecutar en llama.cpp un modelo MoE de 35B con vision y tool calling en un presupuesto de VRAM de unos 21 GB, a costa de un segundo archivo obligatorio: una tabla de n-gramas de 21,8 GB que reside en RAM del sistema. El repositorio es de creacion muy reciente (31 de diciembre de 2026), con 0 descargas y 0 likes, y las pruebas declaradas por el autor son parciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en transformer, con capa MTP (multi-token prediction) y torre de vision |
| Parametros totales | 35B (denominacion del modelo base, Qwen4-35B-A3B) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | Hasta 1M segun las pruebas del autor; el ejemplo de ejecucion usa -c 32768 |
| Tipos de cuantizacion | Q4_K_S para el grueso de pesos; los 93 tensores modificados en Q8_0 (68), IQ4_XS (15), Q4_K (9) y Q6_K (1) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en dos archivos; requiere tabla n-gram Q8_0 aparte (21,8 GB) |
| Tamano del repositorio | 20,9 GB |
| Tamano del archivo del modelo | 20,9 GB (Q4_K_S) |
| Pipeline de Hugging Face | image-text-to-text |

## Arquitectura y entrenamiento

No hay informacion proporcionada sobre los datos de entrenamiento del modelo base Qwen4-35B-A3B (numero de tokens, composicion del dataset, si hubo RLHF o DPO). Lo que si se conoce es que es un MoE con 35B de parametros totales y 3B activos, con cabecera MTP para decodificacion especulativa integrada en los propios pesos (el autor indica que el archivo incluye la capa MTP) y soporte de entrada de imagen mediante un archivo mmproj independiente.

El proceso de construccion de esta cuantizacion es el dato tecnico diferencial. OBLITERATUS modifico 93 de los 911 tensores del modelo base (la lista esta en el archivo `changed-tensors.txt` del repositorio). Esos 93 tensores se cuantizaron desde BF16 a los mismos tipos que usa el archivo Q4_K_S de ISTA-DASLab, empleando la matriz de importancia de Unsloth, y se insertaron en una copia del archivo de ISTA. Los otros 818 tensores (aproximadamente el 80 % de los datos, incluida la capa MTP) son identicos byte a byte al archivo de ISTA. El autor advierte explicitamente de que los 93 tensores modificados usan cuantizacion imatrix ordinaria y no GSQ, por lo que no se trata de una calibracion GSQ completa del modelo modificado. La "abliteration" de OBLITERATUS se limita a eliminar rechazos; en 12 prompts de prueba con el modo thinking desactivado, 1 siguio rehusando.

## Capacidades

- Generacion de texto en ingles y, presumiblemente, multilingue, aunque los idiomas soportados no estan detallados.
- Razonamiento con modo thinking (el autor recomienda sampling con thinking activado: temperature 0.7, top_p 0.95, min_p 0.08, top_k 0).
- Codigo y generacion de texto tecnico; no hay evaluaciones publicadas en benchmarks para confirmarlo.
- Vision: entrada de imagen a traves de archivo `--mmproj` (por ejemplo `mmproj-BF16.0.gguf` del repositorio IQ3_XXS de PersonneAdmin).
- Tool calling / function calling, mediante modo jinja de llama-server (`--jinja`).
- Decodificacion especulativa MTP mediante `--spec-type draft-mtp --spec-draft-n-max 2`.
- Contexto muy largo: el autor declara pruebas con 1M de tokens en 2 x RTX 3090.
- Capacidad de "uncensored": OBLITERATUS elimino en gran medida los rechazos, lo que elimina las barreras de seguridad habituales.

## Casos de uso

- Asistentes de desarrollo local sin censura: el modelo puede integrarse en un flujo de trabajo de programacion via llama-server con tool calling y contexto largo para leer repositorios completos, al precio de requerir la tabla n-gram en RAM.
- Procesamiento de documentos con imagenes: al soportar entrada de imagen con mmproj, es adecuado para extraer estructura de capturas, formularios o diagramas combinados con texto en un mismo prompt.
- Analisis de corpus extensos en una sola pasada: con ventana declarada de hasta 1M de tokens, permite resumir o buscar en documentacion larga sin trocear, siempre que la GPU disponga de VRAM suficiente para el contexto.
- Generacion de codigo en pipelines de automatizacion: la combinacion de tool calling (`--jinja`) y decodificacion MTP permite tareas de edicion y llamadas a herramientas con latencia reducida (285 tok/s declarados en configuracion especifica).
- Investigacion sobre seguridad y alineacion: al ser una variante abliterated con taxones de rechazo medidos (11 de 12 prompts sin rechazo), sirve como objeto de estudio de comportamiento adversarial y mitigaciones.
- Prototipado de agentes multi-paso en hardware consumer de gama alta: 2 x RTX 3090 con 48 GB permiten 8 slots concurrentes segun el autor, adecuado para pruebas de agentes con varios hilos.
- Despliegue en entornos sin conexion a API: al ser GGUF y Apache 2.0, puede ejecutarse en llama.cpp completamente offline en infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente "Benchmarks: Not run" en su tabla de comprobaciones y remite a la model card de OBLITERATUS para los numeros del modelo base. Como unicos datos de rendimiento hay una medicion de throughput: aproximadamente 285 tok/s en un solo flujo, en 2 x RTX 3090 con MTP, usando una compilacion personalizada de llama.cpp (el autor advierte de que en la version estandar de llama.cpp la velocidad puede diferir).

## Requisitos de hardware

- VRAM: aproximadamente 21 GB para el archivo Q4_K_S, mas el espacio del contexto y el archivo de vision (mmproj).
- RAM del sistema: aproximadamente 22 GB para la tabla n-gramas Q8_0, que el autor senala que permanece en la CPU. Sin esta tabla no se puede ejecutar el modelo porque es el segundo archivo del split.
- Configuracion probada: 2 x RTX 3090 (48 GB), con 1M de contexto, 8 slots y vision, ocupando unos 21,5 GB de VRAM y 22 GB de RAM.
- Una sola tarjeta de 24 GB: no probado; el autor anticipa un encaje ajustado con contexto corto.
- Menos de 24 GB: no probado; sugiere descargar capas a CPU o usar una compilacion menor (IQ3_XXS de 15,5 GB o Q3_K de 16,6 GB en otros repositorios).
- Opciones de despliegue: llama.cpp (llama-server con `-ngl 99 -fa on --jinja -ot per_layer_token_embd=CPU --spec-type draft-mtp --spec-draft-n-max 2`). Otras herramientas (Ollama, vLLM, TGI) no se mencionan en la informacion disponible.
- Throughput: alrededor de 285 tok/s en un solo flujo en 2 x RTX 3090 con MTP y llama.cpp modificado. Latencia no disponible.
- Advertencia de despliegue: el autor no ha probado llama.cpp estandar, y la tabla n-gramas Q8_0 no esta probada con este archivo concreto (las pruebas usaron una version Q5_1 de la tabla).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este repo: Qwen4-35B-A3B-OBLITERATED GSQ-RCO Q4_K_S | 35B totales / 3B activos | hasta 1M (declarado) | Apache 2.0 | GGUF Q4_K_S | 20,9 GB + n-gram 21,8 GB; requiere archivo externo |
| PersonneAdmin Qwen4-35B-A3B-OBLITERATED GSQ-RCO IQ3_XXS | 35B / 3B | hasta 1M (declarado) | Apache 2.0 | GGUF IQ3_XXS | 15,5 GB, misma familia, menor precision; alternativa para menos VRAM |
| Nolondil Qwen4-35B-A3B-OBLITERATED GSQ-RCO Q3_K | 35B / 3B | hasta 1M (declarado) | Apache 2.0 | GGUF Q3_K | 16,6 GB, misma familia |
| ISTA-DASLab Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B / 3B | hasta 1M (declarado) | no disponible en la informacion | GGUF | Version no abliterated; el Q4_K_S de referencia con el que se intercambiaron 93 tensores |
| OBLITERATUS Qwen4-35B-A3B-OBLITERATED | 35B / 3B | no disponible | no disponible en la informacion | safetensors (BF16) | Modelo base abliterated de esta cuantizacion |

## Limitaciones y advertencias

- Modelo sin censura: OBLITERATUS elimino en gran medida los rechazos. La responsabilidad del uso recae en el usuario. En las pruebas del autor, 1 de 12 prompts siguio rechazando con thinking desactivado, por lo que el comportamiento de seguridad no es uniforme.
- Sesgos conocidos: no disponibles; al proceder de Qwen4 y de una intervencion de abliteration, se esperan los sesgos del modelo base y posible alteracion de comportamiento con contenido sensible.
- Riesgo de alucinacion: no se han medido tasas. La cuantizacion de 4 bits y la sustitucion de 93 tensores con imatrix (no GSQ) pueden degradar ligeramente la fidelidad respecto al modelo en BF16.
- La cuantizacion de los 93 tensores modificados no es GSQ; el autor lo advierte explicitamente.
- Restricciones de licencia: Apache 2.0, uso comercial permitido con las obligaciones de la licencia (atribucion y aviso de cambios); al estar modificado respecto al modelo base, es relevante conservar los avisos.
- Carencias de validacion: sin benchmarks ejecutados, sin pruebas en llama.cpp estandar, sin pruebas de esta pareja exacta (este archivo + tabla n-gramas Q8_0 de ISTA), y sin pruebas en una sola GPU de 24 GB.
- Dependencia operativa: el modelo no funciona con un solo archivo; la tabla n-gramas de 21,8 GB debe descargarse de un tercero (ISTA-DASLab) y quedar accesible en disco y RAM.
- Repositorio muy reciente (creado el 31 de diciembre de 2026) con 0 descargas y 0 likes; no hay validacion de terceros.
- Idiomas soportados no documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/killameep/Qwen4-35B-A3B-OBLITERATED-GSQ-RCO-Q4_K_S-GGUF
- Modelo base OBLITERATUS: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- GGUF con matriz de importancia de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Variante IQ3_XXS de PersonneAdmin (y mmproj de vision): https://huggingface.co/PersonneAdmin/Qwen4-35B-A3B-OBLITERATED-GSQ-RCO-GGUF
- Variante Q3_K de Nolondil: https://huggingface.co/Nolondil/Qwen4-35B-A3B-OBLITERATED-GSQ-RCO-Q3_K-GGUF
