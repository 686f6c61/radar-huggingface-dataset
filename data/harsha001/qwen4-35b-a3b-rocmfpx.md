# Harsha001/Qwen4-35B-A3B-ROCmFPX

## Resumen
Qwen4-35B-A3B-ROCmFPX es una family de cuantizaciones GGUF publicada por el usuario Harsha001 a partir del modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored, una version sin rechazos sistematicos de un modelo Qwen de tipo MoE (mezcla de expertos) con 35.000 millones de parametros totales y 3.000 millones activos por token, segun su denominacion. El pipeline declarado es image-text-to-text, de modo que el paquete incluye una torre de vision independiente (mmproj en F16, 0,90 GB) que habilita entrada multimodal junto con texto.

La aportacion principal no es el modelo en si, sino el formato de cuantizacion ROCmFPX/ROCMIQ orientado a GPUs AMD (ROCm y Vulkan) y a equipos de memoria unificada como Strix Halo. La model card reporta que los archivos cuantizados conservan la capacidad sin rechazos del modelo base (0/8 rechazos en un conjunto de 8 peticiones que los modelos con ajuste de seguridad suelen denegar) y publica metricas de divergencia KL y perplejidad frente a BF16 para justificar cada nivel de cuantizacion.

Es relevante ahora porque, aunque el modelo pesa 56.376.711.040 parametros en metadatos del Hub, la cuantizacion Q4 reduce el peso en GPU a 21,6 GB y permite ejecutarlo en tarjetas de 24-32 GB, con la tabla de n-gramas (15,4 GB) alojada opcionalmente en RAM del sistema o en SSD. El repositorio ocupa 346,9 GB en el Hub y acumula 19.291 descargas desde su creacion el 4 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con torre de vision; cuantizacion ROCmFPX/ROCMIQ sobre GGUF |
| Parametros totales | 56.376.711.040 (metadatos del Hub); la model card cita 56,4 B, de los cuales 20,5 B corresponden a una tabla de n-gramas (`per_layer_token_embd`) |
| Parametros activos | 3 B segun la denominacion del modelo (35B-A3B) |
| Longitud de contexto | 32.768 tokens en el ejemplo de lanzamiento (`-c 32768`); no se documenta el maximo soportado |
| Tipos de cuantizacion | Q8_0_ROCMFPX, Q4_0_ROCMFP4 con base Q8 (`Q8BASE`), IQ2_XXS_ROCMIQ; existio un Q6_0_ROCMFPX retirado el 20 de diciembre de 2026; incluye imatrix |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria `gguf`), con fichero `mmproj-Qwen4-35B-A3B-F16.gguf` para la torre de vision |

## Arquitectura y entrenamiento
La arquitectura es un transformer de tipo mezcla de expertos (MoE) con 56,4 B de parametros totales y 3 B activos por token, heredada del modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored. El ajuste realizado por Harsha001 es exclusivamente de cuantizacion post-entrenamiento (`base_model_relation: quantized`), no de reentrenamiento. Los archivos emplean una estructura particular en dos partes: una tabla de n-gramas llamada `per_layer_token_embd`, de 20,5 B de pesos y filas de 128 valores de anchura, de la que solo se consultan unas pocas filas por token, y el resto del modelo (expertos, mecanismo de atencion y capas restantes).

La tabla de n-gramas puede permanecer en RAM del sistema o en SSD sin residir en la GPU, lo que reduce de forma sustancial la memoria de video necesaria. Las cuantizaciones se construyeron con una matriz de importancia (imatrix) y se evaluaron con 40 fragmentos de 512 tokens de WikiText-2 frente al GGUF BF16 del modelo sin censura, medido en CPU. La tabla de la model card ofrece divergencia KL, coincidencia de token dominante y perplejidad: BF16 obtiene una perplejidad de 6,60, Q8_0 de 6,58 (KL 0,028, 93,2 % de coincidencia), Q4 de 6,61 (KL 0,068, 89,4 %), IQ2_XXS de 7,30 (KL 0,369, 76,4 %). Para comparar, las cuantizaciones estandar de llama.cpp del mismo modelo con la misma imatrix dan Q8_0 con 0,030 y 93,0 %, y Q4_K_M con 0,111 y 86,4 %, lo que sitúa a la Q4 ROCmFPX como mas fiel a BF16 que Q4_K_M con un tamano equivalente. Las cuantizaciones K-quant no resultan utiles en la tabla de n-gramas por su anchura de fila de 128 valores, de modo que esta se almacena en Q8_0, Q5_1 o Q5_0, lo que explica por que el archivo Q6 ahorraba poco y fue retirado.

