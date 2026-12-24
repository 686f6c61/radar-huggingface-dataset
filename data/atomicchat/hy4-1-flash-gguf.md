# AtomicChat/Hy4.1-flash-GGUF

## Resumen

AtomicChat/Hy4.1-flash-GGUF es una cuantizacion en formato GGUF para llama.cpp del modelo Tencent Hy4.1-flash, un modelo de lenguaje de aproximadamente 218.938 millones de parametros con arquitectura MoE. El trabajo lo publica el usuario AtomicChat bajo el nombre de build "AD-Q4-flat5", una cuantizacion mixta de precision que ocupa 133,42 GB en disco repartidos en dos archivos: los pesos del modelo principal (97,78 GB) y una tabla Engram independiente (35,64 GB) que se carga de forma obligatoria.

El lanzamiento es relevante porque ofrece una via de ejecucion local de un modelo frontera de ~219B parametros con una media de 4,875 bits por peso, algo impracticable en su version BF16 sin infraestructura de centro de datos. La cuantizacion mantiene una fidelidad medida frente a BF16 mediante `llama-perplexity`, con un KL medio de 0,437878 y un 86,995 % de coincidencia top-1 sobre 49.128 posiciones evaluadas.

Se publica como release textual (sin proyector de vision ni decodificador especulativo) y requiere llama.cpp b13681 o superior para reproducir la evaluacion del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (41 capas MoE), con tabla Engram separada |
| Parametros totales | 218.938.353.741 (~218,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; los ejemplos de uso emplean `-c 4096` |
| Tipos de cuantizacion | AD-Q4-flat5 (Q4_K en proyecciones gate y up de expertos enrutados; Q5_K en down; IQ4_NL para la tabla Engram); media de 4,875 bits por peso; etiqueta GGUF `Q4_K_M` |
| Idiomas soportados | no disponible (la evaluacion cubre texto multilingue, con armenio y arabe como mayoria de la muestra) |
| Licencia | tencent-hy-license (`license: other`) |
| Formato de pesos | GGUF (llama.cpp), dos particiones de archivo (`00001-of-00002`, `00002-of-00002`) |

## Arquitectura y entrenamiento

El modelo base, tencent/Hy4.1-flash, es un MoE de ~218,9B parametros organizado en 41 capas MoE. La model card de la cuantizacion solo aporta detalles del esquema de cuantizacion, no del diseno interno ni de los datos de entrenamiento del modelo original: no se indica el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. Si se documenta la presencia de una tabla Engram de 35,64 GB, cuantizada en IQ4_NL, que llama.cpp carga automaticamente al abrir la primera particion.

La innovacion tecnica del release es el esquema "AD-Q4-flat5": en lugar de aplicar un unico tipo de cuantizacion, se asigna Q4_K a las proyecciones gate y up de los expertos enrutados y Q5_K a las proyecciones down, conservando mayor precision en una de las tres matrices del experto. El resultado es una media de 4,875 bits por peso. La evaluacion de calidad frente al checkpoint BF16 se hizo con `llama-perplexity` sobre 8 x A100 80 GB usando la misma revision de llama.cpp (1d113fe) para ambas variantes, con 49.128 posiciones puntuadas en tres dominios (ocho ventanas de 4.096 tokens por muestra, 2.047 posiciones por ventana).

## Capacidades

- Generacion de texto conversacional con plantilla de chat Jinja y formato de razonamiento compatible con DeepSeek (`--reasoning-format deepseek`).
- Modo de razonamiento configurable: la plantilla nativa usa `high` por defecto y admite `no_think` via `chat_template_kwargs` para respuestas directas.
- Tool calling / function calling: verificado en 71 de 72 comprobaciones sinteticas en ingles, chino y ruso (6 escenarios con dos juegos de argumentos por idioma y modo de razonamiento).
- Uso en agentes: se evalua explicitamente sobre transcripciones de agentes, aunque es el dominio con mayor divergencia respecto a BF16.
- Generacion de codigo: incluida como dominio de evaluacion en la tabla de calidad frente a BF16.
- Capacidades multilingues: la muestra de evaluacion es multilingue, dominada por armenio y arabe; no se publica lista oficial de idiomas.
- Release solo texto: sin proyector de vision ni decodificador especulativo.

## Casos de uso

- Agentes con tool calling en produccion: el modelo paso 30/30 llamadas correctas con funciones y argumentos en modo `no_think` y 30/30 en modo `high`, lo que permite integrarlo como nodo de planificacion que invoca APIs mediante el `--jinja` de llama-server.
- Razonamiento matemático con modo directo: preguntas como "17 + 25" devuelven la respuesta con `reasoning_effort: no_think`, reduciendo el consumo de tokens frente al modo `high`, donde una respuesta observada requirio 195 tokens de finalizacion.
- Automatizacion de codigo en local: los 91,170 % de coincidencia top-1 en el dominio de codigo frente a BF16 hacen viable usarlo para completado y reescritura de codigo sin conexion a APIs externas.
- Analisis de texto multilingue (armenes, arabe, chino, ruso, ingles): los idiomas cubiertos en la evaluacion sugieren uso en procesamiento documental en esos scripts, con la cautela de la perdida de fidelidad medida en el dominio multilingue (KL medio 0,280283; acuerdo top-1 89,411 %).
- Despliegue en servidor con GPU y CPU split: el ejemplo oficial mantiene la tabla Engram en CPU (`-ot 'per_layer_token_embd[.]weight=CPU'`) y descarga el resto en GPU (`-ngl 99`), lo que permite ajustar el reparto segun memoria disponible.
- Chat conversacional con razonamiento trazable: el formato deepseek expone el bloque de razonamiento, util en asistentes que deben auditar el proceso de respuesta (dejando margen en `max_tokens`).
- Evaluacion comparativa de cuantizaciones: el repositorio sirve como referencia para medir el impacto de esquemas mixtos Q4_K/Q5_K frente a BF16 en un MoE grande, con SHA256SUMS y reproduccion exacta de la revision de llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). Lo unico publicado es la fidelidad de la cuantizacion frente al checkpoint BF16 evaluada con `llama-perplexity`:

