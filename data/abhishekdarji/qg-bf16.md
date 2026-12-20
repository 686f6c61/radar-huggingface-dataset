# AbhishekDarji/qg-bf16

## Resumen

qg-bf16 es un ajuste fino (fine-tuning) de Qwen3-1.7B orientado exclusivamente a la llamada de herramientas (tool calling / function calling), desarrollado por AbhishekDarji dentro del proyecto QuantGuard. El modelo parte de Qwen/Qwen3-1.7B y se ha entrenado con LoRA sobre ejemplos del conjunto xLAM function-calling 60k de Salesforce, fusionando después los adaptadores en pesos BF16 completos. Su propósito es servir como referencia de precisión ("la versión más precisa" del proyecto y origen de las versiones comprimidas qg-int4-gptq y qg-fp8).

La relevancia actual reside en que mejora de forma medible la precisión de Qwen3-1.7B en generación de llamadas exactas: 86,35 % frente a 71,65 % en xLAM (2.000 preguntas) y 89,30 % frente a 88,10 % en BFCL (1.000 preguntas), con una mejora estadísticamente significativa solo en el primer caso (p < 0,001; p = 0,294 en BFCL). El autor lo declara explícitamente como modelo de investigación y evaluación, no probado en producción.

Se trata de un modelo de 1,7B parámetros con pesos en safetensors (repo de 3,5 GB), licencia Apache 2.0 heredada de Qwen3-1.7B y soporte únicamente para inglés. Está pensado para servirse con vLLM 0.35.0 y un formato de prompt específico con las herramientas en JSON y el modo de razonamiento (thinking) desactivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-1.7B; detalles internos no disponibles) |
| Parametros totales | 1,7B (según modelo base; recuento de parámetros del repo sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento usó prompts de hasta 896 tokens, descripciones de herramientas incluidas) |
| Tipos de cuantizacion | Pesos BF16; el autor publica además versiones comprimidas qg-int4-gptq y qg-fp8 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers; compatible con vLLM y text-generation-inference) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Qwen3-1.7B y se ha obtenido mediante un ajuste fino con LoRA de rango 16, alpha 32, tasa de aprendizaje 2e-4 y una sola época, entrenado sobre 34.822 ejemplos del conjunto Salesforce/xlam-function-calling-60k. Posteriormente los adaptadores LoRA se fusionaron en los pesos completos en BF16. No se documenta el número de tokens totales de entrenamiento ni si hubo fases de RLHF o DPO.

El autor aplica una metodología de evaluación rigurosa: se eliminaron las preguntas de entrenamiento y calibración que se parecían a preguntas de test, y se mantuvieron 354 funciones completamente fuera del entrenamiento para medir generalización a funciones no vistas. La evaluación se realizó en vLLM 0.35.0 sobre una GPU L4, comparando las llamadas generadas con las esperadas (sin ejecutarlas). No se describe ninguna innovación arquitectónica propia más allá del ajuste fino.

## Capacidades

- Generación de llamadas a funciones en formato JSON: devuelve una lista JSON de llamadas con nombre de función y argumentos, o `[]` si ninguna herramienta encaja.
- Soporte de tool calling y function calling de un solo turno, con descripciones de herramientas en JSON dentro del prompt de sistema.
- Razonamiento multi-paso: no disponible; el modelo está entrenado para llamadas de un solo turno.
- Capacidades de agente: no evaluadas; el autor indica que no se midió el rendimiento en conversaciones multi-turno.
- Generación de texto y chat general: no evaluado (el modelo está especializado en una única habilidad).
- Multilingüe: solo inglés; los prompts de entrenamiento eran en inglés de hasta 896 tokens.
- Modo thinking de Qwen3: el autor recomienda desactivarlo (`enable_thinking: False`); no se evaluó con el modo activado.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Enrutamiento de llamadas a herramientas en asistentes: el modelo recibe una lista de herramientas en JSON y una consulta de usuario, y devuelve las llamadas exactas en JSON. Es adecuado porque su precisión en llamadas exactas (86,35 % en xLAM) supera claramente a la del modelo base.
- Evaluación comparativa de cuantizaciones: sirve como referencia BF16 frente a las versiones comprimidas qg-int4-gptq y qg-fp8 del mismo proyecto, para medir la pérdida de precisión al comprimir.
- Punto de partida para compresión propia: el autor lo señala explícitamente como base para experimentos de cuantización o destilación sobre el propio modelo.
- Clasificación de intención con llamada condicional: cuando ninguna herramienta encaja, el modelo está entrenado para responder `[]`, lo que permite usarlo como filtro previo en pipelines de agentes.
- Investigación sobre function calling con modelos pequeños: con 1,7B parámetros y licencia Apache 2.0, es útil para reproducir experimentos de ajuste fino LoRA sobre Qwen3 con el conjunto xLAM.
- Despliegue de bajo coste en GPU consumer o de datacenter pequeña: los pesos BF16 ocupan 3,44 GB en disco y el autor reporta 62 tokens/s en L4 con una petición y 1.121 tokens/s con 64 peticiones paralelas, lo que permite servir cargas moderadas en hardware asequible.
- Extracción estructurada de argumentos: dado un esquema de parámetros con tipos (`str`, `int`, `bool`) y marcas de opcional, el modelo rellena los argumentos de la llamada, útil para convertir lenguaje natural en parámetros de API.

## Benchmarks y rendimiento

