# Franjarjar/Qwen4-35B-A3B-EQ3DHB

## Resumen

Qwen4-35B-A3B-EQ3DHB es una cuantización del modelo Qwen4-35B-A3B (desarrollado por Alibaba Qwen) publicada por el usuario Franjarjar. Se trata de una versión comprimida en el formato propietario EQ (LaneQuant), nativo del motor de inferencia Espetero, diseñado específicamente para Apple Silicon y Metal. El objetivo es ejecutar un modelo de mezcla de expertos de gran tamaño en hardware de consumo de Apple con un equilibrio razonable entre calidad y uso de memoria.

El modelo base es un transformer de mezcla de expertos (MoE) con 27.885.803.683 parámetros reales en los pesos safetensors, aunque el nombre comercial indica 35B totales y 3B activos. La cuantización EQ3DHB emplea códigos de 3 a 8 bits con codebooks ajustados por experto, escalas de 8 bits con signo por cada 16 entradas y escalas fp16 por cada 256, una disposición pensada para que cada lane de los kernels matriciales de la GPU de Apple necesite una sola escala por paso.

La relevancia de esta ficha radica en que permite evaluar un modelo MoE grande en un Mac Studio sin depender de CUDA ni de servidores con GPUs dedicadas. El repositorio ocupa 42,8 GB en disco, de los cuales solo 19,8 GB residen en memoria de GPU, y la tabla n-gram de 23,0 GB permanece en disco leída mediante mmap. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), según tag `qwen4_moe`; incluye atención lineal, expertos compartidos, hyper-connections y cabecera MTP |
| Parámetros totales | 27.885.803.683 (dato real de safetensors); el nombre comercial indica 35B |
| Parámetros activos | 3B (según el nombre del modelo base, no verificado en la información disponible) |
| Longitud de contexto | No disponible de forma explícita; se documenta prefill de 32K tokens y decodificación a 128 tokens de contexto en benchmarks |
| Tipos de cuantización | EQ3DHB: expertos enrutados gate/up a 3 bits con codebook de 8 entradas por experto (4 bits en capas 0-3 y 36-39), down projections a 4 bits con codebook de 16 entradas, resto de matrices a 8 bits EQ, embeddings y LM head MLX affine 8 bits, routers y norms BF16, tabla n-gram MLX affine 8 bits, cabecera MTP con expertos a 4 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato EQ nativo de Espetero, no compatible con llama.cpp ni MLX estándar) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con atención lineal, expertos compartidos, hyper-connections y una cabecera MTP (multi-token prediction) para decodificación especulativa. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original. Esta ficha se centra en la cuantización, no en el entrenamiento del base.

La innovación técnica principal de esta versión es el formato EQ (LaneQuant), que organiza los códigos de cuantización para alinear las escalas con los lanes de los kernels matriciales de Metal. Cada experto enrutado se codifica con su propia pasada GPTQ, y los expertos de gate/up usan codebooks ajustados por experto (8 entradas, o 4 bits en las capas 0-3 y 36-39). El resultado es un archivo que ocupa 42,8 GB en disco pero solo 19,8 GB en memoria de GPU, con la tabla n-gram de 23,0 GB leída desde disco por mmap. La torre de visión no está incluida, por lo que este archivo es solo de texto.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del modelo base Qwen4-35B-A3B.
- Capacidad de mezcla de expertos con 3B parámetros activos, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño total.
- Cabecera MTP incluida, que permite decodificación especulativa y aumenta el throughput servido (de 93 a 117 tok/s en el benchmark del autor).
- Soporte de contexto largo: el autor documenta prefill de 32K tokens en 22,0 s y decodificación a 83 tok/s en ese contexto.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, function calling y comportamiento agéntico: no documentados en la información disponible.
- Modo thinking, visión o audio: no disponibles; la torre de visión está explícitamente excluida.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo cabe en 19,8 GB de memoria de GPU en un Mac Studio M4 Max de 128 GB, lo que permite ejecutar un MoE de 27,9B parámetros reales en hardware de consumo sin GPUs NVIDIA.
- Asistentes de texto de contexto largo: con prefill de 32K tokens en 22 s y decodificación a 83 tok/s en ese contexto, es adecuado para resumir documentos extensos o mantener conversaciones multi-turno con historial amplio.
- Servicio por lotes en local: el modo `espetero batch` con 16 prompts de chat alcanza 117 tok/s servidos con MTP, útil para procesar colas de peticiones en un equipo de escritorio.
- Prototipado de aplicaciones de razonamiento: la calidad medida (KLD media 0,0509 y Top-1 del 93,0 % frente al BF16) es suficiente para tareas de generación donde no se exige fidelidad bit a bit al modelo original.
- Evaluación comparativa de cuantizaciones: el autor publica métricas KLD y Top-1 frente a GGUF y MLX, lo que permite usar este archivo como referencia en estudios de compresión.
- Desarrollo y pruebas de motores de inferencia: al ser un formato nativo de Espetero, sirve para validar el motor en Metal y comparar rendimiento entre variantes EQ3, EQ4, EQ5 y EQ6.
- Despliegue en entornos sin CUDA: equipos de investigación con Mac pueden ejecutar el modelo sin depender de infraestructura cloud con GPUs dedicadas.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantización, medidos contra el modelo BF16 con activaciones fp32 sobre 64 ventanas. La tabla compara las cuatro variantes EQ del mismo autor.

