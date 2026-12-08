# Franjarjar/Qwen4-35B-A3B-EQ4DHB

## Resumen

Qwen4-35B-A3B-EQ4DHB es una cuantización del modelo Qwen4-35B-A3B (Qwen) realizada por el desarrollador independiente Franjarjar para Espetero, un motor de inferencia nativo de Metal para Apple silicon. Emplea EQ (LaneQuant), el formato de cuantización propio de Espetero, que almacena códigos de 3 a 8 bits con una escala entera de 8 bits por cada 16 entradas y una escala fp16 por cada 256, alineando las escalas con las líneas de los kernels matriciales de la GPU de Apple. El resultado ocupa 46,5 GB en disco, de los cuales 23,5 GB residen en memoria de GPU.

El modelo base es un transformer de mezcla de expertos (MoE) con 28.814.862.499 parámetros reales en safetensors (el nombre comercial "35B-A3B" sugiere aproximadamente 35.000 millones totales y 3.000 millones activos, aunque los pesos publicados suman 28,8 mil millones). La cuantización preserva el cabezal MTP (multi-token prediction) para decodificación especulativa, pero excluye la torre de visión, por lo que esta variante es solo de texto.

Su relevancia es doble: por un lado, demuestra que un MoE de este tamaño puede servirse en un Mac con 48 GB de memoria unificada a velocidades de 84-120 tokens/s; por otro, introduce una metodología de cuantización (GPTQ por experto, codebooks ajustados por experto, asignación no uniforme de bits por capa) con métricas de divergencia KL publicadas frente al modelo BF16, algo poco habitual en cuantizaciones comunitarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con atención, atención lineal, experto compartido, embeddings n-gram por capa y cabezal MTP; formato de pesos EQ (LaneQuant) |
| Parametros totales | 28.814.862.499 (safetensors); nombre comercial 35B-A3B |
| Parametros activos | no disponible (el nombre sugiere ~3B, sin confirmación en la informacion) |
| Longitud de contexto | no disponible como límite oficial; se documentan pruebas con prompts de 32K tokens |
| Tipos de cuantizacion | EQ de 3 a 8 bits (expertos enrutados gate/up 4-bit con codebook de 16 entradas, 5-bit en capas 0-7 y 36-39; down 5-bit, 4-bit con codebook en capas 16-23 y 32-39; atención, atención lineal y experto compartido 8-bit, 6-bit en capas 16-31); embedding y LM head MLX affine 8-bit; routers y norms BF16; tabla n-gram MLX affine 8-bit; cabezal MTP con expertos 5-bit EQ |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con cuantización EQ propia de Espetero (no compatible con llama.cpp, MLX ni transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos que combina atención estándar con atención lineal, un experto compartido siempre activo y expertos enrutados por un router, además de una tabla de embeddings n-gram por capa (PLE, per-layer embedding) y un cabezal MTP para decodificación especulativa. Esta cuantización conserva esa estructura: los routers y las normas quedan en BF16, mientras que las matrices grandes se codifican en EQ con precisión variable según su sensibilidad.

El proceso de cuantización, documentado en la model card, consta de tres pasos con la herramienta `espetero quantize`: primero se genera una copia de 8 bits que captura estadísticas de calibración mediante un forward propio sobre `calibration_v5.txt` de mlx-lm (112.860 tokens, 55 ventanas de 2048); después se extraen las estadísticas (E[x x^T] por entrada, E[x x^T] por experto para la proyección down y conteo de filas enrutadas por experto); finalmente se aplica el preset `eq4dhb` con GPTQ por experto. Las proyecciones down usan la E[x x^T] del propio experto (encogida hacia su diagonal en expertos con pocas filas) y gate/up usan la E[x x^T] de la entrada del router escalada por experto. Frente a la primera codificación del preset (con imatrix y down de 5 bits en capas 32-39), el GPTQ por experto y el bloque desplazado reducen la KLD un 5,2 % (intervalo del 95 %: -6,5 % a -3,9 %; menor en 77 % de las 64 ventanas). No se documenta en la informacion disponible si el modelo base recibió RLHF o DPO.

## Capacidades

- Generación de texto: pipeline declarado `text-generation`; esta variante es solo de texto porque la torre de visión no se incluye en la cuantización.
- Razonamiento y código: la evaluación de calidad incluye dos conjuntos de código además de WikiText-2 y prosa inglesa, lo que indica que el modelo base está orientado a código y texto técnico.
- Decodificación especulativa con MTP: el cabezal multi-token prediction se conserva (expertos en 5-bit EQ, resto 8-bit EQ), con una tasa de aceptación de borradores de 0,45 en esta variante.
- Servido compatible con clientes OpenAI, Anthropic y Ollama a través de `espetero serve`.
- Capacidades multilingües: no disponibles en la informacion proporcionada.
- Tool calling, function calling y razonamiento multi-paso en agentes: no documentados en la informacion disponible.

## Casos de uso

- Inferencia local en Mac de gama alta: un Mac Studio M4 Max con 128 GB (mínimo 48 GB según el autor) puede servir el modelo a 92 tokens/s en decodificación y 120 tokens/s con MTP, suficiente para asistentes interactivos sin depender de la nube.
- Procesamiento de documentos largos: con prompts de 32K tokens el modelo decodifica a 84 tokens/s tras un prefill de 21,7 s; útil para resumir contratos, informes o expedientes completos en una sola pasada.
- Generación de código en local: el modelo base está evaluado sobre conjuntos de código y el servidor expone una API compatible con OpenAI, lo que permite integrarlo en editores o pipelines de CI/CD que requieran confidencialidad del código.
- Prototipado de agentes con MTP: la decodificación especulativa integrada acelera bucles de razonamiento multi-paso, adecuada para entornos de desarrollo donde se itera sobre prompts de agente.
- Sustitución de API en pruebas de regresión: al ser compatible con clientes OpenAI, Anthropic y Ollama, permite ejecutar suites de evaluación contra un endpoint local con coste marginal cero.
- Investigación en cuantización: los cuatro ficheros de la familia (EQ6H, EQ5DH, EQ4DHB, EQ3DHB) con KLD y velocidad medidas de forma idéntica sirven como banco de pruebas para estudiar el compromiso precisión/memoria/velocidad en MoE sobre Metal.

## Benchmarks y rendimiento

Datos publicados por el autor para las cuatro variantes, medidos sobre 258.048 tokens (64 ventanas de 4096: WikiText-2 test, prosa inglesa y dos conjuntos de código) con KLD frente al BF16 con activaciones fp32:

| Fichero | En disco | En GPU | KLD media | KLD mediana | KLD p99 | Top-1 | Decode (tok/s) | Con MTP (tok/s) |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|
| EQ6H | 53,2 GB | 30,2 GB | 0,0135 | 0,0020 | 0,170 | 96,2 % | 90 | 117 |
| EQ5DH | 50,5 GB | 27,4 GB | 0,0161 | 0,0024 | 0,208 | 95,9 % | 90 | 119 |
| EQ4DHB (este) | 46,5 GB | 23,5 GB | 0,0253 | 0,0039 | 0,332 | 94,9 % | 92 | 120 |
| EQ3DHB | 42,8 GB | 19,8 GB | 0,0509 | 0,0078 | 0,693 | 93,0 % | 93 | 117 |

Medido en un Mac Studio M4 Max (128 GB) con Espetero `f8409b4`. Este fichero: prefill de 1.873 tokens/s con prompt de 2048 tokens, 21,7 s para un prompt de 32K y 84 tokens/s de decodificación a esa longitud. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: mínimo 48 GB de memoria unificada según el autor; 23,5 GB del fichero se cargan en GPU y los 23,0 GB de la tabla n-gram permanecen en disco, leídos por mmap.
- GPU: exclusivamente Apple silicon con Metal; el motor Espetero es nativo de Metal y no hay soporte para GPU NVIDIA o AMD en la informacion disponible.
- Consumer GPU: no aplica en el sentido habitual; el equivalente es un Mac con 48 GB o más (el autor cita Mac Studio M4 Max de 128 GB en sus mediciones).
- Despliegue: solo Espetero 0.3.1 o posterior (`brew install JarJarFran/espetero/espetero`, luego `espetero serve --model Franjarjar/Qwen4-35B-A3B-EQ4DHB`). Los ficheros EQ no se cargan en llama.cpp, MLX ni transformers.
- Throughput: 92 tokens/s en decodificación de una secuencia a contexto de 128 tokens, 120 tokens/s con MTP en servido por lotes, 84 tokens/s a 32K de contexto; prefill de 1.873 tokens/s a 2048 tokens.
- El comando `espetero recommend` propone este fichero en Macs con 48 GB o más.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD media) | Licencia | Disponibilidad |
|:--|:--|:--|:--|:--|:--|
| Qwen4-35B-A3B-EQ4DHB (este) | 28,8B (MoE) | 32K probados | 0,0253 | apache-2.0 | Hugging Face, solo Espetero |
| Qwen4-35B-A3B-EQ6H | 28,8B (MoE) | 32K probados | 0,0135 | apache-2.0 | Hugging Face, solo Espetero |
| Qwen4-35B-A3B-EQ3DHB | 28,8B (MoE) | 32K probados | 0,0509 | apache-2.0 | Hugging Face, solo Espetero |
| Qwen4-35B-A3B (BF16) | 28,8B (MoE) | no disponible | referencia | apache-2.0 | Hugging Face, transformers/MLX |