| Metrica | qg-bf16 | Qwen3-1.7B (sin ajuste) |
|---|---|---|
| Llamadas exactas, xLAM (2.000 preguntas) | 86,35 % | 71,65 % |
| Llamadas exactas, BFCL (1.000 preguntas) | 89,30 % | 88,10 % |
| Peso en disco | 3,44 GB | No disponible |
| L4, 1 petición | 62 tokens/s | No disponible |
| L4, 16 peticiones paralelas | 656 tokens/s | No disponible |
| L4, 64 peticiones paralelas | 1.121 tokens/s | No disponible |
| H200, 1 petición | 175 tokens/s | No disponible |
| H200, 128 prompts (8 peticiones x 16) | 10.215 tokens/s | No disponible |

Notas del autor: una llamada exacta requiere que todos los nombres de función y todos los argumentos sean correctos. La mejora en xLAM es significativa (p < 0,001); el cambio en BFCL no lo es (p = 0,294). La velocidad se mide en tokens de salida por segundo con 64 tokens por petición; la medición en H200 fue alojada por Parasail e incluye la red. La puntuación de BFCL usa la implementación propia de las reglas y el prompt del autor, no es una puntuación oficial de leaderboard. Cada velocidad se midió una sola vez y pertenece a esa GPU; dos ejecuciones en H200 del mismo modelo difirieron un 9 %.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos BF16 ocupan 3,44 GB en disco; con overhead de activaciones y KV cache se puede estimar un consumo de VRAM en torno a 4-6 GB, aunque el autor no publica la cifra exacta (no disponible).
- GPU recomendadas: el autor reporta mediciones en NVIDIA L4 y H200. No se publican mediciones en otras GPU.
- GPU consumer: no se documenta compatibilidad con GPU consumer concretas; por tamaño de pesos (3,44 GB en BF16) es plausible en tarjetas con 8 GB o más de VRAM, pero no está verificado por el autor.
- Opciones de despliegue: vLLM 0.35.0 (comando `vllm serve AbhishekDarji/qg-bf16`), text-generation-inference y transformers. No se menciona soporte de llama.cpp, Ollama ni GGUF.
- Latencia y throughput: L4 con 1 petición, 62 tokens/s; L4 con 16 peticiones paralelas, 656 tokens/s; L4 con 64 peticiones paralelas, 1.121 tokens/s; H200 con 1 petición, 175 tokens/s; H200 con 128 prompts, 10.215 tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en function calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qg-bf16 | 1,7B | No disponible | 86,35 % exacto en xLAM; 89,30 % en BFCL (implementación propia) | Apache 2.0 | Hugging Face (AbhishekDarji/qg-bf16) |
| Qwen3-1.7B | 1,7B | No disponible en la información | 71,65 % exacto en xLAM; 88,10 % en BFCL (implementación propia) | Apache 2.0 | Hugging Face (Qwen/Qwen3-1.7B) |
| qg-int4-gptq | 1,7B | No disponible | No disponible | Apache 2.0 (heredada) | Hugging Face (AbhishekDarji/qg-int4-gptq) |
| qg-fp8 | 1,7B | No disponible | No disponible | Apache 2.0 (heredada) | Hugging Face (AbhishekDarji/qg-fp8) |

No se dispone de datos de otros modelos de la misma categoría (por ejemplo, otros ajustes de function calling de 1-2B) en la información proporcionada.

## Limitaciones y advertencias

- Una sola habilidad: llamada a herramientas de un solo turno. No se ha medido la precisión en conversaciones multi-turno ni en chat general.
- Entrenado solo con prompts en inglés de hasta 896 tokens, descripciones de herramientas incluidas; el rendimiento fuera de ese rango o en otros idiomas no está medido.
- Las llamadas se compararon con las esperadas, nunca se ejecutaron; el autor recomienda comprobar cada llamada antes de ejecutarla.
- Tasa de error residual: aproximadamente 1 de cada 7 preguntas de xLAM no fue exactamente correcta.
- Un solo ajuste fino con una sola semilla aleatoria; cada velocidad se midió una vez y corresponde a esa GPU; dos ejecuciones en H200 del mismo modelo difirieron un 9 %.
- La puntuación de BFCL usa la implementación propia de las reglas y el prompt del autor; no es una puntuación oficial de leaderboard.
- El modelo requiere un formato de prompt de sistema específico (herramientas en JSON y texto literal del autor) y el modo thinking desactivado; el parámetro `tools=` de la API usa otro formato que no fue probado.
- Licencia de pesos Apache 2.0, pero los datos de entrenamiento (xLAM function-calling 60k de Salesforce, CC BY 4.0) tienen una declaración de uso solo para investigación por parte de sus autores; conviene revisar ambas antes de cualquier otro uso.
- Declarado explícitamente como modelo de investigación y evaluación, no probado en producción.
- Riesgo de alucinación en nombres de función o argumentos: el propio autor reconoce que puede elegir una función o un argumento incorrectos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbhishekDarji/qg-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-1.7B/blob/main/LICENSE
- Repositorio del proyecto QuantGuard: https://github.com/Darji23/QuantGuard
- Versión comprimida qg-int4-gptq: https://huggingface.co/AbhishekDarji/qg-int4-gptq
- Versión comprimida qg-fp8: https://huggingface.co/AbhishekDarji/qg-fp8
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- Paper APIGen (arXiv:2406.18518): https://arxiv.org/abs/2406.18518
