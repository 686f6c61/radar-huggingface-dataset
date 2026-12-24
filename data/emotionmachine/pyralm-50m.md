# EmotionMachine/PyraLM-50M

## Resumen

PyraLM-50M es un modelo de lenguaje causal decoder-only en inglés de 49.814.726 parámetros (menos de 50M), desarrollado por EmotionMachine y entrenado desde cero con la arquitectura propietaria PyraLMNext. Se trata de un Transformer de 20 capas con FFN SwiGLU de anchura piramidal decreciente (más ancho en las capas iniciales y más estrecho en las finales), atención GQA y un tokenizador BPE byte-level propio de 16.384 entradas de vocabulario. El contexto máximo es de 1.024 tokens.

El modelo está pensado para escenarios de inferencia extremadamente ligera: ejecución en CPU o en GPU de consumo con presupuestos mínimos de memoria, prototipado rápido de pipelines de generación de texto y experimentación con arquitecturas compactas. Su relevancia radica en que, según los rankings declarados por el autor, ocupa la primera posición en la categoría por debajo de 50M de parámetros en Open SLM (#1 de 186, puntuación II 22,86, +1,89 frente al segundo) y también en BETU (#1 en su categoría, Overall 35,64, +10,40 frente al segundo). Estas posiciones se comprobaron el 20 de diciembre de 2026.

La licencia es MIT y los pesos están en formato safetensors con código personalizado (`custom_code`), lo que obliga a confiar en el código del repositorio para cargar el modelo en Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de 20 capas con FFN SwiGLU piramidal decreciente (`PyraLMNextForCausalLM`) |
| Parametros totales | 49.814.726 (embeddings de entrada y salida atados) |
| Parametros activos | No aplica (modelo denso, inferencia en una sola pasada) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible en la información proporcionada (pesos publicados en safetensors; el autor no documenta cuantizaciones oficiales) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,2 GB) |

Datos adicionales de arquitectura declarados por el autor:

| Componente | Detalle |
|---|---|
| Hidden size (`d_model`) | 512 |
| Atención | GQA con 8 cabezas de query, 2 cabezas KV, `head_dim` = 64, RoPE con `theta` = 10000, QK-Norm por cabeza, puerta de salida por cabeza y ventana local de 16 en la capa 0 |
| FFN piramidal | `[1376×5, 992×5, 752×3, 736×2, 544×5]` |
| Mezcla residual | Block Attention Residuals (`block_attnres_size` = 4) y Layer-0 Value Residual |
| Mezcla local | Convoluciones depthwise causales Canon A/C con máscara de documento (`kernel` = 4) |
| Tokenizador | BPE byte-level propio, 16.384 tokens (`pad` = 0, `eos` = 1, `bos_token` = null) |
| Tipo de checkpoint | Checkpoint de entrenamiento único sin promediar |
| SHA-256 de los pesos | `3b74d96cca3d5313739d551bf65f98710425a121e7d823341d6ddfd76bcf52ff` |

## Arquitectura y entrenamiento

PyraLMNext es una evolución de la familia PyraLM que combina un Transformer causal estándar con varias modificaciones de eficiencia. La más característica es el FFN piramidal: las capas tempranas tienen una dimensión intermedia mayor (1376 en las cinco primeras) y se estrecha hasta 544 en las cinco últimas, de modo que cada capa se evalúa una única vez por pasada hacia delante y el coste computacional se concentra donde resulta más útil. La atención usa GQA con 8 cabezas de query y 2 de clave/valor, RoPE con theta 10000 y QK-Norm por cabeza; la capa 0 aplica además una ventana local de 16 tokens.

Sobre esa base, el modelo incorpora tres mecanismos adicionales: Block Attention Residuals con tamaño de bloque 4, reutilización de las representaciones value de la primera capa (Layer-0 Value Residual) y convoluciones depthwise causales con kernel 4 y máscara de documento para la mezcla local de información. Los embeddings de entrada y salida están atados, y el checkpoint publicado es una instantánea única de entrenamiento sin promediar.

No se ha publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones de decodificación especulativa ni de atención lineal.

## Capacidades

