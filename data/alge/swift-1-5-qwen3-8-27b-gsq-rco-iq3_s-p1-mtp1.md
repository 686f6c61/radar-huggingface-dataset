# AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1-MTP1

## Resumen

Swift 1.5 Qwen3.8-27B GSQ-RCO IQ3_S P1-MTP1 es una cuantizacion GGUF de un modelo de lenguaje de 27 mil millones de parametros derivado de la familia Qwen3.8, publicada por el usuario AlGe sobre el modelo base de ukisai. El modelo incorpora dos innovaciones tecnicas: por un lado, un vocabulario podado (variante P1) orientado a ASCII estricto, lo que reduce el tamano del fichero y lo hace adecuado para ingles y codigo; por otro, un cabezal MTP1 (multi-token prediction) reentrenado que habilita decodificacion especulativa mediante draft-mtp.

El modelo esta pensado para generacion de texto y codigo agentico en ingles, con un enfasis claro en eficiencia de despliegue: el fichero IQ3_S ocupa 11,57 GB, lo que permite ejecutarlo en GPUs de consumo con suficiente VRAM. La cuantizacion IQ3_S de llama.cpp reduce los pesos a aproximadamente 3 bits por parametro con escalas optimizadas.

Es relevante ahora porque combina tecnicas de compresion agresiva (vocabulario podado, cuantizacion IQ3_S) con aceleracion por decodificacion especulativa integrada en el propio modelo, lo que reduce latencia en cargas de trabajo de codigo y agentes sin requerir un modelo draft separado. La licencia es Swift Open License 1.0, con la base Qwen bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.8), con cabezal MTP1 para decodificacion especulativa |
| Parametros totales | 26.098.922.496 (~26,1 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S (fichero publicado); variantes P1/P1G y cabezales stock/MTP1 en el repo completo |
| Idiomas soportados | en (ingles) |
| Licencia | Swift Open License 1.0; base Qwen bajo Apache 2.0 |
| Formato de pesos | GGUF (single-file), compatible con llama.cpp y Ollama |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3.8 con 26,1 mil millones de parametros, cuantizado a IQ3_S mediante llama.cpp. La variante P1 aplica poda de vocabulario (vocabulary pruning) hacia un conjunto ASCII estricto de 129.006 tokens, lo que reduce el tamano del embedding y del cabezal de salida y, por tanto, el fichero final. Sobre esa base se ha trasplantado un cabezal MTP1 reentrenado procedente de un donante (Safasfly/lnieuwenhuis), verificado tensor a tensor: 15/15 tensores de cabezal `blk.64.*` coinciden con el donante y 851/851 tensores no-cabezal coinciden con el fichero P1 de cabezal stock.

El entrenamiento original del modelo base (datos, numero de tokens, composicion del dataset, RLHF/DPO) no se detalla en la informacion disponible. La innovacion tecnica destacable es la integracion del cabezal MTP1 en un unico fichero GGUF, lo que permite decodificacion especulativa nativa (draft-mtp con n-gram) sin un modelo draft externo. El autor reporta, a partir de la medicion A/B del donante en su variante P2, mejoras de +13,3% en agente en caliente, +12,4% en chat y +7,9% en longitud aceptada en held-out, aunque no hay benchmark de GPU sobre este fichero exacto.

## Capacidades

- Generacion de texto conversacional en ingles.
- Generacion de codigo y tareas de codigo agentico (tag `agentic-coding`).
- Decodificacion especulativa integrada mediante cabezal MTP1 (draft-mtp), con `draft_num_predict 4` en la configuracion de Ollama.
- Compatible con endpoints (tag `endpoints_compatible`) y con el pipeline de text-generation de Hugging Face.
- Soporte de vocabulario ASCII estricto, adecuado para codigo y texto plano en ingles; no cubre matematicas Unicode ni tipografia extendida.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades multilingues: limitadas a ingles.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistencia de codigo en local: el modelo puede generar y completar codigo en ingles sobre una GPU de consumo gracias a su fichero IQ3_S de 11,57 GB, con decodificacion especulativa MTP1 para reducir latencia por token.
- Agentes de codigo de un solo hilo: el tag `agentic-coding` y la configuracion de un request a la vez en GUI lo orientan a flujos agenticos secuenciales donde la latencia importa mas que el throughput agregado.
- Despliegue en Ollama para prototipado: el comando `ollama run hf.co/...` con `draft_num_predict 4` permite probar el modelo con aceleracion especulativa sin configuracion manual de llama.cpp.
- Pipelines de llama.cpp en produccion ligera: el flag `--spec-type draft-mtp,ngram-mod --spec-draft-n-max 4` habilita la decodificacion especulativa en servidores con llama.cpp b12359 o superior.
- Generacion de texto plano y documentacion tecnica en ingles: el vocabulario ASCII estricto evita tokens Unicode innecesarios y reduce el coste de embedding en salidas de texto simple.
- Evaluacion e investigacion de tecnicas de compresion: sirve como caso de estudio de poda de vocabulario, cuantizacion IQ3_S y trasplante de cabezales MTP en un unico fichero GGUF.
- Chat conversacional de un solo usuario: el modelo base es conversacional y el fichero esta pensado para cargas de un request a la vez, adecuado para asistentes personales en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta mediciones A/B de la decodificacion especulativa del donante en la variante P2:

| Metrica | Mejora reportada |
|---|---|
| Agente en caliente | +13,3% |
| Chat | +12,4% |
| Longitud aceptada en held-out | +7,9% |

No hay benchmark de GPU sobre este fichero exacto; la verificacion se realizo con llama.cpp b12359.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero pesa 11,57 GB; se recomienda al menos 12-13 GB de VRAM para cargar pesos y cache KV con contexto moderado.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 40 GB, H100; cualquier GPU con 16 GB o mas puede ser suficiente con contexto corto.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y tarjetas con 16 GB o mas, siempre que se limite el contexto.
- Opciones de despliegue: llama.cpp (b12359 o superior, con `--spec-type draft-mtp,ngram-mod`), Ollama (comando directo con `draft_num_predict 4`), GUI de llama.cpp con MTP habilitado.
- Latencia y throughput: no disponibles como cifras absolutas; solo se conocen las mejoras relativas de decodificacion especulativa del donante (+13,3% agente, +12,4% chat).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift 1.5 Qwen3.8-27B GSQ-RCO IQ3_S P1-MTP1 | 26,1 B | no disponible | IQ3_S | Swift Open License 1.0 | Hugging Face (AlGe) |
| Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1G-MTP1 | 26,1 B | no disponible | IQ3_S | Swift Open License 1.0 | Hugging Face (AlGe), variante recomendada para codigo |
| Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF (base) | 26,1 B | no disponible | GGUF (varias) | Swift Open License 1.0 | Hugging Face (ukisai) |

No se dispone de datos de rendimiento comparativo frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no es adecuado para castellano ni otros idiomas.
- Vocabulario ASCII estricto: no cubre matematicas Unicode ni tipografia extendida; para esos casos el autor recomienda la variante P1G-MTP1.
- No es un lanzamiento oficial de UkisAI; es una cuantizacion y modificacion de terceros.
- Licencia Swift Open License 1.0 con base Qwen Apache 2.0; es necesario revisar `LICENSE`, `LICENSE-APACHE-2.0`, `NOTICE` y `MODIFICATIONS.md` antes de uso comercial.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se han publicado evaluaciones de fidelidad.
- Sin benchmark de GPU sobre este fichero exacto; el rendimiento real puede variar segun runtime y hardware.
- Pensado para un request a la vez en GUI; no esta optimizado para alta concurrencia.
- Longitud de contexto no disponible; conviene validarla en el runtime antes de desplegar cargas con contexto largo.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1-MTP1
- Repo completo de variantes: https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1M
- Variante recomendada para codigo (P1G-MTP1): https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1G-MTP1
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Licencia: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF/blob/main/LICENSE
