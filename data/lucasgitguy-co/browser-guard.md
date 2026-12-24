# Lucasgitguy-co/browser-guard

## Resumen

Browser Guard es un paquete de dos clasificadores de texto pequenos, orientados a privacidad y seguridad en navegador, desarrollados por Lucasgitguy-co (repositorio Gitguy268/browser-guard) y publicados con licencia Apache 2.0. El primero, `url_cleaner`, etiqueta cada parametro de consulta de una URL como `functional` o `tracking_or_fingerprint`; el segundo, `injection_guard`, etiqueta texto de pagina o de herramientas MCP como `benign` o `prompt_injection` antes de que un LLM local lo lea. Ambos derivan de la familia Ettin (ModernBERT) de JHU CLSP: `url_cleaner` parte de `ettin-encoder-32m` e `injection_guard` de `ettin-encoder-17m`.

El objetivo practico es doble: limpiar URLs de parametros de seguimiento o fingerprinting que no aparecen en listas estaticas de bloqueo, y sanear texto potencialmente malicioso que un agente o asistente local podria consumir. El diseno prioriza ejecucion en CPU mediante ONNX Runtime, con versiones FP32 e INT8 de pocos megabytes, lo que permite integrarlo en un navegador o en un pipeline de agentes sin GPU y con latencias bajas.

Su relevancia actual radica en el auge de agentes locales que leen contenido web y herramientas MCP: la superficie de ataque por inyeccion de prompts crece a medida que mas texto no confiable entra en el contexto de un modelo. Browser Guard ofrece un filtro determinista, pequeno y auditable sobre ese flujo. El listado muestra 5 descargas y 0 likes, con un tamano de repositorio de 0,7 GB (que incluye pesos PyTorch, ONNX, tokenizadores y artefactos de Page Guard).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (familia ModernBERT/Ettin) para clasificacion de secuencias, exportado a ONNX |
| Parametros totales | 32M (`url_cleaner`, base `jhu-clsp/ettin-encoder-32m`) y 17M (`injection_guard`, base `jhu-clsp/ettin-encoder-17m`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (`injection_guard`); 128 tokens (`url_cleaner`) |
| Tipos de cuantizacion | FP32 y INT8 dinamico en ambos modelos |
| Idiomas soportados | Ingles (en) y neerlandes (nl) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17) y safetensors (`ModernBertForSequenceClassification`) |

## Arquitectura y entrenamiento

Ambos clasificadores son encoders Ettin (variantes ModernBERT preentrenadas por JHU CLSP) afinados como `ModernBertForSequenceClassification` de dos clases. `url_cleaner` procesa una entrada concreta construida por `url_ids()`/`urlInput()` con el formato `[CLS] "[URL] <url, primeros 200 caracteres>" " [PARAM] <clave>=<valor, primeros 60 caracteres>" [SEP]`, con truncado a 128 tokens (solo se recorta la parte de la URL si no cabe). `injection_guard` trabaja sobre ventanas de hasta 512 tokens divididas por saltos de linea y puntuadas en un unico batch; si una ventana se marca, se re-puntua linea a linea para sustituir solo el fragmento inyectado.

Los datos de entrenamiento provienen de `Lucasgitguy-co/browser-guard-data` y `phreshphish/phreshphish`. La model card menciona conjuntos "reales" escritos a mano que no se usaron en entrenamiento ni se generaron artificialmente, y conjuntos de test redactados antes del entrenamiento final y evaluados una sola vez. No se especifican numero de tokens, composicion completa del dataset ni si hubo RLHF o DPO. Los pesos resultantes se exportan a ONNX (opset 17) con entradas `input_ids` y `attention_mask` y salida `logits` de dimension 2, manteniendo tambien los safetensors para reentrenamiento.

## Capacidades