| Archivo | En disco | En memoria GPU | KLD media | KLD mediana | KLD p99 | Top-1 | Decode (tok/s) | Servido con MTP (tok/s) |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|
| EQ6H | 53,2 GB | 30,2 GB | 0,0135 | 0,0020 | 0,170 | 96,2 % | 90 | 117 |
| EQ5DH | 50,5 GB | 27,4 GB | 0,0161 | 0,0024 | 0,208 | 95,9 % | 90 | 119 |
| EQ4DHB | 46,5 GB | 23,5 GB | 0,0253 | 0,0039 | 0,332 | 94,9 % | 92 | 120 |
| EQ3DHB (este archivo) | 42,8 GB | 19,8 GB | 0,0509 | 0,0078 | 0,693 | 93,0 % | 93 | 117 |

Comparación con cuantizaciones GGUF de unsloth y MLX de mlx-community, ordenadas de menor a mayor tamaño sin la tabla n-gram:

| Archivo | En disco | Sin tabla n-gram | KLD media | KLD mediana | KLD p99 | Top-1 |
|:--|--:|--:|--:|--:|--:|--:|
| unsloth UD-Q3_K_XL (GGUF) | 30,9 GB | 19,4 GB | 0,0410 | 0,0076 | 0,509 | 93,2 % |
| mlx-community 4bit (MLX) | 31,3 GB | 19,7 GB | 0,3174 | 0,0729 | 3,329 | 81,8 % |
| EQ3DHB (este archivo) | 42,8 GB | 19,8 GB | 0,0509 | 0,0078 | 0,693 | 93,0 % |
| mlx-community oQ4e-mtp (MLX) | 34,3 GB | 21,5 GB | 0,0406 | 0,0067 | 0,532 | 93,4 % |
| EQ4DHB | 46,5 GB | 23,5 GB | 0,0253 | 0,0039 | 0,332 | 94,9 % |
| unsloth UD-Q4_K_XL (GGUF) | 36,2 GB | 24,7 GB | 0,0262 | 0,0043 | 0,325 | 94,6 % |
| EQ5DH | 50,5 GB | 27,4 GB | 0,0161 | 0,0024 | 0,208 | 95,9 % |
| unsloth UD-Q5_K_XL (GGUF) | 43,2 GB | 27,8 GB | 0,0179 | 0,0027 | 0,226 | 95,7 % |
| mlx-community 6bit (MLX) | 45,1 GB | 28,5 GB | 0,0289 | 0,0053 | 0,342 | 94,3 % |
| unsloth UD-Q6_K (GGUF) | 50,9 GB | 29,2 GB | 0,0158 | 0,0024 | 0,197 | 95,9 % |
| mlx-community oQ6e-mtp (MLX) | 47,8 GB | 29,9 GB | 0,0147 | 0,0022 | 0,186 | 96,1 % |
| EQ6H | 53,2 GB | 30,2 GB | 0,0135 | 0,0020 | 0,170 | 96,2 % |

Velocidad medida en un Mac Studio M4 Max de 128 GB con Espetero en el commit `f8409b4`, una ejecución exclusiva por archivo. La decodificación se mide con una secuencia y contexto de 128 tokens; el modo servido con MTP usa 16 prompts de chat enviados de uno en uno con aceptación de borradores de 0,45 para este archivo. El prefill de 2048 tokens se realiza a 1.849 tok/s.

