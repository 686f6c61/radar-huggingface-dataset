# Luculent-Technology/Qwen3.8-27B-MTP-GGUF

## Resumen

Qwen3.8-27B-MTP-GGUF es una coleccion de cuantizaciones GGUF en 2 y 3 bits del modelo base Qwen/Qwen3.8-27B, publicadas por Luculent Technology. El objetivo declarado por el autor es permitir la ejecucion de un modelo de clase 27B en GPUs de consumo de entre 12 GB y 20 GB de VRAM, manteniendo la cabeza de draft Multi-Token Prediction (MTP) del modelo original para acelerar la decodificacion mediante speculative decoding nativo en llama.cpp.

La particularidad tecnica de estos builds es que preservan el tensor de la cabeza MTP (`blk.64.*`) en cuantizacion Q8_0 aunque el resto del modelo se comprima a IQ2_XXS, IQ2_XS, Q2_K o IQ3_XS, de forma que la tasa de aceptacion del draft no se degrade. El autor reporta una mejora de velocidad de decodificacion de aproximadamente 1,4x a 2x con el parametro `--spec-draft-n-max 2` y sin perdida de calidad declarada.

El modelo esta etiquetado con licencia Apache 2.0, es compatible con endpoints y esta pensado para desplegarse con llama.cpp o dentro de VoidBall, el stack de control de agentes de Luculent Technology. No se dispone de datos sobre composicion del dataset, idiomas soportados ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.8-27B) con cabeza Multi-Token Prediction (MTP) |
| Parametros totales | no disponible (el ID indica 27B, pero el recuento no esta verificado en el repo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de quickstart usa `-c 32768` |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, Q2_K, IQ3_XS (cabeza MTP en Q8_0) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Los pesos derivan del modelo base Qwen/Qwen3.8-27B, del que no se proporciona informacion sobre arquitectura interna, numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO. Lo que si documenta la model card es que el modelo conserva una cabeza Multi-Token Prediction identificada como `blk.64.*`, que actua como draft head para speculative decoding nativo de llama.cpp.

El proceso de cuantizacion es el aporte principal de este repositorio: se generan cuatro variantes GGUF con distintas relaciones de bits por peso (2,73 BPW para IQ2_XXS, 3,28 BPW para Q2_K) y se mantiene la cabeza MTP en Q8_0 en los builds IQ2_* e IQ3_XS para no degradar la aceptacion del draft. El autor menciona el uso de imatrix (tag `imatrix`) en el proceso de cuantizacion, aunque no detalla el dataset de calibracion. No se indica si el entrenamiento del modelo base incluyo tecnicas como decodificacion especulativa durante el preentrenamiento o si la cabeza MTP se anadio en una fase posterior.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Razonamiento de clase 27B segun el autor, aunque no hay evaluacion publicada en el repo.
- Decodificacion especulativa nativa mediante la cabeza MTP preservada (`--spec-type draft-mtp --spec-draft-n-max 2`).
- Compatibilidad con llama.cpp y con endpoints compatibles (tag `endpoints_compatible`).
- Integracion declarada con el stack VoidBall de Luculent Technology, que incluye revision por arquetipos, memoria persistente SQLite WAL/FTS5 y contencion a nivel de sistema operativo.
- Soporte de tool calling, function calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Inferencia local de un modelo de clase 27B en GPU de consumo: las variantes IQ2_XXS (~8,8 GB) e IQ2_XS (~9,3 GB) estan pensadas para tarjetas de 12 GB, lo que permite ejecutar un modelo de mayor tamano del que cabria en precision completa en un equipo domestico.
- Aceleracion de la decodificacion en llama.cpp: al conservar la cabeza MTP en Q8_0, el servidor puede usar speculative decoding nativo con `--spec-draft-n-max 2`, lo que segun el autor reduce la latencia de generacion entre 1,4x y 2x en tareas de razonamiento de varios pasos.
- Despliegue en entornos con VRAM limitada y contexto largo: el ejemplo de quickstart combina `-c 32768` con cuantizacion de cache KV (`-ctk q4_0 -ctv q4_0`), lo que permite ventanas de 32K tokens en 12-16 GB de VRAM.
- Integracion en el stack VoidBall: el autor indica que estos builds estan probados dentro de VoidBall, un stack de control con capas L0-L9, revision por arquetipos escalada y memoria persistente SQLite, orientado a agentes autonomos con contencion a nivel de sistema operativo.
- Prototipado de agentes conversacionales con memoria persistente: la combinacion de VoidBall con SQLite WAL/FTS5 permite mantener historial y recuperacion por texto completo sin depender de un daemon Docker.
- Evaluacion comparativa de cuantizaciones de 2 bits: el repositorio ofrece cuatro niveles (IQ2_XXS, IQ2_XS, Q2_K, IQ3_XS) que permiten medir el compromiso entre tamano, velocidad y calidad en un mismo modelo base.
- Servidores compatibles con endpoints: el tag `endpoints_compatible` sugiere que los GGUF pueden servirse a traves de llama-server y consumirse desde clientes que hablen la API de endpoints estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun el autor: 12 GB para IQ2_XXS (~8,8 GB, 2,73 BPW) e IQ2_XS (~9,3 GB); 16-20 GB para Q2_K (~10,44 GiB, 3,28 BPW); 16 GB para IQ3_XS (~12,5 GB).
- El ejemplo de quickstart usa `-ngl 99` (todas las capas en GPU) y cache KV cuantizada a q4_0, lo que reduce la VRAM adicional necesaria para el contexto.
- Cabe en GPU de consumo de 12 GB, 16 GB y 20 GB; no se especifican modelos concretos de GPU (RTX 4090, etc.) en la informacion proporcionada.
- Opciones de despliegue: llama.cpp (llama-server), con soporte de speculative decoding MTP; VoidBall como entorno recomendado por el autor. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: el autor reporta una mejora de decodificacion de aproximadamente 1,4x a 2x con `--spec-type draft-mtp --spec-draft-n-max 2`; no se dan tokens por segundo absolutos.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas del modelo base en la informacion proporcionada, por lo que no es posible construir una comparativa fiable con alternativas de la misma categoria. Como referencia estructural, este repositorio se diferencia de cuantizaciones GGUF convencionales de modelos Qwen de clase 27B en que preserva la cabeza MTP en Q8_0, lo que habilita speculative decoding nativo; no se dispone de comparaciones publicadas frente a otras cuantizaciones del mismo modelo base.

## Limitaciones y advertencias

- La cuantizacion a 2 bits (IQ2_XXS, IQ2_XS) implica una perdida de calidad respecto al modelo base que el autor no cuantifica; la afirmacion de "cero perdida de calidad" se refiere a la aceleracion por speculative decoding, no a la precision de los pesos.
- No hay resultados de benchmarks publicados que respalden el rendimiento del modelo cuantizado.
- No se especifican los idiomas soportados ni el comportamiento multilingue.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de los pesos ni la VRAM a partir del ID del repositorio.
- El modelo base Qwen/Qwen3.8-27B no aparece documentado en la informacion proporcionada; no se puede confirmar su arquitectura interna, dataset de entrenamiento ni regimen de alineacion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y las cuantizaciones deben cumplir las condiciones de atribucion correspondientes.
- La integracion con VoidBall es una recomendacion del autor; no hay evidencia independiente de su funcionamiento ni de la seguridad del stack.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; debe asumirse el comportamiento tipico de un modelo de lenguaje de su clase.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Luculent-Technology/Qwen3.8-27B-MTP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Stack VoidBall (GitHub): https://github.com/LuculentTechnology/VoidBall-Cybernetic-AGI-System
