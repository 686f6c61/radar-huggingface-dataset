# ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF es un repositorio de cuantizaciones GGUF publicadas por ggufvault a partir del modelo base `xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic`, un derivado de la linea `Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B`. El modelo combina la arquitectura `Qwen3_5ForConditionalGeneration` con un proceso de destilacion y ajuste supervisado (SFT) orientado a razonamiento y matematicas, segun las etiquetas del repositorio.

El repositorio no contiene pesos en precision completa, sino unicamente ficheros GGUF optimizados mediante calibracion imatrix (perfil `sota_protect`, corpus de referencia `bartowski_v6`) en tres niveles: IQ4_NL, IQ4_XS e IQ3_M. El objetivo es permitir inferencia local en equipos de consumo con llama.cpp, Ollama, LM Studio, Jan u Open WebUI, manteniendo una huella de memoria de entre 3 y 3,5 GB.

Con 4,54 mil millones de parametros declarados en la model card (4.326.350.848 pesos en los metadatos del Hub), licencia Apache-2.0 y soporte declarado para seis idiomas (ingles, chino, coreano, japones, espanol y ruso), el modelo se posiciona como una opcion ligera para despliegue en local con capacidad de razonamiento y tool calling. El repositorio registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer decoder-only) |
| Parametros totales | 4,54 B declarados en la model card (4.326.350.848 pesos en metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama.cpp usa `-c 8192`, pero no se especifica el maximo nativo) |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw), IQ3_M (~3,66 bpw); iMatrix con proteccion de tensores de salida/embedding en Q8_0 |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en formato transformers/safetensors |

## Arquitectura y entrenamiento

La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, un transformer decoder-only de la familia Qwen 3.5 con 4,54 B de parametros. Las etiquetas del repositorio indican que el modelo base se construyo mediante destilacion (`distillation`) desde un modelo mayor de la familia DeepSeek, seguido de ajuste supervisado (`sft`) y entrenamiento orientado a matematicas (`math`). Tambien aparece la etiqueta `mtp` (multi-token prediction), aunque no se detalla su implementacion ni si se emplea en inferencia.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal. Las cuantizaciones de este repositorio se generaron con llama.cpp usando calibracion imatrix y un perfil de proteccion de tensores (`sota_protect`) con corpus de referencia `bartowski_v6`, lo que segun el autor mejora la fidelidad frente a cuantizaciones K-quant estaticas de tamano similar.

## Capacidades

- Generacion de texto conversacional con formato de prompt ChatML (`<|im_start|>` / `<|im_end|>`).
- Razonamiento y matematicas: el modelo base esta etiquetado con `reasoning` y `math`, y la model card menciona el uso de etiquetas think en el modelo de origen.
- Soporte de tool calling / function calling mediante el bloque `<tools>` en el prompt de sistema y respuestas `<tool_call>` con argumentos en JSON.
- Capacidades multilingues declaradas para ingles, chino, coreano, japones, espanol y ruso.
- Ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el Hub).
- No se declaran capacidades de vision, audio ni modo agente multi-paso explicito.

## Casos de uso

- Asistente conversacional local en portatil: con la cuantizacion IQ4_XS (2,79 GB) y unos 3,4 GB de VRAM/RAM, el modelo puede ejecutarse en GPUs de consumo de 6-8 GB mediante Ollama o LM Studio para tareas de chat general sin conexion.
- Razonamiento matematico asistido: el ajuste SFT orientado a matematicas y la etiqueta `reasoning` lo hacen adecuado para resolver problemas paso a paso en entornos educativos o de prototipado, siempre con verificacion humana.
- Automatizacion con tool calling: el formato `<tools>` / `<tool_call>` permite integrarlo en flujos que invocan APIs externas (calendario, busqueda, calculadoras) desde un servidor compatible con OpenAI montado con `llama-server`.
- Generacion de codigo en pipelines locales: puede usarse como asistente de autocompletado o explicacion de codigo en editores integrados con llama.cpp, aunque sin benchmarks publicados que respalden su calidad frente a modelos de codigo especializados.
- Atencion multilingue en seis idiomas: util para prototipos de soporte o traduccion interna en ingles, chino, coreano, japones, espanol y ruso, con la cautela de que no hay evaluaciones multilingues publicadas.
- Despliegue en entornos con restricciones de memoria: la variante IQ3_M (2,40 GB, ~3 GB de RAM/VRAM) permite ejecutar el modelo en mini-PC o Raspberry Pi 5 con 8 GB, a costa de mayor perdida de precision.
- Prototipado de agentes conversacionales: combinando el formato ChatML con tool calling se pueden construir agentes de un solo paso en entornos de desarrollo, aunque el soporte multi-paso no esta documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM minima estimada segun la model card: ~3,5 GB para IQ4_NL, ~3,4 GB para IQ4_XS y ~3,0 GB para IQ3_M.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para IQ4_XS/IQ4_NL (por ejemplo GTX 1650 4 GB, RTX 3050 6 GB, RTX 4060 8 GB). En A100, H100 o RTX 4090 el modelo cabe sobradamente y queda limitado por ancho de banda de memoria, no por capacidad.
- Cabe en GPU de consumo: si, en tarjetas de 4 GB o superiores con las cuantizaciones IQ4; en 3 GB solo con IQ3_M.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (`ollama run hf.co/ggufvault/...:IQ4_XS`), LM Studio, Jan y Open WebUI. El repositorio tambien menciona compatibilidad con endpoints.
- Latencia y throughput: no disponibles; no se publican mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF (este) | 4,54 B | no disponible | Apache-2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Cuantizacion imatrix de un derivado destilado de DeepSeek sobre Qwen 3.5 |
| DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF (mismo autor) | 4,54 B | no disponible | Apache-2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Cuantizaciones K-quant estaticas del mismo modelo base |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic | 4,54 B | no disponible | Apache-2.0 | transformers/safetensors | Modelo base sin cuantizar |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B | no disponible | no disponible | no disponible | no disponible | Linea upstream citada en la model card |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a otros modelos de 4 B de la misma categoria.

## Limitaciones y advertencias

- El sufijo "UNCENSORED-heretic" indica que el modelo base ha sido modificado para reducir rechazos de contenido; esto implica mayor riesgo de generar contenido inapropiado o danino y requiere filtros adicionales en produccion.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que permitan estimar la fiabilidad factual.
- La longitud de contexto nativa no esta documentada; el ejemplo de llama.cpp usa 8192 tokens, pero no se confirma que sea el maximo soportado.
- Las cuantizaciones IQ3_M e IQ4_XS introducen perdida de precision frente al modelo base; para tareas sensibles a exactitud conviene usar IQ4_NL o las K-quants del repositorio hermano.
- El soporte multilingue se declara por etiquetas, sin evaluaciones publicadas por idioma; el rendimiento en espanol, coreano, japones o ruso puede ser inferior al de ingles y chino.
- Aunque la licencia es Apache-2.0, el modelo base y los datos de entrenamiento subyacentes pueden tener condiciones adicionales no reflejadas en este repositorio; conviene revisar la model card del modelo base antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026, por lo que no existe validacion comunitaria ni informes independientes de calidad.
- El soporte de tool calling depende del formato de prompt documentado; no hay garantia de que otros formatos o plantillas funcionen correctamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Linea upstream: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B
- Repositorio hermano con K-quants: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
