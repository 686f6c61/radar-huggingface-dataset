# kingjones777/Ling-3.2-air-ROCmFP4-STRIX-GGUF

## Resumen

Ling-3.2-air es un modelo de lenguaje y vision de tipo mezcla de expertos (MoE) desarrollado por inclusionAI, con 124.000 millones de parametros totales y solo 5.500 millones activos por token. Esta ficha corresponde a una cuantizacion en formato GGUF realizada por el usuario kingjones777, optimizada especificamente para GPUs AMD Strix Halo (gfx1151, Ryzen AI Max+ 395) mediante el formato ROCmFP4, un esquema de 4 bits disenado para ROCm.

El modelo destaca por combinar una ventana de contexto de 262.144 tokens, entrada multimodal de imagen y texto, y una arquitectura `bailingmoe3` con atencion lineal KDA intercalada con atencion latente multi-cabeza. La cuantizacion ocupa 69,81 GB (4,38 bits por peso de media) y permite ejecutar el modelo completo en un equipo con 128 GB de memoria unificada, algo que en BF16 seria inviable en hardware de consumo.

La relevancia actual reside en que demuestra que un MoE de 124B con vision y contexto extremadamente largo puede servirse en un SoC AMD con memoria unificada a velocidades de generacion de 36-45 tok/s, con procesamiento de prompt de hasta 597 tok/s, gracias al runtime Super Roc y al formato ROCmFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `bailingmoe3`: 42 capas en grupos de seis (cinco capas de atencion lineal KDA y una de atencion latente multi-cabeza), las dos primeras densas; 512 expertos con 8 activos por token mas un experto compartido; una capa de prediccion multi-token |
| Parametros totales | 127.486.405.600 (segun metadatos del Hub); 124B segun la model card |
| Parametros activos | 5,5B por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | ROCmFP4 (4,25-4,5 bits por peso), Q8_0 (cabeza draft), Q6_K (cabeza de salida y embeddings), FP32 (routers, capas recurrentes y cabeza draft); media de 4,38 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (archivo principal `Ling-3.2-air-Q4_0-ROCmFP4-STRIX-imatrix-headQ6K.gguf`, 69,81 GB; proyector de vision `mmproj-Ling-3.2-air-bf16.gguf`, 0,88 GB) |

## Arquitectura y entrenamiento

La arquitectura `bailingmoe3` organiza las 42 capas en grupos de seis: cinco capas emplean atencion lineal KDA (Kernelized Decay Attention) y una emplea atencion latente multi-cabeza, con las dos primeras capas de tipo denso. El bloque MoE cuenta con 512 expertos, de los que se activan 8 por token, mas un experto compartido, lo que reduce el coste computacional a 5,5B parametros activos frente a los 124B totales. Incluye ademas una capa de prediccion multi-token (MTP) que puede usarse como cabeza de decodificacion especulativa. El vocabulario tiene 157.184 tokens.

La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento ni si hubo fases de RLHF o DPO; esa informacion corresponde al modelo base `inclusionAI/Ling-3.2-air` y no aparece en los datos proporcionados. La cuantizacion se genero con la herramienta `superroc-quant` en modo STRIX a partir del modelo en BF16, con datos de calibracion publicados en `bartowski/Ling-3.2-air-GGUF`, aplicando Q6_K a la cabeza de salida y al embedding, Q8_0 al bloque de prediccion multi-token y FP32 a routers y pesos de convolucion.

## Capacidades

