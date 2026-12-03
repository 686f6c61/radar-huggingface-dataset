# Honkware/Qwen3.8-27B-MATE-2b

## Resumen

Qwen3.8-27B-MATE-2b es una cuantización de 2 bits del modelo Qwen/Qwen3.8-27B, publicada por Honkware bajo licencia Apache 2.0. El modelo base es un transformer híbrido de 26,9 mil millones de parámetros que combina 48 capas de Gated DeltaNet (GDN, atención recurrente de estado constante) con 16 capas de atención completa. La cuantización emplea el método propietario MATE (mate-cptc-tqir), basado en trellis de 2 bits con profundidad 10, que reduce el peso de los pesos a 10,84 GB con un coste medio de 2,00 bits por peso.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 27B en GPUs de consumo con 12-16 GB de VRAM a 32K de contexto, algo imposible con el modelo en BF16. El truco no es solo la cuantización de pesos: las 48 capas GDN mantienen un estado recurrente de tamaño fijo (no crece con el contexto) y las 16 capas de atención usan una caché KV rotada de 4 bits (R4KV), lo que reduce el KV de 32K de 2,00 GB a 0,56 GB. El resultado es un total de 11,44 GB para pesos más KV a 32K.

El modelo está pensado para inferencia local y despliegue en entornos con recursos limitados, con soporte nativo para modo thinking (etiquetas think), tool calling y plantilla de chat de Qwen. Solo soporta inglés y chino según la model card. La calidad medida en wikitext-2 muestra una perplejidad de 7,923 frente a 6,763 del BF16 de referencia, con un KLD de 0,2392 y un top-1 de 81,29%, lo que indica una degradación notable pero controlada para 2 bits.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 48 capas Gated DeltaNet (GDN) + 16 capas de atención completa |
| Parámetros totales | 26,9B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K recomendado en la variante 2b; el modelo base soporta más, pero la model card dimensiona a 32K |
| Tipos de cuantización | MATE CPTC-TQIR trellis de 2 bits (2,00 bpw); variantes 3b (3,00 bpw) y 4b (4,00 bpw) del mismo autor |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | MATE (formato propietario de la librería `mate-llm`); no es safetensors ni GGUF |
| Tamaño del repo | 22,2 GB |
| Tamaño de pesos cuantizados | 10,84 GB |
| VRAM mínima (32K contexto) | 12-16 GB |
| Caché KV | R4KV de 4 bits en las 16 capas de atención; estado recurrente de tamaño fijo en las 48 capas GDN |
| Precisión selectiva | lm_head, embeddings y norms en BF16/FP16; proyecciones lineales en 2 bits |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer híbrido que intercala 48 capas de Gated DeltaNet con 16 capas de atención completa. Las capas GDN son un mecanismo de atención lineal recurrente con estado de tamaño constante, lo que evita que el coste de memoria crezca con la longitud del contexto. Las 16 capas de atención completa aportan capacidad de recuperación exacta sobre el contexto. Esta combinación es la que permite que la variante 2b mantenga 32K de contexto en 12-16 GB de VRAM.

La cuantización MATE aplica varias técnicas combinadas: transformada FWHT 2D con bloque B=64, trellis CPTC-TQIR con profundidad 10, GPTAQ asimétrico secuencial con LDLQ, refinamiento JARQ, plegado Hadamard V-O por cabeza (R2), suavizado AWQ en las MLP y destilación de escala puramente KL. Además, la ejecución híbrida fusiona conv1d+GDN con persistencia de estado L2, corrección corrx0, estado H2-FP8 de tamaño constante y rollback especulativo O(1) mediante ReplaySSM. La decodificación usa `trellis_gemv_v3` con CUDA Graphs y decodificación especulativa configurada automáticamente por `mate run`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base pasó por RLHF o DPO. La model card no detalla el proceso de entrenamiento del modelo base, solo el de cuantización.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Modo thinking: el modelo soporta etiquetas think para razonamiento explícito, con parámetros de muestreo recomendados distintos (temperatura 0,6, top-p 0,95, top-k 20).
- Modo no-thinking: mediante el token `/no_think`, orientado a chat general, código y tool calls (temperatura 0,7, top-p 0,80, top-k 20).
- Tool calling / function calling: el servidor `mate serve` parsea etiquetas tool_call de forma nativa.
- Razonamiento multi-paso y uso como agente: el soporte de tool calling y el modo thinking permiten flujos de agente, aunque la model card no detalla benchmarks específicos de agentes.
- Generación de código: la model card incluye ejemplos de generación de código C++20 y el modelo base Qwen3.8 está orientado a tareas de código.
- Contexto largo: 32K tokens con caché KV comprimida, adecuado para documentos y conversaciones multi-turno extensas.
- Inferencia con decodificación especulativa y rollback O(1) en las capas GDN, lo que acelera la decodificación en modo agente.

## Casos de uso

- Asistente de código en local: el modelo puede generar y revisar código en inglés y chino con 32K de contexto, ejecutándose en una RTX 4090 o L4 de 24 GB con la variante 3b, o en GPUs de 12-16 GB con la 2b. Es adecuado para entornos sin acceso a API en la nube.
- Chat multi-turno con documentos largos: gracias a los 32K de contexto y al estado recurrente de tamaño fijo de las capas GDN, se puede mantener una conversación sobre un documento extenso sin que el KV crezca de forma lineal.
- Agente con tool calling: el servidor `mate serve` parsea tool_call de forma nativa y expone endpoints compatibles con OpenAI y Anthropic, lo que permite integrarlo en frameworks de agentes existentes sin adaptadores.
- Despliegue en estaciones de trabajo con GPU de consumo: con 11,44 GB de pesos más KV a 32K, cabe en GPUs de 12-16 GB, lo que habilita inferencia de un modelo de 27B en hardware no dedicado.
- Generación de texto en chino e inglés: el modelo está entrenado para ambos idiomas, útil para equipos bilingües o para procesamiento de documentación en chino.
- Prototipado rápido con razonamiento explícito: el modo thinking permite obtener cadenas de razonamiento para tareas de análisis, aunque con la advertencia de no usar temperatura 0,0 para evitar bucles de repetición.
- Servicio de inferencia por lotes en CPU o GPU: el runtime `mate-serve` en C++20 permite compilar y desplegar con control de batch y páginas KV, útil para entornos con requisitos de latencia predecibles.

