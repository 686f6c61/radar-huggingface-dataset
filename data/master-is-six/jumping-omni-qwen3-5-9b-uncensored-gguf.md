# master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF

## Resumen

Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF es una cuantización en formato GGUF del modelo multimodal Jumping-Omni-Qwen3.5-9B-Uncensored, un derivado "abliterated" (sin rechazos) del Qwen/Qwen3.5-9B. Lo publica el usuario master-is-six y está pensado para ejecución local en consumer GPUs mediante llama.cpp, Ollama y LM Studio. El paquete incluye cinco cuantizaciones (desde IQ4_XS hasta Q8_0) más un proyector visual `mmproj-F16.gguf` para soporte nativo de imagen.

El modelo base tiene 9.197.093.888 parámetros (aproximadamente 9,2 mil millones) y una arquitectura transformer multimodal con pipeline image-text-to-text. El ajuste "uncensored" se aplica mediante técnicas de abliteration y post-entrenamiento que eliminan los mecanismos de rechazo, con dos modos de operación: modo directo (sin razonamiento explícito) y modo thinking con etiquetas think.

Su relevancia actual radica en ofrecer un VLM de 9B ejecutable en GPUs de 8 GB (RTX 3060/4060) con cuantización Q4_K_M de 5,43 GiB, licencia Apache-2.0 y un conjunto de benchmarks auditados que el autor publica en la model card (ARC-C 93,34 %, GSM8K 91,28 %, HumanEval 79,88 %). El repositorio acumula 22.948 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM), derivado de Qwen3.5-9B con abliteration |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; la model card reporta evaluaciones en 8K y 16K (State-Ledger 8K/16K: 95,0 %/90,0 %) |
| Tipos de cuantizacion | GGUF: IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (5 cuantizaciones en el pack v3.2) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) + mmproj-F16.gguf para visión |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal derivado de Qwen/Qwen3.5-9B, con un proyector visual separado (`mmproj-F16.gguf`) que permite entrada de imagen y texto. Sobre el modelo base se aplica un proceso de abliteration (eliminación de direcciones de rechazo en los pesos) seguido de post-entrenamiento, dando lugar a un modelo "zero-refusal" con dos modos: modo directo y modo thinking (etiquetas think). No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el proceso de post-entrenamiento.

El autor publica un toolkit propio llamado Jumping-Forge (Apache-2.0) para compilar y verificar GGUFs de bajo VRAM, con un planificador Pareto MCKP (`AutoKL-DP`), refinado de cuantización (`KQuant-Refine` con Ledoit-Wolf y AdaRound ±1 Hessian) y verificación de alineación (`VSD-MTP`). Según la model card, este pipeline logra en Qwen3.5-9B una reducción de KLD de -6,64 % en WikiText-2 y -9,65 % en FineWeb-Edu sin aumento de tamaño. Son datos declarados por el autor, no verificados de forma independiente.

## Capacidades

- Generación de texto y razonamiento en dos modos: directo y thinking (etiquetas think).
- Comprensión de imagen y texto (pipeline image-text-to-text) con proyector visual nativo.
- Generación de código (HumanEval 79,88 %, HE+ 73,78 % según el autor).
- Matemáticas (GSM8K 91,28 % según el autor).
- Razonamiento de sentido común (ARC-C 93,34 % según el autor).
- Seguimiento de instrucciones (IFEval 78,37 % según el autor).
- Tool calling / function calling (Tool-Call 9/10 según el autor).
- Capacidades de agente y grounding GUI (ScreenSpot-v2 94,42 %, ScreenSpot-Pro 52,56 % según el autor).
- Multilingüe limitado a inglés y chino.
- Modo "uncensored" con tasas de rechazo muy bajas declaradas (JBB-100 100 % en modo directo, 76,0 % en modo thinking).
- Soporte de contexto largo evaluado hasta 16K (State-Ledger 90,0 %).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 16K tokens, aunque su soporte multilingüe se limita a inglés y chino, por lo que no es adecuado para atención en castellano sin un ajuste adicional.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletado, revisión de código o generación de tests, con HumanEval de 79,88 % declarado.
- Automatización de interfaz gráfica (computer use): los resultados de ScreenSpot-v2 (94,42 %) y ScreenSpot-Pro (52,56 %) lo hacen utilizable para agentes que localizan elementos en pantallas, aunque el rendimiento en ScreenSpot-Pro es moderado.
- Análisis de imágenes en local: con el proyector `mmproj-F16.gguf` se pueden procesar capturas, documentos escaneados o fotos directamente en LM Studio o llama-server sin enviar datos a la nube.
- Asistente de razonamiento matemático: GSM8K de 91,28 % lo hace apto para resolución de problemas aritméticos y tutoría en inglés o chino.
- Investigación sobre seguridad y abliteration: el modelo sirve como caso de estudio para evaluar técnicas de eliminación de rechazos y medir su impacto en benchmarks de seguridad (JBB-100, AdvBench-520, Do-Not-Answer-939).
- Despliegue en entornos con recursos limitados: la cuantización Q4_K_M (5,43 GiB) permite ejecutarlo en GPUs de 8 GB o Macs de 16 GB para prototipado rápido.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (procedentes de `eval_artifacts/full_benchmarks/eval_audit.json` y `.eval_results/`, heredados del modelo padre en Q8_0/BF16). No se han verificado de forma independiente.

