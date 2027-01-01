# Nanthasit/sakthai-context-1.5b-merged-GGUF

## Resumen

SakThai Context 1.5B merged (GGUF) es la cuantización en formato GGUF del checkpoint `Nanthasit/sakthai-context-1.5b-merged`, un modelo de 1.543.714.304 parámetros derivado de Qwen2.5-1.5B-Instruct y ajustado mediante fine-tuning para tareas de tool calling y flujos agénticos. Lo publica el autor independiente Nanthasit (Nanthasit Burankum) dentro de la colección SakThai Model Family, y el repositorio contiene únicamente los pesos comprimidos, mientras que los pesos completos en safetensors, el tokenizador y los ficheros de evaluación residen en el repositorio principal.

Es relevante ahora, sobre todo, por su estado: la propia model card lo marca como **Deprecated (Do Not Use for Production)**. Según los benchmarks verificados en diciembre de 2026 en BF16, este checkpoint obtuvo un 0.0 % en `sakthai-bench-v2` (modo estricto) y un 0.2 % en BFCL v3 (métrica AST), por lo que se conserva solo para compatibilidad de linaje y archivo. El autor redirige explícitamente a modelos posteriores de la misma familia: SakThai-4B-V9 (91.1 % BFCL v3 AST), sakthai-context-3b-merged-v8.1 (86.5 % BFCL v3 AST), sakthai-context-1.5b-tools-sft-v7 (65.6 % BFCL v3 AST) y sakthai-context-0.5b-merged-v8 (47.6 % BFCL v3 AST).

Por tanto, esta ficha debe leerse como documentación de un artefacto histórico de la familia, útil para estudiar la evolución de las versiones y para reproducir comparativas, no como una opción recomendable para despliegues reales de function calling.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen2.5 (fine-tuning de Qwen2.5-1.5B-Instruct, posteriormente fusionado en pesos completos) |
| Parámetros totales | 1.543.714.304 (aproximadamente 1.5B) |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 4096 tokens en los ejemplos de despliegue documentados (`-c 4096`, `n_ctx=4096`); el máximo nativo no se indica en la información disponible |
| Tipos de cuantización | Q4_K_M como única cuantización publicada en el repositorio (986.048.832 bytes) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, llama-cpp-python); los pesos originales en safetensors están en el repositorio base |

Datos adicionales del repositorio: tamaño total 1.0 GB, 941 descargas, 0 likes, creado el 26 de diciembre de 2026 y actualizado el 1 de enero de 2027. Tags: `gguf`, `llama.cpp`, `ollama`, `qwen2.5`, `sakthai`, `house-of-sak`, `tool-calling`, `function-calling`, `agent`, `merged`, `text-generation`, `conversational`, `endpoints_compatible`. Modelo base: `Nanthasit/sakthai-context-1.5b-merged`. Datasets citados: `Nanthasit/sakthai-combined-v6`, `Nanthasit/sakthai-combined-v7` y `Nanthasit/sakthai-irrelevance-supplement`.

## Arquitectura y entrenamiento

Se trata de un transformer decoder-only de 1.543.714.304 parámetros construido sobre Qwen2.5-1.5B-Instruct. El proceso documentado es un fine-tuning orientado a tool calling y tareas agénticas seguido de una fusión de pesos (de ahí la etiqueta `merged`) que convierte los adaptadores o ramas de entrenamiento en pesos completos. El repositorio base es `Nanthasit/sakthai-context-1.5b-merged`, y esta versión aplica una cuantización posterior a GGUF con el algoritmo Q4_K_M.

Los datos de entrenamiento declarados son tres conjuntos del propio autor: `sakthai-combined-v6`, `sakthai-combined-v7` y `sakthai-irrelevance-supplement`, este último orientado presumiblemente a que el modelo aprenda a rechazar peticiones irrelevantes o fuera de dominio en contextos de invocación de herramientas. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas (decodificación especulativa, atención lineal u otras) más allá de la cuantización Q4_K_M y del soporte de plantillas Jinja para chat (opción `--jinja` en `llama-server`).

