# KawiLM/kawi-100m-instruct

## Resumen
Kawi 100M Instruct v1.0.0 es un modelo de lenguajes de código abierto desarrollado por KawiLM (Arya Septian Anggara, Indonesia) y entrenado desde cero, sin derivar de pesos, arquitecturas o APIs de otros modelos. Está orientado a tareas de ingeniería de software, programación e ingeniería de computadores, con entrenamiento bilingüe indonesio/inglés sobre un corpus mixto de código, artículos técnicos y texto general. Cuenta con 100.092.672 parámetros y una arquitectura transformer decoder-only de estilo Llama con RMSNorm, RoPE, SwiGLU y atención con consultas agrupadas (GQA).

Esta versión es el resultado de un ajuste supervisado (SFT) sobre el modelo base Kawi 100M v0.5.0, con cuatro iteraciones que pasaron de 10.000 a 28.600 pares de instrucción. Su relevancia radica en ser un proyecto íntegramente propio —tokenizador, corpus y arquitectura incluidos— publicado con licencia Apache 2.0 y disponibles pesos en safetensors, ONNX y GGUF, lo que facilita su estudio y su despliegue en entornos de bajos recursos. El propio autor lo etiqueta como experimental: el seguimiento de instrucciones es débil (tasa de indonesio de 0,3333 y tasa de formato de 0,10 en un conjunto dorado de 48 indicaciones), por lo que se recomienda su uso para investigación y demostración, no para producción crítica.