## Benchmarks y rendimiento

La model card solo publica métricas de calidad de cuantización sobre wikitext-2-raw-v1:test (seq_len=2048, referencia BF16 con PPL 6,763). No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de capacidad en la información disponible.

| Variante | bpw | Tamaño | WT-2 PPL | KLD | Top-1 |
|---|---|---|---|---|---|
| 4b | 4,00 | 16,50 GB | 6,714 (-0,049) | 0,0245 | 94,25% |
| 3b | 3,00 | 13,67 GB | 6,922 (+0,160) | 0,0662 | 90,03% |
| 2b (esta) | 2,00 | 10,84 GB | 7,923 (+1,161) | 0,2392 | 81,29% |

La variante 2b pierde 1,161 puntos de perplejidad frente al BF16 y retiene un 81,29% de top-1, una degradación considerable pero coherente con 2 bits por peso. No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 12-16 GB para 32K de contexto con la variante 2b (11,44 GB de pesos más KV R4KV). Sin compresión KV, serían 12,88 GB.
- GPUs recomendadas: NVIDIA Blackwell (sm_120a), Ada/Hopper (sm_89/sm_90) y Ampere (sm_80/sm_86) con soporte CUDA nativo para `trellis_gemv_v3`, `r4kv` y `gdn`.
- Cabe en GPU de consumo: sí, en GPUs de 12-16 GB como la RTX 4090 (24 GB, con margen para la variante 3b) y en GPUs de 12 GB con la variante 2b. La model card menciona L4 de 24 GB para la variante 3b y RTX 5090 / PRO 6000 para la 4b.
- Opciones de despliegue: `mate run` (CLI con autoconfiguración de KV, offload y decodificación especulativa), servidor `mate serve` en C++20 con endpoints OpenAI y Anthropic, y API Python `HybridFastDecodeRunner` con `kv_mode="r4kv"`. No hay soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible, ya que el formato MATE es propietario.
- Latencia y throughput: no disponibles. La model card menciona "fastest 27B decode" para la variante 2b, pero sin cifras concretas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la misma categoría (cuantizaciones de 2 bits de modelos de 27B con arquitectura híbrida) en la documentación proporcionada. La comparación más directa es con las otras variantes del mismo autor:

| Modelo | Parámetros | Contexto | bpw | Tamaño | VRAM mínima | Licencia |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-MATE-2b | 26,9B | 32K | 2,00 | 10,84 GB | 12-16 GB | Apache 2.0 |
| Qwen3.8-27B-MATE-3b | 26,9B | 32K+ | 3,00 | 13,67 GB | 16-24 GB | Apache 2.0 |
| Qwen3.8-27B-MATE-4b | 26,9B | 32K+ | 4,00 | 16,50 GB | 24-32 GB | Apache 2.0 |
| Qwen3.8-27B (BF16) | 26,9B | No disponible | 16,00 | ~54 GB | No disponible | Apache 2.0 |

No se conocen alternativas de otros autores con formato MATE ni cuantizaciones de 2 bits comparables en la información disponible.

## Limitaciones y advertencias

- Degradación de calidad medible: la perplejidad sube de 6,763 a 7,923 y el top-1 cae al 81,29%, lo que puede afectar a tareas sensibles a la precisión como matemáticas o código complejo.
- Sesgos conocidos: no se documentan en la model card; al heredar del modelo base Qwen3.8-27B, es probable que arrastre sesgos de sus datos de entrenamiento, pero no hay información específica.
- Riesgo de alucinación: no cuantificado en la información disponible; la cuantización agresiva a 2 bits puede incrementar la generación de tokens de cola incorrectos, de ahí la recomendación de mantener temperatura ≤ 0,6 o añadir un filtro min_p.
- Limitaciones de idioma: solo inglés y chino; no hay soporte declarado de castellano ni de otros idiomas.
- Limitaciones de contexto: la variante 2b está dimensionada para 32K; no se especifica si soporta contextos mayores con la misma VRAM.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el formato MATE y el runtime `mate-llm` son propietarios de Honkware; la licencia del runtime no se detalla en la información disponible.
- Dependencia de la librería `mate-llm`: no se puede cargar con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y la integración con pipelines existentes.
- En modo thinking, no usar temperatura 0,0 (greedy) para evitar bucles de repetición, según la model card.
- El modelo base Qwen3.8-27B tiene fecha de creación de la ficha en 2026, lo que sitúa el modelo en un contexto temporal que conviene verificar antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Honkware/Qwen3.8-27B-MATE-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio del runtime MATE: https://github.com/Honkware/mate-llm
- Colección de cuantizaciones MATE: https://huggingface.co/collections/Honkware/mate-6b0e3271d4aca4338ff84c57
- Variante 3b: https://huggingface.co/Honkware/Qwen3.8-27B-MATE-3b
- Variante 4b: https://huggingface.co/Honkware/Qwen3.8-27B-MATE-4b