## Requisitos de hardware

- VRAM estimada: 19,8 GB de memoria de GPU para este archivo, más 23,0 GB de tabla n-gram en disco accedida por mmap. El total en disco es de 42,8 GB.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente; el autor mide en un Mac Studio M4 Max de 128 GB. No está pensado para GPUs NVIDIA ni CUDA.
- Cabe en hardware de consumo de Apple: sí, en equipos con al menos 32 GB de memoria unificada, aunque el autor no documenta el mínimo exacto.
- Opciones de despliegue: exclusivamente el motor Espetero (https://github.com/JarJarFran/espetero), que implementa el formato EQ y la lectura por mmap. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 1.849 tok/s a 2048 tokens, 22,0 s para un prompt de 32K tokens, decodificación de 93 tok/s a 128 tokens de contexto y 83 tok/s a 32K. Servido con MTP: 117 tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | KLD media | Top-1 | Licencia | Formato / motor |
|:--|:--|:--|--:|--:|:--|:--|
| EQ3DHB (este archivo) | 27,9B reales (3B activos) | 32K documentado en benchmarks | 0,0509 | 93,0 % | Apache 2.0 | safetensors EQ / Espetero |
| unsloth UD-Q3_K_XL | mismo base | no disponible | 0,0410 | 93,2 % | Apache 2.0 | GGUF / llama.cpp |
| mlx-community oQ4e-mtp | mismo base | no disponible | 0,0406 | 93,4 % | Apache 2.0 | MLX / mlx-lm |
| mlx-community 4bit | mismo base | no disponible | 0,3174 | 81,8 % | Apache 2.0 | MLX / mlx-lm |

La comparación se limita a cuantizaciones del mismo modelo base porque la información proporcionada no incluye modelos de otras familias con los que contrastar. EQ3DHB ocupa menos memoria de GPU (19,8 GB) que EQ4DHB (23,5 GB) y EQ5DH (27,4 GB), con una degradación de calidad mayor (KLD media 0,0509 frente a 0,0253 y 0,0161). Frente a la cuantización MLX de 4 bits, EQ3DHB ofrece una calidad muy superior (Top-1 93,0 % frente a 81,8 %) con un tamaño en memoria similar.

## Limitaciones y advertencias

- La cuantización a 3 bits introduce una degradación medible: KLD media de 0,0509 y p99 de 0,693, frente a 0,0135 y 0,170 de EQ6H. Para tareas que exijan alta fidelidad al BF16, conviene usar EQ4DHB o EQ5DH.
- El archivo es solo de texto: la torre de visión no está incluida, por lo que no admite entradas de imagen.
- Compatibilidad restringida: el formato EQ solo funciona con el motor Espetero en Apple Silicon. No se puede cargar en llama.cpp, Ollama, vLLM, TGI ni mlx-lm.
- La tabla n-gram de 23,0 GB permanece en disco y se lee por mmap; el rendimiento depende de la velocidad del almacenamiento y puede degradarse en discos lentos.
- No hay información sobre sesgos, alucinación ni comportamiento multilingüe específico de esta cuantización; estos riesgos se heredan del modelo base y no están documentados en la información disponible.
- El autor no documenta el mínimo de memoria unificada necesario; 19,8 GB en GPU más el sistema operativo y el resto de procesos sugieren al menos 32 GB, pero no está confirmado.
- El repositorio tiene 56 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es muy limitada.
- La licencia Apache 2.0 permite uso comercial, pero el formato y el motor Espetero son proyectos del mismo autor; conviene revisar su licencia y madurez antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Franjarjar/Qwen4-35B-A3B-EQ3DHB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Espetero: https://github.com/JarJarFran/espetero
- Documentación del formato EQ: https://github.com/JarJarFran/espetero/blob/main/docs/eq.md
- Variante EQ6H: https://huggingface.co/Franjarjar/Qwen4-35B-A3B-EQ6H
- Variante EQ5DH: https://huggingface.co/Franjarjar/Qwen4-35B-A3B-EQ5DH
- Variante EQ4DHB: https://huggingface.co/Franjarjar/Qwen4-35B-A3B-EQ4DHB
- GGUF de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- MLX 4bit: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit
- MLX 6bit: https://huggingface.co/mlx-community/Qwen4-35B-A3B-6bit
- MLX oQ4e-mtp: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- MLX oQ6e-mtp: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
