# beamster/Qwen3.8-Flash-Next-Sushi-3bpw

## Resumen

Qwen3.8-Flash-Next-Sushi-3bpw es un empaquetado cuantizado del modelo Qwen/Qwen3.8-Flash-Next, desarrollado por el usuario beamster para el motor de inferencia nativo sushi, orientado exclusivamente a Apple Silicon. No se trata de un modelo nuevo, sino de una distribucion de pesos optimizada para ejecutar un modelo MoE de gran tamano en un Mac de 64 GB de memoria unificada, combinando cuantizacion EXL3 para los expertos enrutados y cuantizacion afina de 8 bits para la parte densa.

El modelo base es un transformer MoE con vision (pipeline image-text-to-text, torre Qwen3-VL ViT) y una ventana de contexto que llega hasta 1.048.576 tokens mediante YaRN x4 sobre los 262.144 nativos. El pack incluye la cabeza MTP (multi-token prediction) y una tabla de embeddings n-gram que se lee desde el SSD en lugar de cargarse en memoria de GPU, lo que reduce sustancialmente el consumo de VRAM a costa de ~29,8 GiB de disco.

Su relevancia es practica: demuestra que un modelo de ~28.850 millones de parametros totales puede correr en hardware de consumo Apple con una degradacion de calidad medida (KLD de 0,1036 frente al checkpoint bf16 y 90,31 % de acuerdo top-1). La contrapartida es una portabilidad nula: solo funciona con sushi v1.0.0 o superior sobre macOS 26.2 o posterior, y no carga en transformers, vLLM, mlx-lm ni exllamav3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion, GDN, expertos compartidos, hyper-connections, indexer y torre de vision Qwen3-VL ViT; incluye cabeza MTP |
| Parametros totales | 28.849.143.699 (~28,85 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens (YaRN x4 sobre 262.144 nativos) |
| Tipos de cuantizacion | Expertos enrutados en EXL3 (3 bpw); parte densa en 8 bits afina; tabla n-gram en 4 bits afina con group size 32 |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (etiquetada como "other"), con condiciones para servicios comerciales a gran escala |
| Formato de pesos | safetensors (EXL3 para expertos, afina 8 bits para parte densa) + `ngram_table.bin` |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer con mezcla de expertos: 48 capas con 512 expertos enrutados por capa, mas una capa MTP adicional. La parte densa agrupa atencion, capas GDN, expertos compartidos, hyper-connections, indexer, embeddings y lm_head. El pack incorpora ademas una torre de vision Qwen3-VL ViT que habilita entrada de imagen y video, y una tabla de embeddings n-gram almacenada aparte.

Sobre el entrenamiento del modelo base no se aporta informacion en la documentacion disponible (numero de tokens, composicion del dataset, uso de RLHF o DPO: no disponible). La innovacion tecnica de este pack es de despliegue, no de entrenamiento: la cuantizacion EXL3 de los expertos con un conversor propio, la parte densa en 8 bits afina, la tabla n-gram en 4 bits que reside en SSD y se lee bajo demanda, y el soporte de decodificacion MTP. El resultado ocupa unos 79 GiB en disco (49,3 GiB de pesos mas 29,8 GiB de tabla n-gram) y deja los pesos en GPU en 49,33 GiB.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto muy largo (hasta 1.048.576 tokens).
- Razonamiento y resolucion de problemas: el autor reporta evaluacion con esfuerzo "xhigh" y hasta 12k tokens de razonamiento.
- Entrada de imagen y video mediante la torre de vision Qwen3-VL ViT incluida en el pack.
- Decodificacion con cabeza MTP (multi-token prediction) para acelerar la generacion.
- Modelo de mezcla de expertos con 512 expertos enrutados por capa, lo que aporta capacidad efectiva alta con un coste de computo por token menor que un denso equivalente.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; la evaluacion LLMProbe Hard 50 sugiere capacidad de razonamiento complejo.
- Capacidades multilingues: no disponible.
- Modo thinking con etiquetas think: no confirmado en la informacion disponible.

## Casos de uso

- Asistente local en un Mac de 64 GB: el pack esta disenado exactamente para este escenario; permite ejecutar un MoE de ~28,85 mil millones de parametros con vision y contexto largo sin GPU dedicada, usando memoria unificada y dejando la tabla n-gram en SSD.
- Analisis de documentos extensos: con hasta 1.048.576 tokens de contexto se pueden procesar libros, expedientes o bases de codigo completas en una sola pasada, util para resumen, extraccion de entidades y preguntas sobre el documento.
- Procesamiento de imagen y video: al incluir la torre Qwen3-VL ViT, sirve para descripcion de imagenes, transcripcion de contenido visual y respuesta a preguntas sobre fotogramas o capturas.
- Desarrollo y prototipado offline: investigadores que trabajan sin conectividad o con requisitos de privacidad pueden desplegar el modelo en local en Apple Silicon, manteniendo los datos en el equipo.
- Evaluacion comparativa de cuantizaciones: el pack publica KLD y acuerdo top-1 frente a alternativas (oMLX, mlx-serve, TensorFold), lo que lo hace util como referencia para estudiar el impacto de la cuantizacion en modelos MoE con vision.
- Razonamiento de alta dificultad en local: la evaluacion LLMProbe Hard 50 (82,0 % con 12k tokens de razonamiento) lo situa como candidato para tareas de matematicas de olimpiada, MMLU-Pro y LiveBench en un equipo de sobremesa.
- Laboratorios de seguridad y red teaming: el conjunto NIST Juliet incluido en la evaluacion sugiere utilidad para pruebas de robustez y analisis de codigo inseguro.

## Benchmarks y rendimiento

Calidad de cuantizacion medida como KLD frente al checkpoint bf16 (16 prompts x 512 tokens, hasta el primer EOS, 7186 posiciones, KV cache en kv8), con la tabla n-gram que acompana a cada pack:

| Pack | Pesos en GPU (GiB) | KLD | Acuerdo top-1 |
|---|---|---|---|
| Sushi-4bpw | 63,68 | 0,0592 | 92,89 % |
| oMLX oQ5e | 83,97 | 0,0625 | 92,40 % |
| mlx-serve mixed-4-8bit | 70,13 | 0,0818 | 91,39 % |
| Sushi-3bpw (tabla 4 bits) | 49,33 | 0,1036 | 90,31 % |
| Sushi-2.6bpw (tabla 4 bits) | 43,95 | 0,1355 | 89,08 % |
| oMLX oQ4e | 69,21 | 0,1370 | 88,87 % |
| mlx-serve iQ-MLX 3.3bpw | 50,60 | 0,1987 | 86,28 % |
| Vontra 4-bit g32 (TensorFold) | 75,60 | 0,2074 | 85,01 % |
| Sushi-2bpw (tabla 4 bits) | 34,97 | 0,2080 | 85,94 % |

Evaluacion LLMProbe Hard 50 (MMLU-Pro, OlympiadBench, LiveBench, NIST Juliet), con llmprobe 0.6.12, esfuerzo xhigh, 12k tokens de razonamiento y 16k de salida, KV de 8 bits y MTP: 41 correctas, 7 incorrectas, 2 parciales por limite de tokens, 82,0 %.

Impacto de la tabla n-gram elegida:

| Tabla | Tamano en disco | Se distribuye con | KLD con Sushi-3bpw | KLD con Sushi-4bpw |
|---|---|---|---|---|
| 4 bits, group size 32 | 29,8 GiB | Sushi-3bpw | 0,1036 | 0,0654 |
| bf16 | 95,4 GiB | Sushi-4bpw | 0,1006 | 0,0592 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) del modelo base en la informacion disponible.

