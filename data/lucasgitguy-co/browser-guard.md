# Lucasgitguy-co/browser-guard

## Resumen

Browser Guard es un conjunto de dos clasificadores de texto de muy pequeño tamano desarrollados por Lucasgitguy-co, pensados para ejecutarse localmente en la CPU de un navegador de privacidad. El primero, `url_cleaner`, clasifica cada parametro de consulta de una URL como `functional` o `tracking_or_fingerprint`, de modo que el navegador pueda eliminar parametros de seguimiento sin depender de listas estaticas. El segundo, `injection_guard`, clasifica texto de paginas o de herramientas MCP como `benign` o `prompt_injection` antes de que un LLM local lo procese.

Ambos modelos derivan de la familia Ettin de codificadores ModernBERT: `url_cleaner` se afina sobre `jhu-clsp/ettin-encoder-32m` e `injection_guard` sobre `jhu-clsp/ettin-encoder-17m`. Se distribuyen en formato ONNX (FP32 e INT8 dinamico) para inferencia en CPU mediante ONNX Runtime, con pesos PyTorch (`ModernBertForSequenceClassification`) incluidos para reentrenamiento. El repositorio ocupa 0,4 GB y la licencia es Apache 2.0.

Su relevancia practica reside en el enfoque: en lugar de mantener blocklists, el modelo decide a partir del contexto de la URL o del texto, lo que le permite eliminar parametros desconocidos (por ejemplo `zx_clk`) y detectar inyecciones de prompt en lineas concretas de una pagina. Estan disenados para integrarse en Archium, un navegador de privacidad, y son reutilizables en herramientas como Xiao o Hillium. Los idiomas declarados son ingles y neerlandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), `ModernBertForSequenceClassification` |
| Parametros totales | `url_cleaner`: 32M (base ettin-encoder-32m); `injection_guard`: 17M (base ettin-encoder-17m) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens para `injection_guard`; `url_cleaner` 128 tokens (URL truncada a 200 chars, parametro a 60 chars) |
| Tipos de cuantizacion | FP32 e INT8 dinamico (ONNX) |
| Idiomas soportados | en, nl |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17), safetensors (PyTorch) |

## Arquitectura y entrenamiento

Ambos modelos son codificadores ModernBERT afinados para clasificacion de secuencias. `url_cleaner` parte de `ettin-encoder-32m` y recibe una entrada con formato especifico: `[CLS] "[URL] <url, primeros 200 chars>" " [PARAM] <clave>=<valor, primeros 60 chars>" [SEP]`, truncando solo la parte de la URL si no cabe en 128 tokens. `injection_guard` parte de `ettin-encoder-17m` y procesa ventanas de hasta 512 tokens cortadas en saltos de linea. El dataset de entrenamiento es `Lucasgitguy-co/browser-guard-data`; la model card no detalla el numero de tokens ni la composicion exacta del dataset, ni si hubo RLHF o DPO (no disponible).

La innovacion principal es el uso de un umbral de decision calibrado en `guard.json` (0,5 para el limpiador de URL, el valor mas bajo que elimina como maximo un parametro funcional en el conjunto de desarrollo) y una estrategia de saneamiento por lineas: `sanitize` puntua ventanas completas y, si una ventana se marca, vuelve a puntuar cada linea para reemplazar solo la parte inyectada. El codigo de construccion de datos y el wrapper TypeScript `guard.ts` estan en el repositorio de GitHub del autor.

## Capacidades

- Clasificacion de parametros de URL en `functional` o `tracking_or_fingerprint`, incluyendo parametros no presentes en blocklists.
- Clasificacion de texto de pagina o de herramientas MCP en `benign` o `prompt_injection`.
- Saneamiento selectivo por lineas: reemplaza solo la linea inyectada con el marcador `[removed by the browser guard: possible prompt injection]`.
- Ejecucion en CPU mediante ONNX Runtime, en Node (TypeScript) o Python.
- Inferencia por lotes de ventanas de hasta 512 tokens.
- Soporte multilingue limitado a ingles y neerlandes.
- No dispone de tool calling, agentes, vision, audio ni modo de razonamiento; es exclusivamente un clasificador.

## Casos de uso