| Muestra | Posiciones puntuadas | KL medio (menor es mejor) | Acuerdo top-1 |
|---|---:|---:|---:|
| Texto multilingue | 16.376 | 0,280283 | 89,411 % |
| Codigo | 16.376 | 0,175485 | 91,170 % |
| Transcripciones de agentes | 16.376 | 0,857866 | 80,404 % |
| **Las tres juntas** | **49.128** | **0,437878** | **86,995 %** |

En transcripciones de agentes, la mediana de KL fue 0,0098 con un percentil 99 de 13,89: la distribucion tiene cola larga y es el dominio mas sensible a la cuantizacion.

Tool calls (72 comprobaciones sinteticas en ingles, chino y ruso):

| Modo | Funcion y argumentos correctos | Respuesta correcta sin llamada | Total |
|---|---:|---:|---:|
| `no_think` | 30/30 | 6/6 | 36/36 |
| `high` | 30/30 | 5/6 | 35/36 |

El unico fallo se produjo en una respuesta en chino en modo `high` que agoto el limite de 192 tokens (decodificacion greedy con la plantilla de chat de Tencent).

## Requisitos de hardware

- Turismo de memoria en disco: 133,42 GB en dos archivos (97,78 GB de pesos del modelo + 35,64 GB de tabla Engram). Hay que anadir KV cache y buffers de ejecucion.
- VRAM estimada: no disponible de forma explicita; el autor confirma que el ejemplo con `-ngl 99` necesita "memoria suficiente" y evalua la calidad sobre 8 x A100 80 GB. Con la tabla Engram desplazada a CPU, el reparto alternativo depende de cuantas capas se descarguen en GPU.
- GPU recomendadas: 8 x A100 80 GB es la configuracion usada para la evaluacion; no se recomienda ningun modelo concreto para inferencia fuera de esa referencia.
- GPU de consumo: no cabe en ninguna GPU consumer actual (el tamano del checkpoint supera ampliamente los 24 GB de una RTX 4090), ni siquiera con el reparto de Engram en CPU.
- Opciones de despliegue: llama.cpp (revision b13681, la usada en la evaluacion), con `llama-server`; compatible con el endpoint OpenAI (`/v1/chat/completions`). El ejemplo no menciona otras opciones.
- Parametros de ejecucion del ejemplo: `-ngl 99 -ot 'per_layer_token_embd[.]weight=CPU' -c 4096 -np 1 --jinja --reasoning-format deepseek --temp 0.9 --top-p 1.0 --top-k 0`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| AtomicChat/Hy4.1-flash-GGUF (este) | ~218,9B | no disponible | GGUF AD-Q4-flat5, 133,42 GB | tencent-hy-license | Cuantizacion mixta Q4_K/Q5_K, solo texto |
| tencent/Hy4.1-flash (modelo base) | ~218,9B | no disponible | BF16 (safetensors) | tencent-hy-license | Referencia de calidad y precision completa |
| Otros GGUF de AtomicChat (p. ej. DeepSeek-V4.1-Flash-1017-Uncensored-DwarfStar-GGUF, DeepSeek-V4-Flash-0731-GGUF) | no disponible | no disponible | GGUF | no disponible | Misma tienda, familias distintas de modelos frontera; no comparable en tamano |