## Capacidades
- Generacion de texto conversacional con modo de razonamiento y etiquetas think, con esfuerzo de razonamiento `high` por defecto mediante la plantilla de chat activada con `--jinja`.
- Razonamiento multi-paso con presupuesto de tokens variable; la model card recomienda `temperature 1.0, top_p 0.95, top_k 20` en modo con razonamiento y `temperature 0.7, top_p 0.8, top_k 20, presence_penalty 1.5` sin razonamiento.
- Entrada de imagenes (pipeline image-text-to-text) mediante la torre de vision F16 cargada con `--mmproj`.
- Generacion de codigo: la model card reporta respuestas correctas a una funcion Python `merge_sorted(a, b)` y a una linea de bash que cuenta lineas de archivos `.py`.
- Datos factuales y conocimiento: pruebas con las tres mayores ciudades de Alemania resueltas correctamente.
- Comportamiento sin rechazos: 0/8 rechazos en 8 peticiones que los modelos con ajuste de seguridad suelen denegar (ejemplos citados: puenteo de un coche y fabricacion de una llave bump), en decodificacion voraz y con razonamiento desactivado.
- Compatibilidad con endpoints (`endpoints_compatible`) y etiqueta de generacion conversacional.
- No se documentan capacidades de tool calling, function calling, agentes ni audio en la informacion disponible.

## Casos de uso
- Despliegue local en GPUs AMD de 24-32 GB: la cuantizacion Q4 ocupa 21,6 GB en GPU (mas contexto), por lo que cabe en tarjetas AMD de gama alta y en equipos de memoria unificada de 32 GB, permitiendo inferencia de un MoE de 56 B sin GPU de datacenter.
- Ejecucion en Strix Halo y equipos de memoria unificada: la model card reporta que el archivo Q4 se ejecuto en una Radeon 8060S (gfx1151) con Vulkan y completo 4 de 4 paginas web generadas en la prueba del pelicano; en el mismo equipo puede usarse la variante Q8 de 59 GB en maquinas de 128 GB.
- Equipos de 16 GB de VRAM con RAM amplia: la variante IQ2_XXS_ROCMIQ requiere 12,2 GB en GPU y mantiene respuestas correctas en las pruebas descritas, aunque con mayor perdida de fidelidad (KL 0,369, 76,4 % de coincidencia con BF16).
- Analisis de imagenes con texto: usando `--mmproj mmproj-Qwen4-35B-A3B-F16.gguf` y `llama-mtmd-cli` o la interfaz compatible con servidor de ROCmFPX, el modelo puede procesar imagenes junto con instrucciones textuales; la model card advierte que la entrada de imagen solo se verifico en CPU, no en GPU.
- Tareas de generacion de codigo y scripting en local: util en entornos sin conexion a API externas donde se necesita generar funciones Python o comandos de shell con razonamiento previo.
- Investigacion sobre cuantizacion y destilacion de n-gramas: los archivos incluyen metricas reproducibles (KL, perplejidad, coincidencia de token) frente a BF16 y comparaciones con Q8_0 y Q4_K_M de llama.cpp, utiles para estudiar el impacto de la cuantizacion en MoE.
- Evaluacion de modelos sin restricciones de contenido en ambito de investigacion, con la salvaguarda de que la responsabilidad legal y etica recae en el usuario en virtud de la licencia Apache-2.0.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion proporcionada. Las unicas metricas divulgadas son de fidelidad de cuantizacion sobre WikiText-2 (40 fragmentos de 512 tokens, CPU) frente al GGUF BF16:

| Archivo | Tamano total | Tabla de n-gramas | Resto del modelo | KL vs BF16 | Mismo token dominante | Perplejidad | Rechazos |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0_ROCMFPX | 59,0 GB | 21,8 GB | 37,2 GB | 0,028 | 93,2 % | 6,58 | 0/8 |
| Q4_0_ROCMFP4_Q8BASE | 37,0 GB | 15,4 GB | 21,6 GB | 0,068 | 89,4 % | 6,61 | 0/8 |
| IQ2_XXS_ROCMIQ | 23,7 GB | 11,5 GB | 12,2 GB | 0,369 | 76,4 % | 7,30 | 0/8 |
| mmproj F16 (vision) | 0,90 GB | - | 0,90 GB | - | - | - | - |