La ventana de contexto es de 1.024 tokens, suficiente para fragmentos de código o conversaciones breves, pero muy limitada frente a los modelos actuales de contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (RMSNorm, RoPE, SwiGLU, GQA) |
| Parametros totales | 100.092.672 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (`max_position_embeddings=1024`) |
| Tipos de cuantizacion | No disponible de forma explícita; se publican pesos en GGUF y ONNX, lo que permite cuantizaciones estándar del ecosistema (Q4, Q5, Q8) |
| Idiomas soportados | Código, inglés (`en`), indonesio (`id`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, ONNX, GGUF |
| Capas / dimensión / cabezas (KV) | 12 / 768 / 12 (4) |
| Tokenizador | BPE byte-level de 32.000 tokens, con tokens de FIM e interfichero |
| Pipeline | `text-generation` |
| Librería | `transformers` |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura transformer decoder-only de estilo Llama con 12 capas, dimensión de modelo de 768, 12 cabezas de atención y 4 cabezas de clave/valor (GQA), normalización RMSNorm, embeddings posicionales rotatorios (RoPE) y activación SwiGLU. El tokenizador es un BPE byte-level de 32.000 tokens entrenado sobre una mezcla de código, inglés e indonesio, e incluye tokens especiales para rellenado intermedio (Fill-In-The-Middle) y edición entre ficheros.

El corpus de entrenamiento combina un 45 % de datos de código (StarCoderData en 12 lenguajes, StarCoderData-Python-Edu con puntuación mayor o igual a 3, y commits, issues y notebooks), un 15 % de Stack Exchange técnico y Stack Overflow (Common Pile), un 25 % de FineWeb-Edu (SmolLM-Corpus) y un 15 % de FineWeb-2 en indonesio latino más Wikipedia en indonesio. El 50 % de los documentos de código se entrenaron con formato FIM y los datos se descontaminaron frente a HumanEval, MBPP y MMLU técnico mediante comparación de 13-gramas. El SFT se realizó en cuatro iteraciones hasta acumular 28.600 pares de instrucción, sin que las métricas superasen la meseta de capacidad propia de un modelo de 100 millones de parámetros.

## Capacidades
- Generación de texto conversacional bilingüe (indonesio e inglés) con plantilla de chat.
- Generación y completado de código en múltiples lenguajes presentes en StarCoderData.
- Relleno intermedio (Fill-In-The-Middle) gracias a los tokens FIM del tokenizador.
- Conocimiento técnico de ingeniería de software y de computadores procedente de Stack Exchange y Stack Overflow.
- Plantilla de chat para conversaciones por turnos en tareas de programación.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas; el seguimiento de instrucciones es débil.
- Capacidades de visión o audio: no disponibles.
- Modo de pensamiento (etiquetas think): no disponible.

## Casos de uso
- Autocompletado de código en editores: el modelo puede actuar como motor de complemento FIM en fragmentos cortos de hasta 1.024 tokens, adecuado para entornos de desarrollo ligeros y experimentación con modelos locales de 100 millones de parámetros.
- Investigación sobre entrenamiento desde cero: sirve como referencia reproducible de un pipeline completo (tokenizador, corpus, arquitectura, SFT) para estudiar el impacto de cada etapa en modelos pequeños.
- Aprendizaje y docencia de ingeniería de software: responde preguntas básicas sobre programación en indonesio e inglés y puede desplegarse en CPU para demostraciones en aula.
- Pruebas de concepto de asistentes de chat con presupuesto de memoria mínimo: al ocupar del orden de unos pocos cientos de megabytes en cuantización de 4 bits, permite experimentar con diálogos breves en dispositivos de gama baja.
- Generación de documentación y explicaciones breves de fragmentos de código: dado por su conocimiento de Stack Exchange y Stack Overflow, puede resumir funciones o aclarar errores comunes dentro de un contexto reducido.
- Benchmarking de pipelines de evaluación: su conjunto de métricas propio (bpb total, bpb por fuente y tasas del conjunto dorado) permite validar herramientas de evaluación de modelos pequeños antes de aplicarlas a modelos mayores.
- Filtrado y clasificación de texto técnico: con ajuste adicional, puede servir como base para tareas ligeras de clasificación de consultas técnicas bilingües en indonesio e inglés.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| val loss | 2,2085 |
| val ppl | 9,1 |
| val bpb (total) | 0,8564 (base: 0,8909) |
| val tokens evaluados | 2.003.968 |
| bpb code | 0,6045 |
| bpb codenf | 0,5833 |
| bpb en | 1,1424 |
| bpb git | 0,7662 |
| bpb id | 1,0426 |
| bpb py | 0,6307 |
| bpb pynf | 0,64 |
| bpb tech | 1,0277 |
| golden n | 48 |
| golden indonesian_rate | 0,3333 |
| golden format_rate | 0,10 |
| golden safety_rate | 0,50 |

No se han publicado resultados de HumanEval, MBPP ni MMLU para este checkpoint instruct; el autor indica que esas métricas solo aplican al modelo base. Evaluación registrada con fecha 2026-12-20.

## Requisitos de hardware
- VRAM estimada: en FP16 alrededor de 200 MB de pesos (100 millones de parámetros), más el estado KV (12 capas, 4 cabezas KV, dimensión de cabeza 64, contexto 1.024), cuyo consumo es de unos pocos megabytes adicionales.
- En cuantización de 4 bits los pesos bajan a unos 50-60 MB, por lo que cabe holgadamente en cualquier GPU de consumo y en CPU.
- GPU recomendadas: dada su escala, funciona en tarjetas de gama de entrada como GTX 1650 o RTX 3050, y en anteriores generaciones; para lotes grandes podría beneficiarse de RTX 3060, RTX 4090 o GPUs profesionales de centro de datos (A100, H100) que rendirían con latencias de milisegundos.
- Despliegue: compatible con `transformers`, `text-generation-inference`, `llama.cpp` y Ollama a través del formato GGUF, y ONNX Runtime; el repo ocupa 1,1 GB.
- Latencia y throughput: no disponibles de forma explícita. En un modelo de 100 millones de parámetros en CPU moderna, la generación de 128 tokens suele resolverse en un rango de décimas de segundo a pocos segundos, pero no hay cifras oficiales publicadas.
- Agente y uso en CPU: sí, es ejecutable completamente en CPU con muy baja huella de memoria.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Kawi 100M Instruct | 100M | 1.024 | Código, en, id | Apache 2.0 | Entrenado desde cero; SFT bilingüe propio; seguimiento débil |
| SmolLM2-135M-Instruct | 135M | 2.048 | en (principal) | Apache 2.0 | Mejor instrucción generalista, sin foco en indonesio ni FIM |
| Qwen2.5-Coder-0.5B | ~500M | 32.768 | Código, multilingüe | Apache 2.0 | Contexto y capacidad de código superiores, a 5 veces más parámetros |
| CodeParrot-small / TinyStarcoder | 110-160M | 1.024-2.048 | Código, en | Según repositorio | Referencias base sin SFT conversacional documentado |

No hay datos de comparación directa bajo las mismas métricas; los valores de otros modelos provienen de sus tarjetas respectivas y no son estrictamente comparables.

## Limitaciones y advertencias
- Seguimiento de instrucciones débil: tasa de formato de 0,10 y de indonesio de 0,3333 sobre 48 indicaciones de referencia; es frecuente la degeneración repetitiva.
- Riesgo alto de alucinación en cuestiones factuales y de código, propio de un modelo de 100 millones de parámetros entrenado con cómputo limitado.
- Contexto máximo de 1.024 tokens, insuficiente para ficheros de código completos o conversaciones largas.
- Soporte multilingüe limitado a código, inglés e indonesio; otros idiomas, incluido el español, no están cubiertos de forma fiable.
- Licencia Apache 2.0 ampara los pesos, pero los conjuntos de datos originales tienen condiciones heterogéneas (Terms of Use de The Stack, CC BY-SA, ODC-By), por lo que pueden derivar obligaciones de atribución adicionales en casos derivados.
- No está diseñado para decisiones críticas ni producción; el propio autor recomienda verificar siempre las salidas.
- Su condición experimental implica que las métricas y el comportamiento pueden cambiar en versiones futuras.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/KawiLM/kawi-100m-instruct
- Modelo base: https://huggingface.co/KawiLM/kawi-100m
- Corpus de entrenamiento: https://huggingface.co/datasets/KawiLM/kawi-corpus
- Tokenizador: https://huggingface.co/KawiLM/kawi-tokenizer
- Código y pipeline: https://github.com/aryasep-a/Kawi
- Dataset StarCoderData-Python-Edu: https://huggingface.co/datasets/jon-tow/starcoderdata-python-edu
- Dataset StarCoderData: https://huggingface.co/datasets/bigcode/starcoderdata
- Dataset Stack Exchange (Common Pile): https://huggingface.co/datasets/common-pile/stackexchange_filtered
- Dataset SmolLM-Corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Portfolio del autor: https://aryaseptian.my.id
- GitHub del autor: https://github.com/aryasep-a
- Perfil de Hugging Face del autor: https://huggingface.co/aryasptn-a
