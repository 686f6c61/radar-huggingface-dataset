# AegonInfer/MiniCPM5-2B-aegon

## Resumen

AegonInfer/MiniCPM5-2B-aegon es un empaquetado en formato `.aegon` v1 del modelo base openbmb/MiniCPM5-2B, preparado para el motor de inferencia on-device Aegon, orientado a dispositivos Android con GPU Adreno (Vulkan) y NPU Hexagon v75. El paquete permite ejecutar el modelo sin SDK propietario en smartphones Snapdragon 8 Gen 3, con carga zero-copy mediante `mmap` y verificacion SHA-256.

El modelo subyacente es un decoder transformer denso de 42 capas con atencion GQA (16 cabezas Q y 2 KV), SwiGLU, tamano oculto de 2048, tamano intermedio de 6144 y vocabulario de 130.560 tokens. La cuantizacion `q4` reduce los pesos a 4.5 bits por peso mediante grupos simetricos de 32 elementos con escalas FP16 alineadas a 128 bytes, facilitando cargas directas en Neon/HVX/Vulkan.

Su relevancia actual reside en que demuestra inferencia de un modelo de aproximadamente 2B en un telefono, con velocidades de decodificacion de entre 21 y 68 tok/s segun tarea, backend y decodificacion especulativa n-gram. Es texto unicamente, sin encoder de vision, y no incluye drafter empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer denso de 42 capas con atencion GQA (16 Q / 2 KV), SwiGLU, hidden size 2048, intermediate size 6144 y vocabulario de 130.560 tokens |
| Parametros totales | Aproximadamente 2B, segun el nombre del modelo base; cifra exacta no disponible |
| Parametros activos | No aplica: modelo denso, no MoE |
| Longitud de contexto | 2048 tokens en los benchmarks publicados con `--max-ctx 2048`; maxima soportada no disponible |
| Tipos de cuantizacion | Perfil `q4` con cuantizacion simetrica de grupo 32 en 4 bits (Q4_G32, 4.5 bits/peso, escalas FP16) y pesos RMSNorm en FP32 |
| Idiomas soportados | No disponible; el material publica el aviso tags con `region:us`, sin listado de idiomas |
| Licencia | Apache License 2.0 |
| Formato de pesos | `.aegon` v1, archivo `MiniCPM5-2B-q4.aegon` de 1.419.352.320 bytes (1.42 GB), con checksums SHA-256 en `manifest.json`; empaquetado desde safetensors BF16 oficiales del modelo base |

## Arquitectura y entrenamiento

El modelo empaquetado corresponde a una arquitectura decoder transformer densa de 42 capas, con atencion grouped-query (16 cabezas de consulta y 2 cabezas clave-valor), activacion SwiGLU, dimension oculta 2048 y dimension intermedia 6144. El vocabulario se eleva a 130.560 tokens. El modelo base se distribuye oficialmente en safetensors BF16 y este paquete no reentrena los pesos, sino que los cuantiza al perfil `q4`: todas las proyecciones lineales del tronco usan nibbles de 4 bits empaquetados con grupos simetricos de 32 elementos y escalas FP16 alineadas a 128 bytes, mientras que los pesos de RMSNorm se mantienen en FP32. Los archivos `.aegon` alinean cada tensor a fronteras de 128 bytes e incorporan configuracion y tokenizer para inicio zero-copy con `mmap`.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre procesos de RLHF o DPO del modelo base. Respecto a innovaciones tecnicas del motor, el paquete soporta tres backends en Snapdragon 8 Gen 3: Vulkan sobre Adreno GPU, Hexagon v75 NPU y modo hibrido (prefill en Vulkan y decodificacion en Hexagon). No incluye un drafter companion; la decodificacion especulativa n-gram integrada si esta activa, mientras que el autoring DSpark no se habilita en los benchmarks publicados porque no compensa en prosa libre en telefono.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas no especificados; el listado de idiomas no esta disponible en la ficha.
- Razonamiento, matematicas y codigo general del modelo base MiniCPM5-2B; no hay datos especificos de benchmark de estas tareas en la informacion disponible.
- Inferencia on-device en Android sin SDK propietario, con backends Vulkan, Hexagon NPU e hibrido.
- Decodificacion especulativa n-gram integrada, con ganancias notables en tareas tipo needle: hasta 67.8 tok/s en Vulkan con `plain / spec`.
- Carga zero-copy mediante `mmap`, configuracion y tokenizer embebidos y verificacion SHA-256.
- No soporta vision: es un modelo solo texto, sin encoder visual.
- Soporte de tool calling, function calling, uso de agentes o modo de razonamiento thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues detalladas: no disponible.

## Casos de uso