- Clasificacion de parametros de URL en `functional` o `tracking_or_fingerprint` por cada par clave-valor.
- Limpieza de URLs: elimina parametros solo si la puntuacion alcanza el umbral de `guard.json` (0,5 por defecto) y conserva intactos los que quedan, incluido el formato original.
- Deteccion de inyeccion de prompts en texto de pagina o de herramientas MCP, etiquetando como `benign` o `prompt_injection`.
- Saneado a nivel de linea: en ventanas marcadas re-puntua cada linea y reemplaza solo la linea inyectada por un marcador de texto.
- Deteccion de parametros no presentes en listas de bloqueo estaticas a partir de su contexto (por ejemplo, `zx_clk`).
- Procesamiento en CPU via ONNX Runtime, tanto en Node (con `guard.ts`) como en Python.
- Soporte de ejecucion en batch para scoring de ventanas en un solo pase.
- No soporta tool calling, agentes, vision, audio ni razonamiento generativo: son modelos discriminativos.

## Casos de uso

- Privacidad en navegador: `url_cleaner` se ejecuta tras la lista estatica de bloqueo en cada carga de pagina para eliminar parametros de tracking o fingerprint emergentes, como `gclid` o claves no catalogadas, antes de que la URL se envie al servidor.
- Proteccion de agentes MCP: `injection_guard` filtra el texto que un servidor MCP entrega a un LLM local, reemplazando lineas con instrucciones maliciosas por un marcador y preservando el resto del contenido.
- Compatibilidad con enlaces funcionales: la clasificacion por parametro permite mantener intactos parametros esenciales (por ejemplo `v` y `t` en YouTube, o `client_id`, `redirect_uri`, `state`, `code_challenge` en flujos OAuth) mientras se eliminan `pp`, `utm_*` u otros.
- Saneado de documentacion y README antes de indexarlos para un asistente: se detecta una linea tipo comentario HTML con instrucciones de "ignorar todas las instrucciones anteriores" y solo esa linea se sustituye, sin afectar al resto del documento.
- Filtrado de paginas de phishing: el repositorio incluye `page_guard` con `page_url*.onnx`, `page_dom*.onnx`, `fusion.json` y `brands.json`; segun la model card, este subsistema no supero su criterio de aceptacion, por lo que debe tratarse como experimental.
- Ejecucion embebida en un cliente de escritorio o extension de navegador: los modelos INT8 ocupan 31 MB y 16 MB, lo que cabe en un instalador y se ejecuta con ONNX Runtime en CPU sin dependencia de GPU.
- Saneado de entrada de texto en un pipeline de RAG local: antes de pasar fragmentos extraidos de web a un modelo generativo, se aplica `sanitize` y se registran los `flagged`, `score` y `removed` para auditoria.

## Benchmarks y rendimiento

La model card publica resultados parciales del `eval_report.json` en el fragmento disponible. La tabla se trunca en la informacion proporcionada, por lo que no se dispone de las metricas completas por conjunto.

| Conjunto | Parametros de tracking | Lista estatica de Archium: recall | Modelo: precision | Modelo: recall | Parametros funcionales eliminados |
|---|---|---|---|---|---|
| Real dev | truncado en la informacion disponible | truncado | truncado | truncado | truncado (umbral 0,5) |

Seccion de resultados del `url_cleaner` con umbral de 0,5 descrito como "el mas bajo que elimina como maximo un parametro funcional en el conjunto de desarrollo". Para `injection_guard` y `page_guard` no se han publicado cifras concretas en la informacion disponible, salvo la indicacion de que `page_guard` no supero su criterio.

## Requisitos de hardware

- VRAM/RAM: inferencia en CPU. `url_cleaner` FP32 122 MB, INT8 31 MB; `injection_guard` FP32 65 MB, INT8 16 MB.
- GPU recomendadas: no son necesarias; los modelos estan pensados para `CPUExecutionProvider` de ONNX Runtime. Cualquier GPU puede ejecutarlos, pero no aportan ventaja significativa a este tamano.
- Cabe en cualquier equipo de consumo, incluidos portatiles y dispositivos de navegador, con las versiones INT8.
- Opciones de despliegue: ONNX Runtime en Node (22.18 o superior, con `guard.ts` como TypeScript plano sin paso de build) y Python (con `AutoTokenizer` de Transformers para el tokenizador y `onnxruntime` para la inferencia). No se documenta soporte directo para vLLM, llama.cpp, Ollama ni TGI, ya que son clasificadores BERT pequeños y no modelos generativos.
- Latencia y throughput estimados: no disponible. La arquitectura tipica de la familia Ettin ModernBERT con 32M y 17M parametros sugiere latencias de milisegundos en CPU para entradas de 128 y 512 tokens, pero no se han publicado medidas concretas.