- Generación de texto autoregresiva en inglés con contexto de 1.024 tokens.
- Razonamiento básico de sentido común y preguntas de opción múltiple (HellaSwag, ARC-Easy, ARC-Challenge, PIQA), con resultados moderados propios de un modelo de menos de 50M de parámetros.
- Aritmética de baja complejidad, evaluada en ArithMark-3.0 (61,80 de `acc_norm`).
- Modelo denso de pasada única: no hay modo de razonamiento extendido, ni etiquetas think, ni decodificación multi-paso.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni capacidades multilingües más allá del inglés.
- No se documenta modo de chat ni plantilla de conversación; el tokenizador no define `bos_token`.

## Casos de uso

- Completado de texto en local para herramientas de desarrollo: con 49,8M de parámetros y 0,2 GB de repo, el modelo entra en cualquier máquina y se puede integrar en plugins de editor o scripts de generación offline sin depender de APIs.
- Prototipado de pipelines de `text-generation` en Transformers: sirve para validar rápidamente infraestructura de inferencia (tokenización, batching, servidores) antes de escalar a modelos mayores, gracias a su bajo coste por token.
- Evaluación comparativa de arquitecturas compactas: es un punto de referencia útil para investigadores que estudian diseños piramidales, GQA, atención residual por bloques o convoluciones locales, ya que el autor publica la configuración completa.
- Experimentos educativos y docentes: el tamaño de 49,8M y el vocabulario de 16.384 entradas permiten inspeccionar pesos, embeddings y attention heads en un entorno de laboratorio o portátil.
- Inferencia en dispositivos con recursos muy limitados: su huella de memoria (en torno a 200 MB en FP32) lo hace adecuado para entornos sin GPU, donde transformers u otros runtimes pueden ejecutarlo con latencia baja.
- Generación de continuaciones cortas y tareas de `acc_norm` en benchmarks de opción múltiple: el formato de evaluación del propio modelo (`acc_norm`, 0-shot) encaja con pipelines de scoring sobre HellaSwag, ARC o PIQA para comparar checkpoints ligeros.
- Experimentación con checkpoints de investigación: al ser un checkpoint de entrenamiento único y sin promediar, es útil para estudios de convergencia o para aplicar posteriormente técnicas de fine-tuning ligero sobre una base de menos de 50M.

## Benchmarks y rendimiento

Resultados declarados por el autor (evaluación local en FP32, 0-shot, `acc_norm`, no verificados por terceros):

| Benchmark | Resultado (`acc_norm`, 0-shot) |
|---|---|
| HellaSwag (validation) | 36,47 |
| ARC-Easy (test) | 58,92 |
| ARC-Challenge (test) | 32,34 |
| PIQA (validation) | 65,45 |
| ArithMark-3.0 (test) | 61,80 |

Rankings declarados en la model card (comprobados el 20-12-2026):

| Clasificación | Posición / puntuación |
|---|---|
| Open SLM, categoría < 50M | #1 de 186 (II 22,86; +1,89 frente al #2) |
| Open SLM, global | #27 de 337 |
| BETU, categoría < 50M | #1 (Overall 35,64; +10,40 frente al #2) |
| ArithMark-4 | 37,02 % |

Comparativa de pares en Open SLM según la tabla de la model card:

