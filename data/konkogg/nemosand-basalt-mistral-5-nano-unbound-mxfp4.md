# KonKoGG/NemoSand-Basalt-Mistral-5-Nano-Unbound-MXFP4

## Resumen

NemoSand-Basalt-Mistral-5-Nano-Unbound-MXFP4 es una distribucion empaquetada (instalador Linux x86-64 y脚本 de servicio) construida por el usuario KonKoGG sobre el modelo base denso/MoE Mistral-5-Nano-95B-A7B-Unbound-Basalt, con adaptador de memoria dispersa Engram extraido de DeepSeek-V4.1-Flash. En lugar de ofrecer unicamente pesos, el repositorio empaqueta el motor Basalt 0.11.0, optimizaciones GPU asimetricas, un perfil de cuatro slots y una libreria de tokenizer parcheada, junto con instrucciones para descargar por separado los pesos originales.

El modelo utiliza una arquitectura Mistral (MoE con 95B parametros totales y 7B activos, segun el identificador) cuantizada en MXFP4 y orientada a inferencia multi-GPU en dos tarjetas NVIDIA Blackwell de 16 GB (RTX 5080 y RTX 5060 Ti). Ademas, incorpora un adaptador de memoria Engram que lee filas seleccionadas de una tabla de memoria derivada de DeepSeek-V4.1-Flash, sin cargar el generador de DeepSeek. El perfil de referencia declara una ventana de contexto de 1.048.576 posiciones compartida entre hasta cuatro peticiones activas y un encoder de vision dinamico.

Su relevancia actual es fundamentalmente practica: documenta un despliegue reproducible de un modelo MoE de gran tamano sobre hardware consumer de gama alta con 320 GB de NVMe y 128 GB de RAM del host, con una tasa medida de 218-225 tok/s en modo clasico y 260-270 tok/s con memoria elastica R112 (muestra pequena, de dos respuestas por condicion). No obstante, el propio autor advierte de que el paquete portable no se ha benchmarkeado end-to-end en una maquina fresca.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral 5 Nano tipo MoE (base Unbound Basalt) con adaptador de memoria Engram sobre DeepSeek-V4.1-Flash |
| Parametros totales | 95B (segun identificador del modelo base) |
| Parametros activos | 7B (segun identificador A7B) |
| Longitud de contexto | 1.048.576 posiciones compartidas por hasta cuatro peticiones activas |
| Tipos de cuantizacion | MXFP4 para el modelo principal; Q8 para el donante Engram; FP8 para la KV cache |
| Idiomas soportados | no disponible |
| Licencia | other (mitnc-1.0), con terminos upstream adicionales |
| Formato de pesos | Assets originales MXFP4 y GGUF (modelo, vocabulario y tabla Engram); instalador Linux x86-64 tar.gz |

## Arquitectura y entrenamiento

El backbone es Mistral 5 Nano 95B A7B Unbound Basalt, un transformer MoE con 95.000 millones de parametros totales y 7.000 millones activos por token, cuantizado a MXFP4. Sobre el se anade el adaptador M4 Sparse de NemoSand, que proyecta ventanas de tokens de Mistral al tokenizer de DeepSeek y lee filas seleccionadas de una tabla de memoria Engram derivada de DeepSeek-V4.1-Flash (donante Q8 de 208,90 GB; adaptador M4 en FP16; alpha 0,80; segundo mixer). El generador de DeepSeek no se carga en ningun momento: se usa solo su tabla de memoria. Ademas, el modelo incluye un encoder de vision dinamico, drafting MTP con cuatro tokens de borrador, KV en FP8 y una cache de conversacion y restauracion de hasta 32 GiB en disco y 4 GiB en RAM.

El repositorio no documenta detalles del entrenamiento original (tokens, composicion del dataset, RLHF/DPO). La cuantizacion a MXFP4 y las optimizaciones de motor (Basalt 0.11.0, "R86 asymmetric GPU optimizations", perfil R112 de cuatro slots) son trabajo de ajuste y empaquetado, no de preentrenamiento. El instalador verifica los hashes de los assets originales publicados por nokeepai y Unsloth, y parchea el loader para que los 262.144 IDs del vocabulario coincidan en bytes, atributos, flags y scores.

## Capacidades

