# BobClawblaw/Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit es una conversión cuantizada en 8 bits (MLX affine, `group_size=64`, 31,27 GiB, pesos no cuantizados en BF16) del modelo `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`, publicada por el usuario BobClawblaw en Hugging Face. El objetivo de esta variante es ejecutar el modelo de forma nativa en Apple Silicon (Metal 4) mediante el runtime TensorFold, sin necesidad de parches, aprovechando la familia de arquitecturas `nemotron_h`.

El modelo subyacente es un transformer de tipo MoE (mezcla de expertos) con 30B de parámetros totales y 3B activos por token, según la nomenclatura A3B del identificador. La model card reporta una longitud de contexto nativa de 1.048.576 tokens, capacidad de razonamiento con etiquetas think, tool calling y salida estructurada. Es relevante para desarrolladores que quieran desplegar modelos de razonamiento de gran contexto en hardware Apple sin depender de CUDA.

Esta ficha se refiere a la variante cuantizada MLX 8-bit; los datos de arquitectura y entrenamiento del modelo base original no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia `nemotron_h`, según tags del repo) |
| Parametros totales | 30B (según nomenclatura 30B-A3B del modelo base; no verificado en la ficha) |
| Parametros activos | 3B (según nomenclatura A3B; no verificado en la ficha) |
| Longitud de contexto | 1.048.576 tokens (contexto nativo reportado en la model card) |
| Tipos de cuantizacion | MLX affine 8-bit, `group_size=64`; pesos no cuantizados en BF16. Existe variante MLX 4-bit separada |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (heredada del modelo base NVIDIA) |
| Formato de pesos | safetensors (formato MLX), 31,27 GiB; tamaño del repo 33,6 GB |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como `nemotron_h`, dentro de la familia Nemotron de NVIDIA. El identificador del modelo base (`30B-A3B`) indica un diseño de mezcla de expertos con 30.000 millones de parámetros totales y 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño. No se dispone de detalles sobre el número de expertos, el mecanismo de enrutamiento ni si la arquitectura incorpora componentes híbridos (atención lineal, SSM u otros).

Tampoco hay información disponible sobre el corpus de entrenamiento (número de tokens, composición del dataset), el proceso de alineación (RLHF, DPO u otros) ni innovaciones técnicas concretas más allá de las capacidades declaradas en los tags: razonamiento, tool use, salida estructurada y modo de pensamiento con etiquetas think. La cuantización aplicada en esta variante es affine de 8 bits con grupo de 64, manteniendo algunos pesos en BF16.

## Capacidades

- Generación de texto conversacional y de propósito general (pipeline `text-generation`).
- Razonamiento con modo de pensamiento activable o desactivable (etiquetas think); la model card reporta ausencia de fugas de dichas etiquetas en las pruebas de lógica.
- Tool calling en modos auto, required y named (5/5 PASS en la cualificación reportada).
- Salida estructurada mediante gramáticas (xgrammar), con 18/18 PASS y rechazo correcto de regex inválidas (HTTP 400).
- Uso agéntico multi-turno (prueba Hermes Agentic marcada como PASS).
- Contexto largo nativo de hasta 1.048.576 tokens, con caché de prompt de 16 GiB y 2 streams concurrentes en la configuración de referencia.
- Capacidades multilingües: no disponible.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- **Razonamiento y resolución de problemas lógicos en local**: el modelo obtiene 10/10 en la prueba de lógica de 10 preguntas con pensamiento activado y contexto de 50K, a 118,5 tok/s en un Apple M5 Ultra. Adecuado para asistentes de análisis que deban funcionar sin conexión en estaciones de trabajo Apple.
- **Agentes multi-turno con tool calling**: la prueba Hermes Agentic multi-turno pasa con 0,49 s de TTFT y 88,7 % de acierto de caché en caliente. Sirve para orquestar agentes que llaman a APIs y mantienen estado entre turnos.
- **Generación de salida estructurada (JSON, esquemas)**: el soporte de xgrammar con 18/18 PASS permite integrar el modelo en pipelines que requieren respuestas conformes a un esquema, como extracción de datos o generación de configuraciones.
- **Procesamiento de documentos muy largos**: con 1.048.576 tokens de contexto nativo y 16 GiB de caché de prompt, es viable analizar repositorios completos, contratos extensos o transcripciones largas en una sola pasada.
- **Aritmética y problemas matemáticos de nivel escolar**: GSM8K-50 con pensamiento desactivado alcanza 47/50 (94 %) a 105,2 tok/s, útil para tutores o validadores automáticos de ejercicios.
- **Servicio de inferencia local en Apple Silicon**: el despliegue con `tensorfold-native serve` con `--parallel 2` y contexto de 1M permite montar un endpoint compatible con API para equipos de desarrollo que trabajan en macOS.
- **Evaluación de conocimiento general**: MMLU-57 con pensamiento desactivado da 38/57 (66,7 %), suficiente para tareas de clasificación y respuesta factual de dificultad media, aunque no para usos que exijan precisión alta en conocimiento enciclopédico.

## Benchmarks y rendimiento