- Generacion de texto conversacional con plantilla de chat propia del modelo.
- Razonamiento y comprension de documentos tecnicos largos (se ha evaluado con documentos en ingles de 11.467 tokens leidos en una sola pasada).
- Generacion de codigo (medida en 6 prompts de hasta 256 tokens, 42,8 tok/s de media).
- Entrada multimodal imagen-texto mediante el proyector de vision `mmproj-Ling-3.2-air-bf16.gguf`.
- Llamadas a herramientas (tool calling): la model card reporta 6/6 llamadas correctas con una herramienta esperada.
- Llamada automatica a herramientas y conversaciones multi-turno con reutilizacion de cache de prompt (segundo turno de 3.134 tokens con 3.155 de 3.178 tokens recuperados de cache).
- Capacidad de decodificacion especulativa mediante su capa MTP integrada (`--speculative mtp -d 1`), aunque en Strix Halo empeora la velocidad de generacion.
- Compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Atencion al cliente automatizada: con 262.144 tokens de contexto y soporte de tool calling, el modelo puede gestionar conversaciones largas con historial extenso y consultar sistemas externos (pedidos, CRM) mediante funciones.
- Analisis de documentos tecnicos extensos: la model card demuestra el procesamiento de un documento tecnico de 11.467 tokens en una sola pasada con perplejidad de 5,88; es adecuado para resumenes, extraccion de datos y preguntas sobre manuales o informes largos.
- Asistentes de codigo integrados en entornos AMD: el modelo genera codigo a 42,8 tok/s en un Ryzen AI Max+ 395 con 128 GB, lo que permite ejecutar un asistente de programacion local sin GPU dedicada.
- Automatizacion de flujos con agentes: la combinacion de tool calling fiable (6/6 en la prueba publicada), contexto largo y llamadas automaticas permite construir pipelines multi-paso sobre una sola maquina.
- Analisis de imagenes con seguimiento conversacional: el proyector de vision permite preguntas sobre imagenes con turnos de seguimiento, util para inspeccion de capturas, diagramas o documentacion escaneada.
- Despliegue on-premise con requisitos de privacidad: al ejecutarse localmente en una workstation con Ryzen AI Max+ 395 y licencia MIT, permite procesar datos sensibles sin salida a la nube.
- Servidores compatibles con la API de endpoints: la etiqueta `endpoints_compatible` y el comando `superroc serve` permiten exponer el modelo por HTTP en el puerto 8080 para integrarlo en aplicaciones existentes.

## Benchmarks y rendimiento

La model card no incluye benchmarks academicos (MMLU, HumanEval, GSM8K). Si publica mediciones de rendimiento del runtime Super Roc 0.25.0 sobre AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), 128 GB, ROCm 7.2.4, un request a la vez y temperatura 0:

| Medicion | ROCmFP4 STRIX | Q4_0 stock |
|---|---:|---:|
| Procesamiento de prompt, 1.641 tokens | 597,3 tok/s | 612,5 tok/s |
| Procesamiento de prompt, 13.837 tokens | 534,5 tok/s | 563,1 tok/s |
| Procesamiento de prompt, 27.727 tokens | 463,3 tok/s | 483,8 tok/s |
| Generacion tras esos prompts (hasta 256 tokens) | 44,7 / 39,1 / 36,0 tok/s | 36,1 / 32,5 / 30,2 tok/s |
| Generacion de codigo, 6 prompts, hasta 256 tokens, media (rango) | 42,8 tok/s (42,8-42,9) | 34,8 tok/s (34,7-34,8) |
| Tool calls con herramienta esperada, correctas | 6/6 | 6/6 |
| Perplejidad de documento tecnico de 11.467 tokens (plantilla de chat, thinking off) | 5,8808 | 5,8345 |

La cuantizacion ROCmFP4 sacrifica aproximadamente 2,5 % de velocidad de procesamiento de prompt frente a Q4_0 stock, pero gana entre un 19 y un 24 % en velocidad de generacion.

## Requisitos de hardware

