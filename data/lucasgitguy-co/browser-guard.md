# Lucasgitguy-co/browser-guard

## Resumen

Browser Guard es un conjunto de clasificadores de texto pequenos, desarrollados por Lucasgitguy-co, disenados para ejecutarse en local sobre CPU y servir como capa de seguridad y privacidad en un navegador. El paquete incluye dos modelos principales: `url_cleaner`, que clasifica cada parametro de consulta de una URL como `functional` o `tracking_or_fingerprint` para limpiar enlaces antes de cargarlos, e `injection_guard`, que etiqueta texto de paginas o de herramientas MCP como `benign` o `prompt_injection` antes de que lo lea un LLM local. Se distribuyen en formato ONNX (FP32 e INT8 dinamico) y en pesos PyTorch safetensors para reentrenamiento.

Ambos modelos parten de la familia Ettin de JHU CLSP (encoder ModernBERT): `url_cleaner` se basa en `ettin-encoder-32m` e `injection_guard` en `ettin-encoder-17m`. Al ser encoders de 17 y 32 millones de parametros con contexto de 512 tokens, el coste de inferencia es minimo y permiten despliegue en CPU sin GPU. El repositorio incluye ademas variantes experimentales (`injection_guard_v2` y `page_guard`) que, segun la model card, no superaron sus criterios de validacion.

La relevancia actual radica en su enfoque de privacidad y seguridad de agentes: eliminan parametros de seguimiento que no aparecen en listas de bloqueo estaticas (como `zx_clk`) y neutralizan inyecciones de prompt en contenido web o en herramientas MCP sin recurrir a servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo ModernBERT (Ettin) para clasificacion de secuencias |
| Parametros totales | 32M (`url_cleaner`, base `ettin-encoder-32m`); 17M (`injection_guard`, base `ettin-encoder-17m`) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (ventana de scoring); 128 tokens para la parte de URL en `url_cleaner` |
| Tipos de cuantizacion | FP32 e INT8 dinamico (ONNX); pesos PyTorch safetensors en FP32 |
| Idiomas soportados | Ingles (en) y neerlandes (nl) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17) y safetensors (PyTorch) |

## Arquitectura y entrenamiento

Los dos modelos son clasificadores de secuencias basados en encoders Ettin (ModernBERT) de JHU CLSP: `url_cleaner` parte de `ettin-encoder-32m` y `injection_guard` de `ettin-encoder-17m`. Se exportan a ONNX (opset 17) con entradas `input_ids` y `attention_mask` y salida `logits` de dos clases. `url_cleaner` recibe una entrada construida por `train.py`/`guard.ts` con el formato `[CLS] "[URL] <url, primeros 200 caracteres>" " [PARAM] <clave>=<valor, primeros 60 caracteres>" [SEP]`, recortando solo la parte de URL si no cabe en 128 tokens.

El autor menciona los datasets `Lucasgitguy-co/browser-guard-data`, `perplexity-ai/browsesafe-bench` y `phreshphish/phreshphish` como fuentes de datos de entrenamiento y evaluacion. La model card no detalla el numero total de tokens, la composicion exacta del dataset ni si se aplico RLHF o DPO; al tratarse de clasificadores de texto, el entrenamiento es de tipo supervisado por etiquetas. El repositorio incluye un `eval_report.json` con las puntuaciones en FP32 e INT8, y se indica que los conjuntos "real" fueron escritos a mano y nunca se usaron en entrenamiento.

## Capacidades

- Clasificacion binaria de parametros de URL (`functional` frente a `tracking_or_fingerprint`) con puntuacion por parametro.
- Limpieza de URLs eliminando parametros de seguimiento o fingerprinting por encima de un umbral configurable (`guard.json`), incluso si no estan en listas de bloqueo.
- Clasificacion binaria de texto de paginas o de herramientas MCP (`benign` frente a `prompt_injection`).
- Saneamiento de texto por ventanas de hasta 512 tokens, con re-puntuacion linea a linea para reemplazar solo el fragmento inyectado.
- Deteccion de inyecciones de prompt en HTML, README y flujos de herramientas MCP antes de pasar contenido a un LLM local.
- Ejecucion en CPU mediante ONNX Runtime en Node (TypeScript `guard.ts`) o Python.
- Soporte multilingue limitado a ingles y neerlandes.
- Uso como componente en proyectos como Archium, Xiao y Hillium.

## Casos de uso

