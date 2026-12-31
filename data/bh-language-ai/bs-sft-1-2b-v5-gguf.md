# BH-Language-AI/bs-sft-1.2b-v5-GGUF

## Resumen
`bs-sft-1.2b-v5-GGUF` es la version cuantizada en formato GGUF del modelo `bs-sft-1.2b-v5`, un modelo de generacion de texto de 1,2 mil millones de parametros desarrollado por BH-Language-AI y especializado en bosnio (`bs`). Se trata de un modelo entrenado desde cero y posteriormente refinado mediante un SFT de "repair" (correccion) que, segun la model card, mejora tareas como la clasificacion de intenciones.

La relevancia de esta ficha reside en que el artefacto publicado es la conversion a GGUF (Q4_K_M y Q8_0) del modelo base, pensada para su uso directo en llama.cpp y Ollama sobre hardware de consumo con tan solo 2-6 GB de RAM. El autor declara haber verificado la conversion (disposicion interleave de q/k, permutacion de v/o/mlp, y tokenizador alineado con `bs-65k`) ademas de comprobar generacion y clasificacion de ejemplo.

El modelo tiene una licencia Apache 2.0, un peso completo de 1.233.992.448 parametros segun los metadatos del Hub y un repositorio de 2,1 GB. No se dispone de datos sobre arquitectura interna, longitud de contexto, datos de entrenamiento ni resultados de benchmarks detallados, por lo que estos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el autor menciona pipeline de conversion llama.cpp compatible con disposicion interleave q/k y v/o/mlp) |
| Parametros totales | 1.233.992.448 (~1,2B) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (745 MB), GGUF Q8_0 (1,3 GB) |
| Idiomas soportados | bosnio (`bs`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
No se dispone de informacion publicada sobre el tipo exacto de arquitectura (por ejemplo, si es un transformer decoder-only denso ni su configuracion de numero de capas, cabezas o dimension de embedding). Lo unico indicado en la model card es que el modelo esta entrenado "desde cero" y refinado con un SFT de reparacion ("od nule + repair SFT"), y que el tokenizador produce identificadores identicos a los de `bs-65k` segun la verificacion con llama-tokenize.

Tampoco se especifican el numero total de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. No hay informacion sobre innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades
- Generacion de texto en bosnio, verificada con el prompt de ejemplo "Glavni grad Bosne i Hercegovine je", que produce "Sarajevo, koje je ujedno i najveći grad u državi."
- Clasificacion de intenciones, verificada con el ejemplo "Možeš li mi reci cijenu dostave?" clasificado como "upit".
- Compatibilidad con llama.cpp y Ollama (tags `gguf`, `llama.cpp`, `ollama`).
- Tarea de pipeline: text-generation (`text-generation`), con compatibilidad declarada de endpoints (`endpoints_compatible`).
- No consta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio, thinking mode ni capacidades multilingues mas alla del bosnio.

## Casos de uso
- Generacion de texto en bosnio en local: el modelo puede ejecutarse en un portatil con 2-4 GB de RAM mediante la cuantizacion Q4_K_M, util para completar frases, redactar borradores o generar texto corto en entornos sin GPU.
- Clasificacion de intenciones en soporte: la tarea de clasificacion verificada (consulta sobre precio de envio -> "upit") permite rutear mensajes de usuarios en una capa inicial de atencion al cliente.
- Prototipado educativo de modelos en lengua bosnia: al ser un modelo pequeno (1,2B) entrenado desde cero con licencia Apache 2.0, sirve para experimentar con ajuste fino y evaluacion en bosnio sin coste de infraestructura.
- Pruebas de integracion con Ollama: mediante `ollama run hf.co/BH-Language-AI/bs-sft-1.2b-v5-GGUF` se puede desplegar un servidor local para validar pipelines de inferencia antes de escalar a modelos mayores.
- Comparativa de cuantizaciones: permite enfrentar Q4_K_M (745 MB) frente a Q8_0 (1,3 GB) para medir el equilibrio entre precision y consumo de memoria, algo documentado parcialmente en la model card (diferencias de ~10 % en predicciones respecto a `transformers`).
- Evaluacion de modelos aplicados a bosnio en dispositivos modestos: para investigadores que necesitan un baseline bosnio en CPU sin GPU dedicada, con un peso total de 2,1 GB en el repositorio.

## Benchmarks y rendimiento
La model card indica que los resultados de BosnianBench para v5 se midieron a traves de `transformers`, no a traves de llama.cpp, y cita un overall de 62,06 y MC v3.1 de 39,53 %. No se proporcionan tablas comparativas con modelos similares ni resultados de MMLU, HumanEval o GSM8K.

| Evaluacion | Resultado | Entorno |
|---|---|---|
| BosnianBench overall | 62,06 | transformers |
| BosnianBench MC v3.1 | 39,53 % | transformers |
| Diferencia GGUF vs transformers | ~10 % de predicciones | runtime numerico |

## Requisitos de hardware
- VRAM/RAM para Q4_K_M: 745 MB de fichero, recomendado 2-4 GB de RAM segun la model card.
- VRAM/RAM para Q8_0: 1,3 GB de fichero, recomendado 3-6 GB de RAM segun la model card.
- GPU: no se especifican GPU recomendadas. Por tamano (1,2B), el modelo cabe en GPU de consumo (por ejemplo, una RTX 4090 o incluso tarjetas con 4-8 GB), pero no hay datos verificado de rendimiento en GPU publicados.
- Despliegue: llama.cpp (`llama-cli -m bs-sft-1.2b-v5-Q4_K_M.gguf -p "..." -n 32`) y Ollama (`ollama run hf.co/BH-Language-AI/bs-sft-1.2b-v5-GGUF`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. En la informacion proporcionada no se identifican modelos comparables de la misma lengua o tamano con datos suficientes para una comparativa.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta de forma especifica; al ser un modelo de 1,2B entrenado desde cero, es esperable un riesgo alto en tareas de conocimiento abierto.
- Limitaciones de idioma: soporta unicamente bosnio (`bs`) segun el metadato `language: [bs]`.
- Longitud de contexto: no disponible, lo que impide planificar tareas de contexto largo.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion; no obstante, no se han documentado condiciones adicionales en la informacion disponible.
- Caveats de produccion: la model card advierte de una diferencia de aproximadamente el 10 % en predicciones entre la ejecucion en GGUF (llama.cpp) y en `transformers` por diferencias de numerica de runtime; los benchmarks citados (BosnianBench 62,06 overall) no se midieron en GGUF.
- Calificacion de tarea limitada: las comprobaciones publicadas cubren generacion de ejemplo y clasificacion de ejemplo, no un conjunto exhaustivo de tareas.

## Enlaces
- Hugging Face: https://huggingface.co/BH-Language-AI/bs-sft-1.2b-v5-GGUF
- Modelo base: https://huggingface.co/BH-Language-AI/bs-sft-1.2b-v5
- Repositorio llama.cpp (referido por el formato del artefacto): https://github.com/ggerganov/llama.cpp
- Ollama (referido en la model card): https://ollama.com/