- Asistentes de productividad 100 % locales en Android: para resumenes, reescritura o redaccion dentro de apps sin conexion, el paquete `q4` de 1.42 GB se carga zero-copy y ocupa alrededor de 1.63 GB de RSS pico en Vulkan, evitando enviar datos del usuario a la nube.
- Busqueda y respuesta sobre documentos en el dispositivo: en tareas de tipo needle (pregunta-respuesta sobre texto insertado), el backend Vulkan alcanza hasta 67.8 tok/s con decodificacion especulativa n-gram, lo que permite consultas interactivas sobre notas y correos locales.
- Autocompletado contextual en editores moviles: el modelo usa una ventana de 2048 tokens, suficiente para sugerencias de parrafo o frase, y el backend Hexagon reduce el consumo a 1.27 GB de RSS pico frente a 1.63 GB en Vulkan, lo que ayuda en telefonos con memoria ajustada.
- Bots conversacionales de dominio acotado en apps de salud, educacion o comercio: la licencia Apache 2.0 permite uso comercial y el motor funcione sin vendor SDK, simplificando auditoria de privacidad y distribucion.
- Generacion asistida de respuestas en herramientas internas de campo: por ejemplo, resumentes de partes de incidencias o soporte en pantalla, con latencia decreciente al combinar Vulkan para prefill (249 tok/s) y Hexagon para decode en modo hibrido (239 tok/s prefill y 22.8-51 tok/s decode segun tarea).
- Prototipado y evaluacion de arquitecturas on-device: el sistema de archivos `.aegon` con metadata y checksums en `manifest.json` facilita pruebas reproducibles de cuantizacion y comparacion entre backends en un mismo telefono de referencia.
- Inferencia en segundo plano con ahorro de energia: el modo Hexagon v75 NPU permite desplazar la decodificacion fuera de la GPU y reducir el RSS pico a 1.27 GB, util para procesar notificaciones o clasificar mensajes localmente.

## Benchmarks y rendimiento

Resultados publicados en BENCHMARKS.md sobre Samsung Galaxy S24 Ultra (Snapdragon 8 Gen 3, Adreno 750 Vulkan 1.3 y Hexagon v75 NPU), con `--temp 0`, 160 tokens nuevos y `--max-ctx 2048`. Las columnas de decodificacion indican tok/s en formato `plain / spec` con decodificacion especulativa n-gram:

| Backend | Prose (tok/s) | Needle (tok/s) | Needle_long (tok/s) | Needle prefill (tok/s) | RSS pico |
|---|---:|---:|---:|---:|---:|
| Vulkan | 30.1 / 31.7 | 29.7 / 67.8 | 28.3 / 52.1 | 249 | 1.63 GB |
| Hexagon | 29.7 / 31.4 | 26.7 / 49.0 | 21.0 / 36.6 | 85 | 1.27 GB |
| Hybrid | 29.9 / 31.6 | 26.9 / 49.8 | 22.8 / 36.3 | 239 | 1.51 GB |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- Se ejecuta en smartphones Android con Snapdragon 8 Gen 3; referencia verificada: Samsung Galaxy S24 Ultra (SM-S928U1) con Adreno 750 Vulkan 1.3 y Hexagon v75 NPU.
- Memoria: archivo `q4` de 1.42 GB y RSS pico medido de 1.63 GB en Vulkan, 1.27 GB en Hexagon y 1.51 GB en hibrido.
- No cabe en GPUs de consumo de escritorio segun la informacion disponible; el motor Aegon es para Android on-device.
- Despliegue: aplicacion Aegon Bench (descarga con verificacion SHA-256) y CLI `aegon-cli` con `--backend vulkan` o `--backend hexagon`.
- Compatibilidad con llama.cpp, vLLM, Ollama o TGI: no disponible; no se documenta conversion a GGUF.
- Latencia y throughput: prefill de 249 tok/s (Vulkan), 85 tok/s (Hexagon) y 239 tok/s (hibrido); decodificacion de 21,0 a 67,8 tok/s segun backend, tarea y uso de decodificacion especulativa.
- GPU recomendadas: Adreno 750 en el telefono de referencia; otras GPU no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| AegonInfer/MiniCPM5-2B-aegon | ~2B (cifra exacta no disponible) | 2048 en benchmarks; maxima no disponible | Decodificacion 21-68 tok/s en S24 Ultra segun backend y tarea | Apache 2.0 | Hugging Face, formato `.aegon` v1; motor Aegon |
| openbmb/MiniCPM5-2B (base) | ~2B | no disponible | no disponible | Apache 2.0 | Hugging Face, safetensors BF16 |
| Otros modelos Android on-device de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa disponible es con el modelo base del que deriva: misma licencia, pero el paquete de AegonInfer anade cuantizacion `q4`, configuracion y tokenizer embebidos, y rutas de ejecucion Vulkan/Hexagon/Hibridas. No hay datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo solo texto: no hay encoder visual ni capacidades multimodales.
- Los benchmarks publicados se limitan a hardware concreto (Galaxy S24 Ultra, Snapdragon 8 Gen 3); no hay datos de otros dispositivos y el rendimiento puede variar.
- La ventana de contexto verificada es de 2048 tokens en los benchmarks; la maxima real no esta documentada.
- No se informa de los idiomas soportados, por lo que no hay garantia de calidad fuera de los idiomas que el modelo base cubra.
- Riesgo de alucinacion y sesgos: no se han publicado evaluaciones de seguridad, sesgos o tasas de alucinacion en la informacion disponible.
- El perfil `q4` de 4.5 bits/peso introduce perdida de precision frente a los safetensors BF16 originales; no hay comparativa publicada de degradacion de calidad.
- No se incluye drafter companion y DSpark no se activa porque no compensa en prosa libre en telefono; la decodificacion especulativa disponible es la n-gram integrada.
- La licencia Apache 2.0 permite uso comercial, pero debe mantenerse la atribucion al modelo base openbmb/MiniCPM5-2B y el texto de licencia incluido en el repo.
- El repo tiene 0 descargas y 0 likes en la fecha de consulta, creado el 2026-12-21 y actualizado el 2026-12-23, por lo que el respaldo de la comunidad es minimo.
- El paquete depende del motor Aegon; no se documenta interoperabilidad con otros runtimes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AegonInfer/MiniCPM5-2B-aegon
- Modelo base en Hugging Face: https://huggingface.co/openbmb/MiniCPM5-2B
- Motor de inferencia Aegon: https://aegoninfer.dev
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
