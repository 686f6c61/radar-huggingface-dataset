# ExclusiveMoviesOfficial/Mistral-Small-24B-Base-2501

## Resumen

Mistral-Small-24B-Base-2501 es un modelo de lenguaje base de tipo transformer denso desarrollado por Mistral AI, con 23.572.403.200 parametros (aproximadamente 24B). Se posiciona como un modelo de la categoria "small" (por debajo de 70B) con capacidades que, segun el autor, son comparables a modelos de mayor tamano. Es la version base (no instruida) de la familia Mistral Small 3, publicada en enero de 2025 bajo licencia Apache 2.0, lo que permite uso comercial y modificacion sin restricciones.

El modelo resuelve el problema de disponer de un LLM de tamano medio con ventana de contexto de 32k tokens, tokenizador Tekken de 131k entradas de vocabulario y soporte multilingue amplio (incluye ingles, frances, aleman, espanol, italiano, portugues, chino, japones, ruso, coreano, neerlandes y polaco). Su relevancia actual radica en que ofrece un equilibrio entre coste de inferencia y rendimiento, siendo una base solida para fine-tuning y para despliegues en produccion con licencia permisiva.

El repositorio concreto analizado (ExclusiveMoviesOfficial/Mistral-Small-24B-Base-2501) no es un modelo entrenado por su autor, sino una copia byte a byte de los pesos oficiales de mistralai/Mistral-Small-24B-Base-2501, alojada para servir como fuente de pesos dentro de la organizacion. Todas las caracteristicas tecnicas y de entrenamiento corresponden al modelo original de Mistral AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no MoE) |
| Parametros totales | 23.572.403.200 (aproximadamente 24B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (32k) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; al ser safetensors en BF16/FP16, es cuantizable a GGUF/AWQ/GPTQ con herramientas externas |
| Idiomas soportados | en, fr, de, es, it, pt, zh, ja, ru, ko (la model card menciona ademas neerlandes y polaco) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 47,2 GB) |
| Tokenizador | Tekken, vocabulario de 131k |
| Libreria de inferencia | vLLM |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna mas alla de tratarse de un transformer denso de 24B parametros. No se especifica el numero de capas, dimensiones ocultas, numero de cabezas de atencion ni el tipo exacto de atencion (si es attention con RoPE, GQA u otras variantes). Tampoco se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; al tratarse de un modelo base, es esperable que no incluya alineamiento por preferencias, pero este dato no se confirma en la informacion disponible.

Los elementos tecnicos confirmados son el tokenizador Tekken con 131k entradas de vocabulario, la ventana de contexto de 32k tokens y el soporte multilingue declarado. La model card indica que Mistral AI publicara modelos comerciales especializados (mayor contexto, modalidades adicionales, conocimiento de dominio) por separado, lo que sugiere que esta version base esta pensada como fundamento para fine-tuning y no como producto final. No se han documentado innovaciones como decodificacion especulativa o atencion lineal en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva en modo base (completado de texto, no dialogo alineado).
- Razonamiento y conocimiento general: resultados en MMLU de 80,73 (5-shot) y MMLU Pro de 54,37 (5-shot, CoT).
- Generacion de codigo: MBPP pass@1 de 69,64.
- Matematicas: GSM8K 80,73 (5-shot, maj@1) y MATH 45,98 (4-shot, maj).
- Capacidades multilingues en diez idiomas declarados, con MMLU por idioma disponible (frances 78,03; aleman 77,69; espanol 78,86; ruso 75,64; chino 70,35; coreano 56,42; japones 74,46).
- Soporte de tool calling / function calling: no confirmado para la version base; la version Instruct asociada lo incorpora.
- Soporte de agentes y razonamiento multi-paso: no confirmado para la version base.
- Modo thinking: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Fine-tuning supervisado para dominios verticales: al ser un modelo base con licencia Apache 2.0, se puede ajustar con datasets propios (legal, sanitario, financiero) sin restricciones de uso comercial, partiendo de 24B parametros que caben en una unica GPU de 80 GB en BF16.
- Generacion de codigo asistida tras ajuste: con MBPP pass@1 de 69,64 en modo base, un fine-tuning sobre repositorios internos permite construir asistentes de autocompletado o generacion de tests integrados en pipelines de CI/CD.
- Procesamiento de documentos largos: la ventana de 32k tokens permite resumir, extraer entidades o clasificar contratos e informes de hasta aproximadamente 25.000 palabras en una sola pasada, sin necesidad de chunking agresivo.
- Atencion al cliente multilingue: el soporte declarado de diez idiomas y los resultados de MMLU por idioma (espanol 78,86, frances 78,03, aleman 77,69) lo hacen adecuado como base para un modelo de soporte en Europa, previo ajuste instruido.
- Generacion aumentada por recuperacion (RAG): la combinacion de contexto de 32k y conocimiento enciclopedico (TriviaQA 80,32, ARC-c 91,29) permite construir sistemas de pregunta-respuesta sobre corpus documentales con recuperacion de fragmentos largos.
- Investigacion en interpretabilidad y evaluacion: al ser una copia exacta de un modelo base abierto, sirve como referencia reproducible para estudios de sesgo, toxicidad o mecanismos internos, con la ventaja de tener los pesos disponibles en un repositorio propio.
- Despliegue en infraestructura propia con vLLM: el repositorio declara compatibilidad con vLLM, lo que facilita servir el modelo con PagedAttention y batching continuo en entornos on-premise.