No hay en la informacion disponible comparaciones con modelos de otros fabricantes (Llama, Mistral, DeepSeek) ni datos de benchmarks estándar que permitan una comparación de rendimiento tarea a tarea.

## Limitaciones y advertencias

- Dependencia total de Espetero: los pesos EQ no se cargan en llama.cpp, MLX ni transformers; migrar a otro runtime exige reconvertir desde el modelo base.
- Solo texto: la torre de visión no está incluida, por lo que no hay capacidades multimodales.
- Idiomas no declarados: la model card no especifica cobertura lingüística; la calibración y la evaluación se hicieron sobre texto en inglés y código.
- Pérdida de calidad medible: KLD media de 0,0253 y Top-1 del 94,9 % frente al BF16; la cola (p99 = 0,332) indica que algunos tokens se desvían notablemente, con riesgo de degradación en tareas sensibles a la precisión.
- Riesgo de alucinación: inherente al modelo base y no cuantificado en la informacion disponible; la cuantización agrava la desviación en la cola de la distribución.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantías; verificar la licencia del modelo base Qwen4-35B-A3B antes de desplegar en producción.
- Requisito de memoria alto para el ecosistema Apple: 48 GB mínimos, lo que excluye la mayoría de portátiles.
- Sin descargas ni validación comunitaria: 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente sin contraste externo.
- La tabla n-gram de 23 GB se lee por mmap desde disco, por lo que un almacenamiento lento puede afectar la latencia en el primer acceso a filas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Franjarjar/Qwen4-35B-A3B-EQ4DHB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante EQ6H: https://huggingface.co/Franjarjar/Qwen4-35B-A3B-EQ6H
- Variante EQ5DH: https://huggingface.co/Franjarjar/Qwen4-35B-A3B-EQ5DH
- Variante EQ3DHB: https://huggingface.co/Franjarjar/Qwen4-35B-A3B-EQ3DHB
- Repositorio de Espetero: https://github.com/JarJarFran/espetero
- Documentación del formato EQ: https://github.com/JarJarFran/espetero/blob/main/docs/eq.md