Un detalle relevante del linaje: el checkpoint evaluado en BF16 obtuvo puntuaciones prácticamente nulas en las pruebas de function calling, lo que sugiere que el fine-tuning de esta iteración no llegó a consolidar de forma fiable el comportamiento de invocación de herramientas, o que los datos de entrenamiento de esta fase no estaban alineados con los formatos evaluados por BFCL v3 y `sakthai-bench-v2`. Las versiones posteriores de la familia corrigen esa brecha, pasando de 0.2 % a 86.5–91.1 % en BFCL v3 AST.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat compatible con Jinja.
- Tool calling y function calling: es la capacidad objetivo del fine-tuning, pero con rendimiento verificado de 0.2 % en BFCL v3 AST y 0.0 % en `sakthai-bench-v2` estricto en BF16.
- Flujos agénticos y razonamiento multi-paso: etiquetado y entrenado para ello, aunque sin resultados que respalden un uso productivo.
- Tratamiento de peticiones irrelevantes: el corpus `sakthai-irrelevance-supplement` apunta a que el modelo fue entrenado para detectar y descartar solicitudes fuera del dominio de herramientas.
- Capacidad multilingüe: limitada al inglés según los metadatos del repositorio, pese a que Qwen2.5-1.5B-Instruct base cubre más idiomas.
- Modo de razonamiento extenso (*thinking*): no disponible.
- Visión, audio o modalidades adicionales: no disponibles.

## Casos de uso

- **Arqueología de modelos y trazabilidad de linaje**: el caso de uso real es documentar cómo evolucionó la familia SakThai entre versiones, comparando las puntuaciones de esta iteración (0.0 % / 0.2 %) con v7, v8.1 y V9. Adecuado porque la model card conserva las métricas verificadas de cada versión.
- **Reproducción de benchmarks de function calling**: el repositorio principal contiene ficheros de evaluación, por lo que puede servir para reproducir el protocolo de medición de BFCL v3 AST y `sakthai-bench-v2` sobre un modelo de 1.5B cuantizado en Q4_K_M.
- **Pruebas de infraestructura de despliegue en GGUF**: con 0.99 GB y una única cuantización Q4_K_M, es un artefacto ligero para validar pipelines de `llama.cpp`, Ollama o `llama-cpp-python` en entornos con recursos muy limitados, antes de sustituir el fichero por un modelo válido.
- **Evaluación de cuantización Q4_K_M en modelos pequeños**: permite medir la degradación introducida por Q4_K_M frente al BF16 del repositorio base en un modelo de 1.5B, comparando ambas ejecuciones sobre las mismas entradas.
- **Laboratorio docente sobre fallos de fine-tuning para tool calling**: presenta un caso real y documentado de un ajuste que no logra la tarea objetivo, útil para estudiar cómo se diagnostica un colapso de rendimiento en formatos estructurados.
- **Uso en entornos sin GPU para pruebas de formato de chat**: la opción `--jinja` y el soporte de `create_chat_completion` permiten verificar el formato de mensajes de un servidor compatible con OpenAI, aunque las respuestas resultantes no sean fiables en producción.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los que figuran en el aviso de deprecación de la model card, medidos en BF16 sobre el checkpoint del repositorio base y verificados en diciembre de 2026:

| Benchmark | Resultado de este checkpoint (BF16) | Mejor versión de la familia | Nota |
|---|---|---|---|
| `sakthai-bench-v2` (estricto) | 0.0 % | 90.6 % (sakthai-context-1.5b-tools-sft-v7) | Métrica de selección por familia |
| BFCL v3 (AST) | 0.2 % | 91.1 % (SakThai-4B-V9) | Métrica de function calling |

Comparativa de referencia entre versiones de la familia, según los datos de la model card:

| Modelo | `sakthai-bench-v2` (sel.) | BFCL v3 AST | Licencia |
|---|---|---|---|
| sakthai-context-1.5b-merged (este, BF16) | 0.0 % | 0.2 % | Apache 2.0 |
| sakthai-context-1.5b-tools-sft-v7 | 90.6 % | 65.6 % | no disponible en la información proporcionada |
| sakthai-context-0.5b-merged-v8 | 84.4 % | 47.6 % | no disponible en la información proporcionada |
| sakthai-context-3b-merged-v8.1 | 86.0 % | 86.5 % | no comercial (GGUF) |
| SakThai-4B-V9 | no disponible | 91.1 % | Apache 2.0 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el fichero Q4_K_M ocupa 986.048.832 bytes (aproximadamente 0.99 GB), por lo que el modelo ocupa 1 GB en disco y del orden de 1.0–1.5 GB de VRAM en inferencia con ventana de 4096 tokens y caché KV en float16. Con cuantización de caché KV o ventanas más pequeñas, el consumo puede situarse por debajo de 1.5 GB.
- **GPU recomendadas**: no requieren hardware de datacenter. Al ser 1.5B en Q4_K_M, funciona en GPU de consumo con 4 GB o más de VRAM (RTX 3050, GTX 1660, RTX 2060, RTX 3060, RTX 4060 y superiores). En GPU de mayor capacidad (RTX 4090, A100, H100) la carga no compensa, aunque puede usarse para pruebas de throughput.
- **Cabe en GPU de consumo**: sí, en cualquier GPU con 4 GB o más, y también en CPU con 2 GB o más de RAM libre mediante `llama.cpp`.
- **Opciones de despliegue**: `llama.cpp` (`llama serve -hf Nanthasit/sakthai-context-1.5b-merged-GGUF:Q4_K_M -c 4096`, o `llama-server -m sakthai-1.5b-Q4_K_M.gguf -c 4096 --jinja` en builds antiguas), Ollama (`ollama run hf.co/Nanthasit/sakthai-context-1.5b-merged-GGUF:Q4_K_M`) y `llama-cpp-python` (`Llama.from_pretrained` con `n_ctx=4096`, `n_gpu_layers=-1`). El tag `endpoints_compatible` indica compatibilidad con la API de mensajes estilo OpenAI.
- **Latencia y throughput estimados**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sakthai-context-1.5b-merged-GGUF (este) | 1.543.714.304 | 4096 en los ejemplos de despliegue | 0.0 % bench-v2 / 0.2 % BFCL v3 AST (BF16) | Apache 2.0 | GGUF Q4_K_M en HF |
| Nanthasit/sakthai-context-1.5b-tools-sft-v7 | 1.5B (LoRA) | no disponible | 90.6 % bench-v2 sel. / 65.6 % BFCL v3 AST | no disponible | HF |
| Nanthasit/sakthai-context-3b-merged-v8.1-GGUF | 3B | no disponible | 86.0 % bench-v2 sel. / 86.5 % BFCL v3 AST | no comercial | GGUF en HF |
| SakThai-4B-V9-GGUF | 4B | no disponible | 91.1 % BFCL v3 AST | Apache 2.0 | GGUF en HF |
| Nanthasit/sakthai-context-0.5b-merged-v8 | 0.5B | no disponible | 84.4 % bench-v2 sel. / 47.6 % BFCL v3 AST | no disponible | HF |