| Modelo | Parámetros | II (AM4) | HS | ARC-E | ARC-C | PIQA | AM4 | AM3 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| PyraLM-50M | 49,81M | 22,86 | 36,47 | 58,92 | 32,34 | 65,45 | 37,02 | 61,80 |
| Kyro-3-50M | 50,00M | 20,97 | 36,81 | 50,46 | 27,90 | 66,32 | 36,34 | 53,50 |
| Kyro-2.5-50M | 49,99M | 19,58 | 36,89 | 48,53 | 25,94 | 65,83 | 34,61 | 49,50 |
| Kyro-2.1-50M | 49,99M | 18,43 | 35,35 | 47,10 | 25,26 | 66,00 | 33,41 | 56,20 |
| Kyro-2-45M | 45,35M | 18,03 | 35,38 | 46,84 | 26,02 | 66,59 | 30,35 | 45,20 |
| Boris-2-50M | 48,95M | 17,86 | 34,77 | 48,32 | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, los 49,8M de parámetros ocupan aproximadamente 200 MB de pesos; en BF16/FP16 unos 100 MB. Con sobrecarga de activaciones y KV cache para 1.024 tokens, la huella completa es de unos cientos de megabytes.
- GPU recomendadas: cualquier GPU con más de 1 GB de VRAM sirve; una RTX 4090 o una A100/H100 están muy sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU de gama media o baja (por ejemplo GTX 1650, RTX 3060) e incluso en iGPU con memoria compartida, además de en CPU.
- Opciones de despliegue: Transformers con `trust_remote_code` (requiere el código personalizado de PyraLMNext); vLLM, llama.cpp, Ollama y TGI no aparecen documentados en la información disponible para esta arquitectura.
- Latencia y throughput estimados: no disponible en la información proporcionada; el autor no publica cifras de throughput ni de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | II (Open SLM) | Disponibilidad |
|---|---:|---:|---|---:|---|
| PyraLM-50M | 49,81M | 1.024 | MIT | 22,86 | Hugging Face y ModelScope |
| Kyro-3-50M | 50,00M | no disponible | no disponible | 20,97 | Hugging Face |
| Boris-2-50M | 48,95M | no disponible | no disponible | 17,86 | Hugging Face |
| PyraLM-10M-v2 | 9,97M | 1.024 | no disponible en la información | 12,03 | Hugging Face y ModelScope |
| PyraLM-3M | 2,97M | 1.024 | no disponible en la información | 7,54 | Hugging Face y ModelScope |

PyraLM-50M lidera al grupo de 25M-50M en Open SLM según los registros de la model card, con ventajas destacadas en ARC-Easy (58,92 frente a 50,46 de Kyro-3-50M) y ArithMark-3.0 (61,80 frente a 53,50), mientras que HellaSwag y PIQA están en un rango similar al de sus pares.

## Limitaciones y advertencias

- Idiomas: solo inglés; no hay cobertura multilingüe documentada.
- Contexto corto: 1.024 tokens limitan tareas que requieran ventanas extensas, documentos largos o conversaciones multi-turno prolongadas.
- Riesgo de alucinación: al ser un modelo de menos de 50M entrenado desde cero, la fidelidad factual y la coherencia a largo plazo son limitadas; los benchmarks declarados (HellaSwag 36,47, ARC-Challenge 32,34) indican capacidad de razonamiento básica más que fiable.
- Resultados no verificados: los benchmarks del model-index y las posiciones en Open SLM y BETU son datos declarados por el autor; BETU Overall puede variar según la cohorte del leaderboard.
- Código personalizado: el modelo requiere `custom_code` de PyraLMNext (`PyraLMNextForCausalLM`), lo que añade una dependencia de confianza sobre el código del repositorio y puede complicar la compatibilidad con runtimes estándar.
- Licencia: MIT, sin restricciones documentadas para uso comercial; aun así, conviene revisar los términos del código personalizado incluido en el repo.
- Tokenizador sin `bos_token`: puede requerir ajustes en pipelines que esperen una secuencia de inicio.
- Checkpoint de entrenamiento único sin promediar: el autor lo indica explícitamente; podría no ser la instantánea más madura de la serie.
- Modelo solo de texto: sin vision, audio ni tool calling documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EmotionMachine/PyraLM-50M
- Colección PyraLM: https://huggingface.co/collections/EmotionMachine/pyralm
- Copia en ModelScope: https://modelscope.cn/models/Lazyshu/PyraLM-50M
- README en chino simplificado: https://huggingface.co/EmotionMachine/PyraLM-50M/blob/main/README_zh.md
- PyraLM-10M-v2: https://huggingface.co/EmotionMachine/PyraLM-10M-v2
- PyraLM-10M: https://huggingface.co/EmotionMachine/PyraLM-10M
- PyraLM-3M: https://huggingface.co/EmotionMachine/PyraLM-3M
- Peer Kyro-3-50M: https://huggingface.co/Astrosully/Kyro-3-50M
- Peer Kyro-2.5-50M: https://huggingface.co/Astrosully/Kyro-2.5-50M
- Peer Kyro-2.1-50M: https://huggingface.co/Astrosully/Kyro-2.1-50M
- Peer Kyro-2-45M: https://huggingface.co/Astrosully/Kyro-2-45M
- Peer Boris-2-50M: https://huggingface.co/opencerebral/Boris-2-50M
