# AXERA-TECH/Muse-Glimmer-1.5-30B-AX8860-llama.cpp

## Resumen

Muse-Glimmer-1.5-30B-AX8860-llama.cpp es un paquete de despliegue publicado por AXERA-TECH que adapta el modelo multimodal Muse-Glimmer-1.5-30B (procedente de meta-models/Muse-Glimmer-1.5-30B-GGUF) para ejecutarse sobre los aceleradores NPU AX8860 y AX8860P mediante el backend ggml-axera de llama.cpp. Incluye los pesos en formato GGUF INT4-Q4_K, un modelo borrador para decodificación especulativa DFlash2, los pesos de proyección visual mmproj, binarios aarch64 estáticos y scripts de arranque y de reproducción de benchmarks.

El modelo cubre texto e imagen (pipeline image-text-to-text), admite ventanas de contexto de hasta 256K tokens y se ofrece con un servidor compatible con la API de OpenAI. Su relevancia radica en que permite ejecutar un modelo de aproximadamente 27.850 millones de parámetros en hardware NPU de borde sin reconversión offline de pesos ni compilación previa de ficheros .axmodel, reutilizando directamente el GGUF estándar de la comunidad.

Según las mediciones del autor en AX8860P (4 núcleos NPU), el rendimiento alcanza 10,83 t/s en decodificación nativa, hasta 50,75 t/s con decodificación especulativa DFlash2 en tareas matemáticas (4,69× de aceleración), prefill de 1.388,92 t/s con 4K de contexto y 453,96 t/s con 256K, además de 1,08 s para la codificación de una imagen en el codificador ViT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con decodificador autoregresivo, atención de ventana deslizante (SWA) y atención de contexto largo con FP8 por bloques; codificador visual ViT de 50 capas tipo SigLIP más proyección multimodal |
| Parametros totales | 27.854.794.240 (metadatos del Hub, etiquetado comercialmente como 30B) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 262.144 tokens (256K) |
| Tipos de cuantizacion | INT4-Q4_K (pesos principales, modelo borrador y proyección visual) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 (según metadatos del Hub); los pesos siguen la LICENSE y USAGE_POLICY.md del modelo base meta-models/Muse-Glimmer-1.5-30B-GGUF |
| Formato de pesos | GGUF (INT4-Q4_K) |

## Arquitectura y entrenamiento

La ficha del repositorio describe el modelo como un sistema multimodal de tipo image-text-to-text que combina un decodificador de lenguaje con un codificador visual ViT de 50 capas de la familia SigLIP y una capa de proyección hacia el espacio del modelo de lenguaje. La atención incorpora ventana deslizante (SWA) y una variante de atención de contexto largo con FP8 por bloques, lo que permite mantener sesiones de hasta 256K tokens con un pico de memoria CMM declarado de 39,5 GiB en la configuración de contexto completo. El pipeline de inferencia emplea decodificación especulativa DFlash2 mediante un modelo borrador dedicado (dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf) con verificación sin pérdidas y hasta 15 tokens de borrador por paso.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se detalla si la arquitectura contiene componentes MoE o SSM. La innovación técnica documentada en este paquete se centra en la ejecución nativa sobre NPU AX8860 mediante ggml-axera, con grafos completamente ejecutados en NPU (cpu graphs = 0), caché de compilación persistente en AXERA_CACHE_DIR y soporte de decodificación especulativa acelerada en hardware.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Comprensión de imágenes y respuesta a preguntas sobre contenido visual (image-text-to-text), con reconocimiento de texto presente en la imagen.
- Razonamiento matemático y simbólico, con generación de derivaciones paso a paso (por ejemplo, desarrollo en serie de Maclaurin).
- Generación de código en Python y otras tareas de programación (se documenta un ejemplo de implementación de LRU con TTL).
- Generación de gráficos vectoriales SVG a partir de instrucciones en lenguaje natural.
- Contexto largo de hasta 256K tokens para documentos extensos o conversaciones prolongadas.
- Decodificación especulativa DFlash2 con el modelo borrador incluido, con aceleraciones de entre 1,37× y 4,69× según la tarea.
- Servidor compatible con la API de OpenAI (endpoint /v1/chat/completions) y clientes CLI (llama-cli, llama-completion, llama-mtmd-cli).
- Soporte de plantillas de chat mediante la opción --jinja, necesaria para el modo multimodal.
- No se documenta soporte de tool calling, function calling, agentes autónomos, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Atención al cliente multilingüe en inglés y chino: el servidor compatible con OpenAI permite integrar el modelo en un backend de chat con ventanas de hasta 256K tokens, suficiente para conservar el historial completo de conversaciones largas y documentos adjuntos sin truncar el contexto.
- Asistencia visual en el borde: con un coste de codificación ViT de aproximadamente 1,08 s por imagen, el modelo puede describir escenas, leer texto en carteles o etiquetas y responder preguntas sobre imágenes en dispositivos AX8860 sin depender de la nube.
- Generación de código en entornos de desarrollo locales: el modelo produce código Python funcional (se documenta un LRU con TTL) a 21,86 t/s con DFlash2, lo que permite su uso como asistente de autocompletado o generación de funciones en estaciones aarch64 con NPU.
- Tutoría matemática paso a paso: con 50,75 t/s en tareas de razonamiento matemático y una tasa de aceptación de borrador del 51,9 % en series de Maclaurin, resulta adecuado para explicar derivaciones detalladas en tiempo interactivo.
- Generación de gráficos SVG a partir de descripciones: el modelo puede producir ilustraciones vectoriales (se incluye el ejemplo del pelícano en bicicleta) para prototipado de iconos o diagramas en aplicaciones de diseño.
- Análisis de documentos extensos: la ventana de 256K tokens con prefill de 453,96 t/s en el tramo final permite resumir o consultar informes, contratos o bases de código completas en una sola pasada.
- Despliegue de demostraciones locales sin conexión: los binarios estáticos y los scripts run.sh y bench.sh permiten levantar un servicio de inferencia en una placa AX8860P con SDK V0.9.0+ sin acceso a internet tras la descarga inicial.

