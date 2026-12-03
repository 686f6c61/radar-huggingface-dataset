# AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P2-MTP

## Resumen

Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P2-MTP es una cuantizacion GGUF en formato IQ3_S de un modelo derivado de la familia Qwen 3.8, publicado por el usuario AlGe sobre el modelo base de UkisAI. Se trata de una build orientada a GUI de un solo archivo que incorpora el vocabulario denominado P2 junto con la cabeza MTP (multi-token prediction) original de UkisAI, lo que habilita decodificacion especulativa integrada en llama.cpp y en Ollama. El modelo declara 26.223.184.896 parametros (aproximadamente 26,2 mil millones), un vocabulario de 141.141 tokens y un peso de archivo de 11,63 GB.

La relevancia de esta variante reside en su enfoque de poda de vocabulario (vocabulary pruning) orientado a prosa europea y latina: mantiene ASCII, Latin-1 y Latin Extended-A, y descarta los 20 tokens Unicode de flechas y relaciones que conserva la variante P1M. Esto reduce el coste de la capa de embeddings y del muestreo sin renunciar a los caracteres acentuados necesarios para el castellano y otras lenguas latinas. La cabeza MTP stock permite decodificacion especulativa con `draft_num_predict 4`, acelerando la generacion en inferencia local.

El modelo se distribuye bajo la Swift Open License v1.0 (con la base Qwen bajo Apache 2.0) y esta etiquetado para generacion de texto, codificacion agentica y despliegue en llama.cpp. No es un lanzamiento oficial de UkisAI, sino una build de la comunidad derivada de un GGUF previo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen 3.8 con cabeza MTP (multi-token prediction) para decodificacion especulativa |
| Parametros totales | 26.223.184.896 (aprox. 26,2 B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 16.384 tokens (`num_ctx 16384` en el archivo params de Ollama) |
| Tipos de cuantizacion | IQ3_S (esta build); el repo base ofrece otras variantes |
| Idiomas soportados | Ingles (declarado); el vocabulario P2 esta optimizado para prosa europea/latina con ASCII, Latin-1 y Latin Extended-A |
| Licencia | Swift Open License v1.0; base Qwen bajo Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), archivo unico de 11.630 GB, 866 tensores |
| Vocabulario | 141.141 tokens (politica P2) |
| Cabeza MTP | Stock de UkisAI (15 tensores `blk.64.nextn.*`) |
| SHA-256 | `2ac1582e0d5cd9f42cd179c6ffcb1417fd6a1198333e065b1bc076647b3518df` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de su origen en la familia Qwen 3.8 y de la presencia de una cabeza MTP. El modelo base procede de UkisAI y ha sido sometido a un proceso de poda de vocabulario (GSQ-RCO) que reduce el vocabulario a 141.141 tokens bajo la politica P2. Esta politica conserva ASCII, Latin-1 y Latin Extended-A y elimina 20 tokens Unicode de flechas y relaciones, lo que afecta principalmente al tamano de la capa de embeddings y a la distribucion de probabilidad en el muestreo.

La build conserva 864 tensores no vocabulario byte-identicos al origen IQ3_S y preserva `qwen35.nextn_predict_layers`, lo que mantiene operativa la cabeza MTP. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si hubo RLHF o DPO. La innovacion tecnica destacable es la combinacion de poda de vocabulario con decodificacion especulativa mediante MTP, que permite generar varios tokens por paso de verificacion en llama.cpp.

## Capacidades

