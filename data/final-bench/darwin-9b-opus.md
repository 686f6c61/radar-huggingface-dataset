# FINAL-Bench/Darwin-9B-Opus

## Resumen

Darwin-9B-Opus es un modelo de lenguaje denso de 9B parámetros publicado por FINAL-Bench, construido sobre la arquitectura Qwen3.5 y distribuido bajo licencia Apache 2.0. No se trata de un modelo entrenado desde cero, sino del resultado de un proceso de fusión evolutiva de pesos (evolutionary merge) en el que se combinan tensores de modelos padres mediante un algoritmo propietario denominado Darwin v5, guiado por un análisis por capas denominado Model MRI. El objetivo declarado es destilar capacidades de razonamiento avanzado y estilo de respuesta tipo Claude Opus en un modelo denso de tamaño contenido.

El modelo se presenta con una ventana de contexto de 131K tokens, soporte declarado para 201 idiomas, modo de razonamiento con cadena de pensamiento (etiquetas think), capacidades de tool calling y orientación a tareas de agente de código. Su relevancia actual radica en que ofrece un perfil de razonamiento fuerte en un tamaño que puede desplegarse en una sola GPU de gama alta o en configuraciones cuantizadas sobre hardware de consumo, algo poco habitual en modelos con resultados declarados de 82,5 en GPQA Diamond.

