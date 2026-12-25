# benreist/Hy-MT3-1.8B-GGUF

## Resumen

Hy-MT3-1.8B-GGUF es la version cuantizada en formato GGUF del modelo de traduccion automatica tencent/Hy-MT3-1.8B, publicada por el usuario benreist (con la coleccion de cuantizaciones atribuida a Xylolabs). Con 1.791.080.448 parametros, esta disenado especificamente para tareas de traduccion entre mas de 100 idiomas, con un enfoque claro en pares que incluyen chino, ingles y una cobertura amplia de lenguas de bajos recursos (khmer, birmano, cebuano, waray, etc.).

El modelo base es un transformer de 1.8B parametros propiedad de Tencent, y esta version GGUF permite ejecutarlo en llama.cpp sobre CUDA, Metal o CPU, con cuantizaciones que van desde Q8_0 (1.91 GB) hasta IQ1_S (0.50 GB). La relevancia practica reside en que ofrece traduccion multilingue de alta cobertura en un tamano que cabe en GPUs de consumo y en portatiles, con opciones de cuantizacion calibradas mediante imatrix y evaluadas con metricas KL y chrF++.

La licencia Apache 2.0 y la disponibilidad de pesos en safetensors (modelo base) y GGUF (esta version) facilitan su integracion en produccion sin restricciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base tencent/Hy-MT3-1.8B; detalles internos no disponibles) |
| Parametros totales | 1.791.080.448 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la model card; el ejemplo de llama-server usa `-c 8192` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, Q2_K, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | 100+ idiomas, incluyendo zh, en, es, fr, de, it, pt, ru, ja, ko, ar, hi, th, vi, tr, nl, pl, uk, entre muchos otros |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base esta en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base tencent/Hy-MT3-1.8B mas alla de que es un transformer de 1.8B parametros orientado a traduccion automatica. No se especifican datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF o DPO) en la model card proporcionada.

La aportacion tecnica de esta publicacion es el proceso de cuantizacion: se generan 18 variantes GGUF calibradas con un fichero imatrix (`Hy-MT3-1.8B.imatrix`, 4.81 MB) y, segun el changelog, Q4_K_S y Q4_K_M se reconstruyeron el 2026-12-07 con OBS/GPTQ. La evaluacion de la cuantizacion se realiza con divergencia KL frente a BF16 sobre WikiText-2, chat y texto reservado (40/20/20 chunks de 512 tokens), ademas de chrF++ sobre 200 segmentos de WMT24++ por direccion.

## Capacidades

- Traduccion automatica multilingue entre mas de 100 idiomas, con cobertura destacada de lenguas asiaticas y de bajos recursos.
- Generacion de texto conversacional (tag `conversational`), con soporte de plantilla Jinja (`--jinja`) en llama.cpp.
- Instrucciones de traduccion en lenguaje natural: el ejemplo oficial pide traducir al coreano sin explicaciones adicionales.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- EOS configurado en el token 120020 (end-of-turn).
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Traduccion de documentacion tecnica multilingue: el modelo puede traducir guias, README y manuales entre pares como espanol-ingles, chino-ingles o ingles-japones, con la ventaja de una unica ventana de 8192 tokens configurable que permite procesar secciones largas sin fragmentar en exceso.
- Localizacion de productos para mercados de bajos recursos: su cobertura de idiomas como khmer, birmano, cebuano, waray o yiddisch lo hace adecuado para localizar interfaces y contenidos en mercados que los modelos generalistas suelen cubrir peor.
- Traduccion en tiempo real en aplicaciones de mensajeria: con cuantizaciones Q4_K_M (1.13 GB) o Q5_K_M (1.30 GB) el modelo cabe en GPUs de consumo y puede servir traducciones por turno con latencia baja en llama-server.
- Procesamiento por lotes en servidores sin GPU: las variantes Q3_K_M (0.95 GB) o Q2_K (0.78 GB) permiten ejecutar traduccion masiva en CPU con llama.cpp, aceptando una perdida de calidad medible (KL de 0.17 y 0.62 respectivamente frente a BF16).
- Traduccion integrada en pipelines de CI/CD para documentacion: se puede invocar llama-completion con `--temp 0` para obtener salidas deterministas y reproducibles en la generacion de articulos traducidos.
- Sistemas de atencion al cliente multilingue: combinado con un orquestador, puede traducir consultas de usuarios en idiomas minoritarios a ingles o espanol para su procesamiento posterior, y devolver la respuesta traducida al idioma original.
- Investigacion en traduccion automatica de bajos recursos: las metricas chrF++ publicadas por cuantizacion (41.80 en Q8_0, 41.58 en Q4_K_M, 40.27 en Q3_K_M) permiten estudiar el impacto de la cuantizacion en calidad de traduccion.

