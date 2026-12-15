# cooler8/yejin-korean-8b-v3-Instruct9-GGUF

## Resumen

`yejin-korean-8b-v3-Instruct9-GGUF` es la distribucion en formato GGUF del modelo `yejin-korean-8b-v3-Instruct9`, una variante afinada para instrucciones en coreano del modelo base `yejin-korean-8b-v3-cpt2s20000-distill-qwen36-mixK5b-K5a-nsoup2-r128-nothink-v2`, publicado por el usuario `cooler8`. El modelo esta pensado para su uso con `llama.cpp` y ZeliDesk zLM, y se ofrece en dos cuantizaciones: Q4_K_M (4,40 GB) y Q8_0 (7,70 GB).

La arquitectura es Qwen3 con 7.241.740.288 parametros (7,24 B), 32 capas, dimension oculta 4096, 32 cabezas de atencion y 8 cabezas KV, con embeddings atados y una ventana de contexto de 4096 tokens. El tokenizador es un BPE a nivel de byte de 64K, con pre-tokenizador `exaone` en GGUF para preservar los IDs exactos de Hugging Face en coreano, ingles, codigo, digitos y URLs.

Su relevancia radica en que ofrece una build GGUF lista para produccion de un modelo coreano afinado con instrucciones, con plantilla de chat integrada y sin modo de razonamiento (etiquetas think vacias en el prefill). La licencia es Apache 2.0, igual que el modelo fuente. El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, y se creo el 15 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer denso, 32 capas, hidden 4096, 32 cabezas, 8 cabezas KV, embeddings atados) |
| Parametros totales | 7.241.740.288 (7,24 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | Q4_K_M y Q8_0 |
| Idiomas soportados | Coreano (`ko`); el tokenizador cubre tambien ingles, codigo y digitos |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (convertido desde el merge fp32 con `convert_hf_to_gguf.py` en bf16 y cuantizado con `llama-quantize`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 en configuracion densa: 32 capas transformer, dimension oculta 4096, 32 cabezas de atencion con 8 cabezas KV (GQA) y embeddings atados, para un total de 7,24 B de parametros. La ventana de contexto es de 4096 tokens.

El modelo base del que deriva esta build GGUF es `yejin-korean-8b-v3-cpt2s20000-distill-qwen36-mixK5b-K5a-nsoup2-r128-nothink-v2`, que segun su nombre combina continuacion de preentrenamiento (cpt2s20000), destilacion desde Qwen3.6, mezcla de datasets (mixK5b-K5a), fusion con souping (nsoup2), LoRA con rango 128 y un modo "nothink". La variante Instruct9 anade el ajuste de instrucciones. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

Una innovacion tecnica destacable es el tratamiento del tokenizador: el BPE de 64K a nivel de byte aisla cada digito antes de la regex a nivel de byte, y en GGUF se almacena con `tokenizer.ggml.pre = "exaone"` (que en `llama.cpp` corresponde a "split digits, then GPT-2 regex"). Esto reproduce exactamente los IDs de Hugging Face en coreano, ingles, codigo, digitos, URLs y tokens especiales de chat. La unica diferencia conocida es que simbolos numericos no decimales como `½` o `Ⅻ` se dividen de forma ligeramente distinta. El autor advierte explicitamente de no convertir este tokenizador con el pre-tokenizador `gpt-2`, ya que agrupa digitos y cambia los IDs de la mayoria de frases con numeros.

## Capacidades

- Generacion de texto conversacional en coreano, con plantilla de chat integrada en el GGUF (`<s><|user|>\n{system}\n\n{instruction}<|end|>\n<|assistant|>\n<think> </think>{response}<|end|>`).
- Modo de instrucciones (Instruct9) para seguir indicaciones del usuario y del sistema.
- Generacion sin razonamiento: el modelo se entreno sin modo "thinking" y el prefill de etiquetas think va vacio; la generacion se detiene en `<|end|>`.
- Cobertura del tokenizador para coreano, ingles, codigo, digitos y URLs, aunque el idioma declarado oficialmente es solo coreano.
- Compatibilidad con `llama.cpp` (CLI conversacional con `--jinja`) y con ZeliDesk zLM.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni razonamiento multi-paso.

## Casos de uso

- Asistente conversacional en coreano: el modelo puede mantener conversaciones multi-turno en coreano gracias a su plantilla de chat integrada y a la ventana de 4096 tokens, con un system prompt en coreano como el recomendado por el autor ("당신은 친절하고 정확한 한국어 AI 어시스턴트입니다.").
- Despliegue local en equipos de consumo: la cuantizacion Q4_K_M (4,40 GB) cabe en GPU de 6-8 GB, lo que permite ejecutar el asistente en portatiles o estaciones de trabajo con una RTX 3060/4060 o similar mediante `llama.cpp`.
- Procesamiento de texto coreano con numeros y URLs: el pre-tokenizador `exaone` preserva los IDs exactos en frases con digitos, direcciones web y codigo, lo que resulta adecuado para tareas de extraccion o normalizacion de texto coreano con referencias numericas.
- Generacion de codigo con comentarios o documentacion en coreano: el tokenizador cubre codigo y el modelo puede usarse para completar o explicar fragmentos en un entorno de desarrollo local con `llama-cli` o integrado via API compatible con endpoints.
- Prototipado de aplicaciones de IA en coreano: al ser Apache 2.0 y estar en GGUF, se puede integrar en prototipos y demos sin coste de licencia, usando `llama.cpp` o ZeliDesk zLM como motor de inferencia.
- Evaluacion comparativa de modelos coreanos: la disponibilidad de dos cuantizaciones (Q4_K_M y Q8_0) con SHA-256 publicados facilita reproducir experimentos de calidad y latencia en un mismo hardware.
- Fine-tuning posterior sobre el modelo base: al estar disponible el modelo fuente en Hugging Face, se puede partir de el para ajustes especificos en coreano y luego cuantizar a GGUF siguiendo el mismo procedimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M ocupa 4,40 GB en disco y el autor sugiere GPU de 6-8 GB; Q8_0 ocupa 7,70 GB y el autor sugiere 12-16 GB o mas.
- GPU recomendadas: para Q4_K_M, GPUs de 6-8 GB (por ejemplo RTX 3060, RTX 4060); para Q8_0, GPUs de 12-16 GB o superiores (por ejemplo RTX 4070 Ti, RTX 4080, A100, H100).
- Cabe en GPU de consumo: si, la cuantizacion Q4_K_M cabe en GPUs de 6-8 GB; la Q8_0 requiere GPU de gama alta o profesional.
- Opciones de despliegue: `llama.cpp` (con `llama-cli -cnv --jinja --reasoning off --reasoning-format none -c 4096 -n 1024 --temp 0.2 --repeat-penalty 1.05 -ngl 99`) y ZeliDesk zLM. El autor no menciona vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Ajustes recomendados por el autor: `--reasoning off` para que la plantilla anada el prefill vacio de etiquetas think (llama.cpp activa el razonamiento por defecto); `--reasoning-format none` para que la respuesta se emita como salida normal; penalizacion de repeticion de 1.05 (una penalizacion fuerte como 1.3 perjudica particulas y terminaciones del coreano).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de informacion sobre modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base del que deriva (`yejin-korean-8b-v3-cpt2s20000-distill-qwen36-mixK5b-K5a-nsoup2-r128-nothink-v2`) es la alternativa directa en formato Hugging Face, mientras que esta build GGUF anade la cuantizacion y la plantilla de chat para `llama.cpp`.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| yejin-korean-8b-v3-Instruct9-GGUF | 7,24 B | 4096 | Apache 2.0 | GGUF (Q4_K_M, Q8_0) |
| yejin-korean-8b-v3-cpt2s20000-distill-qwen36-mixK5b-K5a-nsoup2-r128-nothink-v2 | no disponible | no disponible | Apache 2.0 | Hugging Face (fp32/bf16) |

## Limitaciones y advertencias

- El modelo esta entrenado y declarado exclusivamente para coreano; su rendimiento en otros idiomas no esta documentado.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad frente a alternativas.
- El modelo se entreno sin modo de razonamiento; si se usa con el razonamiento activado por defecto en `llama.cpp`, la salida puede clasificarse como "reasoning" o comportarse de forma no prevista. Es necesario usar `--reasoning off` y `--reasoning-format none`.
- Una penalizacion de repeticion alta (por ejemplo 1.3) degrada particulas y terminaciones del coreano; el ajuste recomendado es 1.05.
- El tokenizador no debe convertirse con el pre-tokenizador `gpt-2`, ya que agrupa digitos y altera los IDs de la mayoria de frases con numeros.
- Diferencia conocida en el tokenizador: simbolos numericos no decimales como `½` o `Ⅻ` se dividen de forma ligeramente distinta en `llama.cpp`.
- La ventana de contexto es de 4096 tokens, limitada para documentos largos o conversaciones extensas.
- Riesgo de alucinacion no evaluado en la informacion disponible; como modelo de 7,24 B sin benchmarks publicados, conviene validar sus salidas en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo tiene 0 descargas y 0 likes en el Hub, lo que indica una ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face (build GGUF): https://huggingface.co/cooler8/yejin-korean-8b-v3-Instruct9-GGUF
- Modelo base: https://huggingface.co/cooler8/yejin-korean-8b-v3-cpt2s20000-distill-qwen36-mixK5b-K5a-nsoup2-r128-nothink-v2