## Benchmarks y rendimiento

Los datos siguientes provienen de mediciones del autor en una placa AX8860P (4 núcleos NPU, commit a52ec505e) y no constituyen benchmarks académicos estandarizados.

Escalado de contexto sin decodificación especulativa (llama-server, -c 262144 -b 4096 -ub 4096):

| Nivel de contexto | Tokens de prompt | Prefill (t/s) | Decode en caliente (t/s) | Latencia por token (ms) |
|---|---:|---:|---:|---:|
| Corto | 16 | no disponible | 10,83 | 92,3 |
| 4K | 4.096 | 1.388,92 | 10,43 | 95,9 |
| 32K | 32.768 | 862,94 | 8,30 | 120,5 |
| 128K | 131.072 | 618,07 | 6,44 | 155,3 |
| 256K | 253.952 | 453,96 | 5,92 | 168,9 |

Decodificación especulativa DFlash2 (-c 16384 -b 2048 -ub 2048, modo caliente):

| Escenario | Decode nativo (t/s) | DFlash2 (t/s) | Aceleración | Tasa de aceptación |
|---|---:|---:|---:|---:|
| Matemáticas (serie de Maclaurin, 512 tokens) | 10,83 | 50,75 | 4,69× | 51,9 % (452/871) |
| Generación de código (LRU con TTL en Python, 512 tokens) | 10,83 | 21,86 | 2,02× | 17,7 % (369/2.082) |
| Preguntas técnicas en chino (512 tokens) | 10,83 | 17,00 | 1,57× | 12,4 % (328/2.650) |
| Generación de SVG (960 tokens) | 10,83 | 14,80 | 1,37× | 9,7 % (566/5.826) |

Codificación visual (ViT + proyección, imagen de prueba bus.jpg de 1080×810, en caliente):

