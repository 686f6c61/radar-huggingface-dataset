# Franjarjar/Qwen4-35B-A3B-EQ5DH

## Resumen

Qwen4-35B-A3B-EQ5DH es una cuantización del checkpoint base Qwen/Qwen4-35B-A3B, un modelo de lenguaje de arquitectura mixture-of-experts (MoE) con 29.798.033.571 parámetros totales almacenados en safetensors. La cuantización la firma Franjarjar y emplea el formato propietario EQ (LaneQuant), nativo del motor de inferencia Espetero, diseñado específicamente para Apple silicon y Metal. No se trata de un modelo nuevo, sino de una redistribución comprimida del modelo base con licencia Apache 2.0.

El interés de esta ficha reside en que el formato EQ no es compatible con llama.cpp, MLX ni transformers: solo se carga con Espetero 0.3.1 o superior. El autor publica cuatro variantes (EQ6H, EQ5DH, EQ4DHB y EQ3DHB) con distintos compromisos entre tamaño en disco, memoria de GPU y divergencia KL frente al modelo BF16. Esta variante EQ5DH ocupa 50,5 GB en disco y retiene 27,4 GB en memoria de GPU, con un KLD medio de 0,0161 y una tasa de acierto Top-1 del 95,9 %.

La relevancia es acotada pero clara: permite ejecutar un MoE de casi 30.000 millones de parámetros en un Mac con 48 GB o más de memoria unificada, con decodificación de 90 tokens/s en contexto corto y 80 tokens/s a 32K de contexto, según las mediciones del autor en un Mac Studio M4 Max.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) transformer, con atención lineal, expertos compartidos, hyper-connections y cabeza MTP |
| Parametros totales | 29.798.033.571 |
| Parametros activos | no disponible (el nombre comercial sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | no disponible como cifra oficial; el autor reporta prefill de 32K tokens y decodificación a esa longitud |
| Tipos de cuantizacion | EQ (LaneQuant) de 3 a 8 bits; esta variante: 5-bit en gate/up de expertos enrutados, 6-bit en down, 8-bit en el resto; embeddings y LM head en MLX affine 8-bit; routers y norms en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con codigos EQ (no compatible con llama.cpp, MLX ni transformers) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con atención lineal en parte de sus capas, expertos compartidos, hyper-connections y una cabeza MTP (multi-token prediction) incluida en esta cuantización. El tower de visión no está incluido, por lo que el artefacto es solo texto. La cuantización no entrena pesos nuevos: aplica un pipeline de GPTQ por experto sobre el checkpoint BF16 original (snapshot 849378c8db0d4537b7c6731738147378729d8920).

El proceso de calibración usa la forward propia de Espetero sobre el fichero calibration_v5.txt de mlx-lm (112.860 tokens, 55 ventanas de 2048). Se recogen las estadísticas E[x x^T] de cada entrada, de cada experto enrutado para su proyección down, y el recuento de filas enrutadas por experto. El GPTQ por experto reduce el KLD de este fichero un 5,1 % (intervalo del 95 %: -6,4 % a -3,7 %) frente al mismo layout sin GPTQ. Las reglas de cuantización son siete y se pueden inspeccionar con `espetero quantize --preset eq5dh --print-rules` en el commit f8409b4.

## Capacidades

- Generación de texto en modo texto únicamente: el tower de visión no está incluido en este artefacto.
- Razonamiento y generación de código, heredados del modelo base Qwen4-35B-A3B.
- Cabeza MTP incluida, lo que permite decodificación especulativa multi-token dentro de Espetero (aceptación de borradores de 0,45 para este fichero).
- Soporte de tool calling y function calling: no confirmado en la información disponible para este artefacto concreto; depende del modelo base y del motor.
- Capacidades multilingües: no disponibles como lista explícita; el autor no las detalla.
- Despliegue servido con API compatible con OpenAI, Anthropic y Ollama a través de `espetero serve`.
- Contexto largo operativo: el autor reporta prefill de 2048 tokens a 1.889 tokens/s y de 32K tokens en 21,6 s, con decodificación de 80 tokens/s a esa longitud.

## Casos de uso

- Asistente de código en local sobre Mac: el modelo puede integrarse en un flujo de autocompletado y generación de parches ejecutando `espetero serve` en un Mac Studio con 48 GB o más, sin depender de la nube y con licencia Apache 2.0.
- Servicio de chat multi-turno con contexto largo: gracias al prefill de 32K tokens en 21,6 s y la decodificación a 80 tokens/s en esa longitud, es viable para conversaciones con documentos extensos adjuntos.
- Procesamiento de documentación técnica por lotes: la ventana de contexto amplia y el modo batch de Espetero permiten resumir o extraer información de ficheros largos en una máquina de sobremesa.
- Evaluación de cuantizaciones en investigación: los cuatro ficheros publicados (EQ6H, EQ5DH, EQ4DHB, EQ3DHB) permiten medir el compromiso entre KLD, Top-1 y velocidad en el mismo hardware, útil para estudiar formatos de cuantización para Apple silicon.
- Prototipado de agentes con tool calling: si el modelo base conserva esa capacidad, puede conectarse a clientes compatibles con OpenAI o Anthropic que apunten al servidor local de Espetero.
- Desarrollo y pruebas de pipelines de inferencia Metal: el formato EQ y el motor Espetero son un caso de estudio para quienes trabajan con kernels matriciales en Apple GPU y quieren comparar con MLX o llama.cpp.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local, los datos no salen de la máquina, lo que encaja en escenarios con datos sensibles.

## Benchmarks y rendimiento

Los datos publicados por el autor miden divergencia KL frente al modelo BF16 con activaciones fp32 sobre 258.048 tokens (64 ventanas de 4096, 16 de WikiText-2 test, prosa en inglés y dos conjuntos de código). No son benchmarks de tareas estándar como MMLU o HumanEval.

| Fichero | Disco | Memoria GPU | KLD medio | KLD mediana | KLD p99 | Top-1 | Decode (tok/s) | Servido con MTP (tok/s) |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|
| EQ6H | 53,2 GB | 30,2 GB | 0,0135 | 0,0020 | 0,170 | 96,2 % | 90 | 117 |
| EQ5DH (este) | 50,5 GB | 27,4 GB | 0,0161 | 0,0024 | 0,208 | 95,9 % | 90 | 119 |
| EQ4DHB | 46,5 GB | 23,5 GB | 0,0253 | 0,0039 | 0,332 | 94,9 % | 92 | 120 |
| EQ3DHB | 42,8 GB | 19,8 GB | 0,0509 | 0,0078 | 0,693 | 93,0 % | 93 | 117 |

Medido en un Mac Studio M4 Max con 128 GB, Espetero f8409b4. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: mínimo 48 GB de memoria unificada en Mac, según el autor; 27,4 GB del fichero se retienen en GPU y los 23,0 GB de la tabla n-gram se leen desde disco vía mmap.
- GPU: Apple silicon exclusivamente (Metal). El autor reporta cifras en un Mac Studio M4 Max con 128 GB; no hay datos para otras GPU.
- No cabe en GPU de consumo tipo RTX 4090 por incompatibilidad del formato: EQ solo lo carga Espetero, que es nativo de Metal.
- Despliegue: Espetero 0.3.1 o superior, instalable con `brew install JarJarFran/espetero/espetero` y arrancable con `espetero serve --model Franjarjar/Qwen4-35B-A3B-EQ5DH`. Expone API compatible con OpenAI, Anthropic y Ollama.
- Latencia y throughput: prefill de 2.048 tokens a 1.889 tokens/s; 32K tokens en 21,6 s; decodificación de 90 tokens/s en contexto corto y 80 tokens/s a 32K; 119 tokens/s servido con MTP y aceptación de borradores de 0,45.
- El autor recomienda EQ4DHB por defecto (menos memoria, mayor KLD); este fichero debe pasarse explícitamente con `--model`.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Formato | Licencia | Disponibilidad |
|:--|--:|--:|:--|:--|:--|
| Qwen4-35B-A3B-EQ5DH | 29.798.033.571 | no disponible (operativo hasta 32K según el autor) | safetensors EQ | Apache 2.0 | Hugging Face, solo Espetero |
| Qwen/Qwen4-35B-A3B (base) | no disponible en la informacion | no disponible | BF16 | Apache 2.0 | Hugging Face, transformers/MLX |
| EQ4DHB (misma familia) | 29.798.033.571 | no disponible | safetensors EQ | Apache 2.0 | Hugging Face, solo Espetero |
| EQ6H (misma familia) | 29.798.033.571 | no disponible | safetensors EQ | Apache 2.0 | Hugging Face, solo Espetero |

No se dispone de datos de modelos de otros autores comparables en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: el formato EQ solo lo carga Espetero; llama.cpp, MLX y transformers no pueden abrirlo. Esto limita la portabilidad y obliga a usar macOS con Apple silicon.
- Solo texto: el tower de visión no está incluido, así que no hay capacidades multimodales.
- Idiomas soportados no documentados: el autor no publica la lista, lo que dificulta planificar despliegues multilingües.
- Riesgo de alucinación inherente al modelo base; la cuantización añade una divergencia adicional medible (KLD medio 0,0161, p99 0,208), superior a EQ6H y EQ4DHB en cola.
- La tabla n-gram de 23,0 GB permanece en disco y se lee por mmap: el rendimiento depende de la velocidad del almacenamiento.
- Proyecto con 0 descargas y 0 likes en el momento de la consulta, publicado el 2026-12-08: no hay validación comunitaria independiente.
- Las cifras de rendimiento proceden de un único equipo (Mac Studio M4 Max, 128 GB) y un único commit de Espetero; no hay replicaciones.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen4-35B-A3B antes de un uso comercial.
- El autor mismo recomienda EQ4DHB como opción por defecto, lo que sugiere que EQ5DH es un compromiso intermedio no óptimo para todos los casos.

## Enlaces

- Hugging Face: https://huggingface.co/Franjarjar/Qwen4-35B-A3B-EQ5DH
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante EQ6H: https://huggingface.co/Franjarjar/Qwen4-35B-A3B-EQ6H
- Variante EQ4DHB: https://huggingface.co/Franjarjar/Qwen4-35B-A3B-EQ4DHB
- Variante EQ3DHB: https://huggingface.co/Franjarjar/Qwen4-35B-A3B-EQ3DHB
- Repositorio de Espetero: https://github.com/JarJarFran/espetero
- Documentación del formato EQ: https://github.com/JarJarFran/espetero/blob/main/docs/eq.md
