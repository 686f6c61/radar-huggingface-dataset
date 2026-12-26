# BobClawblaw/Qwen4-35B-A3B-FITQ2-3bpw-iOS

## Resumen

Qwen4-35B-A3B-FITQ2-3bpw-iOS es una versión cuantizada y empaquetada para ejecución local en dispositivos Apple de Qwen4-35B-A3B, un modelo multimodal de tipo Mixture-of-Experts (MoE) de aproximadamente 25.250 millones de parámetros totales según los metadatos del Hub. La ficha pertenece al usuario BobClawblaw y deriva del checkpoint Qwen/Qwen4-35B-A3B a través de una versión intermedia (Qwen4-35B-A3B-FITQ2-3bpw-mixed). El sistema FITQ 2.0 combina precisión mixta (bpw 3.00 en expertos enrutados) con tablas auxiliares en FP8/BF16, y añade un empaquetado específico para iOS/iPadOS con el runtime TensorFold.

El objetivo del paquete es ejecutar inferencia 100 % offline en un iPad Pro M5 de 16 GB y en iPhone 17 Pro / 17 Pro Max de 12 GB, empleando Metal 4 y un esquema de carga por bloques con caché LRU en GPU para expertos. El repositorio ocupa 36,9 GB (34,38 GiB por el propio empaquetado) e incluye torre de visión Qwen-VL de 27 bloques en BF16, por lo que cubre entrada texto+imagen. La licencia es Apache 2.0 y aparecen registrados los idiomas inglés y chino.

Su relevancia ahora es que demuestra la viabilidad de ejecutar un modelo MoE multimodal de ~25B en memoria móvil sin conexión y con un runtime de solo lectura, manteniendo calidad competitiva en tareas lógicas, matemáticas y de uso de herramientas, según la documentación del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (Qwen4 MoE) con torre de visión Qwen-VL de 27 bloques; 40 capas × 256 expertos enrutados según el empaquetado; formato de cuantización FITQ 2.0 |
| Parámetros totales | 25.250.962.471 (metadatos del Hub); la designación del nombre es 35B-A3B |
| Parámetros activos | no disponible (no se reporta el número de expertos activos por token) |
| Longitud de contexto | no disponible (hay pruebas de prefilling con hasta 35.0K tokens, sin declarar ventana máxima) |
| Tipos de cuantización | FITQ 2.0 (2.0-dev): expertos en precisión mixta fq2..fq4 a 3.00 bpw; densos y cabeza en fq6 con BF16/F32; embeddings PLE en FP8 E4M3 escalado; embeddings de token en BF16; torre de visión en BF16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (24 archivos en 11 shards) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts con 40 capas y 256 expertos enrutados según el material del empaquetado, además de proyecciones densas, `lm_head` y tablas de embedding. En esta versión cuantizada se conservan verbatim los pesos densos y de cabeza en formato `fq6`, mientras que los expertos enrutados se almacenan en celdas FITQ 2.0 de precisión mixta (fq2..fq4 y 3,00 bits por peso). Las 128 tablas de Per-Layer Embedding se convierten de BF16 a FP8 E4M3 escalado (amax 2,296875, escala 5,12695312e-03) y se eliminan 31 tensores MTP no utilizados. La torre de visión mantiene sus 27 bloques en BF16 íntegros.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo original aplicó RLHF, DPO u otras etapas de alineamiento. La innovación técnica relevante de esta publicación no está en el entrenamiento, sino en el empaquetado y el runtime: carga de tablas grandes mediante `pread()` sin reserva de dirección virtual, caché LRU en GPU para expertos (`mmap` de 32 MiB con `bufferNoCopy`) y ejecución de la torre de visión con stream por bloques usando M-RoPE 3D, orientados a límites de memoria (Jetsam) de iOS/iPadOS.

## Capacidades

