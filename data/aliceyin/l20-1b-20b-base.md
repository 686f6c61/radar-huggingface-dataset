# AliceYin/L20-1B-20B-Base

## Resumen

Prelude-1B-Base (publicado originalmente como L20-1B-20B-Base) es un modelo de lenguaje causal en inglés de 1.100.048.384 parámetros, entrenado desde inicialización aleatoria por el autor AliceYin (familia Epode) sobre 20.000 millones de tokens de predicción utilizando una única GPU NVIDIA L20. Se trata de un modelo base de completado, no un modelo instruido ni de chat, y tanto los pesos como el tokenizador se entrenaron desde cero, sin partir de ningún checkpoint preentrenado de terceros.

El modelo sigue una arquitectura LlamaForCausalLM densa con 22 capas, tamaño oculto 2.048, atención GQA con 32 cabezas de consulta y 4 de clave/valor, MLP de 5.632 y una longitud de contexto de 2.048 tokens. El vocabulario es un BPE a nivel de byte de 32.000 entradas, también entrenado desde cero. Su interés principal es como experimento reproducible de preentrenamiento a escala 1B en hardware de gama profesional (una sola L20), documentando la curva de eficiencia computacional y sirviendo de base para la posterior familia Epode MoE.

La model card incluye una actualización de diciembre de 2026 que describe el sucesor, Epode 1B dense (1.120 millones de parámetros, 14.300 millones de tokens, 2× NVIDIA B300, tokenizador de 65.536 entradas y mezcla multilingüe), cuyos pesos aún no se han publicado. Las comparativas de esa sección se midieron con el mismo arnés (lm-eval 0.4.13, BF16) y son directamente comparables con las cifras de Prelude-1B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM densa (transformer decoder-only) |
| Parametros totales | 1.100.048.384 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible en la model card; los safetensors se publican en FP32 y la carga recomendada es BF16 |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint final exacto en FP32) |
| Capas | 22 |
| Tamano oculto | 2.048 |
| Cabezas de atencion / KV | 32 / 4 (GQA) |
| Tamano intermedio MLP | 5.632 |
| Vocabulario | 32.000, BPE a nivel de byte |
| Codificacion posicional | RoPE, theta 10.000 |
| Weight tying | no |
| Tokens de entrenamiento | 20.000 millones (19.999.703.040 tokens de predicción) |
| Pasos de optimizacion | 19.148 |
| Tamano del repo | 4,4 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso con la arquitectura estándar de Llama: 22 capas, dimensión oculta 2.048, atención con 32 cabezas de consulta y 4 cabezas de clave/valor (GQA), MLP con tamaño intermedio 5.632, RoPE con theta 10.000 y sin weight tying entre la matriz de embeddings y la cabeza de salida. El tokenizador BPE a nivel de byte de 32.000 entradas se entrenó específicamente para este modelo, no se heredó de ningún vocabulario existente.

El entrenamiento se realizó desde inicialización aleatoria sobre 20.000 millones de tokens de predicción en inglés, con una única NVIDIA L20. Se empleó precisión mixta BF16, PyTorch SDPA compilado, AdamW fusionado, longitud de secuencia 2.048 y micro-batch de 6, completando 19.148 pasos de optimización. No se menciona en la información disponible el uso de RLHF, DPO ni ninguna fase de alineación posterior; se trata estrictamente de un modelo base. La model card no detalla la composición exacta del corpus de entrenamiento más allá de indicar que es en inglés ni el número total de tokens vistos por el tokenizador.

## Capacidades

- Generación de texto por completado autoregresivo en inglés, a partir de un prompt sin formato de instrucciones.
- Modelado de lenguaje puro: la model card reporta métricas de bits por byte sobre un conjunto de evaluación retenido, lo que confirma capacidad de estimación de probabilidad de secuencias.
- Razonamiento de sentido común básico en inglés, medido en tareas como HellaSwag, ARC, PIQA, WinoGrande, BoolQ, OpenBookQA y SciQ.
- Capacidad matemática y de código muy limitada: GSM8K 1,52 y HumanEval 0,61 pass@1 en el protocolo de la model card.
- Soporte de tool calling / function calling: no disponible; no es un modelo instruido ni se ha entrenado para seguir formatos de herramientas.
- Soporte de agentes y razonamiento multi-paso: no disponible por la misma razón.
- Capacidades multilingües: no disponibles; el modelo solo declara inglés y no se entrenó con datos de otros idiomas.
- Modo thinking, visión o audio: no disponible.
- Integración con text-generation-inference y endpoints compatibles, según las etiquetas del repositorio.