La información pública disponible es limitada: la model card está truncada y no detalla la composición del dataset de entrenamiento ni los modelos padres exactos empleados en la fusión. Los datos de benchmarks proceden exclusivamente del model-index declarado por el autor y no están verificados de forma independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3.5 (qwen3_5) |
| Parámetros totales | 9.653.104.368 (aproximadamente 9,65B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131K tokens (declarado en la model card) |
| Tipos de cuantización | No disponible (el repo solo contiene safetensors en BF16; no se listan GGUF oficiales para este modelo) |
| Idiomas soportados | 201 idiomas declarados; language tags: en, zh, ko, ja, de, fr, es, ru, ar, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |
| Tamaño del repo | 19,3 GB |
| Pipeline | text-generation (con tags image-text-to-text) |
| Librería | transformers |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso derivado de Qwen3.5, con aproximadamente 9,65B de parámetros en BF16. El modelo no se ha entrenado de forma convencional: es el producto de una fusión evolutiva de pesos entre modelos padres. El pipeline Darwin v5 combina dos señales para decidir las proporciones de mezcla por tensor: un diagnóstico Model MRI (que mide norma L2, entropía de Shannon y desviación típica de cada tensor en todas las capas) y una búsqueda evolutiva tipo CMA-ES sobre un espacio de genomas que incluye ratios de mezcla, atención, FFN, embeddings y densidades de máscara. La proporción final se calcula como 70% MRI y 30% genoma.

El algoritmo de fusión es DARE-TIES, que aplica una máscara binaria aleatoria sobre el delta de pesos y una suma ponderada. Cuando el ratio MRI cae por debajo de 0,05 o supera 0,95, se realiza un transplante directo de tensor desde uno de los padres sin interpolación. La búsqueda evolutiva se ejecuta en dos fases: 200 pasos con un proxy heurístico y 10 pasos con benchmark real. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que la model card está truncada en ese punto.

## Capacidades

- Generación de texto conversacional y de formato largo con ventana de 131K tokens.
- Razonamiento avanzado con cadena de pensamiento explícita (etiquetas think) y modo de razonamiento declarado.
- Razonamiento científico y de nivel posgrado, con resultados declarados en GPQA Diamond.
- Tool calling y function calling, orientado a flujos de agente.
- Capacidades de agente de código (coding-agent) y razonamiento multi-paso.
- Soporte multilingüe amplio: 201 idiomas declarados, con cobertura explícita de en, zh, ko, ja, de, fr, es, ru y ar.
- Capacidad image-text-to-text según los tags del repo, aunque la model card no detalla el módulo de visión.
- Compatibilidad con endpoints y despliegue en Azure (tags deploy:azure, endpoints_compatible).

## Casos de uso

- Razonamiento científico y técnico asistido: el modelo puede resolver preguntas de nivel posgrado en física, química y biología, adecuado para herramientas de apoyo a investigadores que necesitan explicaciones razonadas con trazas de pensamiento.
- Agente de código en pipelines de CI/CD: gracias al soporte de tool calling y al perfil coding-agent, puede integrarse como paso de revisión o generación de parches en flujos automatizados.
- Atención al cliente multilingüe: con 131K tokens de contexto y cobertura de 201 idiomas, puede mantener conversaciones multi-turno largas con historial extenso sin truncar.
- Análisis de documentación técnica extensa: la ventana de contexto permite procesar manuales, contratos o bases de código completas en una sola pasada para extracción y resumen.
- Asistente de razonamiento con trazas auditables: el modo think permite registrar la cadena de razonamiento para revisión humana en dominios regulados.
- Despliegue en infraestructura propia o cloud con requisitos de licencia permisiva: al ser Apache 2.0, puede integrarse en productos comerciales sin restricciones de copyleft.
- Prototipado rápido en una sola GPU: el tamaño de 9,65B en BF16 permite iterar en una GPU de 24-48 GB sin necesidad de sharding.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Benchmark | Métrica | Valor |
|---|---|---|
| GPQA Diamond | Accuracy | 82,5 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar para este modelo.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 19,3 GB de pesos, más overhead de activaciones y KV cache; se recomienda un mínimo de 24 GB para contexto corto y 40-48 GB para contexto largo.
- VRAM estimada en cuantización de 8 bits: en torno a 10-11 GB de pesos; en 4 bits, alrededor de 5-6 GB (no se listan GGUF oficiales para este modelo, por lo que habría que generarlos).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para BF16 con contexto largo; RTX 4090 (24 GB) para BF16 con contexto moderado o cuantización 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) con BF16 y contexto limitado, o en GPUs de 12-16 GB si se cuantiza.
- Opciones de despliegue: transformers, vLLM, TGI, llama.cpp u Ollama (requiere conversión a GGUF, no incluida en el repo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Darwin-9B-Opus | 9,65B denso | 131K | Apache 2.0 | GPQA Diamond 82,5 (declarado, no verificado) |
| Qwen3.5 Dense 9B | ~9B denso | no disponible | Apache 2.0 | Modelo base de la familia; sin datos de benchmark en esta ficha |
| Darwin-31B-Opus | ~31B | no disponible | Apache 2.0 | Variante mayor de la misma familia Darwin |
| Darwin-35B-A3B-Opus | 35B (MoE, 3B activos) | no disponible | Apache 2.0 | Variante MoE de la familia, con GGUF oficial y de terceros |

La comparación con modelos externos a la familia Darwin no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El resultado de GPQA Diamond (82,5) está declarado por el autor y marcado como no verificado; debe tratarse con cautela hasta que exista replicación independiente.
- Al ser un modelo de fusión de pesos y no de entrenamiento desde cero, puede heredar sesgos y comportamientos de los modelos padres, que no se detallan en la información disponible.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en el modo de razonamiento con cadenas de pensamiento largas.
- La model card está truncada: no se documentan la composición del dataset, los modelos padres exactos ni los detalles del módulo de visión.
- Aunque se declaran 201 idiomas, no hay evaluación publicada por idioma; el rendimiento real en lenguas distintas de en y zh es desconocido.
- No se ofrecen pesos GGUF oficiales para este modelo concreto, lo que añade fricción al despliegue en hardware de consumo.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero conviene revisar las obligaciones de atribución de los modelos padres si se redistribuye.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/Darwin-9B-Opus
- Demo (Space): https://huggingface.co/spaces/FINAL-Bench/Darwin-9B-Opus
- Variante Darwin-4B-Opus: https://huggingface.co/FINAL-Bench/Darwin-4B-Opus
- Variante Darwin-4B-David: https://huggingface.co/FINAL-Bench/Darwin-4B-David
- Variante Darwin-4B-Genesis: https://huggingface.co/FINAL-Bench/Darwin-4B-Genesis
- Variante Darwin-31B-Opus: https://huggingface.co/FINAL-Bench/Darwin-31B-Opus
- Variante Darwin-35B-A3B-Opus: https://huggingface.co/FINAL-Bench/Darwin-35B-A3B-Opus
- GGUF oficial Q8 de Darwin-35B-A3B-Opus: https://huggingface.co/FINAL-Bench/Darwin-35B-A3B-Opus-Q8-GGUF
- GGUF de terceros (bartowski): https://huggingface.co/bartowski/FINAL-Bench_Darwin-35B-A3B-Opus-GGUF
- Leaderboard FINAL Bench: https://huggingface.co/spaces/FINAL-Bench/Leaderboard
- Leaderboard ALL Bench: https://huggingface.co/spaces/FINAL-Bench/all-bench-leaderboard
- Paper de referencia citado (arXiv:2311.03099): https://arxiv.org/abs/2311.03099
- Paper de referencia citado (arXiv:2605.14386): https://arxiv.org/abs/2605.14386