- Generacion de texto conversacional y prosa en ingles y, por diseno del vocabulario P2, en lenguas latinas con acentos (castellano, frances, portugues, italiano, aleman parcialmente).
- Codificacion agentica (tag `agentic-coding`): el modelo esta orientado a tareas de codigo con uso de herramientas.
- Decodificacion especulativa mediante cabeza MTP stock, con `draft_num_predict 4` como valor recomendado.
- Compatibilidad con llama.cpp, Ollama y Unsloth Studio (que detecta la cabeza MTP y activa la decodificacion especulativa por defecto).
- Soporte de conversacion multi-turno dentro de la ventana de 16.384 tokens.
- No se declaran capacidades de vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Generacion de prosa en castellano y otras lenguas latinas: el vocabulario P2 conserva Latin-1 y Latin Extended-A, por lo que los acentos y caracteres propios del castellano se tokenizan de forma eficiente y sin perdida de calidad en la salida.
- Asistente de codigo en local: la orientacion agentica y la compatibilidad con llama.cpp permiten integrarlo en editores o pipelines de CI/CD que invoquen el binario con tool calling a traves de plantillas de chat.
- Despliegue en estaciones de trabajo con GPU de consumo: con 11,63 GB en IQ3_S, el modelo cabe en tarjetas de 12-16 GB de VRAM, lo que facilita prototipos y uso personal sin infraestructura dedicada.
- Servicio de chat con Ollama: el repositorio incluye un archivo params con `num_ctx 16384` y `draft_num_predict 4`, de modo que `ollama run` arranca con la configuracion correcta para la cabeza MTP.
- Generacion acelerada con decodificacion especulativa: en llama.cpp, los flags `--spec-type ngram-mod,draft-mtp --spec-draft-n-max 4` aprovechan la cabeza MTP para reducir la latencia en tareas de autocompletado o generacion larga.
- Experimentacion con poda de vocabulario: investigadores pueden comparar esta variante P2 con la P1M y la P2-MTP1 para medir el impacto del recorte de tokens Unicode en la perplejidad y en la calidad de la prosa.
- Evaluacion de cabezas MTP: la build permite contrastar la cabeza stock frente a la reentrenada (MTP1) en condiciones identicas de cuantizacion y vocabulario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona que no existe benchmark en GPU para este archivo exacto y que, en el par P1G del repositorio completo, ambas cabezas (stock y MTP1) empatan bajo borradores greedy, siendo la stock mas rapida con `--spec-draft-sampling probabilistic`. Tambien se indica que el hermano P1M supero una prueba de humo en CPU con `--spec-type draft-mtp --spec-draft-n-max 2`.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11,6 GB solo para los pesos en IQ3_S; con cache KV para 16.384 tokens hay que anadir varios GB, por lo que conviene reservar 14-16 GB.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 3090 (24 GB), A10G (24 GB), L4 (24 GB); en A100 y H100 sobra capacidad y se puede aumentar el contexto o el batch.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas con contexto moderado; en 12 GB es ajustado y requiere reducir `num_ctx`.
- Opciones de despliegue: llama.cpp (con flags de decodificacion especulativa), Ollama (`ollama run hf.co/AlGe/...`), Unsloth Studio (GUI con MTP activado por defecto).
- Latencia y throughput: no disponibles. La model card solo indica que la cabeza stock es mas rapida que la reentrenada con muestreo probabilistico en decodificacion especulativa.
- Recomendacion de concurrencia: la model card sugiere mantener una peticion a la vez en Unsloth Studio para no degradar la decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P2-MTP (este) | 26,2 B | 16.384 | IQ3_S, 11,63 GB | Swift Open License 1.0 | Vocabulario P2, cabeza MTP stock |
| Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P2-MTP1 | 26,2 B | 16.384 | IQ3_S | Swift Open License 1.0 | Mismo vocabulario P2, cabeza MTP reentrenada |
| Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1M | 26,2 B | 16.384 | IQ3_S | Swift Open License 1.0 | Vocabulario P1M con 20 tokens Unicode extra |
| Qwen base (familia Qwen 3.8) | no disponible | no disponible | no disponible | Apache 2.0 | Modelo origen de la destilacion/derivacion |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada, salvo el empate entre cabezas MTP bajo borradores greedy.

## Limitaciones y advertencias

- La model card solo declara soporte de ingles; el rendimiento en castellano u otras lenguas latinas es plausible por el vocabulario P2, pero no esta validado con benchmarks.
- El vocabulario P2 elimina 20 tokens Unicode de flechas y relaciones: tareas que dependan de esos simbolos (diagramas, notacion matematica con flechas) pueden degradarse.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan mitigaciones especificas.
- La licencia Swift Open License v1.0 no es una licencia open source estandar; es necesario revisar `LICENSE`, `NOTICE` y `MODIFICATIONS.md` antes de uso comercial, y la base Qwen queda sujeta a Apache 2.0.
- No es un lanzamiento oficial de UkisAI; el soporte y la trazabilidad dependen del autor de la build.
- La decodificacion especulativa requiere configuracion explicita (`draft_num_predict 4`); con valor 0 se desactiva y se pierde la ventaja de la cabeza MTP.
- No hay benchmark en GPU para este archivo exacto, por lo que las cifras de rendimiento deben validarse en el hardware objetivo.
- El contexto efectivo esta limitado a 16.384 tokens por la configuracion incluida; ampliarlo exige ajustar `num_ctx` y la VRAM disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P2-MTP
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Repositorio completo de variantes: https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1M
- Variante con cabeza MTP reentrenada: https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P2-MTP1
- Licencia: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF/blob/main/LICENSE
