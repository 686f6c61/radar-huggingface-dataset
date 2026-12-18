# alpharomercoma/LFM2.5-1.2B-Instruct-q8kv-ExecuTorch

## Resumen

LFM2.5-1.2B-Instruct-q8kv-ExecuTorch es una exportación experimental del modelo LiquidAI/LFM2.5-1.2B-Instruct al formato `.pte` de ExecuTorch, preparada por el usuario alpharomercoma para ejecución en CPU mediante el backend XNNPACK. Su rasgo diferencial es que la caché KV se almacena en int8 (mediante `quantize_kv_cache` de ExecuTorch) en lugar de fp32, lo que reduce la memoria residente y acelera ligeramente la decodificación en profundidades de contexto altas.

Los pesos están cuantizados a 4 bits con GPTQ (grupo 32), las activaciones a int8 dinámico y los embeddings a int8, siguiendo el esquema de otras exportaciones ExecuPack. El modelo está construido exclusivamente para una ventana de 2.048 tokens, y el ancho de la caché forma parte del propio fichero, por lo que no existe conmutador en tiempo de ejecución.

Se trata de un artefacto de investigación, no de un modelo publicado oficialmente: el autor lo etiqueta explícitamente como experimento y no se ha ejecutado todavía en dispositivo. Su interés radica en validar la viabilidad de cachés KV cuantizadas en int8 sobre hardware móvil Android con un modelo de 1.200 millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LiquidAI/LFM2.5-1.2B-Instruct, detalles no disponibles en la model card) |
| Parametros totales | 1,2 mil millones (según el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 2.048 tokens (ventana fija del fichero `.pte`) |
| Tipos de cuantizacion | Pesos 4-bit GPTQ (grupo 32), activaciones int8 dinámico, embeddings int8, caché KV int8 |
| Idiomas soportados | no disponible |
| Licencia | other (LFM Open License, heredada de LiquidAI/LFM2.5-1.2B-Instruct, revisión 0f604ada3f766f9f257460c4c9f0b5d6f69d431b) |
| Formato de pesos | `.pte` (ExecuTorch), fichero `LFM2.5-1.2B-Instruct-q8kv-8da4w-gptq-2k.pte` |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base LFM2.5-1.2B-Instruct ni su proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí se detalla es el pipeline de exportación y cuantización aplicado: el modelo original se convierte a ExecuTorch 1.5.1 con pesos 4-bit GPTQ en grupos de 32, activaciones int8 dinámicas, embeddings int8 y, como innovación principal de esta variante, caché KV cuantizada a int8 mediante la utilidad `quantize_kv_cache` de ExecuTorch.

El objetivo técnico es doble: reducir la huella de memoria de la caché KV (que en modelos de contexto largo suele dominar el consumo) y mejorar el rendimiento de decodificación en contextos profundos. Según el estudio de referencia citado por el autor, con una profundidad de 1.900 tokens la decodificación pasa de 65,8 a 71,1 tok/s (factor 1,08×) y el prefill sobre los primeros 2.000 tokens de 462 a 491 tok/s (factor 1,06×), mientras la memoria residente tras la carga baja de 1.053 a 1.016 MB. La calidad medida a 1.900 tokens de profundidad no muestra diferencias significativas (KL Δ +0,003, IC 95 % de −0,009 a +0,014).

## Capacidades

- Generación de texto autoregresiva en CPU mediante el runner C++ `TextLLMRunner` de ExecuTorch (la prueba de humo con generación greedy se superó en host).
- Ejecución con backend XNNPACK, orientada a dispositivos Android y entornos sin GPU.
- Caché KV en int8 con ventana fija de 2.048 tokens, pensada para contextos de profundidad media-alta en móvil.
- Carga mediante `LlmModule` de ExecuTorch o mediante ExecuServe (`execuserve --model <folder>`), colocando `tokenizer.json` junto al `.pte`.
- Capacidades específicas del modelo base (razonamiento, código, matemáticas, tool calling, agentes, multilingüismo) no están documentadas en esta model card; deben consultarse en la ficha de LiquidAI/LFM2.5-1.2B-Instruct.

## Casos de uso

- Inferencia en móvil Android sin GPU: el `.pte` se carga con ExecuTorch y XNNPACK para ejecutar generación de texto en CPU, aprovechando la reducción de memoria de la caché KV int8 en dispositivos con RAM limitada.
- Asistentes embebidos con contexto de hasta 2.048 tokens: conversaciones multi-turno o resúmenes de documentos cortos que caben en la ventana fija del fichero, con un consumo residente de aproximadamente 1 GB tras la carga.
- Evaluación de cuantización de caché KV: el artefacto sirve como banco de pruebas para medir el impacto de la caché int8 frente a fp32 en latencia, memoria y calidad (KL) antes de adoptar la técnica en producción.
- Prototipado de pipelines ExecuServe: integración del `.pte` en un servidor local de inferencia mediante `execuserve --model <folder>` para pruebas de extremo a extremo con el tokenizador adjunto.
- Investigación sobre despliegue en el borde: comparación de exportaciones ExecuPack (4-bit GPTQ, activaciones int8) en hardware móvil para decidir configuraciones de cuantización.
- Integración en aplicaciones de escritorio o embebidas con CPU x86/ARM: al no requerir GPU, el modelo puede incrustarse en clientes ligeros con ventanas de contexto acotadas a 2.048 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento proceden del estudio de referencia sobre caché KV en CPU (tres teléfonos Android, tres libros, profundidad de 1,9k tokens), que el autor advierte que no constituyen una prueba de este fichero en dispositivo:

| Metrica | Cache KV fp32 | Cache KV int8 | Mejora |
|---|---|---|---|
| Decodificacion a 1,9k tokens (tok/s) | 65,8 | 71,1 | 1,08x |
| Prefill primeros 2k tokens (tok/s) | 462 | 491 | 1,06x |
| Memoria residente tras carga (MB) | 1.053 | 1.016 | -37 MB |
| Calidad a 1,9k tokens (KL Δ) | referencia | +0,003 (IC 95 % -0,009 a +0,014) | sin diferencia significativa |

## Requisitos de hardware

- VRAM/GPU: no aplica; la exportación es para CPU con XNNPACK. No se requiere GPU.
- Memoria residente estimada: aproximadamente 1.016 MB tras la carga según el estudio de referencia (con caché KV int8).
- Tamaño del repositorio: 0,8 GB.
- Hardware objetivo: teléfonos Android y CPUs con soporte XNNPACK; no se han publicado pruebas en dispositivo para este fichero concreto.
- Despliegue: ExecuTorch 1.5.1 (`LlmModule` o `execuserve --model <folder>`), con `tokenizer.json` junto al `.pte`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que esperan otros formatos de pesos.
- Latencia y throughput: los valores del estudio (71,1 tok/s en decodificación a 1,9k tokens y 491 tok/s en prefill) son orientativos y provisionales; no hay mediciones del fichero en dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct-q8kv-ExecuTorch (este) | 1,2B | 2.048 tokens | `.pte` ExecuTorch, 4-bit GPTQ + KV int8 | LFM Open License | Hugging Face, experimental |
| LiquidAI/LFM2.5-1.2B-Instruct | 1,2B | no disponible en esta ficha | safetensors (modelo base) | LFM Open License | Hugging Face, oficial |
| Otras exportaciones ExecuPack de LFM2.5-1.2B-Instruct | 1,2B | no disponible | `.pte` ExecuTorch, 4-bit GPTQ, KV fp32 | LFM Open License | Hugging Face |

La diferencia frente al modelo base y frente a otras exportaciones ExecuPack es la caché KV en int8 y la ventana fija de 2.048 tokens; el resto de la cuantización (4-bit GPTQ grupo 32, activaciones int8, embeddings int8) es común.

## Limitaciones y advertencias

- Estado experimental: el autor lo declara explícitamente como experimento y no como modelo ExecuPack publicado; no debe tratarse como artefacto estable de producción.
- Ventana fija de 2.048 tokens: el ancho de la caché está grabado en el fichero y no hay conmutador en tiempo de ejecución; no es posible ampliar el contexto sin reexportar.
- Sin pruebas en dispositivo: las mediciones proceden de un estudio externo con una muestra pequeña y tres teléfonos Android; el fichero concreto no se ha ejecutado en hardware real.
- Datos de calidad provisionales: la equivalencia con la caché fp32 se basa en un KL Δ de +0,003 con intervalo de confianza que cruza cero en una única medición; no hay evaluación exhaustiva en tareas downstream.
- Idiomas y capacidades del modelo base no documentados en esta ficha; deben verificarse en la model card de LiquidAI/LFM2.5-1.2B-Instruct antes de asumir cobertura multilingüe o tool calling.
- Licencia "other" (LFM Open License): es necesario revisar los términos del enlace de licencia para uso comercial y atribución; no es una licencia estándar permisiva.
- Riesgo de alucinación y sesgos del modelo base no evaluados en esta exportación; la cuantización a 4 bits y la caché int8 pueden introducir degradaciones adicionales no medidas.
- Dependencia de versión: la exportación se realizó con ExecuTorch 1.5.1; versiones distintas del runtime pueden no cargar el `.pte`.

## Enlaces

- Hugging Face: https://huggingface.co/alpharomercoma/LFM2.5-1.2B-Instruct-q8kv-ExecuTorch
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Licencia (LFM Open License): https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct/blob/0f604ada3f766f9f257460c4c9f0b5d6f69d431b/LICENSE
- Estudio de caché KV citado por el autor: https://experimentalmachines.org/research/kv-cache/