- VRAM/memoria estimada: el archivo GGUF ocupa 69,81 GB; sumando el proyector de vision (0,88 GB) y la cache KV para contextos largos, se necesita un equipo con al menos 72-80 GB disponibles. La model card indica que el archivo esta disenado para 128 GB de memoria unificada.
- GPU recomendada: AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), que es el chip para el que esta calibrada la cuantizacion.
- Cabe en GPU de consumo: si, en APUs con memoria unificada de 128 GB como Strix Halo. No cabe en GPUs de consumo con 24 GB (RTX 4090, RTX 3090). La model card indica que con menos memoria el runtime puede mantener algunas capas en memoria del sistema, a menor velocidad.
- Otras GPUs AMD (preview): RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) con el build AMD Preview 1; sin velocidades publicadas.
- Opciones de despliegue: Super Roc (runtime probado y recomendado, release 0.25.0 o superior) mediante `superroc serve`; las cuantizaciones stock del modelo (por ejemplo Q4_0 del mismo repositorio) tambien se cargan. No se han probado otros runtimes con estos archivos.
- Latencia y throughput: con Super Roc 0.25.0 en Ryzen AI Max+ 395 (gfx1151), 128 GB y ROCm 7.2.4, procesamiento de prompt de 463-597 tok/s segun longitud y generacion de 36,0-44,7 tok/s.

## Comparativa con modelos similares

No se dispone de datos comparativos de otros modelos en la informacion proporcionada. La model card unicamente menciona que Ling-3.2-air se sirve bajo la misma familia (`bailingmoe3`) que Ling-3.0-flash. Como referencia interna de esta cuantizacion:

| Comparativa | ROCmFP4 STRIX (este repo) | Q4_0 stock (mismo repo) |
|---|---|---|
| Tamano | 69,81 GB (4,38 bits/peso) | 69,81 GB (referencia de la card) |
| Procesamiento de prompt (1.641 tok) | 597,3 tok/s | 612,5 tok/s |
| Generacion (256 tok) | 44,7 tok/s | 36,1 tok/s |
| Generacion de codigo | 42,8 tok/s | 34,8 tok/s |
| Perplejidad (11.467 tok) | 5,8808 | 5,8345 |
| Tool calling | 6/6 | 6/6 |

## Limitaciones y advertencias

- La cuantizacion ROCmFP4 solo ha sido probada con Super Roc; otros runtimes no fueron validados con estos archivos, y la etiqueta automatica de precision de Hugging Face puede mostrar un valor distinto al real porque la plataforma no reconoce los tipos de tensor ROCmFP4.
- Las llamadas forzadas a herramientas (`tool_choice: "required"` o funcion con nombre) no estan aplicadas para esta familia: si el modelo responde sin llamar a la herramienta, el servidor devuelve HTTP 502 con `tool_choice_unsatisfied`.
- Sin plantilla de chat, la precision cae a partir de unos 7.000 tokens en una sola lectura (perplejidad 12,37 frente a 12,54 en ventanas independientes de 512 tokens); para entradas largas hay que usar la plantilla de chat.
- La decodificacion especulativa con la capa MTP integrada (`--speculative mtp -d 1`) resulto mas lenta en Strix Halo (37,5 frente a 44,7 tok/s tras el prompt de 1.641 tokens), por lo que el comando de servicio recomendado no la activa.
- Idiomas soportados: no disponible. La evaluacion de calidad publicada se hizo con un documento en ingles.
- Licencia MIT, sin restricciones conocidas para uso comercial, pero el modelo base y el proyector de vision proceden de inclusionAI y su model card no se ha revisado en esta ficha.
- No se han publicado datos sobre sesgos, tasas de alucinacion ni comportamiento en idiomas distintos del ingles.
- El rendimiento en GPUs AMD distintas de Strix Halo es una vista previa sin velocidades publicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Ling-3.2-air-ROCmFP4-STRIX-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Cuantizaciones GGUF con datos de calibracion: https://huggingface.co/bartowski/Ling-3.2-air-GGUF
- Runtime Super Roc: https://github.com/kingjones30/superroc
- Release 0.25.0 de Super Roc: https://github.com/kingjones30/superroc/releases/tag/v0.25.0
- Build AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Incidencias de compatibilidad en otras GPUs AMD: https://github.com/kingjones30/superroc/issues/4
- Documentacion del modelo en Super Roc (enlace truncado en la model card): docs/models/ling-3.2-air