## Casos de uso

- Investigación sobre eficiencia de preentrenamiento: reproducir o analizar la curva de pérdida de un modelo 1B entrenado con 20.000 millones de tokens en una sola GPU L20, usando los safetensors en FP32 como referencia exacta del checkpoint final.
- Generación de texto de completado en inglés para experimentos controlados: dado que es un modelo base, encaja en pipelines de investigación que necesitan un modelo pequeño, entrenado desde cero y sin sesgo de instrucciones para estudiar comportamientos de generación.
- Punto de partida para fine-tuning supervisado: sus 1.100 millones de parámetros y su contexto de 2.048 tokens permiten adaptarlo a tareas concretas de clasificación o generación en una GPU de gama profesional, partiendo de pesos publicados íntegramente en FP32.
- Estudio de tokenizadores entrenados desde cero: el vocabulario BPE de 32.000 entradas propio permite analizar el efecto del tokenizador en tareas de modelado de lenguaje frente a vocabularios heredados.
- Evaluación comparativa de modelos pequeños: sirve como referencia de "modelo 1B con presupuesto de cómputo bajo" (1,32 × 10²⁰ FLOPs según 6ND) en estudios que comparan eficiencia por token frente a modelos entrenados con muchos más datos.
- Docencia y divulgación: un checkpoint de 4,4 GB que cabe en memoria de GPU consumer y se carga con `transformers` en BF16 permite ilustrar el ciclo completo de preentrenamiento, tokenización y evaluación con lm-eval en un entorno asequible.

## Benchmarks y rendimiento

Resultados medidos por el autor con lm-eval 0.4.13 en BF16. La model card advierte que las cifras de Prelude-1B en esta tabla pueden diferir ligeramente de las del protocolo de 7 tareas usado más abajo (macro de 7 tareas 51,09 aquí frente a 51,26 en la tarjeta).

| Benchmark (shots, metrica) | Prelude-1B | Epode 1B dense | Qwen2.5-0.5B (referencia) |
|---|---:|---:|---:|
| Media de 8 tareas de sentido comun (0-shot) | 54,72 | 56,10 | 57,18 |
| Macro de 7 tareas, protocolo de la tarjeta (0-shot) | 51,09 | 51,12 | 52,41 |
| MMLU (5-shot, acc) | 25,37 | 26,56 | 47,57 |
| CMMLU (0-shot, acc) | 25,00 | 24,87 | 49,27 |
| C-Eval valid (0-shot, acc) | 26,00 | 26,97 | 51,78 |
| GSM8K (5-shot, exact match flexible) | 1,52 | 4,32 | 34,72 |
| HumanEval (0-shot, pass@1, greedy) | 0,61 | 9,76 | 29,27 |
| MBPP (3-shot, pass@1, greedy) | 4,20 | 2,00 | 30,40 |
| MBPP con finales de línea normalizados (3-shot, pass@1) | 6,20 | 8,60 | 28,80 |
| Bits por byte, todos los dominios (menor es mejor) | 1,082 | 0,719 | 0,736 |
| Bits por byte, inglés | 0,841 | 0,815 | 0,813 |
| Bits por byte, chino | 2,109 | 1,080 | 1,098 |
| Bits por byte, matemáticas | 0,644 | 0,421 | 0,487 |
| Tokens de entrenamiento | 20,0B (inglés) | 14,3B (≈⅓ inglés) | 18T (reportado) |
| Cómputo de entrenamiento, 6ND | 1,32 × 10²⁰ FLOPs | 0,96 × 10²⁰ FLOPs | – |

