# kingjones777/Agnes-3.0-Flash-Preview-MTP-ROCmFP4-imatrix-GGUF

## Resumen

Agnes-3.0-Flash-Preview-MTP-ROCmFP4-imatrix-GGUF es una cuantizacion GGUF de 4 bits del modelo Agnes-3.0-Flash (Preview) desarrollada por el usuario kingjones777, no por el autor original del modelo. El modelo base es un transformer denso de 33.000 millones de parametros (32.661.228.864 exactos) con ventana de contexto de 262.144 tokens y capacidad multimodal texto-imagen, publicado por Agnes-AI bajo licencia Apache 2.0. Esta version concreta aplica cuantizacion ROCmFP4 calibrada con importance matrix (imatrix) y esta optimizada para el hardware AMD Strix Halo (gfx1151, Ryzen AI Max 395, Radeon 8060S).

La relevancia de este repositorio es doble. Por un lado, demuestra que la calibracion imatrix mejora de forma medible la calidad de una cuantizacion de 4 bits sin aumentar el tamano del archivo: la divergencia KL media frente a BF16 cae un 11,6 % en el tier STRIX_LEAN y un 16,4 % en COHERENT, con la misma huella en disco. Por otro lado, el autor publica una metodologia de evaluacion poco habitual en cuantizaciones comunitarias, con corpus de calibracion y de evaluacion separados, intervalos de error y verificacion de reproducibilidad.

