# Nanthasit/sakthai-context-1.5b-tools-sft-v4

## Resumen

SakThai Context 1.5B — Tool-Calling QLoRA v4 es un adaptador LoRA (PEFT) para llamada de herramientas (tool calling) afinado sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, desarrollado por Nanthasit dentro de la familia SakThai (House of Sak). Resuelve el problema de generar llamadas a funciones estructuradas y precisas en un modelo de solo 1.5B parámetros, pensado para entornos con recursos limitados. La ficha corresponde a la versión v4, entrenada durante 3 épocas con sobremuestreo de llamadas paralelas x3 sobre el dataset Nanthasit/sakthai-cycle-suite-v1 (v1.4.0), solo en inglés y con verificación de fugas (leak-checked).

El modelo se publica como adaptador LoRA de 0.1 GB, por lo que requiere cargar el modelo base Qwen2.5-1.5B-Instruct por separado. Los resultados declarados por el autor son de 90.0% de selección y 31.3% de modo estricto en sakthai-bench-v2, y 90.12% de selección no-live y 61.31% de AST no-live macro en BFCL v3 (n=1240). La model card marca explícitamente esta versión como obsoleta (deprecated/superseded) y recomienda migrar a sakthai-context-1.5b-tools-sft-v7.

Su relevancia radica en que demuestra que un QLoRA de rango 16 sobre un modelo de 1.5B puede alcanzar una precisión de selección de la función superior al 90% en BFCL v3, aunque el AST estricto sigue por debajo del 63%, lo que refleja debilidades en la generación exacta de argumentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 1.5B (modelo base); adaptador LoRA r16 (tamaño de ficheros de adaptador no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 (longitud de secuencia usada en entrenamiento; la ventana nativa del modelo base Qwen2.5-1.5B-Instruct no se indica en la información disponible) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante entrenamiento; cuantizaciones de inferencia del adaptador no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere pesos del modelo base Qwen/Qwen2.5-1.5B-Instruct |

## Arquitectura y entrenamiento

El modelo es un afinado mediante QLoRA (cuantización 4-bit NF4, rango r16) de Qwen/Qwen2.5-1.5B-Instruct, un transformer denso de 1.5B parámetros. El entrenamiento se realizó en una única GPU Kaggle T4 en fp16, con batch de 1x16, secuencia de 1024 tokens, tasa de aprendizaje 2e-4, 3 épocas y sobremuestreo de llamadas paralelas x3 sobre el dataset Nanthasit/sakthai-cycle-suite-v1 v1.4.0 (solo inglés, con verificación de fugas y 0 NaN). Se completaron 729 pasos en 4 horas y 3 minutos, con una pérdida de entrenamiento de 0.774 y una precisión de tokens de evaluación de 0.881.

La hipótesis del autor era comprobar si 3 épocas con sobremuestreo paralelo x3 superaban a la versión 1.5b-v3; el resultado fue un empate técnico (selección 90.0 frente a 90.2, estricto 31.3 frente a 31.7, held-out 87.8 frente a 85.4, BFCL 90.1/61.3 frente a 90.9/61.4), lo que indica que a 1.5B el entrenamiento de 3 épocas provoca sobreajuste, igual que se observó en el modelo de 0.5B. No se mencionan RLHF, DPO ni innovaciones de decodificación especulativa.

## Capacidades

- Llamada a herramientas (tool calling) y selección de la función adecuada con alta precisión (90.12% en BFCL v3 no-live selection).
- Generación de texto conversacional y de chat.
- Generación de llamadas a funciones en paralelo (sobremuestreo x3 de llamadas paralelas en entrenamiento).
- Razonamiento de un paso para decidir si se debe invocar una herramienta o no.
- Multilingüe: solo inglés.
- Gestión de herramientas no vistas durante el entrenamiento (87.8% en held-out tools con n=41).
- Sin capacidades de visión, audio ni modo de razonamiento explícito (thinking).

## Casos de uso

- Enrutamiento de consultas en agentes con un conjunto de herramientas pequeño: el modelo selecciona la función correcta más del 90% de las veces en BFCL v3 no-live, lo que permite integrarlo como primer eslabón de un pipeline de tool calling en producción con bajo coste de cómputo.
- Asistentes de chat con API ligera: al ser un adaptador de 1.5B, puede servir en entornos de borde (edge) o CPU con llama.cpp/Ollama y desplegarse en contenedores pequeños, gestionando conversaciones multi-turno en inglés.
- Llamadas paralelas a múltiples herramientas: el sobremuestreo x3 de llamadas paralelas durante el entrenamiento hace que sea adecuado para escenarios en los que debe invocar varias funciones en una misma respuesta, como consultas a APIs de clima y geolocalización simultáneas.
- Clasificación de intención previa a la ejecución de funciones: el 90% de selección de función lo hace útil como clasificador de rutas antes de delegar en modelos mayores, reduciendo costes.
- Generación de argumentos en scripts internos con validación posterior: con un AST estricto de 61.31% en BFCL v3, es realista usarlo cuando el sistema receptor puede validar y re-solicitar argumentos en caso de formato incorrecto.
- Prototipado en investigación sobre tool calling de bajo coste: como adaptador LoRA reentrenable sobre Qwen2.5-1.5B, permite iterar sobre el dataset sakthai-cycle-suite-v1 en una T4 gratuita en menos de 5 horas, sirviendo de base para experimentos académicos reproducibles.

## Benchmarks y rendimiento

Los siguientes resultados han sido declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 90.0 |
| SakThai Bench v2 | Overall Strict | 31.3 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 87.8 |
| BFCL v3 (n=1240) | Non-Live Selection (macro) | 90.12 |
| BFCL v3 (n=1240) | Non-Live AST (macro) | 61.31 |
| BFCL v3 (n=1240) | Overall AST (micro) | 62.34 |

En la información disponible no hay resultados de MMLU, HumanEval ni GSM8K. Para contexto interno del autor, la comparación con la versión 1.5b-v3 indica resultados equivalentes (selección 90.0 vs 90.2; estricto 31.3 vs 31.7), por lo que esta v4 no mejora a su predecesora y está marcada como obsoleta.

## Requisitos de hardware

- Al ser un adaptador LoRA sobre Qwen2.5-1.5B-Instruct, el peso total en inferencia lo determina el modelo base: aproximadamente 3 GB en fp16 y alrededor de 1 GB en cuantización 4-bit.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 (p. ej. T4, RTX 3060); con cuantización 4-bit cabe en GPUs consumer de 2 GB, aunque la compatibilidad exacta no está documentada.
- Cabe en GPU consumer (RTX 3090, RTX 4090, RTX 3060, T4) y potencialmente en CPU con cuantización.
- Despliegue: por ser un adaptador PEFT, debe cargarse con la librería peft junto al modelo base; no se enumeran opciones de despliegue (vLLM, TGI, llama.cpp, Ollama) en la información proporcionada, aunque el autor publica un GGUF del modelo 4B de la familia, no de esta versión 1.5B v4.
- Latencia y throughput: no disponibles. Solo se conoce el coste de entrenamiento (729 pasos, 4h03m en una T4).

## Comparativa con modelos similares

| Modelo | Tamano | Tipo | BFCL v3 AST | bench-v2 sel | Licencia |
|---|---|---|---|---|---|
| sakthai-context-1.5b-tools-sft-v4 (este) | 1.5B | Adaptador LoRA | 61.3% | 90.0% | Apache 2.0 |
| sakthai-context-1.5b-tools-sft-v7 | 1.5B | Adaptador LoRA | 65.6% | no disponible | Apache 2.0 |
| sakthai-context-3b-merged-v8.1 | 3B | Pesos completos | 86.5% | 86.0% | No comercial (Qwen Research) |
| SakThai-4B-V9 | 4B | Adaptador LoRA + GGUF | 91.1% | no disponible | Apache 2.0 |

La versión v7 del mismo tamaño (1.5B) supera a esta v4 en AST (65.6% frente a 61.3%), y la model card recomienda migrar a ella. Los modelos de mayor tamaño de la misma familia elevan sustancialmente el AST, a costa de más VRAM y, en el caso de 3B v8.1, de una licencia no comercial. No se dispone de comparativa con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Versión obsoleta: la model card la marca explícitamente como deprecated/superseded y recomienda usar sakthai-context-1.5b-tools-sft-v7.
- Generación estricta de argumentos débil: el AST de 61.31% en BFCL v3 implica que casi el 40% de las llamadas no pasa la validación sintáctica estricta, lo que exige validación en el receptor.
- Sesgo de sobreajuste a 3 épocas en 1.5B, demostrado por la comparación con v3 (sin mejora) y por el comportamiento observado en el modelo de 0.5B.
- Solo inglés: no se declaran capacidades multilingües pese a la procedencia del autor.
- Contexto de entrenamiento corto (1024 tokens): las conversaciones largas pueden degradar la precisión.
- Resultados no verificados de forma independiente (verified: false en todos los benchmarks declarados).
- Licencia Apache 2.0 permisiva, pero el adaptador requiere el modelo base Qwen2.5-1.5B-Instruct, cuyos términos deben respetarse por separado.
- Riesgo de alucinación en la selección de herramientas no vistas, aunque el 87.8% en held-out tools con n=41 es un indicador razonable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Versión recomendada (v7): https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Modelo 4B flagship: https://huggingface.co/Nanthasit/sakthai-context-4b-tools-sft-v9
- GGUF 4B: https://huggingface.co/Nanthasit/SakThai-4B-V9-GGUF
- Modelo 3B v8.1: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
