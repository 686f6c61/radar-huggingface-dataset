# chwar102145/Qwen4-35B-A3B-W4A16-G128-AutoRound-FP8PLE

## Resumen

Qwen4-35B-A3B es un modelo multimodal nativo de tipo Mixture-of-Experts desarrollado por Alibaba Qwen, publicado bajo licencia Apache 2.0. Combina un backbone de lenguaje de 35B parámetros totales con unos 3B activos por token, una tabla de embeddings N-gram por capa (PLE) de 20,48B parámetros, una capa MTP (multi-token prediction) y un encoder de visión de 0,45B, sumando 56,82B parámetros lógicos almacenados. Su contexto nativo alcanza 1.048.576 tokens (1M).

La ficha que nos ocupa no es el modelo original, sino una cuantización calibrada INT4 W4A16 (simétrica, grupo 128) del checkpoint base, generada con Intel AutoRound por el usuario chwar102145. Los expertos MoE enrutados se cuantizan a INT4; la tabla PLE se almacena en FP8 E4M3 compacto (19,07 GiB); y MTP, visión, atención, routers y Gated Residual permanecen en BF16 sin cuantizar. El resultado son 23,28 GiB de pesos residentes en GPU, lo que permite servir un modelo de 1M de contexto en una sola GPU de 32 GiB si se descarga la tabla PLE a RAM del host o NVMe.

Su relevancia práctica es doble: por un lado demuestra que es viable ejecutar un MoE multimodal de gran contexto en hardware de consumo o de gama profesional; por otro, documenta una ruta de despliegue verificada en vLLM (≥ 0.35, con PRs específicos para Qwen4) y SGLang, incluyendo soporte para Intel XPU. Es una pieza pensada para evaluación técnica de la familia Qwen4 en entornos con VRAM limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención 3:1 (Gated DeltaNet + Qwen Sparse Attention), 40 capas, Gated Residual de 4 ramas |
| Parámetros totales | 56,82B lógicos (35B backbone + 20,48B PLE + 0,86B MTP + 0,45B visión); safetensors reporta 28.920.654.483 elementos almacenados por el empaquetado int32 |
| Parámetros activos | ~3B por token (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens (1M) nativo |
| Tipos de cuantización | W4A16-G128 INT4 simétrica (AutoRound/GPTQ) en expertos enrutados; PLE en FP8 E4M3; MTP, visión, atención, routers y Gated Residual en BF16 |
| Idiomas soportados | Multilingüe (sin desglose en la información disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado AutoRound/GPTQ int32), compatible con transformers, vLLM y SGLang |

## Arquitectura y entrenamiento

El backbone emplea un stack híbrido de 40 capas con patrón 3:1: tres bloques de Gated DeltaNet (32 cabezas V, 16 QK, head_dim 128) seguidos de un bloque de Qwen Sparse Attention (16 cabezas Q, 2 KV, head_dim 256, indexador MQA por bloques de 512 con presupuesto de 2048 tokens). Gated DeltaNet aporta estado recurrente constante para eficiencia en secuencias largas, mientras que QSA preserva recuperación exacta a larga distancia. La capa MoE tiene 256 expertos enrutados con 8 activos más uno compartido, hidden_size 2048 y moe_intermediate_size 512. El Gated Residual de 4 ramas mezcla flujos residuales con rango de cuello de botella 256.

Sobre el entrenamiento del modelo base no se proporcionan detalles en la información disponible (número de tokens, composición del dataset, uso de RLHF/DPO). La cuantización sí está documentada: AutoRound con `format="auto_round"` y `packing_format="auto_round:auto_gptq"`, calibrada y verificada contra el modelo BF16 sin cuantizar en la misma pila de servicio. El tamaño de grupo 128 divide limpiamente gracias a moe_intermediate_size = 512, lo que permite TP=1/2/4 sin desalineaciones.

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline image-text-to-text).
- Procesamiento de imágenes mediante encoder de visión de 0,45B en BF16.
- Decodificación multi-token (MTP) para acelerar la generación.
- Contexto extremadamente largo (1M tokens) apto para recuperación sobre documentos masivos.
- Soporte multilingüe declarado en la model card.
- Compatibilidad con tool calling y function calling: no confirmado explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente en la información disponible.
- Modo thinking: no confirmado en la información disponible.

## Casos de uso

