# hudsongouge/Petrel4-340M-15hr

## Resumen

Petrel4-340M-15hr es un modelo de lenguaje base en inglés de 341,7 millones de parámetros (403,1 millones contando embeddings de bigramas con hash) desarrollado por el usuario hudsongouge como parte de un proyecto personal para medir la mejor calidad alcanzable con recursos muy limitados: un único RTX 5090 durante 14,9 horas (equivalente a unos 6 dólares a tarifas de Vast AI en el momento de la publicación). Es el cuarto "landmark" del proyecto Petrel, entrenado desde cero.

El modelo es un transformer decoder-only con atención agrupada (GQA), QK RMSNorm, RoPE, activaciones SwiGLU, residuales de valor y una innovación central: embeddings de bigramas con hash que añaden unos 60 millones de parámetros efectivos. Se entrenó con Token Superposition Training (arXiv:2605.06546) seguido de predicción estándar del siguiente token, acumulando 23,84 mil millones de tokens. Su relevancia actual radica en que demuestra que un modelo competitivo con alternativas como SmolLM2-360M o LFM2.5-350M puede entrenarse desde cero en un solo día y con un presupuesto mínimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA, QK RMSNorm, RoPE, SwiGLU, residuales de valor y embeddings de bigramas con hash |
| Parametros totales | 341,7M (403,1M incluyendo embeddings de bigramas con hash) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; el entrenamiento usó NVFP4 → FP8) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, requiere `trust_remote_code=True`) |
| Capas / ancho | 13 / 1.152 |
| Cabezas de atención | 18 query / 6 KV |
| Vocabulario | 32.000 |
| Tiempo de entrenamiento | 14,9 horas en una RTX 5090 |
| Tokens de entrenamiento | 23,84B (5,92B en fases estándar de siguiente token; el resto mediante superposición de tokens) |

## Arquitectura y entrenamiento

Se trata de un transformer decoder-only de 13 capas y ancho 1.152, con 18 cabezas de consulta y 6 de clave-valor (atención agrupada), QK RMSNorm, codificación posicional rotatoria (RoPE) y activaciones SwiGLU. Incorpora dos elementos distintivos: residuales de valor en la atención y embeddings de bigramas con hash de aproximadamente 60 millones de parámetros adicionales que se añaden al modelo base. El vocabulario es de 32.000 tokens.

El entrenamiento se realizó desde cero en una única RTX 5090 durante 14,9 horas, procesando 23,84 mil millones de tokens, de los cuales solo 5,92 mil millones se usaron en fases estándar de predicción del siguiente token y el resto mediante Token Superposition Training (enlace al paper arXiv:2605.06546), una técnica que superpone varios tokens para mejorar la eficiencia de entrenamiento. Como optimizador se empleó un híbrido NorMuon–Aurora. La precisión durante el entrenamiento pasó de NVFP4 a FP8, y los pesos finales se publican en BF16. No se menciona uso de RLHF ni DPO; es un modelo estrictamente base, sin ajuste de instrucciones.

## Capacidades

- Generación de texto en inglés: modelo base entrenado para continuación de secuencia, no para seguir instrucciones.
- Razonamiento básico de sentido común y comprensión lectora, evaluado en HellaSwag, ARC, PIQA y OpenBookQA con resultados comparables a modelos de su tamaño.
- Conocimiento gramatical y probabilístico del inglés, con 83,3 de macro-promedio en BLiMP (67 paradigmas).
- Aritmética elemental y resolución de problemas con cadena de pensamiento en formato few-shot (GSM8K Platinum en modo 5-shot CoT).
- No soporta tool calling ni function calling (modelo base sin ajuste).
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés.
- Sin capacidades de visión, audio, ni modo de razonamiento explícito.

## Casos de uso

- **Fine-tuning para dominios específicos**: al ser un base model pequeño y de licencia Apache 2.0, es adecuado como punto de partida para ajustar a tareas de clasificación de texto, generación de titulares o extracción de información con datasets pequeños. Su tamaño permite iterar en una sola GPU consumer.
- **Prototipado rápido de pipelines de NLP**: sirve para validar arquitecturas de aplicación (por ejemplo, resumen extractivo o filtrar oraciones) antes de pasar a modelos más grandes, gracias a su inferencia rápida y bajo coste de despliegue.
- **Investigación en entrenamiento eficiente**: con solo 15 horas en una RTX 5090, reproduce el pipeline completo de entrenamiento desde cero, incluyendo Token Superposition Training, lo que lo convierte en un banco de pruebas accesible para experimentos de investigación sobre optimizadores y arquitecturas.
- **Generación de texto de baja latencia en edge**: con unos 340M de parámetros en BF16 o cuantizado en int8, puede ejecutarse en portátiles con GPU modestas o incluso CPU, sirviendo para autocompletar o continuar texto con 2.048 tokens de contexto.
- **Evaluación de técnicas de eficiencia**: su combinación de embeddings de bigramas con hash y residuales de valor permite estudiar el impacto de estas componentes en métricas de lenguaje, comparándolo con SmolLM2 o LFM2.5 bajo el mismo harness.
- **Aplicaciones educativas de NLP**: por su licencia permisiva y pequeño tamaño, es idóneo para cursos o talleres donde los alumnos entrenan o ajustan modelos en hardware propio.