## Requisitos de hardware

- Objetivo de diseno: un Mac con 64 GB de memoria unificada. Los pesos ocupan 49,33 GiB en GPU con este pack.
- Almacenamiento: ~79 GiB en disco (49,3 GiB de pesos mas 29,8 GiB de tabla n-gram de 4 bits). Con la tabla bf16 el requisito sube a ~144,7 GiB.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas. El pack no carga en transformers, vLLM ni exllamav3.
- Cabe en GPU de consumo: solo en Apple Silicon con memoria unificada suficiente (objetivo 64 GB); no en GPUs discretas de consumo por incompatibilidad del formato.
- Despliegue: exclusivamente mediante sushi v1.0.0 o superior sobre macOS 26.2 o posterior. No es compatible con llama.cpp, Ollama, TGI, vLLM, mlx-lm ni exllamav3.
- Latencia y throughput: no disponibles de forma numerica; la documentacion remite a la guia de uso de sushi para memoria y contexto por modelo de Mac.

## Comparativa con modelos similares

Comparativa de packs del mismo modelo base Qwen3.8-Flash-Next, que es la categoria relevante para este artefacto:

| Pack | Formato | Pesos en GPU (GiB) | KLD | Acuerdo top-1 | Motor |
|---|---|---|---|---|---|
| Sushi-3bpw | EXL3 + afina 8 bits | 49,33 | 0,1036 | 90,31 % | sushi (Apple Silicon) |
| Sushi-4bpw | EXL3 + afina 8 bits | 63,68 | 0,0592 | 92,89 % | sushi (Apple Silicon) |
| oMLX oQ5e | cuantizacion oMLX | 83,97 | 0,0625 | 92,40 % | oMLX |
| mlx-serve mixed-4-8bit | MLX mixta | 70,13 | 0,0818 | 91,39 % | mlx-serve |
| mlx-serve iQ-MLX 3.3bpw | MLX iQ | 50,60 | 0,1987 | 86,28 % | mlx-serve |
| Vontra 4-bit g32 | TensorFold | 75,60 | 0,2074 | 85,01 % | TensorFold |

