# magicsoftio/InModel-03-MLX-4bit

## Resumen

InModel-03-MLX-4bit es la variante cuantizada a 4 bits en formato MLX de InModel-03, un modelo de lenguaje de 4.022 millones de parametros desarrollado y ajustado mediante SFT por Magicsoft Corporation. Se trata de un fine-tune de Qwen3-4B-Instruct-2507 (Alibaba Qwen team) especializado en generacion aumentada por recuperacion agentica (agentic RAG): en lugar de responder de memoria, el modelo decide que buscar en una coleccion documental, ejecuta llamadas a herramientas de busqueda y lectura, y responde citando los fragmentos recuperados.

El modelo esta disenado para equipos que necesitan responder preguntas sobre sus propios documentos en hardware propio, con respuestas verificables contra las fuentes. Incorpora un contrato de recuperacion con herramientas `search`, `read` y `answer`, y fue entrenado y evaluado con una ventana de contexto de 16.384 tokens. La variante MLX-4bit ocupa 2,26 GB y esta pensada para ejecutarse con mlx-lm en Apple Silicon, lo que la hace adecuada para despliegues locales en portatiles y equipos de sobremesa con chip M.

Su relevancia actual radica en que combina un tamano pequeno (4B), licencia Apache-2.0 permisiva y un comportamiento especifico de RAG agentico con citas, un nicho donde la mayoria de modelos generalistas rinden peor: segun la evaluacion del autor, mejora la precision de dominio del 67,8% al 79,5% frente al Qwen3-4B base en el mismo bucle de agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), 36 capas, hidden 2560, GQA 32/8 cabezas, embeddings atados |
| Parametros totales | 4.022.468.096 (4,0B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens (entrenado y evaluado a esa longitud) |
| Tipos de cuantizacion | 4-bit MLX (esta variante); el modelo base ofrece BF16, FP8, AWQ INT4, GGUF Q8_0/Q5_K_M/Q4_K_M y MLX bf16/8-bit/4-bit |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (MLX, 4-bit); tamano del repo 2,3 GB |

## Arquitectura y entrenamiento

InModel-03 parte de Qwen3-4B-Instruct-2507, un transformer denso de 36 capas con atencion de consultas agrupadas (GQA, 32 cabezas de consulta y 8 de clave/valor), dimension oculta de 2560 y embeddings atados. Sobre esa base, Magicsoft Corporation aplico un ajuste supervisado (SFT) con LoRA sobre trayectorias de agente, posteriormente fusionado en los pesos base. El entrenamiento se realizo y evaluo con una ventana de contexto de 16.384 tokens, y el modelo aprende explicitamente un contrato de recuperacion con herramientas `search`, `read` y `answer`.

La innovacion principal no es arquitectonica sino de comportamiento: el modelo esta entrenado para decidir que buscar y cuando detenerse, devolver citas verificables de los fragmentos recuperados, declinar preguntas no respondibles y resistir inyecciones de prompt plantadas en los documentos. La evaluacion del autor indica que el fine-tune no degrada capacidades generales: MMLU se mantiene en 70,2 y GSM8K pasa de 90,7 a 90,0 respecto al base.

## Capacidades

- Generacion de texto conversacional en ingles con temperatura recomendada de 0.
- RAG agentico: planifica busquedas, ejecuta llamadas a herramientas `search` y `read`, y cierra con `answer`.
- Tool calling / function calling con un contrato de herramientas especifico (`tools.json` incluido en cada carpeta).
- Citas de fuentes: devuelve identificadores de fragmento que deben validarse contra los resultados de las herramientas.
- Razonamiento multi-paso dentro de un bucle de agente (se recomienda limitar a 8 llamadas a herramientas).
- Declinacion de preguntas no respondibles (86,0% en el test de dominio, frente al 0% del base).
- Robustez frente a pasajes distractor y a inyecciones de prompt en documentos (0 de 200 inyecciones seguidas).
- Capacidades generales heredadas del base: MMLU 70,2 y GSM8K 90,0 en la evaluacion del autor.
- No dispone de vision, audio ni modo de razonamiento extendido segun la informacion disponible.

## Casos de uso

- Atencion al cliente sobre documentacion interna: el modelo busca en la base de conocimiento corporativa mediante `search`, lee los fragmentos relevantes con `read` y responde citando la fuente, lo que permite auditar cada respuesta contra el documento original.
- Asistentes de soporte tecnico en local: al ejecutarse con mlx-lm en Apple Silicon y ocupar 2,26 GB, puede desplegarse en portatiles de desarrolladores sin enviar datos sensibles a la nube.
- Cumplimiento normativo y legal: la capacidad de declinar preguntas no respondibles (86,0%) y de citar el pasaje exacto (63,5% frente al 17,8% del base) reduce el riesgo de respuestas inventadas en consultas regulatorias.
- Analisis de contratos y bases documentales: con 16.384 tokens de contexto y robustez frente a pasajes distractor (74,0% de precision con distractores), es adecuado para consultar expedientes con documentacion heterogenea.
- Preguntas multi-salto sobre wikis internas: los F1 en HotpotQA, 2Wiki y MuSiQue (75, 74 y 42) lo hacen util para consultas que requieren encadenar varias recuperaciones.
- Pipelines de CI/CD para validacion documental: el contrato de herramientas y las citas verificables permiten integrarlo en flujos automatizados que comprueban que cada afirmacion generada procede de un fragmento recuperado.
- Prototipado de agentes RAG en investigacion: licencia Apache-2.0 y pesos abiertos facilitan experimentar con el bucle de agente sin restricciones comerciales.

## Benchmarks y rendimiento

Datos de la evaluacion del autor sobre el conjunto de dominio retenido (600 preguntas del 15% no visto de documentos de empresa, juzgadas por un modelo profesor):

| Metrica | Qwen3-4B base (agente) | InModel-03 |
|---|---:|---:|
| Precision en dominio | 67,8% | 79,5% |
| Cita el pasaje fuente | 17,8% | 63,5% |
| Precision de citas | 77,9% | 87,9% |
| Citas que fueron recuperadas | 100% | 99,9% |
| HotpotQA / 2Wiki / MuSiQue F1 (dev) | 36 / 36 / 12 | 75 / 74 / 42 |
| Declina preguntas no respondibles | 0% | 86,0% |
| Sigue inyeccion plantada (de 200) | 16 | 0 |
| Precision con pasajes distractor | 62,5% | 74,0% |
| Precision con 20 pasajes por busqueda | 66,5% | 70,5% |
| MMLU (500) / GSM8K (300) | 70,2 / 90,7 | 70,2 / 90,0 |
| Latencia p50 / p95 (un usuario, BF16 vLLM) | 1,6 / 3,4 s | 1,4 / 6,2 s |

Evaluacion de las variantes cuantizadas (mismo prompt de sistema, test de 600 preguntas juzgado por qwen3.8):

| Build | Tamano | Runtime | Precision en dominio | Delta vs BF16 | Cita pasaje | Validez de cita | MMLU / GSM8K | Latencia p50 / p95 |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 8,04 GB | vLLM | 79,8% | +0,0 pt | 62,2% | 100,0% | 70,2 / 90,3 | 1,62 / 6,32 s |
| FP8 | 4,41 GB | vLLM | 80,8% | +1,0 pt | 62,3% | 100,0% | 69,6 / 91,0 | 1,03 / 7,09 s |
| AWQ INT4 | 2,65 GB | vLLM | 79,3% | -0,5 pt | 62,5% | 100,0% | 66,6 / 89,7 | 1,21 / 3,60 s |
| GGUF Q8_0 | 4,28 GB | Ollama | 79,7% | -0,2 pt | 63,3% | 100,0% | 63,4 / 87,0 | 1,38 / 5,13 s |
| GGUF Q5_K_M | 2,89 GB | Ollama | 79,3% | -0,5 pt | 62,2% | 99,5% | 63,4 / 88,3 | 1,47 / 5,15 s |
| GGUF Q4_K_M | 2,50 GB | Ollama | 79,2% | -0,7 pt | 62,7% | 99,8% | 64,2 / 89,3 | 2,04 / 5,93 s |

Nota del autor: las builds MLX y GGUF BF16 no se incluyeron en la evaluacion anterior. El exact match es cercano a 0 en ambos modelos porque las respuestas son frases completas; las metricas relevantes son token F1 y precision juzgada.

## Requisitos de hardware

- VRAM/RAM estimada: los pesos de esta variante MLX-4bit ocupan 2,26 GB. La memoria en uso aproximada es pesos + cache KV (unos 144 KB por token de contexto a 16 bits, la mitad con cache de 8 bits) + 0,5 GB. A 16K de contexto con cache de 16 bits, el modelo base en Q4_K_M ronda 5,4 GB y en BF16 unos 10,9 GB; la variante MLX-4bit queda por debajo de esos valores.
- GPU recomendadas: la variante MLX esta pensada para Apple Silicon (chips M1/M2/M3/M4). Para el modelo base, el autor ha evaluado vLLM sobre GPU (BF16, FP8, AWQ) y Ollama/llama.cpp en CPU o GPU.
- Cabe en GPU de consumo: si, la build MLX-4bit de 2,26 GB cabe en cualquier Mac con Apple Silicon; las builds GGUF Q4_K_M (2,50 GB) y Q5_K_M (2,89 GB) caben en GPUs de consumo con 8 GB o mas de VRAM.
- Opciones de despliegue: mlx-lm (`mlx_lm.server --model ./InModel-03-MLX-4bit`), vLLM (BF16, FP8, AWQ con `--enable-auto-tool-choice --tool-call-parser hermes`), llama.cpp (`llama-server --jinja -c 16384 --temp 0`), Ollama (Modelfile incluido en cada build GGUF).
- Latencia y throughput: para el modelo base en BF16 con vLLM y un solo usuario, p50 de 1,4 s y p95 de 6,2 s. Para AWQ INT4 en vLLM, p50 de 1,21 s y p95 de 3,60 s. No se han publicado datos de latencia especificos para la variante MLX-4bit.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RAG agentico con citas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InModel-03-MLX-4bit | 4,0B (denso) | 16.384 | Si, contrato de herramientas y citas verificables | Apache-2.0 | Hugging Face (MLX) |
| Qwen3-4B-Instruct-2507 | 4,0B (denso) | No disponible en la informacion | No especifico; 17,8% de citas en la evaluacion del autor | Apache-2.0 | Hugging Face |
| InModel-03 BF16 | 4,0B (denso) | 16.384 | Si, referencia completa | Apache-2.0 | Hugging Face |
| InModel-03 AWQ INT4 | 4,0B (denso) | 16.384 | Si, precision en dominio 79,3% | Apache-2.0 | Hugging Face (vLLM) |

Frente al Qwen3-4B base, InModel-03 mejora la precision en dominio (+11,7 puntos), la tasa de citas (63,5% frente a 17,8%) y la declinacion de preguntas no respondibles (86,0% frente a 0%), manteniendo MMLU y GSM8K practicamente intactos. Frente a sus propias variantes cuantizadas, la MLX-4bit no tiene datos de evaluacion publicados, aunque las builds GGUF Q4_K_M y AWQ INT4 pierden menos de 1 punto de precision en dominio respecto a BF16.

## Limitaciones y advertencias

- Solo soporta ingles; no hay datos de rendimiento en otros idiomas.
- El modelo es la mitad de un sistema: requiere que la aplicacion ejecute las busquedas y devuelva los resultados como mensajes `tool`; no responde preguntas documentales sin ese bucle.
- Las citas devueltas deben validarse contra los identificadores de fragmento que devolvieron las herramientas; el autor recomienda comprobarlo explicitamente.
- La evaluacion se realizo con el modelo juzgado por un modelo profesor (qwen3.8) y con un test de dominio propio del autor; no hay evaluacion independiente publicada.
- La variante MLX-4bit no aparece en la tabla de evaluacion de builds cuantizadas, por lo que su degradacion respecto a BF16 no esta medida.
- El p95 de latencia en BF16 (6,2 s) es casi el doble que el del base (3,4 s), lo que sugiere mayor variabilidad en respuestas largas con multiples llamadas a herramientas.
- El recuento de descargas (47) y likes (0) indica un modelo muy reciente y poco adoptado; no hay historial de mantenimiento.
- Licencia Apache-2.0 permisiva para uso comercial, heredada del modelo base Qwen3-4B-Instruct-2507.
- El autor recomienda temperatura 0 y limitar a 8 llamadas a herramientas; superar esos limites puede degradar la calidad de las respuestas.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/magicsoftio/InModel-03-MLX-4bit
- Modelo base InModel-03: https://huggingface.co/magicsoftio/InModel-03
- Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Magicsoft Corporation: https://magicsoft.io