- Generacion de texto multilingue (idiomas no documentados en el modelo card).
- Razonamiento multi-paso con tokens de razonamiento incluidos en la generacion.
- Comprension de imagenes (pipeline `image-text-to-text`, encoder de vision dinamico).
- Recuperacion de contexto largo: se verifico una prompt de 1.047.544 tokens que devolvio un marcador al inicio tras unos 16,5 minutos.
- Memoria Engram esporadica: lectura de filas seleccionadas de la tabla de DeepSeek-V4.1-Flash como memoria externa.
- Drafting especulativo via MTP (cuatro tokens) y cache KV en FP8.
- Servidor compatible con la API de OpenAI en `/v1`, con modelo `nemosand` y clave local en `state/api.key`.
- Restauracion de prefijos coincidentes desde cache de conversation persistente (hasta 32 GiB en disco).

No se documenta soporte explicito de tool calling, function calling ni agentes en la informacion disponible.

## Casos de uso

- Asistentes conversacionales de contexto muy largo: con 1.048.576 posiciones y cache de conversacion persistente de 32 GiB, el modelo puede mantener hilos extensos y restaurar prefijos ya procesados sin recalcularlos.
- Recuperacion sobre documentacion corporativa masiva: la prueba de 1.047.544 tokens demuestra que puede localizar informacion al principio de prompts gigantes, util para auditar bases documentales o expedientes completos.
- Analisis de documentos con imagenes: al incluir encoder de vision, permite procesar capturas, diagramas o paginas escaneadas junto a texto en un unico pipeline image-text.
- Generacion de prosa y redaccion asistida: el benchmark de prosa (225,30 tok/s clasico, 260,76 tok/s con memoria elastica R112) indica que el perfil esta optimizado para generacion continua en local.
- Laboratorio de investigacion sobre memoria externa: el adaptador M4 Sparse y la tabla Engram permiten experimentar con lectura esporadica de memoria tipo DeepSeek sobre un backbone Mistral sin cargar el modelo donante.
- Despliegue local privado compatible con OpenAI: el servidor expuesto en `127.0.0.1:8080/v1` permite conectar clientes existentes sin salida a internet, util para entornos con datos sensibles.
- Benchmarking de motores de inferencia: el repositorio incluye datos crudos y metodo de prueba para comparar configuraciones de memoria reservada frente a memoria elastica en dos Blackwell.

## Benchmarks y rendimiento

| Configuracion | Prompt de conversacion | Prompt de prosa |
|---|---:|---:|
| Memoria reservada (R112, 4 slots) | 218,41 tok/s | 225,30 tok/s |
| Memoria elastica R112 | 270,98 tok/s | 260,76 tok/s |

Condiciones: dos tarjetas (RTX 5080 16 GB primero, RTX 5060 Ti 16 GB despues), relojes de stock, cuatro slots activos, una peticion activa, dos respuestas semilla por resultado; la tasa incluye tokens de razonamiento y excluye procesamiento de prompt.

Prueba de recuperacion: prompt fresca de 1.047.544 tokens, unos 16,5 minutos, devolvio el marcador al inicio.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El propio autor advierte de que la muestra de cuatro respuestas visibles no permite establecer calidad en otras tareas y que el paquete portable no se ha medido end-to-end en una maquina fresca.

## Requisitos de hardware