Frente a alternativas de otros modelos de tamano comparable: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Portabilidad nula: solo funciona con sushi v1.0.0 o superior en Apple Silicon con macOS 26.2 o posterior; no carga en transformers, vLLM, mlx-lm ni exllamav3.
- Dependencia de disco: la tabla n-gram de 29,8 GiB se lee desde el SSD en cada uso, por lo que un almacenamiento lento penaliza la latencia.
- Perdida de calidad respecto al bf16: KLD de 0,1036 y acuerdo top-1 del 90,31 %, inferior al pack de 4 bpw (0,0592 y 92,89 %).
- Licencia Qwen Community License 1.0 con condiciones especificas para servicios comerciales a gran escala; es obligatorio revisar el fichero LICENSE antes de un despliegue comercial.
- Idiomas soportados no documentados: no se puede asumir calidad homogenea fuera de los idiomas principales del modelo base.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como en cualquier modelo generativo, requiere verificacion en produccion.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- El rendimiento reportado (LLMProbe Hard 50, 82,0 %) procede de una unica configuracion de evaluacion con esfuerzo xhigh y hasta 12k tokens de razonamiento, no de un benchmark estandar reproducible de forma directa.
- Dos de las 50 preguntas de la evaluacion quedaron parciales por alcanzar el limite de tokens, lo que indica que el presupuesto de salida puede ser insuficiente en tareas muy largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beamster/Qwen3.8-Flash-Next-Sushi-3bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor sushi: https://github.com/beamivalice/sushi
- Guia de uso de sushi: https://github.com/beamivalice/sushi/blob/main/docs/usage.md
- mlx-serve (origen del fork): https://github.com/ddalcu/mlx-serve
- Pack alternativo mlx-serve mixed-4-8bit: https://huggingface.co/ddalcu/Qwen3.8-Flash-Next-MLX-Serve-mixed-4-8bit
- Pack alternativo mlx-serve iQ-MLX 3.3bpw: https://huggingface.co/ddalcu/Qwen3.8-Flash-Next-MLX-Serve-iQ-MLX-3.3bpw
