# Angshul/TransWave-Meyer-96M-C4-4.5B

## Resumen

TransWave-Meyer-96M-C4-4.5B es un modelo de lenguaje causal de 96,13 millones de parámetros desarrollado por Angshul Majumdar que opera directamente sobre bytes UTF-8 sin tokenizador externo. Su propuesta principal es una arquitectura sin atención (attention-free) que combina lifting de bloques aprendido con una memoria multirresolución estructurada de Meyer basada en wavelets, entrenada sobre C4 en inglés durante 4,5 mil millones de tokens.

El modelo procesa bloques de 8 bytes mediante tres etapas de lifting local aprendidas que generan ocho escalas multirresolución (un estado de bloque de 768 dimensiones), y 12 capas que aplican filtros FIR espectrales Meyer/Bernstein causales sobre 512 bloques, mezcla de escalas 8x8 y una ruta DWConv7 estrictamente causal. La decodificación dentro de cada bloque se realiza byte a byte con un GRUCell de anchura 256.

Es relevante por su enfoque alternativo a la tokenización BPE y a la atención cuadrática: al eliminar tanto el vocabulario aprendido externo como el mecanismo de atención, explora un paradigma de modelado byte-level con coste lineal en contexto. El checkpoint entrenado alcanzó una perplejidad por byte de 9,29 sobre validación, lejos del objetivo de PPL=3 fijado como criterio de parada temprana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal TransWave con block lifting y memoria multirresolución Meyer (`causal_transwave_blocklifting_meyer_byte_lm_g4_v2`), attention-free |
| Parametros totales | 96.130.040 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 20.480 tokens de entrenamiento (bytes); máximo estructural de 32.768 bytes (4.096 bloques de 8 bytes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `best_model.pt` (PyTorch), repo de 0,4 GB |

## Arquitectura y entrenamiento

Ocho bytes en bruto forman un bloque. Una embedding compartida de 256 entradas proyecta cada byte a 96 canales; tres etapas de lifting local de bloque aprendidas generan recursivamente ocho escalas multirresolución que componen un estado de bloque de 768 dimensiones. Cada una de las 12 capas combina un FIR espectral Meyer/Bernstein causal aprendido sobre 512 bloques, mezcla completa de escalas 8x8 aprendida, puertas espectrales aprendidas, una ruta DWConv7 estrictamente causal independiente, normalización RMS y una red feed-forward SwiGLU de anchura 2816. La representación global del bloque se desplaza un bloque antes de decodificar: el bloque b se predice desde h[b-1], nunca desde h[b]. Dentro del bloque objetivo, un decodificador GRUCell de 8 pasos y anchura 256 predice los bytes autorregresivamente reutilizando la embedding compartida para el clasificador.

El entrenamiento se realizó sobre `allenai/c4:en` con objetivo de NLL causal exacto por siguiente byte, 4.499.988.480 tokens consumidos, batch físico de 280 y 785 pasos de optimizador. No se menciona RLHF, DPO ni ajuste por instrucciones. La tokenización tiene dos capas: `TransWaveByteTokenizer` es el códec de entrada de Hugging Face (bytes UTF-8 0-255 sin merges BPE) y `CTWBlockLiftingTokenizer` es el tokenizador aprendido interno, con embedding compartida, tres etapas de lifting y mezclador entre escalas, cargado como parte de `CTWModel`. El único cambio de portabilidad respecto al código original es que las dos regiones de autocast CUDA deshabilitadas en la ruta FFT de Meyer usan el tipo de dispositivo del parámetro, permitiendo carga y scoring en CPU y CUDA.

## Capacidades

- Generación de texto causal a nivel de byte sobre UTF-8, sin tokenizador externo.
- Puntuación exacta de NLL y perplejidad por byte sobre secuencias completas de bloques de 8 bytes.
- Generación autoregresiva de bytes mediante `generate_bytes` con muestreo (temperatura, top-k).
- Modelado de contexto largo estructural (hasta 32.768 bytes), aunque entrenado solo hasta 20.480.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe no disponible: solo entrenado y etiquetado en inglés.

## Casos de uso

- Investigación en arquitecturas attention-free: el modelo sirve como referencia reproducible para comparar lifting de bloques y memoria Meyer frente a transformers con atención, con código y paper públicos.
- Modelado de lenguaje a nivel de byte: útil en experimentos sobre tokenización end-to-end donde se quiere evitar el vocabulario BPE y medir perplejidad por byte directamente.
- Prototipado de decodificación especulativa o jerárquica: la estructura bloque-a-bloque (predicción de bloque y luego 8 pasos GRU) facilita experimentos de decodificación en dos niveles.
- Evaluación de eficiencia en CPU: al ser attention-free y de 96M parámetros, permite ejecutar scoring y generación de referencia en CPU para validar pipelines sin GPU.
- Estudio de wavelets y filtros FIR espectrales en secuencias: el componente Meyer/Bernstein sobre 512 bloques es un caso concreto para investigar representaciones multirresolución en LLM.
- Baseline académico para modelos byte-level pequeños: con 96M parámetros y 4,5B tokens, es un punto de comparación controlado frente a modelos byte-level tipo ByT5 o CANINE en tareas de modelado de lenguaje.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| NLL de validación (mejor/final) | 2,228725893 |
| Perplejidad por byte (mejor/final) | 9,288024598 |
| Tokens de validación | 16.773.120 |
| Tokens de entrenamiento | 4.499.988.480 |
| Pasos de optimizador | 785 |
| Objetivo de parada temprana | PPL=3 (no alcanzado; se agotó el presupuesto de 4,5B tokens) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,4 GB de pesos (96M parámetros), más overhead de activaciones; en FP16/BF16 alrededor de 0,2 GB. No se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; no se requieren A100 ni H100. Funciona en RTX 4090, RTX 3090 y GPUs consumer de gama media.
- Cabe en GPU consumer y también en CPU, según la nota de portabilidad del autor (las regiones de autocast usan el tipo de dispositivo del parámetro).
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y `use_fast=False` para el tokenizador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El generador de referencia `generate_bytes` recalcula el contexto de bloques completados y está pensado para corrección e inspección del checkpoint, no para throughput optimizado.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia cualitativa, el modelo se sitúa en la categoría de LM byte-level pequeños (en torno a 100M parámetros) sin tokenizador externo, pero no hay cifras de benchmarks que permitan una comparación numérica con alternativas.

## Limitaciones y advertencias

- Rendimiento limitado: la perplejidad por byte de 9,29 está muy lejos del objetivo de PPL=3 y del rango habitual de modelos de tamaño similar con tokenizador BPE; el modelo no completó su presupuesto de entrenamiento hasta convergencia.
- Solo inglés: no hay datos de otros idiomas ni de robustez multilingüe.
- Contexto efectivo de 20.480 bytes: aunque la arquitectura soporta 32.768, las posiciones más allá de 20.480 no se ejercitaron durante el pretraining.
- Requiere bloques completos de 8 bytes para scoring exacto según el ejemplo de la model card; secuencias no alineadas a 8 bytes deben truncarse.
- Riesgo de alucinación y texto incoherente elevado dado el nivel de perplejidad alcanzado; no es adecuado para producción sin ajuste adicional.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre obras derivadas y uso en red; revisar implicaciones antes de uso comercial.
- Código personalizado: requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; auditar `transwave_core.py` antes de desplegar.
- Sin soporte documentado de tool calling, agentes, cuantización oficial ni motores de inferencia optimizados.
- El generador de referencia no está optimizado para streaming ni para latencia baja.

## Enlaces

- Hugging Face: https://huggingface.co/Angshul/TransWave-Meyer-96M-C4-4.5B
- Repositorio de implementación: https://github.com/AngshulMajumdar/TransWaveV1
- Paper (OpenReview): https://openreview.net/forum?id=3a22WBU5kT
- Dataset: https://huggingface.co/datasets/allenai/c4
