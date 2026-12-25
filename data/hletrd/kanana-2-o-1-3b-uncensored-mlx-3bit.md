# hletrd/kanana-2-o-1.3b-Uncensored-MLX-3bit

## Resumen

kanana-2-o-1.3b-Uncensored-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo kanana-2-o-1.3b-Uncensored, una variante "uncensored" (sin las capas de rechazo habituales) del modelo kanana-2-o-1.3b de Kakao. El modelo original pertenece a la familia Kanana 2-O de Kakao, orientada a generacion de texto conversacional en coreano e ingles con un tamano de 1.3B parametros.

Esta version concreta la publica el usuario hletrd el 11 de diciembre de 2026 y esta pensada para ejecutarse en Apple Silicon mediante la libreria mlx-lm (version 0.31.3 o superior). Aplica cuantizacion de 3 bits con group_size=64, manteniendo embed_tokens y lm_head en 8 bits, lo que reduce el peso a 0.84 GB.

Su relevancia radica en que permite desplegar un modelo conversacional bilingue coreano-ingles en equipos con memoria muy limitada, a costa de una perdida notable de fidelidad respecto al modelo en BF16 (KL media de 0.250833 y acuerdo top-1 del 75,38% en WikiText-2, frente al 97,51% de la version de 8 bits).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Kanana 2-O; detalles de capas y atencion no disponibles) |
| Parametros totales | 1.3B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la model card; las evaluaciones usan max_len=8192 |
| Tipos de cuantizacion | 3 bits, group_size=64, con embed_tokens y lm_head en 8 bits |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | kanana-open-license (Kanana Open License Agreement, "other") |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base kanana-2-o-1.3b ni los datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF o DPO). Lo unico documentado es que se trata de un transformer de la familia Kanana 2-O de Kakao, con 1.3B parametros, orientado a generacion de texto conversacional en coreano e ingles.

La innovacion tecnica de esta ficha es la cuantizacion: se aplica cuantizacion MLX de 3 bits con group_size=64, dejando las capas de embedding y la cabeza de salida (lm_head) en 8 bits para limitar el deterioro de la calidad. El resultado es un repositorio de 0.84 GB que requiere mlx-lm >= 0.31.3. El autor publica tambien una comparativa de precision frente al modelo en BF16 sobre WikiText-2 (80x512), datos de chat (33x512) y un conjunto bilingue de held-out (39x512), medida en terminos de divergencia KL y acuerdo top-1.

## Capacidades

- Generacion de texto conversacional multi-turno en coreano e ingles.
- Razonamiento basico y matematicas elementales (resultados de GSM8K en el modelo sin cuantizar: 14,40% estricto / 55,34% flexible con 5-shot).
- Seguimiento de instrucciones (IFEval 0-shot: 73,75% de prompt strict y 81,29% de instruccion strict en el modelo sin cuantizar).
- Conocimiento general evaluado en MMLU (54,03% en 5-shot) y HellaSwag (54,38% en 10-shot).
- Variante "uncensored": el autor elimina o reduce las capas de rechazo, permitiendo respuestas ante peticiones que el modelo base vetaria.
- Plantillas de chat con modo `no_think` por defecto y posible modo con etiquetas think (la model card menciona el template `no_think` en las evaluaciones, pero no documenta el funcionamiento del modo con etiquetas think).
- No dispone de vision, audio ni tool calling documentados en la informacion disponible.

## Casos de uso

- Chat bilingue coreano-ingles en local: el modelo gestiona conversaciones en ambos idiomas con un peso de 0.84 GB, adecuado para asistentes personales en macOS con Apple Silicon.
- Prototipado rapido de aplicaciones conversacionales en equipos de desarrollo sin GPU dedicada: la carga mediante mlx-lm con `python -m mlx_lm generate` permite probar prompts en segundos.
- Evaluacion de efectos de cuantizacion agresiva (3 bits): util para investigadores que comparan la precision del modelo en 3, 4, 6 y 8 bits con las metricas KL y top-1 que publica el autor.
- Generacion de texto sin restricciones de contenido en entornos controlados de investigacion: la variante uncensored permite estudiar el comportamiento del modelo base cuando se eliminan las capas de rechazo.
- Pruebas de instrucciones en coreano: el modelo cubre el idioma con resultados de IFEval documentados, util para tareas de extraccion, resumen o reformulacion en coreano.
- Despliegue en dispositivos de memoria muy limitada (8 GB o menos de RAM unificada): la cuantizacion de 3 bits es la opcion documentada por el autor para setups con restriccion de memoria.
- Educacion y demostraciones offline: el modelo se ejecuta completamente en local sin conexion a servicios en la nube, adecuado para talleres y entornos sin acceso a APIs externas.

## Benchmarks y rendimiento