| Métrica | Tiempo | Detalle |
|---|---:|---|
| Codificación completa | 1,08 s (1.083 ms) | 50 capas ViT: 1.074 ms; proyección (T=972): 9 ms |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K ni similares) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: placa de desarrollo AXERA AX8860 o AX8860P con SDK V0.9.0 o superior; el autor indica compatibilidad con configuraciones de memoria CMM de 48, 64 y 112 GiB.
- Memoria necesaria: 20,4 GiB de CMM aproximadamente para el servicio con 256K de contexto sin DFlash; 39,5 GiB de pico en CMM con el contexto completo en modo de test de 256K; el tamaño del repositorio es de 19,6 GB.
- No cabe en GPU de consumo convencional: la ejecución documentada es sobre NPU aarch64 mediante el backend ggml-axera, no sobre CUDA ni Metal.
- El paquete incluye binarios estáticos aarch64 (llama-cli, llama-server, llama-completion, llama-bench, llama-mtmd-cli, llama-perplexity) y scripts run.sh y bench.sh.
- No se documenta el despliegue con vLLM, TGI, Ollama ni llama.cpp estándar sobre CPU; las instrucciones solo cubren el binario del repositorio sobre AX8860.
- Latencia y throughput declarados: prefill de 4K a 1.388,92 t/s descendiendo a 453,96 t/s en 256K; decodificación entre 10,83 t/s (corto) y 5,92 t/s (256K), con hasta 50,75 t/s en tareas matemáticas usando DFlash2.
- Coste de arranque: la primera ejecución compila y cachea grafos en AXERA_CACHE_DIR con aproximadamente 1 minuto de latencia; las ejecuciones posteriores cargan desde caché en milisegundos.
- Codificación de imagen: 1,08 s por imagen de 1080×810 en estado caliente, con un límite por defecto de 1.024 tokens de imagen.

## Comparativa con modelos similares

| Aspecto | Muse-Glimmer-1.5-30B-AX8860-llama.cpp | Muse-Glimmer-1.5-30B-GGUF (base) | Modelos GGUF desplegados en NPU (referencia genérica) |
|---|---|---|---|
| Parámetros | 27.854.794.240 | 27.854.794.240 | no disponible |
| Contexto | Hasta 256K | no disponible | no disponible |
| Cuantización | INT4-Q4_K | GGUF (variantes no detalladas) | no disponible |
| Multimodalidad | Sí (ViT de 50 capas + proyección) | No disponible | no disponible |
| Decodificación especulativa | DFlash2 con modelo borrador incluido | No disponible | no disponible |
| Licencia | Apache-2.0 (según Hub), sujeta a LICENSE y USAGE_POLICY.md del modelo base | no disponible | no disponible |
| Hardware de destino | AXERA AX8860 / AX8860P (llama.cpp + ggml-axera) | Genérico | no disponible |
| Rendimiento documentado | 10,83 t/s nativo; 50,75 t/s con DFlash2 en matemáticas; 1.388,92 t/s de prefill en 4K | no disponible | no disponible |

No se identifican en la información disponible otros modelos comparables de la misma categoría con datos verificables; cualquier comparación adicional requeriría benchmarks publicados por terceros.

## Limitaciones y advertencias

- Idioma: solo se declaran inglés y chino; no se confirma el rendimiento en castellano ni en otros idiomas, por lo que su uso en español requiere validación previa.
- Sesgos: no se documenta información sobre sesgos ni sobre la composición del corpus de entrenamiento.
- Alucinación: no se publican evaluaciones de fidelidad factual ni tasas de alucinación; el uso en producción exige controles externos.
- Licencia: los metadatos del Hub indican Apache-2.0, pero la ficha remite expresamente a la LICENSE y a USAGE_POLICY.md del modelo base meta-models/Muse-Glimmer-1.5-30B-GGUF, por lo que deben revisarse ambos antes del uso comercial.
- Exclusividad de hardware: la ejecución documentada depende de la NPU AX8860/AX8860P y del backend ggml-axera; no hay soporte acreditado en GPUs de consumo ni en servidores CUDA.
- Memoria: el contexto completo de 256K puede requerir un pico de 39,5 GiB de CMM, lo que descarta placas de 48 GiB si se necesita margen adicional.
- Estado de despliegue: el primer arranque implica compilación de grafos (aproximadamente 1 minuto) y el proceso no está optimizado para cargas multi-usuario; las mediciones son de un único usuario.
- Funcionalidades no documentadas: no se acredita soporte de tool calling, agentes, audio ni modo de razonamiento explícito; la multimodalidad requiere --jinja activado.
- Los datos de rendimiento no han sido reproducidos por terceros ni han pasado revisión independiente; se presentan como mediciones del autor.
- Los archivos descargados desde Hugging Face no incluyen permisos de ejecución: el autor indica lanzar los scripts con sh y verificar el contenido de bin/ antes de usarlos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AXERA-TECH/Muse-Glimmer-1.5-30B-AX8860-llama.cpp
- Modelo base (GGUF): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Ficheros incluidos en el repositorio: Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf, dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf, mmproj-Muse-Glimmer-1.5-30B-INT4.gguf, run.sh, bench.sh, bin/, pelican.svg, pelican.png, LICENSE y USAGE_POLICY.md
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios de código ni demostraciones.