- Análisis de repositorios completos: con 1M de tokens de contexto, el modelo puede ingerir bases de código enteras y responder preguntas de arquitectura o trazabilidad entre ficheros sin trocear.
- Procesamiento de documentación legal o científica: ingesta de contratos o papers de cientos de páginas para extracción de cláusulas o resumen estructurado, aprovechando la ventana nativa sin RAG.
- Asistentes multimodales sobre capturas y diagramas: el encoder de visión permite interpretar diagramas de arquitectura, gráficos o capturas de pantalla junto con texto de contexto largo.
- Despliegue en estaciones de trabajo con una sola GPU de 32 GiB: el particionado PLE a RAM del host permite servir el modelo completo (con visión y 32K de contexto) en tarjetas como RTX 5090 o Arc Pro B70.
- Servicio de inferencia de alto rendimiento en clúster pequeño: con TP=2 sobre 2× RTX 3090/4090 se obtienen 169,6 tok/s en tareas matemáticas y 270 tok/s con concurrencia 8, adecuado para APIs internas.
- Evaluación comparativa de cuantizaciones: el repo sirve como referencia reproducible frente al hermano BF16-PLE para medir degradación por cuantización en la misma pila de servicio.
- Procesamiento batch de corpus largos en Intel XPU: con las PRs indicadas y `--enforce-eager`, se puede ejecutar en aceleradores Intel para pipelines de extracción masiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos numéricos son de throughput en la pila de servicio:

| Configuración | Métrica | Valor |
|---|---|---|
| TP=2 | Decodificación, tarea matemática | 169,6 tok/s |
| TP=2 | Throughput con concurrencia 8 | 270 tok/s |
| TP=4 | Throughput agregado con concurrencia 8 | 321,6 tok/s |
| TP=4 | Tokens KV BF16 a MEM_FRAC=0.68 | ~900K |

## Requisitos de hardware

- VRAM de pesos residentes: 23,28 GiB con visión y MTP; 22,45 GiB solo texto con MTP; 21,68 GiB sin MTP; 20,85 GiB solo texto sin MTP.
- Tabla PLE: 19,07 GiB en FP8, alojada en RAM del host o mapeada desde NVMe (0 GiB de VRAM con offloading en vLLM/SGLang).
- RAM del host: ≥ 32 GB recomendado para RAM fijada (pinned); 64 GB si se opta por la variante BF16-PLE.
- Disco: 42,35 GiB (45,5 GB) para este repo.
- GPU recomendadas: 1× 32 GiB (RTX 5090, Arc Pro B70) para TP=1; 2× 24–32 GiB (RTX 3090/4090, B70) para TP=2; 4× 24–32 GiB para TP=4. En nodos de 8 GPU, usar EP=8 o DP=2 × TP=4.
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GiB) con offloading de PLE; en 24 GiB solo en modo texto sin MTP.
- Despliegue: vLLM ≥ 0.35 o nightly con PR #71659 (Intel XPU requiere además #61607, #64925/#64926, auto-round-lib ≥ 0.17.0 y `--enforce-eager`); SGLang con PR #55220 y el fix de prefijo VL en `auto_round.py`. Para transformers, usar el repo hermano BF16-PLE.
- Latencia y throughput: ver tabla de benchmarks (169,6–321,6 tok/s según topología y concurrencia).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 56,82B lógicos, ~3B activos | 1M | BF16 | Apache 2.0 | Hugging Face (Qwen) |
| Qwen4-35B-A3B-W4A16-G128-AutoRound (BF16-PLE) | Igual | 1M | INT4 + PLE BF16 | Apache 2.0 | Hugging Face (chwar102145) |
| Este modelo (FP8-PLE) | Igual | 1M | INT4 + PLE FP8 | Apache 2.0 | Hugging Face (chwar102145) |

No se dispone de datos de benchmarks para comparar rendimiento con alternativas de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización INT4 de los expertos puede degradar la calidad frente al BF16 original; la model card afirma verificación contra el base, pero no publica métricas de calidad.
- La tabla PLE en FP8 E4M3 introduce una pérdida adicional respecto a la variante BF16-PLE; el impacto real no está cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no evaluado en la información disponible; aplicable el riesgo habitual de modelos generativos.
- Cobertura idiomática: declarada como multilingüe sin listado ni evaluación por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base enlazada en la model card.
- Requiere versiones concretas de vLLM/SGLang con PRs específicas; fuera de esas pilas el soporte no está garantizado.
- La carga ingenua con transformers y `device_map="cuda:0"` provoca OOM al arrastrar los 42,35 GiB a VRAM; es imprescindible usar motores con offloading de PLE.
- El badge de tamaño de Hugging Face muestra menos elementos de los reales por el empaquetado int32; no debe interpretarse como parámetros efectivos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chwar102145/Qwen4-35B-A3B-W4A16-G128-AutoRound-FP8PLE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante BF16-PLE: https://huggingface.co/chwar102145/Qwen4-35B-A3B-W4A16-G128-AutoRound
- Licencia del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Benchmarks del autor: https://xencorenexus.com/benchmarks