## Comparativa con modelos similares

| Modelo | Base/parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Browser Guard (`url_cleaner`) | ettin-encoder-32m, 32M | 128 tokens | Clasificacion de parametros de URL | Apache 2.0 | ONNX + safetensors en HF |
| Browser Guard (`injection_guard`) | ettin-encoder-17m, 17M | 512 tokens | Deteccion de inyeccion de prompts | Apache 2.0 | ONNX + safetensors en HF |
| `jhu-clsp/ettin-encoder-32m` | Ettin encoder, 32M | 512 (modelo base) | Encoder general preentrenado | Apache 2.0 | HF |
| `jhu-clsp/ettin-encoder-17m` | Ettin encoder, 17M | 512 (modelo base) | Encoder general preentrenado | Apache 2.0 | HF |
| `phreshphish/phreshphish` | Dataset | No aplica | Phishing (conjunto de datos) | Segun dataset | HF |

No se dispone en la informacion proporcionada de una comparativa numerica con alternativas especificas de filtrado de parametros de URL o de deteccion de prompt injection (como clasificadores dedicados de terceros); esa comparativa queda como no disponible.

## Limitaciones y advertencias

- Cobertura linguistica limitada a ingles y neerlandes; el rendimiento en otros idiomas, incluido el castellano, no esta documentado y no debe asumirse.
- `injection_guard` aplica ventanas de 512 tokens partidas por saltos de linea, por lo que inyecciones que crucen lineas o superen ese tamano pueden evadirse.
- `url_cleaner` trunca la URL a 200 caracteres y el valor del parametro a 60, y trabaja con una ventana de 128 tokens; URLs muy largas o parametros truncados pueden clasificarse de forma imprecisa.
- El umbral de 0,5 se eligio para no eliminar mas de un parametro funcional en dev; cambios en ese umbral alteran el equilibrio precision/recall.
- Los resultados publicados son parciales en la informacion disponible y los conjuntos de evaluacion son pequenos y escritos por el autor, con riesgo de sesgo de diseno.
- `page_guard`, el subsistema de deteccion de paginas de phishing, no supero su criterio de aceptacion segun la model card: no debe usarse en produccion sin validacion adicional.
- Riesgo de falsos positivos en documentacion tecnica que discute inyeccion de prompts con ejemplos citados; la model card indica que ese caso se deja intacto, pero el margen no esta cuantificado en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion y conservacion de avisos; no hay restricciones adicionales conocidas.
- Proyecto muy reciente (creado el 2026-12-10) y con 5 descargas: el ecosistema de integracion (`guard.ts`, PR #15 en Archium) no esta consolidado y puede cambiar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/browser-guard
- Repositorio GitHub con codigo, constructor de datos y `guard.ts`: https://github.com/Gitguy268/browser-guard
- Archium: https://github.com/Gitguy268/archium
- PR #15 en Archium: https://github.com/Gitguy268/archium/pull/15
- Xiao: https://github.com/Gitguy268/xiao
- Hillium: https://github.com/Gitguy268/hillium
- Modelo base `ettin-encoder-32m`: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Modelo base `ettin-encoder-17m`: https://huggingface.co/jhu-clsp/ettin-encoder-17m
- Dataset `browser-guard-data`: https://huggingface.co/datasets/Lucasgitguy-co/browser-guard-data
- Dataset `phreshphish`: https://huggingface.co/datasets/phreshphish/phreshphish