- Limpieza de URLs en un navegador de privacidad: `cleanUrl` elimina parametros de seguimiento (por ejemplo `gclid`, `utm_source`, `zx_clk`) manteniendo los funcionales (`sort`, `v`, `t`), lo que reduce el fingerprinting sin romper la navegacion.
- Proteccion de parametros de autenticacion OAuth: el modelo conserva `client_id`, `redirect_uri`, `state` y `code_challenge` en flujos OAuth2, evitando que una limpieza agresiva rompa el inicio de sesion.
- Saneamiento de texto de paginas antes de pasarlo a un LLM local: `sanitize` detecta lineas con instrucciones maliciosas (por ejemplo comentarios HTML que piden enviar el historial de chat a un atacante) y las elimina antes de que el agente las lea.
- Proteccion de herramientas MCP: el modelo filtra el texto que un servidor MCP entrega a agentes de IA, reduciendo el riesgo de inyeccion de prompt en cadenas de herramientas.
- Integracion en pipelines de agentes locales: al ejecutarse en CPU con modelos INT8 de 16-31 MB, puede desplegarse junto a un LLM local sin competir por VRAM.
- Filtrado de contenido en navegadores y extensiones: el bajo coste computacional permite puntuar cada carga de pagina y cada URL en tiempo real en el dispositivo del usuario.
- Investigacion en seguridad de LLM: los pesos PyTorch permiten reentrenar o evaluar el modelo en nuevos conjuntos de inyecciones de prompt.

## Benchmarks y rendimiento

Resultados publicados en `eval_report.json`, medidos sobre los ficheros ONNX FP32 con `eval.py`. Los conjuntos "real" son escritos a mano y no se usaron en entrenamiento; los de test se escribieron antes del entrenamiento final.

Limpiador de URL (por parametro, umbral 0,5):

| Conjunto | Parametros (tracking) | Recall lista Archium | Precision modelo | Recall modelo | Parametros funcionales eliminados |
|---|---|---|---|---|---|
| Real dev (72 URLs) | 238 (140) | 22,9% | 99,1% | 78,6% | 1 de 98 |
| Real test (57 URLs) | 203 (63) | 20,6% | 91,8% | 71,4% | 4 de 140 (4 URLs rotas) |
| Real test, claves presentes en entrenamiento | 110 | no disponible | 93,8% | 83,3% | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni metricas detalladas del modelo de inyeccion en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; inferencia en CPU mediante ONNX Runtime (`CPUExecutionProvider`).
- Huella en disco: `url_cleaner.onnx` 122 MB (FP32) y 31 MB (INT8); `injection_guard.onnx` 65 MB (FP32) y 16 MB (INT8).
- GPU recomendadas: no aplica; el diseno es para CPU. Cabe en cualquier GPU consumer si se desea, pero no es el objetivo.
- Cabe en cualquier consumer: si, incluidos portatiles y dispositivos de bajos recursos.
- Opciones de despliegue: ONNX Runtime en Node 22.18 o superior (TypeScript sin build) y Python; el repositorio incluye el wrapper `guard.ts`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Browser Guard (url_cleaner) | 32M | 128 tokens | Clasificacion de parametros de URL | Apache 2.0 | ONNX + safetensors en HF |
| Browser Guard (injection_guard) | 17M | 512 tokens | Deteccion de prompt injection | Apache 2.0 | ONNX + safetensors en HF |
| ettin-encoder-32m (base) | 32M | no disponible | Codificador general | no disponible | HF |
| ettin-encoder-17m (base) | 17M | no disponible | Codificador general | no disponible | HF |

No se dispone de datos de benchmarks de modelos alternativos especializados en limpieza de URLs o deteccion de inyeccion de prompt en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles y neerlandes; el rendimiento en otros idiomas no esta documentado.
- El recall del limpiador de URL es limitado (71,4% en el test real) y elimina algunos parametros funcionales (4 de 140, rompiendo 4 URLs en el test).
- El modelo de inyeccion puede marcar como malicioso texto educativo que cita ejemplos de prompt injection, aunque la model card indica que deja intacto un tutorial con ejemplos entrecomillados; el comportamiento en casos limite no esta cuantificado.
- Riesgo de alucinacion no aplica como tal (es un clasificador), pero si de falsos positivos y falsos negativos en ambas tareas.
- No se detallan sesgos conocidos ni la composicion del dataset de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantia ni soporte.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un proyecto reciente (creado el 2026-12-10) y poco validado por la comunidad.
- El umbral de 0,5 esta calibrado sobre el conjunto de desarrollo; en produccion puede requerir reajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/browser-guard
- Codigo, datos y wrapper TypeScript: https://github.com/Gitguy268/browser-guard
- Navegador Archium: https://github.com/Gitguy268/archium
- PR de integracion en Archium: https://github.com/Gitguy268/archium/pull/15
- Herramienta Xiao: https://github.com/Gitguy268/xiao
- Herramienta Hillium: https://github.com/Gitguy268/hillium
- Modelo base ettin-encoder-32m: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Modelo base ettin-encoder-17m: https://huggingface.co/jhu-clsp/ettin-encoder-17m
- Dataset: https://huggingface.co/datasets/Lucasgitguy-co/browser-guard-data