La media de 8 tareas agrega HellaSwag, ARC-Easy, ARC-Challenge, PIQA, WinoGrande, BoolQ, OpenBookQA y SciQ, con acc_norm salvo en WinoGrande y BoolQ, que usan acc. La model card indica además que, en 20 prompts abiertos en inglés con decodificación greedy, el sucesor entra en bucle en el 75 % de los casos y Prelude-1B en el 90 %.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 2,2 GB solo para pesos, más activaciones y caché KV; en FP32, unos 4,4 GB solo para pesos.
- GPU recomendadas: NVIDIA L20 (hardware de entrenamiento original), A100, H100 o cualquier GPU con al menos 8 GB de VRAM para BF16.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090) cargando en BF16; en FP32 requiere al menos 6-8 GB y conviene cuantizar o usar BF16.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` (snippet de la model card), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles; no se mencionan pesos GGUF en el repositorio, por lo que llama.cpp u Ollama requerirían conversión propia.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Caché KV: con 22 capas, 4 cabezas KV y dimensión de cabeza 64 (2.048 / 32), la caché por token es reducida, lo que favorece despliegues con lotes grandes a contexto 2.048.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU (5-shot) | HumanEval (0-shot) | GSM8K (5-shot) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---|---|
| Prelude-1B-Base | 1,10B | 2.048 | 25,37 | 0,61 | 1,52 | no disponible | pesos publicados (safetensors FP32) |
| Epode 1B dense (sucesor) | 1,12B | no disponible | 26,56 | 9,76 | 4,32 | no disponible | pesos no publicados aún |
| Qwen2.5-0.5B | 0,5B | no disponible en la información | 47,57 | 29,27 | 34,72 | no disponible en la información | público en Hugging Face |

El sucesor Epode 1B dense mejora a Prelude-1B en la mayoría de métricas con menos tokens de entrenamiento (14,3B frente a 20,0B) y menos cómputo (0,96 × 10²⁰ frente a 1,32 × 10²⁰ FLOPs), gracias a una mezcla multilingüe y un tokenizador mayor. Qwen2.5-0.5B, con la mitad de parámetros pero entrenado sobre aproximadamente 18 billones de tokens, supera ampliamente a ambos en conocimiento, matemáticas y código, lo que ilustra el peso del volumen de datos frente al tamaño del modelo en este rango.

## Limitaciones y advertencias

- Es un modelo base, no instruido: no sigue instrucciones ni mantiene formatos de chat; requiere fine-tuning o prompting de completado para tareas dirigidas.
- Conocimiento muy limitado: MMLU, CMMLU y C-Eval están cerca del azar (25-26 %), coherente con un presupuesto de solo 20.000 millones de tokens.
- Matemáticas y código prácticamente inexistentes: GSM8K 1,52 y HumanEval 0,61 pass@1 en el protocolo de la tarjeta.
- Tendencia fuerte a la repetición en decodificación greedy: la model card reporta bucles en el 90 % de 20 prompts abiertos en inglés.
- Solo inglés: no se entrenó con datos de otros idiomas, por lo que su rendimiento fuera del inglés no está soportado.
- Contexto corto: 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Licencia no disponible: no se especifican términos de uso comercial; conviene contactar con el autor antes de un despliegue en producción.
- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse sobre corpus web en inglés es previsible que herede sesgos de esos datos, pero no se documentan evaluaciones al respecto.
- Riesgo de alucinación: alto en un modelo base de este tamaño y presupuesto de datos; no debe usarse como fuente de hechos sin verificación.
- Los pesos se publican en FP32; cargarlos sin convertir a BF16 multiplica el uso de memoria y reduce el throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AliceYin/L20-1B-20B-Base
- Página de la familia Epode: https://huggingface.co/spaces/epode-ai/README
- Repositorio del sucesor (referenciado en la model card): https://huggingface.co/epode-ai/Prelude-1B-Base
- Gráfica de eficiencia computacional del sucesor: https://huggingface.co/epode-ai/Prelude-1B-Base/resolve/main/assets/epode-1b-dense-efficiency.png