- Generación de texto multimodal (entrada de texto e imagen, pipeline image-text-to-text).
- Razonamiento lógico evaluado en 10/10 preguntas, tanto con modo de pensamiento desactivado como activado; el material menciona etiquetas think y ausencia de fugas (0 leaks) en la prueba.
- Aritmética y problemas de matemáticas: 49/50 en GSM8K con el modo de pensamiento desactivado.
- Conocimiento general medido en MMLU: 51/57 (89,5 %) en la muestra de una pregunta por cada una de 57 asignaturas.
- Visión: 6/6 en la verificación integrada (lectura de imagen con salida textual asociada).
- Salidas estructuradas: 18/18 con XGrammar; un esquema o regex inválido devuelve HTTP 400.
- Llamadas a herramientas (tool calling): 5/5 en las pruebas del harness.
- Bucles agénticos de codificación (Agentic Hermes): aprobado, con 7 respuestas y 4/4 módulos leídos, sin repeticiones.
- Contexto conversacional multiturno con reutilización de caché de prompt: prueba superada con reanudación idéntica (`resumed == again: True`) y 5.633/5.649 tokens en caché.
- Muestreo determinista con semilla: 9/9 repeticiones idénticas bit a bit.
- Idiomas admitidos: inglés y chino.

## Casos de uso

- Asistente de razonamiento sin conexión en iPhone o iPad: el paquete está diseñado para ejecutarse con carga por bloques desde almacenamiento local, lo que permite consultas razonadas sin red y sin enviar datos a servidores externos, algo relevante para uso privado en movilidad.
- Análisis de documentos con imágenes en tablet: la torre de visión Qwen-VL de 27 bloques permite pasar capturas, fotos o esquemas junto a texto y obtener descripciones, transcripciones o resúmenes combinados; el coste de memoria en reposo de la torre es bajo (≈0,12 GiB de pico), por lo que cabe dentro de un iPad.
- Flujos agénticos de programación en un entorno local: las pruebas de Agentic Hermes y tool calling (5/5) indican que puede encadenar lectura de módulos, edición y generación de código en ciclos de varios pasos, útil para prototipado en escritorio Apple Silicon o en iPad con teclado.
- Automatización con salida estructurada: la compatibilidad con XGrammar (18/18 esquemas y regex) permite generar JSON o formatos fijos para integraciones con apps y servicios internos, evitando postprocesos frágiles.
- Chat multiturno con memoria de contexto: la caché de prompt reutilizada (5.633/5.649 tokens caché y TTFT de 0,138 s) favorece conversaciones largas donde el historial crece y el usuario espera respuestas rápidas tras la primera petición.
- Evaluación e investigación de cuantización móvil: el paquete incluye dossiers reproducibles (Quick Gate Dossier y trazas de la prueba de lógica), útil para medir el impacto de la precisión mixta FITQ 2.0 frente a versiones EXL3 con 2,5 y 2,0 bpw.
- Asistencia a la matemática educativa sin conexión: GSM8K en 49/50 sugiere resolución de problemas de secundaria en un dispositivo personal, lo que permite usar el modelo en aula o estudio sin red.
- Ensayos de streaming de expertos en GPU: las métricas de paridad LRU (33,43 tok/s de decode con caché de 2 GiB frente a 53,31 tok/s residente, con 32/32 tokens idénticos bit a bit) sirven como banco de pruebas para técnicas de carga dinámica de pesos.

## Benchmarks y rendimiento

Los resultados provienen del harness del autor (TensorFold 4aabbc13d3) ejecutado sobre Apple M5 Ultra, no de terceros independientes. No hay comparaciones de terceros en la información aportada.

