# Franjarjar/Qwen4-35B-A3B-EQ3DHB

## Resumen

Qwen4-35B-A3B-EQ3DHB es una cuantización del checkpoint BF16 Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de la familia Qwen4, publicada por el usuario Franjarjar. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de pesos al formato EQ (LaneQuant), propietario del motor de inferencia Espetero, diseñado específicamente para Apple silicon y Metal. Su relevancia radica en que comprime un modelo MoE de gran tamaño hasta 42,8 GB en disco (19,8 GB residentes en memoria de GPU) manteniendo una divergencia KL media de 0,0509 frente al modelo BF16 de referencia.

El modelo base conserva una arquitectura MoE con 27.885.803.683 parámetros totales según los pesos safetensors del repositorio, aunque la nomenclatura del autor indica 35B y 3B activos. La cuantización aplica 3 bits a las proyecciones gate/up de los expertos enrutados (con codebook de 8 entradas por experto, y de 16 entradas en las capas 0-3 y 36-39), 4 bits a las proyecciones down, y 8 bits al resto de matrices (atención, atención lineal, experto compartido, hiperconexiones). Incluye la cabeza MTP pero no la torre de visión, por lo que es un modelo exclusivamente de texto.

El interés práctico está en que permite ejecutar un MoE de esta escala en un Mac con 36 GB de memoria unificada, algo imposible con los pesos BF16 originales. La contrapartida es que el formato EQ solo lo carga Espetero: ni llama.cpp, ni MLX, ni transformers pueden leer estos pesos, lo que limita su portabilidad fuera del ecosistema Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con atención lineal y experto compartido |
| Parametros totales | 27.885.803.683 (según safetensors); el autor lo denomina 35B |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible (el modelo base se sirve con prompts de hasta 32K en las pruebas del autor) |
| Tipos de cuantizacion | EQ (LaneQuant): 3-bit con codebook de 8 entradas por experto en gate/up; 4-bit con codebook de 16 en down; 8-bit en atención, atención lineal, experto compartido e hiperconexiones; routers y norms en BF16; embedding y LM head MLX affine 8-bit; tabla n-gram MLX affine 8-bit; cabeza MTP con expertos 4-bit EQ y resto 8-bit EQ |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato EQ nativo de Espetero) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con atención lineal y experto compartido, según se deduce de las matrices mencionadas en la model card (atención, atención lineal, experto compartido, hiperconexiones). La cuantización no altera la arquitectura: redistribuye la precisión numérica de cada matriz según su sensibilidad. Los expertos enrutados se codifican individualmente con su propio pase de GPTQ, usando la matriz E[x x^T] de cada experto para las proyecciones down (encogida hacia su diagonal en expertos con pocas filas) y la E[x x^T] de la entrada del router escalada por experto para gate/up. Este GPTQ por experto reduce la KLD del archivo un 6,8 % (intervalo del 95 %: -7,9 % a -5,7 %) frente al mismo layout sin él.

La calibración se realizó con el forward propio de Espetero sobre `calibration_v5.txt` de mlx-lm: 112.860 tokens en 55 ventanas de 2048. Las estadísticas capturadas incluyen E[x x^T] por entrada, E[x x^T] por experto para su proyección down y el recuento de filas enrutadas a cada experto. La innovación técnica destacable es el formato EQ: códigos de 3 a 8 bits con escala de 8 bits con signo por cada 16 entradas y escala fp16 por cada 256, con los 16 inputs de una escala elegidos para que cada lane de los kernels matriciales de la GPU de Apple necesite una escala por paso. La tabla n-gram de embedding por capa (23,0 GB) permanece en disco y se lee por mmap.

## Capacidades

- Generación de texto: modelo de pipeline text-generation, sin torre de visión incluida.
- Razonamiento y matemáticas: capacidades heredadas del modelo base, no verificadas de forma independiente en esta cuantización.
- Generación de código: el conjunto de evaluación de la cuantización incluye dos sets de código, lo que sugiere competencia en este dominio.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la evaluación de calidad usa WikiText-2, prosa en inglés y sets de código.
- Cabeza MTP (multi-token prediction) incluida, usada para decodificación especulativa con una tasa de aceptación de borradores de 0,45 en este archivo.
- Servicio compatible con clientes OpenAI, Anthropic y Ollama a través de `espetero serve`.

## Casos de uso

- Inferencia local en Mac de 36 GB o más: el modelo cabe con 19,8 GB en memoria de GPU y 23,0 GB de tabla n-gram leída por mmap desde disco, lo que permite ejecutar un MoE de 27,9B parámetros en hardware de consumo Apple.
- Asistente de código en estación de trabajo: con 93 tok/s de decodificación y 1.849 tok/s de prefill en un M4 Max, es viable para autocompletado y revisión de código en local sin conexión a la nube.
- Procesamiento de documentos largos: el autor reporta 22,0 s para un prompt de 32K tokens y 83 tok/s de decodificación a esa longitud, adecuado para resumir o consultar documentos extensos.
- Servicio multi-cliente ligero: `espetero batch` con 16 prompts de chat alcanza 117 tok/s servidos con MTP, suficiente para un equipo pequeño o uso personal con interfaz web en `127.0.0.1:8080`.
- Prototipado de agentes conversacionales: la compatibilidad con clientes OpenAI, Anthropic y Ollama permite conectar frameworks existentes sin adaptadores propios.
- Evaluación de cuantizaciones: sirve como referencia práctica para comparar el equilibrio calidad/velocidad entre los cuatro archivos EQ publicados (EQ6H, EQ5DH, EQ4DHB y este EQ3DHB).

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos sobre un Mac Studio M4 Max de 128 GB con Espetero `f8409b4`. La KLD se calcula frente al modelo BF16 con activaciones fp32 sobre 258.048 tokens (64 ventanas de 4096: WikiText-2 test, prosa en inglés y dos sets de código).