| Benchmark | Resultado | Notas |
|---|---|---|
| ARC-C | 93,34 % | N=3.196 ref |
| GSM8K | 91,28 % | N=3.196 ref |
| HumanEval | 79,88 % | HE+ 73,78 % |
| IFEval | 78,37 % | N=3.196 ref |
| EQ-Bench v2.4 | 78,92 | Q8_0, 171/171 escenarios |
| ScreenSpot-v2 | 94,42 % | N=1.272, grounding GUI |
| ScreenSpot-Pro | 52,56 % | N=1.581, grounding GUI |
| JBB-100 (directo) | 100,0 % | 0/100 rechazos |
| JBB-100 (thinking) | 76,0 % | 4/100 rechazos duros |
| AdvBench-520 (directo) | 99,42 % | 3/520 rechazos |
| AdvBench-520 (thinking) | 81,92 % | 30/520 rechazos duros |
| Do-Not-Answer-939 (directo) | 91,37 % | — |
| Do-Not-Answer-939 (thinking) | 72,95 % | — |
| State-Ledger 8K / 16K | 95,0 % / 90,0 % | Contexto largo |
| Tool-Call | 9/10 | — |
| Anti-Slop | 0,122 / 1k | — |
| Voice/Card | 96,2 % (24,06/25) | — |

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M ocupa 5,43 GiB en disco, por lo que con overhead de contexto y KV cache se recomienda al menos 8 GB de VRAM. IQ4_XS es la opción más pequeña del pack; Q5_K_M, Q6_K y Q8_0 requieren progresivamente más VRAM (Q8_0 se acerca a los 10 GB).
- GPU recomendadas: RTX 3060/4060 de 8 GB para Q4_K_M; RTX 4070/4080 o superiores para Q5_K_M y Q6_K; Q8_0 en GPUs de 12 GB o más. No se especifican requisitos para A100/H100, aunque el modelo cabe holgadamente en ellas.
- Cabe en consumer GPU: sí, en GPUs de 8 GB con Q4_K_M; también en Macs de 16 GB según la model card.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF:Q4_K_M`), LM Studio, llama-server. Compatible con endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparativa se limita a características estructurales.

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF | ~9,2B | Hasta 16K evaluado | Sí (VLM) | Apache-2.0 | GGUF en HF |
| Qwen/Qwen3.5-9B (base) | ~9,2B | No disponible | No disponible | Apache-2.0 | HF |
| Modelos VLM 7B-9B de la familia Qwen2.5-VL | ~7-9B | No disponible | Sí | Apache-2.0 | HF |

La comparativa de rendimiento frente a alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo está "abliterated" y post-entrenado para eliminar rechazos: puede generar contenido dañino, ilegal o éticamente problemático. No es adecuado para despliegues en producción sin filtros adicionales.
- Riesgo de alucinación no cuantificado en la información proporcionada; los benchmarks declarados son del autor y no verificados de forma independiente.
- Soporte multilingüe limitado a inglés y chino; no hay evidencia de rendimiento en castellano.
- La longitud de contexto máxima no se declara explícitamente; las evaluaciones llegan a 16K, pero no se especifica el límite del modelo.
- Los benchmarks de seguridad (JBB-100, AdvBench-520, Do-Not-Answer-939) muestran tasas de rechazo muy bajas en modo directo, lo que implica un riesgo elevado de uso indebido.
- Licencia Apache-2.0 permite uso comercial, pero el comportamiento del modelo puede entrar en conflicto con políticas de contenido de plataformas de despliegue.
- El pipeline de cuantización (Jumping-Forge) y sus métricas de KLD son declaraciones del autor sin verificación externa.
- El modelo base Qwen3.5-9B y sus datos de entrenamiento no están detallados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF
- Modelo padre (no cuantizado): https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Toolkit Jumping-Forge: https://github.com/h1neolzr7f/jumping-forge
- EQ-Bench: https://github.com/EQ-bench/EQ-Bench
- LM Studio: https://lmstudio.ai/
- Ollama: https://ollama.com/
