# domyn/Domyn-Edge-Teacher-IF-GGUF

## Resumen

Domyn-Edge-Teacher-IF-GGUF es la conversión a formato GGUF del checkpoint Teacher de instruction following del modelo Domyn-Edge, un modelo de aproximadamente 4B parámetros (3.928.787.968 exactos) que el desarrollador Domyn está publicando de forma progresiva dentro de su fase de post-entrenamiento. Este repositorio concreto contiene únicamente dos ficheros (BF16 sin pérdida y Q8_0), pensados para ejecutarse con llama.cpp, Ollama y LM-Studio en hardware de consumo.

La relevancia del modelo radica en su orientación a instruction following y function calling en un tamaño compacto, con soporte declarado para trece idiomas (incluido el castellano) y una ventana de contexto máxima recomendada de 256k tokens. Al estar liberado bajo Apache 2.0, es apto para uso comercial sin restricciones adicionales, lo que lo sitúa como candidato para despliegues en el edge o en entornos con recursos limitados.

Al tratarse de un checkpoint intermedio de post-entrenamiento (el "Teacher" de destilación, no el modelo final), conviene tratarlo como material de evaluación y experimentación más que como un modelo de producción consolidado: la model card no incluye benchmarks de tareas ni una descripción detallada del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer decoder-only, segun el formato GGUF y el pipeline text-generation; no se detalla en la model card) |
| Parametros totales | 3.928.787.968 (~3,9B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 256k tokens maxima recomendada; probado en llama.cpp con 4.096, 32.768 y 65.536 |
| Tipos de cuantizacion | BF16 (sin perdida) y Q8_0; versiones mas agresivas en preparacion |
| Idiomas soportados | en, it, fr, de, es, pt, ru, zh, ja, ar, nl, id, tr |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base más allá de su naturaleza de modelo de generación de texto de ~4B parámetros. Se trata de un checkpoint de la fase de post-entrenamiento de Domyn-Edge, concretamente el Teacher de Instruction Following, lo que sugiere un proceso de destilación hacia un modelo Student (referenciado como `domyn/Domyn-Edge-SFT`). No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La información técnica disponible se centra en la conversión a GGUF y su fidelidad respecto al BF16 de referencia. La cuantización Q8_0 presenta un ratio de perplejidad de 1,0043 ± 0,0004 frente al BF16, una divergencia KL media de 0,0016 (0,0093 en el percentil 99), un 98,0% de acuerdo top-1 y un RMS Δp del 1,05%, medido con `llama-perplexity --kl-divergence` sobre wikitext-2 (test split), contexto de 4096 y 20 chunks en backend Metal. El autor indica que la evaluación sobre datos de razonamiento y agenticos está en curso.

## Capacidades

- Generación de texto conversacional multi-turno.
- Instruction following (es la especialidad declarada del checkpoint).
- Function calling / tool calling, según las etiquetas del repositorio.
- Soporte multilingüe en trece idiomas: inglés, italiano, francés, alemán, español, portugués, ruso, chino, japonés, árabe, neerlandés, indonesio y turco.
- Contexto largo, con hasta 256k tokens recomendados (memoria aparte).
- Compatible con endpoints (`endpoints_compatible` en las etiquetas).
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Asistente conversacional en edge: con Q8_0 (3,9 GB) y contexto de 4.096 tokens cabe en ~4,9 GiB de memoria, por lo que puede ejecutarse en portátiles y mini-PC con GPU integrada o Apple Silicon, gestionando diálogos multi-turno sin conexión.
- Clasificación y extracción de instrucciones en pipelines locales: su naturaleza de modelo IF permite convertir peticiones en lenguaje natural en salidas estructuradas dentro de flujos de automatización sin depender de la nube.
- Function calling en agentes ligeros: las etiquetas del repositorio indican soporte de function calling, lo que permite integrarlo como planificador de herramientas en asistentes de escritorio o plugins.
- Atención al cliente multilingüe: al cubrir trece idiomas, incluido el castellano, puede gestionar consultas en varios idiomas con un único despliegue de bajo coste.
- Procesamiento de documentos largos: con contexto de hasta 65.536 tokens y Q8_0 necesita ~11,0 GiB (con caché KV F16), suficiente para resumir o extraer información de contratos e informes extensos en una estación de trabajo.
- Prototipado y evaluación de destilación: al ser el Teacher del pipeline de Domyn-Edge, sirve para generar datos de entrenamiento o comparar la calidad del Student frente al Teacher en tareas de instruction following.
- Despliegue en entornos con requisitos de licencia permisiva: Apache 2.0 permite incorporarlo a productos comerciales sin obligaciones de atribución más allá de las estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo incluye métricas de fidelidad de la cuantización:

| Metrica | BF16 | Q8_0 |
|---|---|---|
| Tamano del fichero | 7,3 GB | 3,9 GB |
| Ratio de perplejidad vs BF16 | 1,0000 (referencia) | 1,0043 ± 0,0004 |
| KLD media | — | 0,0016 |
| KLD percentil 99 | — | 0,0093 |
| Acuerdo top-1 | — | 98,0% |
| RMS Δp | — | 1,05% |

Medido con `llama-perplexity --kl-divergence` sobre wikitext-2 (test split), contexto 4096, 20 chunks, backend Metal.

## Requisitos de hardware

- VRAM/RAM estimada (llama.cpp, todas las capas en GPU, flash attention, caché KV F16, `-np 1`):
  - BF16, contexto 4.096: 8,6 GiB totales (7,9 GiB pesos).
  - BF16, contexto 32.768: 11,4 GiB totales.
  - BF16, contexto 65.536: 14,7 GiB totales.
  - Q8_0, contexto 4.096: 4,9 GiB totales (4,2 GiB pesos).
  - Q8_0, contexto 32.768: 7,7 GiB totales.
  - Q8_0, contexto 65.536: 11,0 GiB totales.
- Cabe en GPU de consumo: Q8_0 con contexto corto entra en tarjetas de 8 GB (RTX 3060 Ti, RTX 4060, etc.); con contexto de 32k requiere ~8 GB y con 65k ~11 GB (RTX 4080/4090 o similar). BF16 necesita al menos 9-15 GB según contexto.
- Probado por el autor en Apple M4 Pro con 24 GB de RAM unificada (Metal).
- Opciones de despliegue: llama.cpp (desde b12568), Ollama (desde 0.40.18), LM-Studio (desde v0.4.29 con runtime Metal llama.cpp >= 2.83.0). No se mencionan vLLM ni TGI para esta versión GGUF.
- La caché KV F16 domina el consumo en contextos largos; puede reducirse a la mitad con caché Q8_0 (`-ctk q8_0 -ctv q8_0`).
- Latencia y throughput: no disponibles.
- Parámetros de muestreo recomendados: temperature 1.0, top-p 0.95, top-k 20, min-p 0, sin penalizaciones de presencia, frecuencia ni repetición.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo que permitan una comparación cuantitativa fiable con alternativas de la misma categoría. A modo orientativo estructural:

| Modelo | Parametros | Contexto | Licencia | Formato GGUF |
|---|---|---|---|---|
| Domyn-Edge-Teacher-IF | ~3,9B | 256k (recomendado) | Apache 2.0 | Si (BF16, Q8_0) |
| Alternativas de ~3-4B con function calling | no disponible | no disponible | no disponible | no disponible |

La comparación con modelos como Qwen, Llama o Gemma de tamaño similar no puede establecerse con rigor sin resultados de benchmarks publicados en la información disponible.

## Limitaciones y advertencias

- Es un checkpoint intermedio de post-entrenamiento (Teacher), no el modelo final de Domyn-Edge; su comportamiento puede diferir del modelo definitivo.
- No hay benchmarks de tareas publicados, por lo que su calidad real en razonamiento, código o matemáticas es desconocida.
- Riesgo de alucinación inherente a los modelos de ~4B; no se documentan medidas específicas de mitigación.
- El contexto máximo recomendado es de 256k, pero el autor solo ha probado memoria y funcionamiento hasta 65.536 tokens en llama.cpp.
- La evaluación de la cuantización se ha hecho sobre wikitext-2 (texto general); la evaluación sobre datos de razonamiento y agenticos está pendiente, por lo que la fidelidad de Q8_0 en esos dominios no está verificada.
- No se documentan sesgos conocidos ni limitaciones idiomáticas específicas; el soporte de trece idiomas no implica calidad uniforme en todos ellos.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con las obligaciones estándar de la licencia.
- Requiere versiones mínimas de los frameworks (llama.cpp b12568, Ollama 0.40.18, LM-Studio v0.4.29); versiones anteriores pueden no cargar el modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/domyn/Domyn-Edge-Teacher-IF-GGUF
- Modelo original: https://huggingface.co/domyn/Domyn-Edge-Teacher-IF
- Dataset mix del Teacher: https://huggingface.co/datasets/domyn/Domyn-Edge-Teacher-IF-Mix
- Modelo Student SFT: https://huggingface.co/domyn/Domyn-Edge-SFT
- Dataset mix del Student: https://huggingface.co/datasets/domyn/Domyn-Edge-SFT-Mix
- Colección Domyn Edge: https://huggingface.co/collections/domyn/domyn-edge
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Release de llama.cpp b12568: https://github.com/ggml-org/llama.cpp/releases/tag/b12568
- Release de Ollama 0.40.18: https://github.com/ollama/ollama/releases/tag/v0.40.18
- Changelog de LM-Studio v0.4.29: https://lmstudio.ai/changelog/lmstudio/lmstudio-v0.4.29