| Prueba | Resultado | Notas |
|---|---|---|
| Logic, 10 preguntas (pensamiento off) | 10/10 (100,0 %) | 47,2 tok/s de media; 517,9 tok por respuesta; 0 truncados |
| Logic, 10 preguntas (pensamiento on) | 10/10 (100,0 %) | 51,8 tok/s de media; 613,2 tok; 810 caracteres de razonamiento; 0 fugas |
| GSM8K (pensamiento off) | 49/50 (98,0 %) | 58,4 tok/s; 0 errores; 0 cortes |
| MMLU (57 asignaturas × 1) | 51/57 (89,5 %) | 48,0 tok/s; 0 errores |
| Visión integrada | 6/6 (100,0 %) | 29,4 tok/s; 0 errores |
| Salidas estructuradas (XGrammar) | 18/18 (100 %) | Todos los esquemas y regex cumplidos |
| Tool calling | 5/5 (100 %) | Todos los casos superados |
| Muestreo con semilla | 9/9 (100 %) | Repeticiones idénticas bit a bit |
| Agentic Hermes | PASS | 7 respuestas; 4/4 módulos leídos; pico 23.670 tok; 91,0 % de caché en caliente |
| Multi-turno y caché de prompt | PASS | Cadena 4/4; TTFT 0,138 s; 5.633/5.649 tokens en caché |
| Decodificación de usuario (código, prosa, listas) | 50,2–52,7 tok/s | TTFT 0,19–0,34 s |
| Prefilling en contexto largo | 214,1 tok/s | 4,4K: 214,1; 8,8K: 207,8; 17,5K: 213,4; 35,0K: 92,2 tok/s |

De forma indirecta, en modo residente y sobre M5 Ultra, el modelo logra 53,31 tok/s de decodificación y 255,58 tok/s de prefilling; con caché LRU de expertos de 2 GiB y 4,10 GiB de pesos totales, el rendimiento baja a 33,43 tok/s de decode y 172,51 tok/s de prefilling, con paridad bit a bit en 32 tokens.

## Requisitos de hardware

- Dispositivo objetivo de movilidad: iPad Pro M5 de 16 GB e iPhone 17 Pro / 17 Pro Max de 12 GB, ejecutando Metal 4 con el runtime TensorFold v0.4.0. El tamaño efectivo de disco es de 34,38 GiB (36,9 GB de repositorio).
- Memoria GPU residente mínima observada: alrededor de 1,34 GiB para densos y cabeza, más 0,83 GiB de torre de visión (pico de 0,12 GiB al ejecutar) y un rango ajustable de 0,9 a 2,3+ GiB para caché LRU de expertos; el resto de pesos (tablas PLE y `embed_tokens`) se lee desde almacenamiento sin ocupar memoria virtual.
- En Apple M5 Ultra: los datos de referencia son de un equipo de 16 GB (iPad Pro M5) y de un M5 Ultra; no hay cifras oficiales para M1/M2/M3/M4. El paquete "de escritorio" está diseñado para Apple Silicon con Metal 4, pero no se han declarado requisitos de VRAM para GPU NVIDIA.
- Despliegue soportado: TensorFold Qwen4 iOS/iPadOS (clonar `cantkow/tensorfold-qwen4-ios`, obtener la librería estática con `./scripts/fetch_ios_lib.sh` y descargar el pack desde la pestaña Models). No se indica compatibilidad con llama.cpp, vLLM, Ollama, TGI ni MLX.
- Latencia y rendimiento: TTFT de 0,19 a 0,34 s en decodificación de usuario y de 0,138 s con caché de prompt; throughput de decodificación de 47,2 a 58,4 tok/s en las pruebas de M5 Ultra (hasta 53,31 tok/s en modo residente) y por encima de 200 tok/s en prefilling en el rango 4,4K–17,5K, cayendo a 92,2 tok/s a 35,0K.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato / bpw | Idiomas | Licencia | Naturaleza del paquete |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FITQ2-3bpw-iOS | 25.250.962.471 (Hub); nombre 35B-A3B | FITQ 2.0, expertos a 3,00 bpw, densos fq6 | en, zh | Apache 2.0 | Empaquetado móvil iOS/iPadOS con Metal 4 y visión BF16 (34,38 GiB) |
| Qwen4-35B-A3B-FITQ2-3bpw-mixed | no disponible | FITQ 2.0 mixto (precisión mixta) | no disponible | no disponible | Checkpoint base de este empaquetado |
| Qwen4-35B-A3B-Abliterated-v1-EXL3-2p5bpw-iOS | no disponible | EXL3 2,5 bpw | no disponible | no disponible | Paquete iOS/iPadOS de 31,66 GiB, "más rápido en Metal 4 NAX" según el autor |
| Qwen4-35B-A3B-Abliterated-v1-EXL3-2bpw-iOS | no disponible | EXL3 2,0 bpw | no disponible | no disponible | Paquete iOS/iPadOS más pequeño, 29,79 GiB |
| Qwen/Qwen4-35B-A3B | no disponible | BF16 (modelo base) | no disponible | no disponible | Modelo original sin cuantización móvil |

