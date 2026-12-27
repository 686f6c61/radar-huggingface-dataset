# asoba/nehanda-v4-GGUF

## Resumen

Nehanda v4 27B — GGUF es la distribucion cuantizada en formato GGUF del modelo Nehanda v4 27B, desarrollado por Asoba sobre la base Qwen/Qwen3.6-27B y afinado mediante un adaptador LoRA PEFT (OpenResearcher) entrenado con SFT y DPO y orientado a "epistemic alignment". El resultado es un checkpoint multimodal (texto e imagen) de 27.000 millones de parametros en BF16, con torre de vision heredada de v3, que Asoba publica ahora en dos niveles de cuantizacion (Q4_K_M y Q3_K_L) mas un proyector de vision `mmproj` listo para llama.cpp.

El interes inmediato de esta ficha es que el repositorio GGUF permite ejecutar el modelo en equipos con 12 GB de VRAM (nivel Q4_K_M con offload parcial) o incluso en portatiles de 16 GiB de memoria unificada (Q3_K_L), sin renunciar a la torre de vision cuando se necesita. El proyecto se posiciona en la interseccion de tres tendencias: modelos de 27B con vision utilizable en local, adaptadores LoRA faciles de mezclar y publicar, y tecnicas de "epistemic alignment" orientadas a reducir respuestas seguras en premisas falsas.

Conviene senalar que el autor documenta un pipeline muy cuidado de procedencia (hashes SHA-256, versiones fijadas de Unsloth 2026.8.18, transformers 5.5.0, torch 2.10.0 y llama.cpp b13171) y que el modelo declara compatibilidad con endpoints conversacionales. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales significativas, aunque el modelo base Qwen/Qwen3.6-27B tiene su propia licencia que debe verificarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (metadato GGUF `general.architecture=qwen35`, 64 bloques) con torre de vision CLIP y proyector `qwen3vl_merger` (27 bloques de vision) |
| Parametros totales | 27B (etiqueta de tamano del GGUF; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible en la informacion proporcionada; la plantilla de chat va incrustada y el ejemplo de uso emplea `-c 4096` |
| Tipos de cuantizacion | Q4_K_M (16,74 GB), Q3_K_L (14,73 GB); el checkpoint BF16 fusionado completo (54,71 GB, 12 shards) esta disponible como fuente |
| Idiomas soportados | ingles (segun `language: [en]` de la model card); no disponible dato adicional |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) + `mmproj` GGUF para vision; el adaptador fuente esta en safetensors PEFT y el checkpoint fusionado en BF16 safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27B derivado de Qwen/Qwen3.6-27B, con 64 bloques y una torre de vision CLIP con proyector `qwen3vl_merger` (27 bloques de vision) heredada del checkpoint v3. La cadena de construccion es: base v3 BF16 (`asoba/nehanda-v3-27b`) -> fusion del adaptador LoRA PEFT (`asoba/nehanda-v4-27B`) -> checkpoint BF16 fusionado de 54,7 GB en 12 shards con coincidencia exacta del conjunto de claves frente a v3 (1.184 claves) y torre de vision retenida -> exportacion a GGUF con llama.cpp b13171 incluido en Unsloth, cuantizando a `q4_k_m` y `q3_k_l`.

El entrenamiento del adaptador se realizo con Unsloth 2026.8.18, transformers 5.5.0 y torch 2.10.0+cu128, combinando SFT y DPO y con una componente etiquetada como "epistemic-alignment". La model card tambien menciona tags `rag`, `research` y `vision-language`, lo que sugiere que el ajuste se orienta a tareas de investigacion con recuperacion y a robustez ante premisas falsas; el autor indica que se verifico el comportamiento ante premisas falsas en la traza de razonamiento muestreada. No se publican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni la receta exacta de RLHF/DPO.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat incrustada en el GGUF.
- Comprension de imagenes mediante el proyector `mmproj` (CLIP), activable solo cuando se envian imagenes.
- Razonamiento con modo de pensamiento: la model card menciona trazas de razonamiento y el ejemplo desactiva el modo thinking con `-st`.
- Manejo de premisas falsas: se documenta como caracteristica entrenada ("epistemic alignment") y verificada en la traza de muestreo.
- Aplicaciones de investigacion asistida y RAG, segun los tags `rag` y `research`.
- Compatibilidad con endpoints conversacionales (tag `endpoints_compatible`).
- No consta soporte explicito de tool calling ni de function calling en la informacion disponible.
- No consta modo de agente multi-paso en la informacion disponible.

## Casos de uso