No hay datos publicados en la informacion disponible para comparar rendimiento con alternativas de la misma categoria en el mismo rango de parametros.

## Limitaciones y advertencias

- Es un release solo texto: no hay proyector de vision ni decodificador especulativo, pese a existir en el modelo original (segun se indica en la model card).
- Peligro de desalineacion con BF16 en dominios de agente: 80,404 % de acuerdo top-1 y un KL medio de 0,857866, con percentil 99 de 13,89. No se recomienda sustituir una ejecucion BF16 en flujos de agentes sin validacion propia.
- La tabla Engram es obligatoria: es imprescindible descargar las dos particiones y mantener sus nombres; abrir solo la primera no funciona.
- Obligacion de usar la version exacta de llama.cpp: la model card fija b13681 y la revision 1d113fe para las mediciones; versiones distintas pueden alterar los resultados.
- Modo de razonamiento por defecto: la plantilla nativa fija `high`, con el coste de tokens que conlleva (195 tokens de finalizacion en una respuesta de "000247"); hay que activar `no_think` y ajustar `max_tokens` en consecuencia.
- Un fallo de tool calling observado en chino bajo modo `high` por agotar el limite de 192 tokens.
- Sesgos: no se publica informacion sobre sesgos en ninguna parte del material disponible.
- Idiomas: la muestra multilingue esta fuertemente sesgada a armenio y arabe; no hay lista oficial de idiomas soportados, asi que el rendimiento en otros idiomas no esta verificado.
- Licencia: tencent-hy-license con `license: other`; las condiciones exactas no vienen detalladas en la informacion proporcionada, por lo que hay que consultar el archivo LICENSE antes de un uso comercial.
- Capacidad de contexto: no se documenta longitud de contexto del modelo; el ejemplo usa 4.096 tokens, y la evaluacion mide ventanas de 4.096, lo que no permite asumir ventanas mayores.
- Repositorio con 0 descargas y 2 likes en el momento de la consulta: es un lanzamiento muy reciente sin verificacion independiente de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AtomicChat/Hy4.1-flash-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash (revision e08355106a4203e212bc512c809912a28d2509ff)
- Perfil del autor en Hugging Face: https://huggingface.co/AtomicChat
- Listado de modelos del autor: https://huggingface.co/AtomicChat/models
- Aplicacion Atomic Chat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X / Twitter: https://x.com/atomic_chat_hq
- llama.cpp b13681: https://github.com/ggml-org/llama.cpp/releases/tag/b13681
- Revision de llama.cpp usada en la evaluacion: https://github.com/ggml-org/llama.cpp/tree/1d113fe07aaf9ab8cd2348b386df10c6df711374
- Sumas de verificacion: https://huggingface.co/AtomicChat/Hy4.1-flash-GGUF/resolve/main/SHA256SUMS