No se dispone de benchmarks públicos de terceros para ninguno de los modelos comparables en la información aportada. Las referencias de rendimiento del paquete actual (GSM8K 98,0 %, MMLU 89,5 %, 50,2–52,7 tok/s) no pueden contrastarse con las de los paquetes EXL3 ni con el modelo original.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor mediante su propio harness sobre M5 Ultra; los tamaños muestrales son reducidos (10 preguntas de lógica, 57 ítems de MMLU, 50 de GSM8K, 6 de visión, 18 de salidas estructuradas). No deben interpretarse como evaluación independiente.
- Idiomas declarados únicamente inglés y chino; no hay datos de calidad en castellano ni en otros idiomas.
- La longitud máxima de contexto no está declarada; el material ofrece prefilling hasta 35,0K pero no garantiza una ventana formal ni la calidad más allá de las pruebas.
- No se ha publicado información de entrenamiento, alineamiento ni dataset; no se puede consultar sesgos específicos, aunque el modelo hereda los del original Qwen4-35B-A3B.
- La cuantización de 3,00 bpw en expertos y FP8 en PLE introduce error respecto al original BF16; no se aporta medición de degradación frente a Qwen/Qwen4-35B-A3B.
- Dependencia de un runtime concreto (TensorFold v0.4.0 en rama `feat/qwen4-ios-fitq2`, commit 513bdf650f), que no es un formato estándar de llama.cpp, vLLM u Ollama. La portabilidad queda limitada a ese ecosistema.
- Riesgo de alucinación propio de un modelo de este tamaño y de cuantización agresiva; no se han publicado mediciones de calibración o tasa de alucinación.
- El uso comercial está permitido por la licencia Apache 2.0 del paquete, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B, cuyo texto de licencia no figura en la información disponible.
- El empaquetado elimina 31 tensores MTP; esta decisión puede afectar a técnicas de decodificación especulativa que requieren dichos tensores.
- Las cifras de rendimiento dependen de la memoria disponible del dispositivo: en iPhone con 12 GB el rango de caché LRU es menor que en iPad Pro de 16 GB y el throughput puede ser inferior al reportado para M5 Ultra.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-FITQ2-3bpw-iOS
- Checkpoint base de empaquetado: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-FITQ2-3bpw-mixed
- Modelo original: Qwen/Qwen4-35B-A3B (referenciado en la model card; no se ha incluido URL completa)
- Runtime cliente iOS/iPadOS: https://github.com/cantkow/tensorfold-qwen4-ios
- Mirror del runtime: https://recipes.c21r.com/recipe/tensorfold-qwen4-ios/
- Motor TensorFold (rama feat/qwen4-ios-fitq2): https://github.com/cantkow/TensorFold/tree/feat/qwen4-ios-fitq2
- Dossier de la prueba rápida: https://recipes.c21r.com/target/qwen4-35b-fitq2-3bpw-ios-m5/20261222-200440-quick/
- Trazas de las 10 preguntas lógicas: https://recipes.c21r.com/logic/qwen4-35b-fitq2-3bpw-ios-m5/
- Empaquetado hermano EXL3 2,5 bpw: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-Abliterated-v1-EXL3-2p5bpw-iOS
- Empaquetado hermano EXL3 2,0 bpw: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-Abliterated-v1-EXL3-2bpw-iOS
- Búsqueda de modelos con la misma etiqueta FITQ: https://huggingface.co/models?other=fitq
- Búsqueda de modelos cuantizados derivados: https://huggingface.co/models?other=base_model%3Aquantized%3ABobClawblaw%2FQwen4-35B-A3B-FITQ2-3bpw-mixed
