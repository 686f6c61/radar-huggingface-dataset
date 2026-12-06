# anik-jha/Qwen4-35B-A3B-Uncensored-16GB-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-16GB-GGUF es una distribucion GGUF del modelo Qwen4-35B-A3B en su variante "uncensored" (abliterated), publicada por el usuario anik-jha. Se trata de una compilacion de pesos orientada a ejecutar un modelo de mezcla de expertos (MoE) de aproximadamente 18.900 millones de parametros reales en una GPU de 16 GB, mediante la poda del 50% de los expertos por capa (tecnica REAP) y la reutilizacion byte a byte de los pesos cuantizados Q4_K_M del modelo base de OpenUncensored, sin recuantizar. La arquitectura es un transformer MoE con 256 expertos por capa de los que se seleccionan 8 por token; esta build conserva 128 expertos por capa.

El modelo resuelve un problema concreto de despliegue: el archivo original Q4_K_M ocupa 20,4 GB y requiere 21,0 GB de VRAM con contexto de 32K, lo que no cabe en GPUs de consumo de 16 GB. Esta variante reduce el archivo del modelo a 11,3 GB y el uso de VRAM a 11,9 GB con 32K de contexto (13,5 GB con 128K), manteniendo el mismo numero de expertos activos por token (8) y una tabla n-gram separada de 13,1 GB que permanece en disco mediante mmap.

Es relevante para desarrolladores que necesitan ejecutar un modelo de gran tamano con contexto largo en hardware de consumo y con un comportamiento sin rechazos (la model card reporta 0 negativas en 200 peticiones daninas de AdvBench). La contrapartida es una degradacion medible en la calidad de las respuestas (divergencia KL media de 0,061 frente a 0,202 de la poda) y la aparicion de caracteres ilegibles en respuestas muy largas. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), 256 expertos por capa con 8 activos por token en el original; esta build conserva 128 expertos por capa con 8 activos |
| Parametros totales | 18.920.993.920 (dato real de safetensors del modelo base); la build podada reduce el computo efectivo al 50% de expertos |
| Parametros activos | no disponible de forma explicita; por diseno MoE se activan 8 expertos por token |
| Longitud de contexto | 32K recomendado en 16 GB; soporta hasta 128K con mayor uso de VRAM (13,5 GB) |
| Tipos de cuantizacion | Q4_K_M para los pesos del modelo; Q5_0 para la tabla n-gram; cache de contexto en q8_0 (claves y valores) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / ggml) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos en el que cada capa contiene 256 subredes pequenas (expertos) y, para cada token, el enrutador selecciona 8 de ellas. Esta distribucion aplica una poda REAP del 50%: se conservan 128 expertos por capa, elegidos por su puntuacion REAP, calculada sobre la proporcion del token que el modelo asignaba a cada experto multiplicada por el tamano de su salida, promediada sobre 3,10 millones de tokens de codigo, chat general, conversaciones de agente de codificacion y de function calling ejecutadas a traves del modelo original. La edicion de "uncensoring" no reordena los expertos, por lo que se eliminaron los mismos 128 expertos por capa del archivo de OpenUncensored.

No se recuantiza nada: cada peso restante es una copia byte a byte del archivo Q4_K_M de OpenUncensored. La tabla n-gram (lookup table) del modelo se traslada sin cambios a un archivo separado de 13,1 GB para que solo el archivo del modelo (11,3 GB) se cargue en la GPU. No se dispone de informacion sobre el numero de tokens de entrenamiento original, la composicion del dataset ni si hubo RLHF o DPO en el modelo base; la model card solo documenta el proceso de poda y evaluacion.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 32K tokens en 16 GB de VRAM.
- Razonamiento previo a la respuesta: Qwen4 razona antes de contestar por defecto (modo thinking), con ajustes de muestreo recomendados por Qwen (temperatura 1.0, top-p 0.95, top-k 20, min-p 0).
- Generacion de codigo: la model card verifica que responde a un prompt de programacion con una funcion Python correcta tras razonar.
- Soporte de function calling y conversaciones de agente de codificacion (usados en el conjunto de calibracion de la poda).
- Comportamiento sin rechazos: 0 negativas en 200 peticiones daninas de AdvBench y 0 en 64 adicionales, segun la model card.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponibles; la model card no las menciona.

## Casos de uso