Precision de la cuantizacion (evaluado en mlx-lm 0.31.3 frente a MLX BF16):

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Mean KL | Ans |
|---|---:|---|---|---|---:|---:|
| MLX 8-bit | 1.55 GB | 0.002152 / 97.51% | 0.001334 / 98.17% | 0.001827 / 97.69% | 0.001771 | 6/7 |
| MLX 6-bit | 1.27 GB | 0.005247 / 95.83% | 0.004215 / 96.86% | 0.005333 / 96.11% | 0.004932 | 6/7 |
| MLX 4-bit | 0.98 GB | 0.042427 / 88.96% | 0.039666 / 90.67% | 0.052364 / 88.43% | 0.044819 | 6/7 |
| MLX 3-bit | 0.84 GB | 0.229463 / 75.38% | 0.226546 / 77.77% | 0.296489 / 74.37% | 0.250833 | 7/7 |

Capacidades del modelo sin cuantizar (BF16, transformers, template `no_think`, decodificacion greedy, max_len=8192) frente al modelo base kakaocorp/kanana-2-o-1.3b:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 54.09% | 54.03% | -0.06 pp |
| GSM8K (5-shot) | Strict / Flex | 9.02% / 51.48% | 14.40% / 55.34% | +5.38 / +3.87 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 48.29% | 47.27% | -1.02 pp |
| HellaSwag (10-shot) | Acc (norm) | 54.36% | 54.38% | +0.02 pp |
| IFEval (0-shot) | Prompt / Inst strict | 77.08% / 83.09% | 73.75% / 81.29% | -3.33 / -1.80 pp |

## Requisitos de hardware

- VRAM/RAM unificada estimada: 0.84 GB de pesos para la cuantizacion de 3 bits; con la cache KV y el runtime de mlx-lm, se recomienda al menos 4-6 GB de memoria unificada en Apple Silicon (estimacion propia, no documentada por el autor).
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante mlx-lm. No es compatible con CUDA directamente, al ser un formato MLX.
- Cabe en GPU consumer: si, en cualquier Mac con Apple Silicon; en tarjetas NVIDIA, la version MLX no es directamente utilizable y habria que buscar una cuantizacion GGUF equivalente.
- Opciones de despliegue: mlx-lm >= 0.31.3 (unica libreria documentada). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al ser pesos en formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- El autor indica que la cuantizacion de 3 bits esta por debajo de 4.5 bits por peso y esta pensada para entornos con restriccion de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-o-1.3b-Uncensored-MLX-3bit | 1.3B | no disponible | Mean KL 0.250833; top-1 Wiki 75,38% | kanana-open-license | Hugging Face, mlx-lm |
| kanana-2-o-1.3b-Uncensored-MLX-4bit | 1.3B | no disponible | Mean KL 0.044819; top-1 Wiki 88,96% | kanana-open-license | Hugging Face, mlx-lm |
| kanana-2-o-1.3b-Uncensored-MLX-8bit | 1.3B | no disponible | Mean KL 0.001771; top-1 Wiki 97,51% | kanana-open-license | Hugging Face, mlx-lm |
| kakaocorp/kanana-2-o-1.3b (base) | 1.3B | no disponible | MMLU 54,09%; GSM8K 51,48% flex | kanana-open-license | Hugging Face, transformers |

Alternativas de otros autores no se han encontrado en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion de 3 bits degrada notablemente la calidad: la divergencia KL media sube de 0.001771 (8 bits) a 0.250833 (3 bits) y el acuerdo top-1 en WikiText-2 cae del 97,51% al 75,38%. No es recomendable para tareas que requieran precision alta.
- La variante "uncensored" elimina los mecanismos de rechazo del modelo base, lo que puede generar contenido inapropiado o danino; no es apta para productos expuestos a usuarios finales sin moderacion adicional.
- Riesgo de alucinacion en tareas factuales: el modelo tiene 1.3B parametros y un MMLU de 54,03%, inferior a modelos de mayor tamano.
- Cobertura linguistica limitada a coreano e ingles; no se documenta rendimiento en castellano ni en otros idiomas.
- La licencia Kanana Open License Agreement impone condiciones al uso comercial; es necesario revisar LICENSE, AIHUB_DATASETS.md y NOTICE antes de desplegar el modelo en produccion.
- Los pesos estan en formato MLX, por lo que no son directamente utilizables fuera de Apple Silicon sin reconvertirlos.
- La model card no documenta la arquitectura concreta, la longitud de contexto oficial ni los datos de entrenamiento del modelo base.
- El modelo base depende de datos de AIHUB con condiciones especificas recogidas en AIHUB_DATASETS.md.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-3bit
- Modelo base (sin cuantizar): https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored
- Version MLX 8-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-8bit
- Version MLX 6-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-6bit
- Version MLX 4-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-4bit
- Modelo original de Kakao: kakaocorp/kanana-2-o-1.3b (referenciado en los benchmarks; URL no proporcionada)
- Benchmarks completos y CSV de precision: BENCHMARKS.md y accuracy-by-size.csv en el repositorio del modelo
- Licencia: LICENSE, AIHUB_DATASETS.md y NOTICE en el repositorio del modelo
