# AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P2-MTP1

## Resumen

Swift 1.5 Qwen3.8-27B GSQ-RCO IQ3_S P2-MTP1 es una cuantizacion GGUF de un modelo de lenguaje de aproximadamente 26.200 millones de parametros, derivado de la familia Qwen3.8 y distribuido por el usuario AlGe sobre el modelo base `ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF`. Se trata de una build de un solo fichero pensada para inferencia en llama.cpp y Ollama, con un vocabulario reducido (141.141 tokens) optimizado para prosa europea y latina, y con un cabezal MTP (multi-token prediction) reentrenado para habilitar decodificacion especulativa.

El modelo incorpora dos modificaciones tecnicas destacables: por un lado, un vocabulario podado (vocabulary pruning) que conserva ASCII, Latin-1 y Latin Extended-A y elimina 20 tokens Unicode de flechas y relaciones respecto a la variante P1M; por otro, un cabezal MTP1 reentrenado a partir del donante `Safasfly/lnieuwenhuis`, que permite decodificacion especulativa con `draft_num_predict 4`. El resultado es un fichero de 11,63 GB en cuantizacion IQ3_S que cabe en GPUs de consumo con VRAM suficiente.

Es relevante ahora porque combina tres tendencias practicas del ecosistema open source: cuantizaciones agresivas de calidad (IQ3_S), poda de vocabulario orientada a idiomas europeos y decodificacion especulativa integrada en llama.cpp. La licencia es Swift Open License v1.0 sobre la base Qwen Apache 2.0, y no se trata de un lanzamiento oficial de UkisAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8) con cabezal MTP1 reentrenado |
| Parametros totales | 26.223.184.896 (~26,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S (fichero GGUF de 11,63 GB) |
| Idiomas soportados | en (ingles); optimizado para prosa europea y latina |
| Licencia | swift-open-license-1.0 (base Qwen bajo Apache 2.0) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer de la familia Qwen3.8, con 26.223.184.896 parametros totales segun los safetensors del modelo base. Sobre esa base, esta variante aplica una poda de vocabulario que reduce el tokenizer a 141.141 tokens, conservando ASCII, Latin-1 y Latin Extended-A y descartando 20 tokens Unicode de flechas y relaciones que si mantiene la variante P1M. El tokenizer se mantiene sin cambios antes del trasplante del cabezal.

La innovacion principal es el cabezal MTP1 reentrenado, tomado del donante `Safasfly/lnieuwenhuis`, que habilita decodificacion especulativa con un borrador de 4 tokens (`draft_num_predict 4`). La verificacion reportada indica que los 15 tensores `blk.64.*` del cabezal coinciden con el donante y que los 851 tensores no-cabezal coinciden con el fichero P2 de cabezal stock. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis en prosa europea y latina.
- Codigo y tareas de tipo agentic-coding, segun los tags del modelo; para coding se recomienda la variante P1G-MTP1.
- Decodificacion especulativa mediante cabezal MTP1 (hasta 4 tokens de borrador).
- Compatibilidad con endpoints (`endpoints_compatible`) y pipeline de text-generation.
- Soporte multilingue limitado: idioma declarado `en`, con vocabulario adaptado a caracteres latinos.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling explicito ni modo thinking.

## Casos de uso

- Generacion de prosa en lenguas europeas: el vocabulario podado conserva Latin-1 y Latin Extended-A, lo que reduce la fragmentacion de tokens en textos con acentos y caracteres latinos.
- Despliegue local en estaciones de trabajo con GPU de consumo: el fichero IQ3_S de 11,63 GB permite ejecutar el modelo en llama.cpp u Ollama sin infraestructura de servidor.
- Asistentes conversacionales de un solo turno concurrente: la model card recomienda mantener una peticion a la vez cuando se activa MTP, adecuado para uso personal o demos.
- Pruebas de decodificacion especulativa: util para medir el impacto del cabezal MTP1 en latencia y longitud aceptada en pipelines de llama.cpp con `--spec-type draft-mtp,ngram-mod`.
- Prototipado de agentes de codigo: aunque la variante recomendada para coding es P1G-MTP1, esta build puede usarse para experimentar con flujos agenticos en local.
- Investigacion sobre poda de vocabulario: sirve como caso de estudio de como la reduccion del tokenizer afecta al tamano del fichero y al rendimiento en idiomas concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una medicion A/B del donante sobre la variante P2: +13,3% en agente en caliente, +12,4% en chat y +7,9% en longitud aceptada en held-out. No hay benchmark de GPU sobre este fichero exacto; la verificacion se hizo con llama.cpp b12359.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 11,63 GB; se necesita al menos esa cantidad mas overhead de contexto y cache KV, por lo que conviene disponer de 16 GB o mas de VRAM para uso comodo.
- GPU recomendadas: no disponibles de forma especifica; por tamano, encaja en RTX 4090 (24 GB) y GPUs profesionales como A100 o H100 si se busca mayor contexto o concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas de VRAM (por ejemplo RTX 4080/4090); en 12 GB queda muy justo o requiere offload a CPU.
- Opciones de despliegue: llama.cpp (verificado con b12359), Ollama (`ollama run hf.co/AlGe/...`) y runtimes GUI compatibles con GGUF que expongan MTP/decodificacion especulativa.
- Latencia y throughput: no disponibles para este fichero exacto; el donante reporta mejoras relativas con MTP activado (+13,3% agente, +12,4% chat).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Swift-1.5-Qwen3.8-27B GSQ-RCO IQ3_S P2-MTP1 (este) | ~26,2 B | no disponible | IQ3_S, 11,63 GB | swift-open-license-1.0 | Vocabulario podado europeo, MTP1 |
| Swift-1.5-Qwen3.8-27B GSQ-RCO IQ3_S P1G-MTP1 | ~26,2 B | no disponible | IQ3_S | swift-open-license-1.0 | Variante recomendada para coding |
| Swift-1.5-Qwen3.8-27B GSQ-RCO IQ3_S P1M | ~26,2 B | no disponible | IQ3_S | swift-open-license-1.0 | Mantiene 20 tokens Unicode de flechas/relaciones; ~54 MB menor |
| Modelo base ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF | ~26,2 B | no disponible | GGUF | swift-open-license-1.0 | Referencia sin cabezal MTP1 reentrenado |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo derivado de Qwen3.8, hereda los sesgos de su base y de los datos de entrenamiento originales.
- Riesgo de alucinacion: no cuantificado; como todo modelo generativo, puede producir contenido factualmente incorrecto.
- Limitaciones de idioma: solo declara `en`; el vocabulario esta adaptado a caracteres latinos, pero no se garantiza calidad en castellano ni en otras lenguas.
- Restricciones de licencia: Swift Open License v1.0 con base Qwen Apache 2.0; es necesario revisar `LICENSE`, `LICENSE-APACHE-2.0`, `NOTICE` y `MODIFICATIONS.md` antes de uso comercial. No es un lanzamiento oficial de UkisAI.
- Caveat de produccion: la model card recomienda una peticion a la vez con MTP activado; no hay benchmark de GPU sobre este fichero exacto.
- El cabezal MTP1 procede de un donante externo; la verificacion reportada es de coincidencia de tensores, no de calidad end-to-end en todas las cargas.

## Enlaces

- Hugging Face: https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P2-MTP1
- Repo de variantes completo: https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1M
- Variante recomendada para coding (P1G-MTP1): https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1G-MTP1
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Licencia: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF/blob/main/LICENSE
- Donante del cabezal MTP1: https://huggingface.co/Safasfly/lnieuwenhuis