## Benchmarks y rendimiento

Resultados publicados en la model card para Mistral-Small-24B-Base:

| Benchmark | Metrica | Resultado |
|---|---|---|
| MMLU | 5-shot | 80,73 |
| MMLU Pro | 5-shot, CoT | 54,37 |
| GPQA Main | 5-shot, CoT | 34,37 |
| TriviaQA | 5-shot | 80,32 |
| TriviaQA | 5-shot (segunda entrada) | 76,6 |
| ARC-c | 0-shot | 91,29 |
| MBPP | pass@1 | 69,64 |
| GSM8K | 5-shot, maj@1 | 80,73 |
| MATH | 4-shot, MaJ | 45,98 |
| AGIEval | - | 65,80 |

Resultados MMLU por idioma:

| Idioma | MMLU |
|---|---|
| Espanol | 78,86 |
| Frances | 78,03 |
| Aleman | 77,69 |
| Ruso | 75,64 |
| Japones | 74,46 |
| Chino | 70,35 |
| Coreano | 56,42 |

No se han publicado en la informacion disponible resultados comparativos directos con otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada en BF16/FP16: aproximadamente 47 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 60-80 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 24-28 GB, apta para una RTX 4090 (24 GB) con cuantizacion agresiva o para A6000 (48 GB) con margen.
- VRAM estimada en cuantizacion de 4 bits (GGUF Q4): aproximadamente 13-15 GB, cabe en RTX 4090, RTX 3090 y GPUs consumer de 16 GB o mas.
- GPU recomendadas: A100 80 GB o H100 80 GB para BF16 sin cuantizar; A6000/L40S para 8 bits; RTX 4090 para 4 bits.
- Cabe en GPU consumer: si, en configuraciones de 4 bits (RTX 4090, RTX 3090, RTX 4080 Super con 16 GB ajustado).
- Opciones de despliegue: vLLM (declarado en el repositorio), llama.cpp, Ollama y TGI como alternativas compatibles con safetensors/GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Mistral-Small-24B-Base-2501 | 24B | 32k | Apache 2.0 | Modelo base, tokenizador Tekken, multilingue |
| Mistral-Small-24B-Instruct-2501 | 24B | 32k | Apache 2.0 | Version instruida del mismo modelo, con alineamiento |
| Modelos de la categoria 20-30B de otros proveedores | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparacion mas directa y documentada es con la version Instruct del mismo modelo, referenciada en la model card. No se dispone de datos de benchmarks de terceros para establecer comparaciones cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo base sin alineamiento: no esta ajustado para seguir instrucciones ni para mantener conversaciones; requiere fine-tuning instruido o tecnicas de prompting especificas para tareas de dialogo.
- Riesgo de alucinacion: como todo LLM generativo, puede producir contenido facticamente incorrecto con apariencia de veracidad; no se han publicado evaluaciones de TruthfulQA en la informacion disponible.
- Sesgos: no se documentan evaluaciones de sesgo (BBQ, Winogender, BOLD) en la model card, aunque las referencias a estos benchmarks aparecen en las etiquetas; se desconoce el estado real.
- Rendimiento desigual por idioma: el MMLU en coreano (56,42) y chino (70,35) es notablemente inferior al de espanol (78,86) o frances (78,03); el uso en produccion para esos idiomas debe validarse.
- Licencia Apache 2.0: permisiva para uso comercial, pero el aviso de la model card menciona el tratamiento de datos personales segun la politica de privacidad de Mistral AI, lo que conviene revisar en despliegues con datos de usuarios.
- Repositorio espejo: este repositorio concreto es una copia no modificada de los pesos oficiales; no debe citarse como un modelo entrenado por ExclusiveMoviesOfficial ni asumirse soporte o mantenimiento por parte de esa organizacion.
- Sin garantias de soporte: al ser una copia, las actualizaciones, correcciones o mejoras solo llegaran si se sincroniza con el repositorio upstream de Mistral AI.

## Enlaces

- Repositorio analizado: https://huggingface.co/ExclusiveMoviesOfficial/Mistral-Small-24B-Base-2501
- Repositorio oficial upstream: https://huggingface.co/mistralai/Mistral-Small-24B-Base-2501
- Version instruida: https://huggingface.co/mistralai/Mistral-Small-24B-Instruct-2501
- Blog de Mistral Small 3: https://mistral.ai/news/mistral-small-3/
- Politica de privacidad de Mistral AI: https://mistral.ai/terms/
- Paper MMLU: https://arxiv.org/abs/2009.03300
- Paper MMLU Pro: https://arxiv.org/abs/2406.01574
- Paper GPQA: https://arxiv.org/abs/2311.12022
- Paper GSM8K: https://arxiv.org/abs/2110.14168
- Paper MATH: https://arxiv.org/abs/2103.03874
- Paper MBPP: https://arxiv.org/abs/2108.07732
- Paper HumanEval: https://arxiv.org/abs/2107.03374
- Paper ARC: https://arxiv.org/abs/1911.01547
- Paper TriviaQA: https://arxiv.org/abs/1705.03551
- Paper AGIEval: https://arxiv.org/abs/2304.06364