| Metrica | EQ6H | EQ5DH | EQ4DHB | EQ3DHB (este) |
|---|---:|---:|---:|---:|
| Tamano en disco | 53,2 GB | 50,5 GB | 46,5 GB | 42,8 GB |
| Memoria de GPU | 30,2 GB | 27,4 GB | 23,5 GB | 19,8 GB |
| KLD media | 0,0135 | 0,0161 | 0,0253 | 0,0509 |
| KLD mediana | 0,0020 | 0,0024 | 0,0039 | 0,0078 |
| KLD p99 | 0,170 | 0,208 | 0,332 | 0,693 |
| Top-1 | 96,2 % | 95,9 % | 94,9 % | 93,0 % |
| Decodificacion (tok/s) | 90 | 90 | 92 | 93 |
| Servido con MTP (tok/s) | 117 | 119 | 120 | 117 |

Rendimiento adicional de este archivo: prefill de 1.849 tok/s con prompt de 2048 tokens, 22,0 s para un prompt de 32K y 83 tok/s de decodificación a 32K de contexto. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: mínimo 36 GB de memoria unificada en Mac; el autor recomienda EQ4DHB a partir de 48 GB.
- VRAM efectiva: 19,8 GB en memoria de GPU, más 23,0 GB de tabla n-gram leída por mmap desde disco.
- GPU: exclusivamente Apple silicon con Metal; no hay soporte para A100, H100 ni RTX.
- Consumer GPU: no compatible con GPUs discretas NVIDIA o AMD.
- Despliegue: Espetero 0.3.1 o superior (`brew install JarJarFran/espetero/espetero`); no es compatible con llama.cpp, MLX ni transformers.
- Throughput: 93 tok/s de decodificación a contexto de 128 tokens; 117 tok/s servido con MTP; 83 tok/s a 32K de contexto.
- Latencia de prefill: 1.849 tok/s a 2048 tokens; 22,0 s para 32K tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EQ3DHB | 27,9B (3B activos) | no disponible | KLD 0,0509 vs BF16 | Apache 2.0 | Solo Espetero / Apple silicon |
| Qwen4-35B-A3B-EQ4DHB | 27,9B (3B activos) | no disponible | KLD 0,0253 vs BF16 | Apache 2.0 | Solo Espetero / Apple silicon |
| Qwen4-35B-A3B (BF16) | 27,9B (3B activos) | no disponible | Referencia | Apache 2.0 | transformers, MLX, vLLM |
| Qwen4-35B-A3B-EQ6H | 27,9B (3B activos) | no disponible | KLD 0,0135 vs BF16 | Apache 2.0 | Solo Espetero / Apple silicon |

La comparación con alternativas de otros fabricantes no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Portabilidad nula: el formato EQ solo lo carga Espetero; llama.cpp, MLX y transformers no pueden leer estos pesos.
- Solo Apple silicon: requiere Metal y un Mac con 36 GB o más de memoria unificada.
- Pérdida de calidad medible: KLD media de 0,0509 y p99 de 0,693, con un Top-1 del 93,0 % frente al BF16; la cola de divergencia es notablemente peor que en EQ4DHB (p99 de 0,332).
- Sin visión: la torre de visión no está incluida, por lo que es un modelo exclusivamente de texto.
- Idiomas no declarados: la model card no especifica idiomas soportados y la evaluación se limita a inglés y código.
- Riesgo de alucinación: inherente al modelo base; no se han publicado evaluaciones específicas de factualidad para esta cuantización.
- Sesgos: no documentados en la información disponible; hereda los del checkpoint Qwen4-35B-A3B.
- Licencia Apache 2.0 permite uso comercial, pero la práctica está condicionada por la dependencia del motor Espetero y del hardware Apple.
- Madurez: repositorio con 0 descargas y 0 likes en el momento de la consulta; creado y actualizado el 8 de diciembre de 2026.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Franjarjar/Qwen4-35B-A3B-EQ3DHB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Espetero: https://github.com/JarJarFran/espetero
- Documentación del formato EQ: https://github.com/JarJarFran/espetero/blob/main/docs/eq.md
- Cuantización EQ6H: https://huggingface.co/Franjarjar/Qwen4-35B-A3B-EQ6H
- Cuantización EQ5DH: https://huggingface.co/Franjarjar/Qwen4-35B-A3B-EQ5DH
- Cuantización EQ4DHB: https://huggingface.co/Franjarjar/Qwen4-35B-A3B-EQ4DHB