- Privacidad en navegador: limpieza de URLs al cargar paginas para eliminar parametros `gclid`, `utm_*` o parametros desconocidos como `zx_clk` mediante clasificacion contextual.
- Proteccion de agentes LLM: saneamiento del texto de paginas o de resultados de herramientas MCP antes de que los lea un modelo local, reduciendo ataques de inyeccion de prompt.
- Extensiones de navegador o clientes desktop: inferencia en CPU local sin enviar URLs ni contenido a servidores externos.
- Pipelines de ingestion documental: filtrado de contenido enriquecido con instrucciones ocultas (por ejemplo comentarios HTML) antes de alimentar un RAG.
- Analisis de enlaces en sistemas de soporte: normalizacion de URLs compartidas por usuarios para eliminar metadatos de seguimiento antes de almacenarlas o registrarlas.
- Prototipado y seguridad de bajo coste: modelos de 16-31 MB cuantizados en INT8 que caben en cualquier entorno Node 22.18+ o Python con ONNX Runtime, adecuados para CI o entornos sin GPU.
- Investigacion en seguridad: base para estudios sobre clasificacion de parametros de tracking e inyecciones de prompt con datasets propios, reentrenando los pesos safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks tabulados en la informacion disponible. La model card indica que existe un `eval_report.json` con los scores de FP32 e INT8 y que los conjuntos "real" fueron escritos a mano y no se usaron en entrenamiento, pero no se incluian cifras concretas en la informacion proporcionada.

## Requisitos de hardware

- Inferencia en CPU con ONNX Runtime: es el modo previsto de despliegue; no requiere GPU.
- Tamano de los artefactos: `url_cleaner.onnx` 122 MB (FP32) y 31 MB (INT8); `injection_guard.onnx` 65 MB (FP32) y 16 MB (INT8).
- VRAM estimada: el repo ocupa 0.8 GB en total con ambos modelos, tokenizers y pesos PyTorch; cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) si se quiere acelerar, aunque no es necesario.
- Aceleracion opcional via `providers` de ONNX Runtime (CPUExecutionProvider por defecto; se puede sustituir por CUDA o CoreML).
- Despliegue en Node 22.18+ usando `guard.ts` (TypeScript erasable, sin paso de build, con `npm ci`) o en Python con `onnxruntime` y `transformers`.
- Latencia y throughput: no disponibles en la informacion proporcionada, aunque por tamano de modelo y ejecucion en CPU se esperan tiempos de milisegundos por parametro o ventana.
- No se recomienda servirlo con vLLM, TGI ni llama.cpp: es un modelo ONNX de clasificacion, no un modelo generativo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Browser Guard (`url_cleaner` + `injection_guard`) | 32M + 17M | 512 tokens | Clasificacion de parametros URL y de inyecciones de prompt | Apache 2.0 | Hugging Face (ONNX + safetensors) |
| `jhu-clsp/ettin-encoder-32m` (base) | 32M | 512 tokens | Encoder general multilingue, sin finetuning especifico | Apache 2.0 | Hugging Face |
| `jhu-clsp/ettin-encoder-17m` (base) | 17M | 512 tokens | Encoder general multilingue, sin finetuning especifico | Apache 2.0 | Hugging Face |
| Clasificadores de phishing / tracking genericos | no disponible | no disponible | Clasificacion binaria de URLs o contenido | variable | no disponible en la informacion |

## Limitaciones y advertencias

- Solo soporta ingles y neerlandes; el comportamiento en otros idiomas no esta garantizado.
- La cobertura de deteccion depende de umbrales fijados en `guard.json`; un umbral incorrecto puede causar falsos positivos (romper URLs funcionales) o falsos negativos (dejar pasar tracking o inyecciones).
- El autor declara que `injection_guard_v2` no supero su criterio de recall y que `page_guard` (phishing) fallo su gate: no deben considerarse aptos para produccion.
- Riesgo de falso negativo en inyecciones de prompt novedosas o disenadas para evadir clasificadores.
- Modelos de 17M y 32M parametros con conocimiento limitado; no sustituyen a un analisis de seguridad completo.
- La entrada de `url_cleaner` requiere exactamente el formato `[CLS] "[URL] ..." " [PARAM] ..." [SEP]` construido por `train.py` o `guard.ts`; usar otro formato degrada el rendimiento.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos de los datasets de entrenamiento y de los modelos base Ettin.
- El autor indica que el proyecto esta pensado para Archium y otros proyectos personales; el soporte y mantenimiento no estan garantizados.
- Advertencia practica: la cuantizacion INT8 puede alterar las puntuaciones respecto a FP32; debe revalidarse el umbral con `eval_report.json`.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/browser-guard
- Repo con codigo, datos y `guard.ts`: https://github.com/Gitguy268/browser-guard
- Proyecto Archium: https://github.com/Gitguy268/archium
- PR #15 de Archium: https://github.com/Gitguy268/archium/pull/15
- Modelo base `ettin-encoder-32m`: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Modelo base `ettin-encoder-17m`: https://huggingface.co/jhu-clsp/ettin-encoder-17m
- Dataset Browser Guard Data: https://huggingface.co/datasets/Lucasgitguy-co/browser-guard
- Dataset BrowseSafe Bench: https://huggingface.co/datasets/perplexity-ai/browsesafe-bench
- Dataset PhreshPhish: https://huggingface.co/datasets/phreshphish/phreshphish
- Proyecto Xiao: https://github.com/Gitguy268/xiao
- Proyecto Hillium: https://github.com/Gitguy268/hillium