La comparativa relevante es interna a la familia SakThai: un modelo de la misma talla (1.5B, versión v7) obtiene 90.6 % en selección de `sakthai-bench-v2` frente al 0.0 % de esta iteración, sin coste adicional de parámetros. El modelo base, Qwen2.5-1.5B-Instruct, no aparece con métricas en la información proporcionada, por lo que no se incluye en la tabla.

## Limitaciones y advertencias

- **Estado deprecado**: la model card indica explícitamente «Do Not Use for Production» y recomienda modelos posteriores de la familia para cualquier uso de tool calling.
- **Colapso del rendimiento en function calling**: 0.0 % en `sakthai-bench-v2` estricto y 0.2 % en BFCL v3 AST en BF16. No hay garantía de que la cuantización Q4_K_M mejore estas cifras; en general, la cuantización tiende a degradar, no a mejorar.
- **Riesgo de alucinación en llamadas a herramientas**: con métricas próximas a cero en evaluación estructurada, cabe esperar invocaciones mal formadas, parámetros inventados o herramientas inexistentes.
- **Cobertura de idiomas**: solo inglés declarado; no se garantiza un rendimiento correcto en castellano ni en otros idiomas pese a la base Qwen2.5.
- **Ventana de contexto**: los ejemplos de despliegue fijan 4096 tokens; conviene no asumir ventanas mayores sin verificación, y en caso de usarse, monitorizar la calidad.
- **Licencia**: Apache 2.0 permite uso comercial, pero al tratarse de un artefacto deprecado con rendimiento nulo en su tarea objetivo, la restricción práctica es técnica, no legal. El modelo base Qwen2.5-1.5B-Instruct tiene su propia licencia, que conviene revisar antes de redistribuir.
- **Documentación incompleta**: no se detallan tokens de entrenamiento, composición del dataset, técnicas de alineación ni detalles de la fusión de pesos; los datos de hardware y latencia no están publicados.
- **Advertencia sobre los enlaces de la model card**: la tarjeta incluye texto narrativo personal del autor y enlaces a versiones alternativas; conviene verificar cada destino antes de usarlo en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Nanthasit/sakthai-context-1.5b-merged-GGUF
- Fichero de cuantización: https://huggingface.co/Nanthasit/sakthai-context-1.5b-merged-GGUF/resolve/main/sakthai-1.5b-Q4_K_M.gguf
- Modelo base (pesos completos y evaluación): https://huggingface.co/Nanthasit/sakthai-context-1.5b-merged
- SakThai-4B-V9: https://huggingface.co/Nanthasit/sakthai-context-4b-tools-sft-v9
- SakThai-4B-V9 GGUF: https://huggingface.co/Nanthasit/SakThai-4B-V9-GGUF
- sakthai-context-3b-merged-v8.1 GGUF: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1-GGUF
- sakthai-context-3b-merged-v8.1: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- sakthai-context-1.5b-tools-sft-v7: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- sakthai-context-0.5b-merged-v8: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Colección SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- llama.cpp: https://github.com/ggml-org/llama.cpp