## Benchmarks y rendimiento

Los resultados son los declarados por el autor, evaluados con el mismo harness, prompts e inferencia FP32; las puntuaciones múltiple-choice usan log-verosimilitud normalizada por longitud y GSM8K Platinum usa precisión de respuesta final con hasta 256 tokens generados.

| Benchmark | Setting | Petrel4-340M-15hr | SmolLM2-135M | SmolLM2-360M | LFM2.5-230M-Base | LFM2.5-350M-Base | Olmicro-275M-base | Olmicro-450M-base |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| HellaSwag | 0-shot, acc_norm | 43,5 | 43,7 | 56,6 | 39,3 | 45,2 | 42,0 | 49,2 |
| ARC-Easy | 0-shot, acc_norm | 58,6 | 58,3 | 67,4 | 60,1 | 69,8 | 56,3 | 63,7 |
| ARC-Challenge | 0-shot, acc_norm | 32,6 | 29,0 | 36,9 | 35,4 | 41,3 | 30,4 | 32,6 |
| PIQA | 0-shot, acc_norm | 70,8 | 68,8 | 72,4 | 63,3 | 67,2 | 66,2 | 69,5 |
| OpenBookQA | 0-shot, acc_norm | 34,2 | 33,4 | 36,6 | 33,4 | 35,2 | 31,0 | 32,8 |
| BLiMP | Macro-avg, 67 paradigmas | 83,3 | 80,4 | 81,4 | 77,5 | 79,5 | 81,2 | 81,9 |
| GSM8K Platinum | 5-shot CoT, greedy | 5,9 | 1,6 | 4,0 | 21,3 | 23,1 | 3,7 | 26,6 |
| **Promedio** | | **47,0** | **45,0** | **50,8** | **47,2** | **51,6** | **44,4** | **50,9** |

## Requisitos de hardware

- **VRAM para inferencia**: unos 808 MB en BF16 (403,1M parámetros × 2 bytes), aproximadamente 404 MB en int8 y unos 202 MB en int4.
- **GPU recomendadas**: entrenado en una RTX 5090, pero para inferencia basta cualquier GPU con más de 1 GB de VRAM; una RTX 4090, A100 o H100 no son necesarias.
- **Cabe en GPU consumer**: sí, en cualquier GPU consumer moderna (RTX 3060, 4060, 4090) y también en CPU, dado el reducido tamaño.
- **Opciones de despliegue**: transformers (>= 5) con `trust_remote_code=True`; el formato safetensors y la arquitectura personalizada no garantizan compatibilidad directa con llama.cpp, Ollama o vLLM, por lo que su conversión requeriría trabajo adicional (no disponible en la información).
- **Latencia y throughput estimados**: no disponibles en la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Promedio benchmarks | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Petrel4-340M-15hr | 341,7M (403,1M con bigramas) | 2.048 | 47,0 | Apache 2.0 | Hugging Face |
| SmolLM2-360M | 360M | no disponible en la información | 50,8 | no disponible en la información | Hugging Face (referenciado por el autor) |
| LFM2.5-230M-Base | 230M | no disponible en la información | 47,2 | no disponible en la información | no disponible en la información |
| Olmicro-450M-base | 450M | no disponible en la información | 50,9 | no disponible en la información | no disponible en la información |

## Limitaciones y advertencias

- Modelo base en inglés sin ajuste de instrucciones ni de chat: no debe usarse directamente como asistente ni en conversación multi-turno sin fine-tuning.
- No dispone de entrenamiento de seguridad ni de filtrado de salidas; puede generar contenido dañino o reproducir texto de los datos de entrenamiento.
- Contexto corto (2.048 tokens), insuficiente para tareas con documentos largos o diálogos extensos.
- Rendimiento en razonamiento matemático (GSM8K Platinum 5,9%) muy por debajo de alternativas como Olmicro-450M-base (26,6) o LFM2.5-350M-Base (23,1).
- Licencia Apache 2.0 permisiva para uso comercial, pero el código personalizado (`trust_remote_code=True`) exige auditar el código remoto antes de ejecutarlo en producción.
- Los benchmarks proceden del propio autor con su harness; pueden no ser estrictamente comparables con evaluaciones de otros frameworks.
- Sesgos del corpus de entrenamiento no documentados en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/hudsongouge/Petrel4-340M-15hr
- Paper Token Superposition Training: https://arxiv.org/abs/2605.06546
