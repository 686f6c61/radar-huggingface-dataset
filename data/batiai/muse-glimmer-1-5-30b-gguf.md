# batiai/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GGUF es la coleccion de cuantizaciones GGUF del modelo multimodal Muse-Glimmer-1.5-30B, publicado por meta-models y cuantizado por BatiAI para su uso en llama.cpp y Ollama. El modelo base es un transformer denso de 29.800 millones de parametros (27.854.794.240 segun los metadatos del Hub) que procesa texto e imagen, con soporte de tool calling y modo de razonamiento mediante etiquetas think.

La relevancia de esta publicacion radica en que ofrece versiones cuantizadas listas para ejecucion local con vision, desde 11,1 GB (IQ3_XXS) hasta 21,8 GB (Q6_K), con el proyector multimodal tambien cuantizado a Q8_0 (2,0 GB) o BF16 (3,9 GB). BatiAI anade un imatrix calibrado con texto en coreano, codigo e ingles, validacion de cada cuantizacion con imagenes reales y pruebas de tool calling. Todo el paquete se distribuye bajo licencia Apache 2.0.

El modelo esta orientado a dos idiomas principalmente (coreano e ingles) y a entornos donde el despliegue on-device o en GPU de consumo es prioritario. Su tamano de 30B lo situa en la gama alta de modelos densos ejecutables con cuantizacion en estaciones de trabajo y Mac con 24 GB o mas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto e imagen) |
| Parametros totales | 29,8B (27.854.794.240 segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 32.768 tokens en la configuracion de ejemplo con llama-server (`-c 32768`) |
| Tipos de cuantizacion | IQ3_XXS, Q3_K_M, IQ4_XS, Q4_K_M, Q6_K; proyector en Q8_0 y BF16 |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 (heredada de meta-models/Muse-Glimmer-1.5-30B) |
| Formato de pesos | GGUF (llama.cpp), con archivo `mmproj-*.gguf` separado para vision |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 29,8B parametros con capacidad multimodal: procesa simultaneamente texto e imagen mediante un proyector multimodal cuya salida se adapta al espacio de tokens del modelo de lenguaje. Incluye un modo de razonamiento controlable mediante etiquetas think y un parser de llamadas a herramientas propio (tool calling), expuesto al usuario a traves de la plantilla de chat del modelo (`--jinja` en llama.cpp).

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO en el modelo base. La publicacion de BatiAI se limita al proceso de cuantizacion: genera las cuantizaciones directamente desde los pesos oficiales mediante un archivo imatrix calibrado con una mezcla de texto en coreano, codigo e ingles, lo que segun el autor permite preservar el rendimiento en coreano y programacion incluso en bits bajos. El proyector multimodal se cuantiza a Q8_0 (2,0 GB) para reducir el peso total, comparado con el proyector BF16 (3,9 GB), y el autor indica que ambos leen la imagen de prueba de forma identica.

## Capacidades

- Generacion de texto y razonamiento en coreano e ingles, con modo de razonamiento activable/modo normal mediante etiquetas think.
- Vision e image-text-to-text: descripcion de imagenes, transcripcion de documentos (validado con un recibo coreano convertido a tabla con 15 celdas correctas).
- Generacion de codigo: el autor prueba 8 problemas (intervalos, cache LRU, Dijkstra, parser de expresiones sin `eval`, programacion dinamica de monedas, extraccion de chosung coreano) con ejecucion y aserciones, obteniendo 8/8 en todas las cuantizaciones.
- Tool calling / function calling: soportado y verificado en llama.cpp y Ollama con llamadas reales.
- Capacidades de agentes y razonamiento multi-paso en la medida en que el modo think y el tool calling lo permiten.
- Capacidad multilingue limitada a coreano e ingles; el autor reporta entre 68,9% y 71,2% de caracteres Hangul en pruebas genericas en coreano y 0 caracteres Han/kana.
- Perfil conversacional (tag `conversational`).

## Casos de uso

- Documentos escaneados en coreano: transcripcion de recibos, facturas o formularios a tabla estructurada. El autor valida este escenario con un recibo de 4 filas y 15 celdas, con resultado correcto en todas las cuantizaciones probadas.
- Asistentes locales multilingues coreano-ingles en Mac o PC con GPU unica: la cuantizacion IQ4_XS (17,3 GB con vision) cabe en un Mac de 24 GB y en GPUs de 24 GB, ofreciendo conversacion con contexto de hasta 32.768 tokens.
- Generacion de codigo asistida en local con prompts en coreano: los 8 problemas de codigo de la bateria del autor se resuelven en todas las cuantizaciones, lo que lo hace adecuado para autocompletado y generacion de funciones en entornos sin conexion.
- Agentes con herramientas en local: la compatibilidad con tool calling y el modo think permiten construir flujos agenticos con llamadas a funciones desde llama.cpp u Ollama, por ejemplo consulta a bases locales y ejecucion de acciones sugeridas por imagen.
- Analisis de imagenes en tiempo real sin nube: verificacion de capturas de pantalla, lectura de etiquetas o control de calidad visual en pipelines locales donde no se permite enviar datos a servicios externos.
- Prototipado educativo o de investigacion sobre modelos multimodales: las cinco cuantizaciones documentadas (de IQ3_XXS a Q6_K) permiten ajustar el equilibrio entre calidad y huella de memoria en una misma GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. BatiAI publica unicamente pruebas internas de regresion, no comparables con benchmarks publicos:

| Metrica (autoria de BatiAI) | IQ3_XXS | Q3_K_M | IQ4_XS | Q4_K_M | Q6_K |
|---|---|---|---|---|---|
| Peso del modelo + vision Q8_0 | 13,2 GB (con mmproj Q8_0) | 15,7 GB | 17,3 GB | 19,0 GB | 23,8 GB |
| Coding smoke (8 problemas, greedy, con assert) | 8/8 | 8/8 | 8/8 | 8/8 | n.d. |
| Generacion `llama-bench tg128` (RTX 6000 Ada, offload completo) | 67,5 tok/s | 58,4 tok/s | 54,1 tok/s | 48,8 tok/s | 37,4 tok/s |
| Coreano (greedy) | 71,2% Hangul | 70,5% Hangul | 71,1% Hangul | 70,8% Hangul | 68,9% Hangul |
| Caracteres Han / kana | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | n.d. |
| Tool call (llama.cpp) | Correcto | Correcto | Correcto | Correcto | Correcto |
| Vision en Ollama | Correcto | Correcto | Correcto | Correcto | No probado |
| Recibo en coreano (15 celdas, con mmproj Q8_0 y BF16) | 15/15 correctas | n.d. | 15/15 correctas | n.d. | n.d. |

El autor indica que la prueba de codigo es una sola pasada greedy y no constituye un benchmark. Los numeros de velocidad son de `llama-bench tg128` con offload completo en una RTX 6000 Ada, no en Mac; BatiAI indica que no ha medido la velocidad en Mac.

## Requisitos de hardware

- VRAM estimada con vision incluida: 13,2 GB (IQ3_XXS + mmproj Q8_0), 15,7 GB (Q3_K_M), 17,3 GB (IQ4_XS), 19,0 GB (Q4_K_M) y 23,8 GB (Q6_K). Sin vision, los pesos solos ocupan entre 11,1 GB y 21,8 GB.
- Para anadir el proyector BF16 en lugar del Q8_0, sumar 1,9 GB adicionales (3,9 GB frente a 2,0 GB).
- GPU recomendadas: una RTX 6000 Ada (48 GB) es la plataforma usada por el autor para las pruebas de velocidad con offload completo. Cualquier GPU con 17-24 GB o mas (RTX 4090, RTX 3090, RTX A6000, A100, H100) puede ejecutar IQ4_XS o superiores con offload completo.
- GPU de consumo: IQ4_XS (17,3 GB con vision) cabe en una RTX 4090 de 24 GB; Q4_K_M (19,0 GB) tambien; IQ3_XXS (13,2 GB) cabe en GPUs de 16 GB tipo RTX 4080.
- Mac: el autor indica que IQ4_XS cabe en un Mac de 24 GB; IQ3_XXS (13,2 GB) es el mas cercano a un Mac de 16 GB, pero no cabe completo en memoria GPU y requiere offload parcial a CPU y contexto reducido.
- Opciones de despliegue: llama.cpp (`llama-server` con `--mmproj` y `--jinja`, ejemplo con `-c 32768`), Ollama 0.32.8 o superior (etiquetas `batiai/muse-glimmer-1.5:iQ3`, `:iq4`, `:q3`, `:q4`), y descarga via `hf download`.
- Throughput medido: entre 37,4 k y 67,5 tok/s en RTX 6000 Ada con offload completo segun cuantizacion (`llama-bench tg128`). No hay datos de latencia por peticion ni de rendimiento en Mac.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-GGUF (BatiAI) | 29,8B denso | 32.768 tokens (configuracion de ejemplo) | Si, proyector Q8_0/BF16 | Coreano, ingles | Apache 2.0 | GGUF en HF, Ollama |
| Muse-Glimmer-1.5-30B (oficial) | 29,8B denso | No disponible | Si | Coreano, ingles | Apache 2.0 | Pesos oficiales en HF |
| Ollama oficial `muse-glimmer:30b` | 29,8B denso | No disponible | Si | Coreano, ingles | Apache 2.0 | 18,2 GB (Q4_K_M + proyector), unica etiqueta |

No se dispone en la informacion proporcionada de modelos comparables de otros desarrolladores de tamano y capacidades equivalentes. La comparativa se limita a las variantes del propio modelo dentro del ecosistema Ollama.

## Limitaciones y advertencias

- Idiomas: solo coreano e ingles. No hay evidencia en la informacion disponible de rendimiento en castellano u otros idiomas; la prueba de salida en coreano muestra 0 caracteres Han o kana, pero no se reporta cobertura de otros alfabetos.
- Alucinacion: es un modelo de 30B denso cuantizado a 3-6 bits; no hay evaluaciones publicas de tasas de alucinacion. Las pruebas del autor son de regresion, no de fidelidad factual.
- Cuantizacion de baja precision: IQ3_XXS y Q3_K_M pierden algo de calidad frente a Q6_K (68,9% Hangul frente a 71,2% en IQ3_XXS), y no hay evaluaciones exhaustivas de tareas complejas en bits bajos.
- Vision: el autor indica que los proyectores Q8_0 y BF16 dan el mismo resultado en la prueba del recibo, pero solo se validaron dos cuantizaciones (IQ3_XXS e IQ4_XS) con ese testeo.
- Rendimiento en Mac: no medido por el autor; IQ3_XXS en Mac de 16 GB requerira offload parcial y contexto corto.
- Licencia: Apache 2.0 permite uso comercial, pero el autor remite ademas a la politica de uso de Meta (`USAGE_POLICY.md` del repositorio original), que puede imponer restricciones adicionales.
- Contexto: la longitud maxima de 32.768 tokens se deriva de la configuracion de ejemplo; no se documenta la ventana nativa del modelo base.
- Etiquetas think y tool calling requieren `--jinja` en llama.cpp para aplicar la plantilla de chat del modelo; sin esa opcion el comportamiento de herramientas y modo de razonamiento no estara disponible.
- Las cuantizaciones Q3_K_M, Q4_K_M y Q6_K no estan subidas a Hugging Face por defecto; el autor indica que se publican bajo peticion mediante Discusiones.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/batiai/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio de scripts de BatiAI: https://github.com/batiai/batiai-models/blob/main/scripts/dev/coding-smoke.py
- BatiAI: https://flow.bati.ai
- Ollama: `batiai/muse-glimmer-1.5` (etiquetas `:iq3`, `:q3`, `:iq4`, `:q4`)