El modelo incluye una cabeza MTP (multi-token prediction) integrada que habilita decodificacion especulativa, y un proyector de vision. Los pesos se distribuyen en formato GGUF para llama.cpp, con dos tiers de 4 bits (16,82 GiB y 17,77 GiB). El repositorio tiene 38,1 GB y 154 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con capas de atencion hibridas: 54 capas "delta-rule" y 18 capas globales (72 capas de tronco); cabeza MTP integrada; proyector de vision |
| Parametros totales | 32.661.228.864 (33B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | GGUF 4 bits en dos tiers: Q4_0_ROCMFP4_STRIX_LEAN (16,82 GiB) y Q4_0_ROCMFP4_COHERENT (17,77 GiB), ambos con calibracion imatrix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo tambien contiene fichero imatrix en formato GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 33B con una estructura de atencion poco comun: 72 capas de tronco divididas en 54 capas con atencion "delta-rule" y 18 capas globales, segun la descripcion de cobertura del imatrix del autor. Esta mezcla sugiere un esquema hibrido de atencion lineal o de estado recurrente combinado con atencion completa en capas seleccionadas, orientado a sostener un contexto de 262.144 tokens con coste de computo manejable. El modelo incorpora ademas una cabeza MTP (multi-token prediction) que actua como modelo borrador para decodificacion especulativa, y un proyector de vision para entrada de imagen.

La informacion disponible no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. Respecto a esta cuantizacion, el autor documenta el proceso con precision: la importance matrix se calculo sobre el GGUF BF16 con 129 fragmentos de 512 tokens (66.048 tokens en total) usando el conjunto de calibracion comunitario bartowski calibration_datav3.txt, sobre ROCm0. La matriz cubre 558 entradas, correspondientes a todas las matrices de multiplicacion de las 72 capas de tronco (54 x 8 + 18 x 7), quedando fuera la proyeccion de salida y el bloque MTP. El fichero imatrix resultante tiene sha256 eb66b219d8bb057b78b933e5b78042fc47e028415d626690883c8c8f72707a09.

La innovacion tecnica de esta publicacion es el uso de la ruta de cuantizacion ponderada por importancia de ROCmFP4: con `--imatrix`, la escala de cada bloque de 4 bits se elige mediante busqueda exhaustiva minimizando el error ponderado por la magnitud de activacion de cada peso, en lugar del criterio no ponderado por defecto. Esto cambia que escalas se seleccionan al mismo ancho de bits y mismos tipos de tensor, por lo que mejora la calidad sin alterar el tamano ni el coste de computo por token.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de contexto de hasta 262.144 tokens.
- Razonamiento explicito: el repositorio etiqueta el modelo como "reasoning" y la model card menciona soporte de modo de pensamiento con etiquetas think.
- Procesamiento de imagen: pipeline image-text-to-text con proyector de vision incluido en los pesos cuantizados.
- Decodificacion especulativa mediante cabeza MTP integrada, que acelera la generacion en llama.cpp.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita en la informacion proporcionada.
- Compatibilidad con endpoints: el repositorio incluye la etiqueta endpoints_compatible.

## Casos de uso

- Asistente conversacional de contexto largo en local: con 262.144 tokens de ventana, el modelo puede mantener el hilo de documentos extensos, historiales de incidencia o transcripciones completas sin truncar, lo que resulta util en estaciones de trabajo con GPU integrada AMD Strix Halo donde no se quiere enviar datos a la nube.
- Analisis de documentacion tecnica con imagenes: al aceptar entrada texto-imagen, permite extraer y resumir informacion de diagramas de arquitectura, capturas de pantalla de errores o tablas escaneadas junto al texto que las acompana, en un unico prompt.
- Inferencia privada en hardware de consumo: los 16,82 GiB del tier STRIX_LEAN caben en la memoria unificada de un Ryzen AI Max 395, lo que habilita un asistente de codigo o de redaccion completamente local sin GPU dedicada de datacenter.
- Prototipado de razonamiento con modo de pensamiento: el modelo puede emplearse para tareas de analisis que requieren cadenas de razonamiento largas, aprovechando la decodificacion especulativa MTP para reducir la latencia del modo thinking.
- Evaluacion de cuantizaciones en produccion: el repositorio sirve como referencia metodologica para equipos que necesitan medir el impacto real de una cuantizacion de 4 bits sobre la distribucion de probabilidad del modelo, con KLD, acuerdo top-1 y percentil 99 documentados.
- Despliegue en pipelines de llama.cpp sobre ROCm o Vulkan: con velocidades medidas de 26,31 tok/s de decodificacion y 260,8 tok/s de prefill en ROCm0 para el tier STRIX_LEAN, es viable para tareas por lotes de resumen o clasificacion de documentos en una estacion de trabajo AMD.
- Generacion asistida de codigo en local: aunque no se documenta soporte explicito de tool calling, el modelo puede integrarse como autocompletado o revisor de parches en un IDE, siempre que la latencia de 26 tok/s resulte aceptable para el flujo de trabajo.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Si documenta una evaluacion de calidad de la cuantizacion frente al GGUF BF16 sobre wikitext-2 test, con 40 fragmentos de 1.023 tokens puntuados (40.920 tokens en total), ventana de 2.048 y corpus distinto del de calibracion.

| Tier | Build | Tamano | KLD vs BF16 | Acuerdo top-1 | PPL (x BF16) | KLD percentil 99 |
|---|---|---:|---:|---:|---:|---:|
| Q4_0_ROCMFP4_STRIX_LEAN | estandar | 16,82 GiB | 0,0438 ± 0,0010 | 91,29 % | 6,4877 ± 0,0792 (x1,0250) | 0,4262 |
| Q4_0_ROCMFP4_STRIX_LEAN | imatrix | 16,82 GiB | 0,0387 ± 0,0010 | 91,52 % | 6,4269 ± 0,0777 (x1,0154) | 0,3863 |
| Q4_0_ROCMFP4_COHERENT | estandar | 17,77 GiB | 0,0385 ± 0,0009 | 91,39 % | 6,4290 ± 0,0780 (x1,0157) | 0,3765 |
| Q4_0_ROCMFP4_COHERENT | imatrix | 17,77 GiB | 0,0322 ± 0,0008 | 92,11 % | 6,4004 ± 0,0772 (x1,0112) | 0,3131 |

La mejora de imatrix es de -11,6 % en KLD medio para STRIX_LEAN (3,5 sigma) y -16,4 % para COHERENT (5,4 sigma); la mediana mejora aun mas (-16,9 % y -18,3 %), lo que indica que la ganancia es amplia y no solo la reparacion de valores atipicos. En rendimiento, el autor mide con MTP: STRIX_LEAN decodifica a 26,31 tok/s en ROCm0 frente a 25,37 tok/s en Vulkan0, y COHERENT a 23,30 tok/s en ROCm0 y 25,46 tok/s en Vulkan0; el prefill es de 260,8 tok/s (STRIX_LEAN, ROCm0) frente a 231,9 tok/s (COHERENT, ROCm0).

## Requisitos de hardware

- VRAM o memoria unificada: al menos 16,82 GiB para el tier STRIX_LEAN y 17,77 GiB para COHERENT, mas el espacio de cache KV correspondiente al contexto configurado; con 262.144 tokens de contexto el consumo de cache crece de forma significativa y conviene ajustar `-c` al caso de uso.
- GPU objetivo: AMD Strix Halo (gfx1151), es decir, Ryzen AI Max 395 con Radeon 8060S y memoria unificada; el autor tambien reporta mediciones sobre Vulkan0, lo que amplia la compatibilidad a otros dispositivos con llama.cpp.
- GPU de datacenter: no se documentan pruebas en A100, H100 ni RTX 4090; la cuantizacion ROCmFP4 esta pensada para el backend ROCm sobre gfx1151, por lo que en otras GPU el rendimiento puede diferir.
- GPU de consumo: cabe en la memoria unificada de un Ryzen AI Max 395; en tarjetas discretas de 24 GB (RTX 4090) el tamano del archivo es compatible en teoria, pero no hay datos de rendimiento publicados para ese hardware.
- Opciones de despliegue: llama.cpp con backend ROCm (ROCm0) o Vulkan (Vulkan0); el repositorio incluye un parche de cache de prompt y cabeza MTP integrada para decodificacion especulativa.
- Latencia y throughput medidos: 26,31 tok/s de decodificacion con MTP y 260,8 tok/s de prefill en ROCm0 para STRIX_LEAN; 23,30 tok/s y 231,9 tok/s respectivamente para COHERENT. El autor considera que diferencias de decodificacion por debajo del 8,3 % son empate, y de prefill por debajo del 3,0 % tambien.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Calidad documentada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Agnes-3.0-Flash-Preview MTP ROCmFP4 imatrix (este repo) | 33B denso | 262.144 | 4 bits ROCmFP4 + imatrix, 16,82-17,77 GiB | KLD 0,0322-0,0387 vs BF16 | Apache 2.0 | GGUF en Hugging Face |
| Agnes-3.0-Flash-Preview MTP ROCmFP4 estandar (repo hermano) | 33B denso | 262.144 | 4 bits ROCmFP4 sin imatrix, mismo tamano | KLD 0,0385-0,0438 vs BF16 | Apache 2.0 | GGUF en Hugging Face |
| Agnes-3.0-Flash (modelo base BF16) | 33B denso | 262.144 | BF16 | Referencia de calidad | Apache 2.0 | Pesos originales en Hugging Face |

No se dispone de datos de benchmarks estandar ni de comparaciones con otros modelos de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- La cuantizacion de 4 bits introduce perdida de calidad frente a BF16: el mejor tier medido conserva el 92,11 % de acuerdo top-1 y una KLD media de 0,0322, lo que puede afectar a tareas sensibles a la distribucion exacta de probabilidades, como la generacion con restricciones estrictas o la evaluacion de calibracion.
- El modelo base esta marcado como "Preview"; no hay garantia de estabilidad de la version ni de soporte a largo plazo por parte de Agnes-AI.
- No se documentan los sesgos del modelo base, los idiomas soportados ni el comportamiento en dominios especializados; la evaluacion publicada se limita a wikitext-2 en ingles.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como en cualquier modelo generativo, conviene verificar las salidas en produccion.
- La calibracion imatrix se realizo con un conjunto comunitario en ingles (bartowski calibration_datav3.txt); su efecto en otros idiomas o dominios no esta medido.
- El rendimiento reportado corresponde a hardware AMD Strix Halo con ROCm y Vulkan; no hay datos para CUDA, A100, H100 ni RTX 4090, y el backend ROCmFP4 puede no estar disponible o comportarse de forma distinta en otras GPU.
- Las mediciones de velocidad tienen dispersion: el autor documenta variaciones de hasta el 8,3 % en decodificacion entre ejecuciones de archivos que realizan el mismo trabajo por token, por lo que las cifras deben interpretarse con ese margen.
- El autor advierte de que los valores de KLD de 4 bits cambiaron un 7,8-9,4 % tras un reinicio de la maquina, mientras los archivos de 8 bits reprodujeron su salida exactamente; las cifras actuales se recalcularon contra logits BF16 de la misma sesion, pero la reproducibilidad entre sesiones no es perfecta.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Agnes-3.0-Flash y conservar los avisos de atribucion correspondientes.
- El repositorio tiene 0 likes y 154 descargas, y esta mantenido por un autor individual, no por Agnes-AI; para produccion conviene evaluar la variante oficial del modelo base.

## Enlaces

- Repositorio de esta cuantizacion: https://huggingface.co/kingjones777/Agnes-3.0-Flash-Preview-MTP-ROCmFP4-imatrix-GGUF
- Repositorio hermano sin imatrix: https://huggingface.co/kingjones777/Agnes-3.0-Flash-Preview-MTP-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.0-Flash
- Conjunto de calibracion bartowski calibration_datav3.txt: no disponible como enlace directo en la informacion proporcionada
- Paper, blog o demo oficial de Agnes-3.0-Flash: no disponible en la informacion proporcionada