Resultados reportados en la model card para 1x Apple M5 Ultra con Metal 4 y TensorFold `e3569f2440`:

| Benchmark | Resultado | Velocidad |
|---|---|---|
| Lógica (thinking on, 50K) | 10/10 (100,0 %) | 118,5 tok/s (pico 140,9) |
| Lógica (thinking off, 16K) | 8/10 (80,0 %) | 116,6 tok/s (pico 148,0) |
| GSM8K-50 (thinking off) | 47/50 (94,0 %) | 105,2 tok/s (43 s) |
| MMLU-57 (thinking off) | 38/57 (66,7 %) | 104,0 tok/s (49 s) |
| Prefill en frío (4K / 16K / 32K) | — | 4.974,7 / 4.883,4 / 4.698,0 tok/s |
| Hermes Agentic (multi-turno) | PASS | 6,7 s total, 4.741,1 tok/s turno 1, TTFT 0,49 s |
| Salida estructurada (xgrammar) | 18/18 PASS | — |
| Tool calling (auto + required + named) | 5/5 PASS | — |

No se han publicado en la información disponible comparaciones con otros modelos en estos benchmarks.

## Requisitos de hardware

- **VRAM/unified memory**: el repo ocupa 33,6 GB y los pesos cuantizados 31,27 GiB; se necesita un Mac con al menos 48 GB de memoria unificada para cargar el modelo con margen para caché de prompt (16 GiB en la configuración de referencia) y contexto.
- **GPU recomendadas**: Apple Silicon con Metal 4; la cualificación se realizó en un Apple M5 Ultra. No hay datos de rendimiento en GPU NVIDIA para esta variante MLX concreta (existe una variante 4-bit que menciona soporte CUDA + Metal).
- **¿Cabe en GPU de consumo?**: no en GPUs NVIDIA de consumo con 24 GB; en Apple Silicon requiere equipos de gama alta (Ultra) por el tamaño de pesos y la caché de prompt.
- **Opciones de despliegue**: TensorFold (`tensorfold-native serve`), con soporte de API HTTP, `--parallel 2`, `--context 1048576`, `--prompt-cache-gib 16` y `--thinking`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- **Latencia y throughput**: prefill de 4.698 a 4.974 tok/s según longitud; decodificación de 104 a 118 tok/s en modo normal y picos de hasta 148 tok/s; TTFT de 0,49 s en caché caliente.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La única referencia interna es la variante MLX 4-bit del mismo modelo (`BobClawblaw/Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit`), que reduce el tamaño de pesos a costa de precisión y que, según la model card, soporta tanto NVIDIA CUDA como Apple Silicon Metal.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit | 30B totales / 3B activos (según nomenclatura) | 1.048.576 | OpenMDW-1.1 | Hugging Face (MLX, Apple Silicon) |
| Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit | 30B totales / 3B activos (según nomenclatura) | no disponible | OpenMDW-1.1 | Hugging Face (MLX, CUDA + Metal) |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B | 30B totales / 3B activos (según nomenclatura) | no disponible | OpenMDW-1.1 | Hugging Face (modelo base) |

## Limitaciones y advertencias

- **Licencia OpenMDW-1.1**: es una licencia "other" heredada de NVIDIA; conviene revisar sus términos antes de uso comercial, ya que no es una licencia permisiva estándar como Apache 2.0 o MIT.
- **Riesgo de alucinación**: no hay datos específicos de tasas de alucinación; el 66,7 % en MMLU-57 sugiere un conocimiento factual moderado que puede traducirse en errores en preguntas de conocimiento general.
- **Idiomas**: no se especifican los idiomas soportados; no hay garantía de rendimiento en castellano.
- **Dependencia de hardware**: la variante está pensada para Apple Silicon con Metal 4 y el runtime TensorFold; no es directamente portable a CUDA sin usar la variante 4-bit u otra conversión.
- **Contexto efectivo**: aunque se declara 1.048.576 tokens nativos, el rendimiento en contextos muy largos no está validado más allá de las pruebas de prefill hasta 32K.
- **Modelo derivado no oficial**: el repositorio es de un usuario tercero (BobClawblaw), no de NVIDIA; la cualificación y los benchmarks provienen del autor de la conversión, no de una evaluación independiente.
- **Recuento de parámetros sin verificar**: el tamaño de 30B-A3B se infiere del identificador del modelo base; la propia ficha advierte de que el recuento no está verificado.
- **Madurez**: 0 descargas y 0 likes en el momento de la consulta; el ecosistema de soporte (TensorFold, recetas) es incipiente.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Variante MLX 4-bit: https://huggingface.co/BobClawblaw/Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit
- Runtime TensorFold: https://github.com/ashhart/TensorFold
- Receta de despliegue: https://github.com/cantkow/nemotron-cascade-3-30b-a3b-mlx
- Dossier de cualificación: https://recipes.c21r.com/target/nemotron-cascade-3-30b-a3b-mlx-8bit-m5/20261220-232551-logic/
- Prueba de lógica interactiva: https://recipes.c21r.com/logic/nemotron-cascade-3-30b-a3b-mlx-8bit-m5/
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