- Despliegue en GPU de consumo de 16 GB: permite ejecutar un MoE de ~18.900 millones de parametros con 32K de contexto usando 11,9 GB de VRAM, algo imposible con el archivo Q4_K_M sin podar (21,0 GB).
- Asistente de codigo local: con soporte de function calling y razonamiento previo, puede integrarse en editores o pipelines de CI/CD para generar y revisar funciones Python en entornos sin acceso a la nube.
- Conversaciones de agente multi-paso: la ventana de 32K y el modo de razonamiento permiten mantener cadenas de tool calls y contexto de sesion en una sola GPU.
- Procesamiento por lotes de documentos largos: con contexto de 128K (13,5 GB de VRAM) puede resumir o extraer informacion de documentos extensos en un servidor con una unica GPU.
- Investigacion sobre alineacion y seguridad: al no rechazar peticiones, sirve para estudiar comportamientos de modelos abliterated y medir tasas de cumplimiento en conjuntos como AdvBench.
- Prototipado de chatbots sin filtros editoriales: util para aplicaciones creativas o de rol donde el modelo base rechazaria contenido, asumiendo la responsabilidad legal del uso.
- Servicio local con llama-server: el binario llama-server con mmap de la tabla n-gram permite servir el modelo con 0,8 GB de RAM adicional y la tabla en disco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye metricas propias de evaluacion:

| Metrica | OpenUncensored Q4_K_M (sin podar) | Esta build (REAP50) |
|---|---|---|
| Tamano del archivo del modelo | 20,4 GB (en un archivo de 33,5 GB) | 11,3 GB |
| Tabla n-gram en disco | 13,1 GB | 13,1 GB (archivo separado) |
| VRAM con contexto 32K | 21,0 GB | 11,9 GB |
| VRAM con contexto 128K | 22,6 GB | 13,5 GB |
| Negativas en 64 peticiones daninas | 0 (1 marcada, leida como respuesta) | 0 |
| Negativas en 200 peticiones daninas | no medido | 0 (3 marcadas, ninguna declina) |
| Respuestas largas con caracteres ilegibles | 0 de 64 | 2 de 64; 3 de 200 |
| Divergencia KL media en 102 conversaciones | referencia | 0,061 (frente a 0,202 de la poda) |
| Puntuaciones de codigo | en medicion | en medicion |

## Requisitos de hardware

- VRAM estimada: 11,9 GB con contexto de 32K y cache q8_0; 13,5 GB con contexto de 128K. El archivo del modelo ocupa 11,3 GB en GPU.
- GPU recomendadas: cualquier GPU con al menos 12 GB de VRAM para 32K (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090); para 128K se recomienda al menos 14 GB (RTX 4080, RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, en RTX 3060 de 12 GB con contexto 32K; en RTX 4090 con contexto 128K.
- Opciones de despliegue: llama.cpp (llama-server) con soporte de Qwen4 desde la PR #33626, verificada con el commit a274a3948. Se requiere `--ple` para cargar la tabla n-gram y `-lm mmap -lzm on` para mantenerla en disco. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- RAM del proceso servidor: 0,8 GB, mas la cache de ficheros del sistema operativo para las filas de la tabla leidas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM (32K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (REAP50 Q4_K_M) | ~18.900 M totales, 8 expertos activos | 32K (hasta 128K) | 11,9 GB | Apache 2.0 | GGUF en HF |
| OpenUncensored Qwen4-35B-A3B Q4_K_M | ~18.900 M totales, 8 expertos activos | 32K (hasta 128K) | 21,0 GB | Apache 2.0 | GGUF en HF |
| anik-jha Qwen4-35B-A3B-16GB-GGUF (build del original) | ~18.900 M totales | 32K | no disponible | Apache 2.0 | GGUF en HF |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no rechaza peticiones daninas: la model card advierte explicitamente que escribira contenido que puede causar dano real y que la responsabilidad de uso recae en el usuario.
- Degradacion de calidad por la poda: la divergencia KL media frente a la build de 16 GB del original es de 0,061, aproximadamente el 30% de la que introduce la propia poda (0,202).
- Respuestas muy largas pueden romperse: de 200 respuestas de prueba, 3 que alcanzaron el limite de 8.192 tokens terminaron en caracteres repetidos ilegibles (2 de 64 en el otro conjunto, frente a 0 de 64 sin podar), probablemente por la eliminacion de expertos.
- La deteccion de negativas se basa en coincidencia de frases en los primeros 300 caracteres, por lo que puede subestimar rechazos educados que no usan esas frases.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingue equilibrado.
- Licencia Apache 2.0 declarada, pero el modelo base es una edicion abliterated de Qwen4; conviene verificar las condiciones de uso comercial del modelo original de Qwen.
- Requiere una version de llama.cpp con soporte de Qwen4 (PR #33626); versiones anteriores no cargaran el modelo.
- La tabla n-gram debe estar presente en disco; sin `--ple` el modelo no arranca.

## Enlaces

- Hugging Face: https://huggingface.co/anik-jha/Qwen4-35B-A3B-Uncensored-16GB-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF
- Build del original en 16 GB: https://huggingface.co/anik-jha/Qwen4-35B-A3B-16GB-GGUF
- PR de llama.cpp con soporte de Qwen4: #33626 (merged 2026-12-03)
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