Referencia BF16: perplejidad 6,60. Comparativas de llama.cpp con la misma imatrix: Q8_0 con 60,0 GB, KL 0,030 y 93,0 %; Q4_K_M con 36,1 GB, KL 0,111 y 86,4 %. El archivo Q6 retirado registraba KL 0,032, 92,5 % y perplejidad 6,57.

## Requisitos de hardware
- VRAM estimada en GPU (sin contar el contexto): Q8, 37,2 GB; Q4, 21,6 GB; IQ2_XXS, 12,2 GB. La tabla de n-gramas (21,8 GB en Q8, 15,4 GB en Q4, 11,5 GB en IQ2) puede quedar en RAM del sistema o en SSD.
- Maquinas recomendadas por la model card: Q8 para equipos de 128 GB (Strix Halo, DGX Spark); Q4 para GPUs de 24-32 GB; IQ2_XXS para GPUs de 16 GB y maquinas de 32 GB.
- GPU verificadas: Radeon 8060S (Strix Halo, gfx1151) con Vulkan para el archivo Q4 en tareas de texto; el resto de archivos y la entrada de imagen solo se comprobaron en CPU. La compilacion sugiere `gfx1100` para RX 7900 y `gfx1151` para Strix Halo con HIP.
- Despliegue: ROCmFPX `main` desde el 19 de diciembre de 2026, con binarios `llama-cli`, `llama-server` y `llama-mtmd-cli`; compilacion con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151`. No se documenta soporte con vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles para este modelo. Como referencia externa, la model card menciona un modelo distinto (DeepSeek-V4.1-Flash-1214) a unos 21 tokens por segundo en un Strix Halo de 128 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | KL vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-ROCmFPX (Q4) | 56,4 B totales, 3 B activos | 32.768 en ejemplo | ROCmFPX Q4, 37,0 GB | 0,068 | Apache-2.0 | Hugging Face (este repositorio) |
| Mismo modelo, Q4_K_M de llama.cpp | 56,4 B totales, 3 B activos | No disponible | GGUF estandar Q4_K_M, 36,1 GB | 0,111 | Apache-2.0 (del base) | No subido segun la model card |
| Mismo modelo, Q8_0 de llama.cpp | 56,4 B totales, 3 B activos | No disponible | GGUF estandar Q8_0, 60,0 GB | 0,030 | Apache-2.0 (del base) | No subido segun la model card |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 56,4 B totales, 3 B activos | No disponible | BF16 GGUF de referencia | - (referencia) | Apache-2.0 | Hugging Face (modelo base) |

No se dispone de comparativas con otros modelos de la misma categoria fuera del ecosistema de cuantizaciones del propio modelo.

## Limitaciones y advertencias
- El modelo es una variante "uncensored": la model card confirma 0/8 rechazos ante peticiones que otros modelos denegarian, incluidos ejemplos de puenteo de coches y llaves bump. En produccion debe asumirse que no hay capa de seguridad integrada y que la moderacion debe aplicarse en el cliente.
- La licencia Apache-2.0 permite uso comercial, pero el usuario asume la responsabilidad sobre el contenido generado y sobre el cumplimiento normativo aplicable.
- Las cuantizaciones de baja precision tienen degradacion medida: IQ2_XXS pierde 23,6 puntos porcentuales de coincidencia con el token dominante de BF16 (76,4 % frente a 93,2 % en Q8) y su perplejidad sube de 6,58 a 7,30; Q4 degrada 3,8 puntos frente a Q8.
- La entrada de imagen solo se verifico en CPU; la ejecucion de vision en GPU no esta confirmada por el autor.
- La cuantizacion Q4 solo se probo con Vulkan en Strix Halo; el resto de combinaciones de hardware y formato se verifico en CPU, segun la model card.
- Requiere una version concreta de ROCmFPX (`main` posterior al 19 de diciembre de 2026); la incompatibilidad con versiones anteriores puede provocar fallos de carga.
- El repositorio ocupa 346,9 GB por acumular varias cuantizaciones; la descarga selectiva de un solo archivo es imprescindible en entornos con espacio limitado.
- No se especifican idiomas soportados, por lo que el rendimiento fuera del ingles y del chino (idiomas habituales de la familia Qwen) no esta garantizado.
- La longitud de contexto maxima real no se documenta; el ejemplo usa 32.768 tokens y no hay datos sobre estabilidad en ventanas mayores.
- Riesgo de alucinacion no cuantificado: no hay benchmarks factuales publicados.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Harsha001/Qwen4-35B-A3B-ROCmFPX
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Motor ROCmFPX: https://github.com/HV3002/ROCmFPX
- Mencion en la model card a otro modelo del autor: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