- Investigacion asistida con RAG en ingles: el modelo etiqueta `rag` y `research` junto con la capacidad de modo thinking permiten montar un pipeline de preguntas y respuestas sobre corpus tecnicos con citas, usando el `mmproj` cuando el corpus incluye figuras o capturas.
- Analisis de documentos con imagenes en entornos con GPU de gama media: gracias a Q4_K_M (~16,7 GB) y al proyector opcional, se pueden procesar facturas, pantallazos o graficos en un host con 12 GB de VRAM y offload parcial.
- Deteccion de premisas falsas en atencion tecnica: la componente de epistemic alignment y el modo thinking facilitan que el modelo corrija supuestos erroneos del usuario antes de responder, reduciendo respuestas plausibles pero incorrectas.
- Despliegue local en portatiles de 16 GiB de memoria unificada: la variante Q3_K_L (14,7 GB) esta pensada por el autor para equipos de esa clase, lo que permite ejecutar un 27B en local sin GPU dedicada de gama alta.
- Evaluacion de alineacion y estudios academicos: la procedencia detallada (hashes, versiones fijadas, coincidencia de 1.184 claves con v3) proporciona una base reproducible para comparar SFT frente a DPO frente a epistemic alignment, siempre con el fin de justificar decisiones de entrenamiento.
- Prototipado de asistentes conversacionales en ingles con `llama.cpp` o Whisper-style wrappers: la plantilla de chat incrustada y la compatibilidad con endpoints simplifican integrar el modelo en backends compatibles con OpenAI en un servidor modesto.
- Generacion de respuestas visuales accesibles: el proyector CLIP permite describir imagenes y responder preguntas visuales sin depender de un modelo de vision externo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta validacion cualitativa (respuestas correctas en prompt con grounding en ambas cuantizaciones, manejo de premisa falsa en la traza de razonamiento, y salida distinta de la cuantizacion v3 genuina, lo que confirma la aplicacion del adaptador).

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: ~16,7 GB de pesos; con 12 GB de VRAM el modelo requiere offload de capas a RAM/CPU, segun la propia model card (ejemplo "GPU-offloaded hosts with ~12 GB VRAM").
- VRAM estimada en Q3_K_L: ~14,7 GB de pesos; el autor lo recomienda para portatiles de 16 GiB de memoria unificada con contexto modesto.
- Proyector `mmproj` adicional de ~931 MB solo cuando se usan imagenes; no necesita estar residente en inferencia texto.
- Checkpoint BF16 completo (54,7 GB): requiere hosts con mas de 48 GB de memoria.
- GPU recomendadas: no disponibles de forma explicita en la informacion proporcionada; por tamano, encaja en GPUs de 24 GB o mas (A5000, L40S, RTX 4090 con Q4_K_M) y en H100/A100 sin cuantizar.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y en GPUs de 16 GB con cuantizacion Q3_K_L y contexto reducido; no en GPUs de 8-12 GB sin offload.
- Opciones de despliegue: llama.cpp (probado con b13171; ejemplo `llama-cli -m ... -st -c 4096 --temp 0` y `--mmproj` para imagenes), y cualquier backend compatible con GGUF (Ollama, llama-cpp-python, LM Studio). Compatible con endpoints conversacionales segun el tag.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| asoba/nehanda-v4-GGUF | 27B | no disponible | Si (mmproj CLIP) | Apache 2.0 | GGUF + fuente PEFT | Version cuantizada del v4, derivada de Qwen/Qwen3.6-27B |
| asoba/nehanda-v4-27B | 27B | no disponible | Si (torre heredada) | Apache 2.0 | LoRA PEFT sobre v3 | Repositorio fuente del adaptador |
| asoba/nehanda-v3-27b | 27B | no disponible | Si | Apache 2.0 | BF16 12 shards | Base sobre la que se fusiona el adaptador v4 |
| Qwen/Qwen3.6-27B | 27B (sin verificar) | no disponible | no disponible | propia del autor (no detallada) | safetensors | Modelo base declarado |

Los modelos comparables dentro de la propia familia son los unicos documentados en la informacion proporcionada; no hay datos de benchmarks ni tamaño de contexto de los modelos Qwen de la misma gama con los que comparar objetivamente.

## Limitaciones y advertencias

- Solo se declara ingles como idioma soportado (`language: [en]`); no hay garantia de calidad multilingue.
- No se publican benchmarks cuantitativos, por lo que las afirmaciones de rendimiento son cualitativas y limitadas a la validacion del autor.
- Riesgo de alucinacion: aunque el modelo entrena "epistemic alignment" para premisas falsas, no hay datos cuantitativos de tasa de alucinacion en la informacion disponible.
- La cuantizacion Q3_K_L introduce perdida de calidad adicional; el autor la recomienda solo para equipos con memoria limitada y contexto modesto.
- El modelo hereda la licencia y posibles restricciones del base Qwen/Qwen3.6-27B, que deben verificarse antes de uso comercial a pesar de que el repositorio GGUF figura como Apache 2.0.
- El recuento de parametros esta "sin verificar" segun la propia plataforma y los 27B son una etiqueta de tamano; no inferir VRAM a partir de ese dato sin medir.
- El modo thinking implica trazas de razonamiento mas largas que consumen contexto y latencia; en modelos con contexto corto conviene desactivarlo (`-st`).
- El proyector de vision (`mmproj`) es necesario para entrada de imagenes y ocupa VRAM adicional; no cargarlo si solo se usa texto.
- No consta soporte de tool calling, function calling ni agentes multi-paso; si el caso de uso los requiere, habra que implementarlos en la capa de aplicacion.
- La plantilla de chat esta incrustada en el GGUF; versiones antiguas del backend podrian no interpretarla correctamente (se recomienda llama.cpp b13171 o posterior).
- El repositorio GGUF no incluye la version BF16 como fichero individual: para hosts con mas de 48 GB hay que acudir a `asoba/nehanda-v4-27B`.

## Enlaces

- Repositorio GGUF: https://huggingface.co/asoba/nehanda-v4-GGUF
- Repositorio fuente del adaptador (v4 27B): https://huggingface.co/asoba/nehanda-v4-27B
- Modelo base v3 (BF16): https://huggingface.co/asoba/nehanda-v3-27b
- Modelo base declarado: https://huggingface.co/Qwen/Qwen3.6-27B
- Homepage: https://asoba.co
- Substack: https://asobapowerbrief.substack.com/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Unsloth (herramienta de exportacion GGUF): https://github.com/unslothai/unsloth
- llama.cpp (backend de inferencia): https://github.com/ggml-org/llama.cpp