## Benchmarks y rendimiento

Metricas publicadas por el autor de la cuantizacion (KL frente a BF16 y chrF++ en WMT24++):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | chrF++ |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 1.91 GB | 0.001531 | 0.001249 | 0.001884 | 41.80 |
| Q6_K | 1.47 GB | 0.005641 | 0.004730 | 0.006545 | 41.73 |
| Q5_K_M | 1.30 GB | 0.015369 | 0.012669 | 0.021031 | 41.76 |
| Q4_K_M | 1.13 GB | 0.032111 | 0.031628 | 0.042670 | 41.58 |
| Q4_K_S | 1.08 GB | 0.037508 | 0.036105 | 0.047985 | 41.59 |
| IQ4_XS | 1.03 GB | 0.052421 | 0.045714 | 0.061127 | 41.35 |
| Q3_K_M | 0.95 GB | 0.171603 | 0.149093 | 0.250698 | 40.27 |
| Q2_K | 0.78 GB | 0.616055 | 0.629628 | 0.968391 | no disponible |
| IQ1_S | 0.50 GB | 4.677690 | 4.163671 | 4.673470 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BLEU en WMT) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0.5 GB (IQ1_S) y 1.91 GB (Q8_0) solo para los pesos; anadir el KV cache segun la longitud de contexto (el ejemplo usa 8192 tokens).
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre para Q4_K_M o Q5_K_M; A100, H100 y RTX 4090 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1060 6GB, RTX 3050, RTX 4060, etc.) con cuantizaciones Q4_K_M o superiores; tambien en Apple Silicon via Metal.
- Opciones de despliegue: llama.cpp (llama-server, llama-completion), con soporte CUDA, Metal y CPU; requiere una version de llama.cpp igual o posterior a `5a09582d80600fb5b0a8966e870061bddc8a3732`. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. El ejemplo oficial usa `-ngl 99 -c 8192` con `--temp 0` y `-n 512`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-1.8B (base) | 1.79B | no disponible | Traduccion multilingue | Apache 2.0 | Hugging Face (safetensors) |
| Hy-MT3-1.8B-GGUF (esta ficha) | 1.79B | no disponible | Traduccion multilingue cuantizada | Apache 2.0 | Hugging Face (GGUF) |
| Alternativas de traduccion de ~2B | no disponible | no disponible | Traduccion | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de traduccion en la informacion proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos en la model card; al ser un modelo entrenado por Tencent con cobertura amplia de idiomas, es esperable un sesgo hacia el chino y el ingles en calidad de traduccion, aunque no hay datos que lo confirmen.
- Riesgo de alucinacion: no evaluado en la informacion disponible. El ejemplo oficial insiste en pedir "solo el resultado traducido sin explicaciones adicionales", lo que sugiere que el modelo puede anadir texto no solicitado si no se le instruye explicitamente.
- La calidad cae de forma marcada por debajo de Q4_K_M: Q3_K_M pierde 1.3 puntos de chrF++ y Q2_K multiplica por 20 la KL frente a Q4_K_M. Para produccion se recomienda Q4_K_M o superior.
- Las cuantizaciones IQ1_S e IQ2_* tienen KL muy altas (3-4.7 en IQ1_S) y no tienen chrF++ publicado; su uso en produccion no esta justificado salvo restricciones extremas de memoria.
- No hay informacion sobre la longitud de contexto nativa del modelo; el ejemplo usa 8192 tokens, pero no se confirma que sea el maximo soportado.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar `LICENSE.txt` y `NOTICE` del repositorio para obligaciones de atribucion.
- El modelo esta orientado exclusivamente a traduccion; no se documentan capacidades de razonamiento, codigo o tool calling, por lo que no es adecuado como modelo generalista.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (2026-12-25); se trata de una publicacion reciente sin validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/benreist/Hy-MT3-1.8B-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/hy-mt3-1.8b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Xylolabs (herramientas de cuantizacion): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/benreist/Hy-MT3-1.8B-GGUF/blob/main/BENCHMARKS.md