- Dos GPU NVIDIA Blackwell de 16 GB: configuracion de referencia con RTX 5080 y RTX 5060 Ti, con placement de expertos y proyecciones seleccionadas en la segunda tarjeta.
- Host x86-64 con CPU x86-64-v3 y 128 GB de RAM.
- Unos 320 GB de NVMe libre: el instalador descarga 268,43 GB de assets (59,21 GB del modelo Unbound MXFP4, 208,90 GB del donante Engram Q8 y cabeceras/vocabulario), mas dependencias de runtime y 32 GiB de cache de conversacion. El instalador portable ahorra unos 53 GB al descargar solo 19,18 MB de metadatos de vocabulario.
- Sistema: Linux x86-64, glibc 2.38+, GLIBCXX_3.4.32, driver NVIDIA R580 o superior, CUDA 13 con cuBLAS y cuBLASLt, Python 3.12-3.14 con venv y pip, curl y libgomp.
- Despliegue: motor Basalt 0.11.0 incluido en el release; servidor propio compatible con OpenAI. vLLM, llama.cpp, Ollama y TGI no se mencionan para este empaquetado.
- Latencia y throughput: 218-271 tok/s de generacion en el hardware de referencia; recuperacion de 1,05M de tokens en ~16,5 minutos.
- No cabe en una GPU consumer unica ni en GPUs consumer de generacion anterior: el requisito explicito es doble Blackwell de 16 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NemoSand-Basalt-Mistral-5-Nano-Unbound-MXFP4 | 95B totales / 7B activos | 1.048.576 | mitnc-1.0 + terminos upstream | Empaquetado Linux para doble Blackwell 16 GB con adaptador Engram |
| nokeepai/Mistral-5-Nano-95B-A7B-Unbound-Basalt | 95B / 7B | no disponible | no disponible | Base directa; sin adaptador Engram ni instalador |
| nokeepai/Mistral-5-Nano-95B-A7B-Unbound-GGUF | 95B / 7B | no disponible | no disponible | Solo aporta el vocabulario en este paquete |
| unsloth/DeepSeek-V4.1-Flash-1214-GGUF | no disponible | no disponible | no disponible | Usado unicamente como donante de la tabla Engram Q8 |

No se dispone de tasas comparativas publicadas para los modelos de referencia en esta misma configuracion.

## Limitaciones y advertencias

- El paquete portable no se ha benchmarkeado end-to-end en un sistema GPU limpio; las tasas publicadas corresponden a un despliegue anterior.
- Requiere dos GPU Blackwell de 16 GB, 128 GB de RAM de host y ~320 GB de NVMe: no es desplegable en hardware inferior sin cambios no documentados.
- La muestra de evaluacion de calidad es de dos respuestas semilla por condicion; no hay benchmarks estandar y no se puede inferir calidad general.
- Idiomas soportados no documentados.
- Licencia `mitnc-1.0` con terminos upstream adicionales (Mistral, DeepSeek, nokeepai): revisar el enlace de licencia antes de uso comercial.
- Riego de alucinacion no cuantificado; la recuperacion a 1M de contexto se verifico con un solo marcador.
- El instalador ejecuta descargas, parcheo de loader y servidor local: conviene ejecutarlo como usuario normal en un directorio nuevo y mantener `state/api.key` privada.
- La integracion Engram solo funciona con el ejecutable incluido; abrir el archivo Unbound original en un Basalt agregado ejecuta solo el backbone.
- No se documenta soporte de tool calling ni function calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KonKoGG/NemoSand-Basalt-Mistral-5-Nano-Unbound-MXFP4
- Release Linux: https://huggingface.co/KonKoGG/NemoSand-Basalt-Mistral-5-Nano-Unbound-MXFP4/resolve/main/NemoSand-Basalt-R112-linux-x86_64.tar.gz?download=true
- Sumas SHA-256: https://huggingface.co/KonKoGG/NemoSand-Basalt-Mistral-5-Nano-Unbound-MXFP4/raw/main/SHA256SUMS
- Fuente y datos de benchmark: https://github.com/2jztricks/basalt-nemosand/tree/01e36ac730f0ebedf963502d9cec67b6a0d4fb63/tools/nemosand/experiments/m4-vision-batch
- Licencia: https://github.com/RNA4219/NemoSand/blob/7a3903452055d2e687830d4bf6d5c79ad57c23a6/LICENSE
- Modelo base: https://huggingface.co/nokeepai/Mistral-5-Nano-95B-A7B-Unbound-Basalt/tree/205b87026f4dbcc709562457e70bdfcd238da25b
- Vocabulario Unbound GGUF: https://huggingface.co/nokeepai/Mistral-5-Nano-95B-A7B-Unbound-GGUF/tree/f23aa18d9708b8ab9791a55f23ca4ab9021d2098
- Donante DeepSeek V4.1 Flash: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF/tree/d84dcdef7b153330554f89c54070152486b12b8f
- RNA4219 NemoSand: https://github.com/RNA4219/NemoSand
- Adaptador M4 Sparse: https://github.com/RNA4219/NemoSand/releases/tag/v0.1.0
- Motor Basalt: https://github.com/jesdga95/basalt/tree/468552bf6a082ac527a7133d749c5702ff7da019
- llama.cpp b13525: https://github.com/
