# Lucasgitguy-co/minicpm-mermaid-heretic-trial65-MLX-4bit

## Resumen

`Lucasgitguy-co/minicpm-mermaid-heretic-trial65-MLX-4bit` es una cuantizacion en 4 bits del modelo multimodal `minicpm-mermaid-heretic-trial65`, orientada a ejecucion en Apple Silicon mediante la libreria MLX. El modelo base deriva de la familia MiniCPM-V 4.7 (identificador de arquitectura `minicpmv4_7`), un modelo de vision-lenguaje que acepta imagenes y texto como entrada y genera texto como salida (`image-text-to-text`). El autor, Lucasgitguy-co, publica esta variante como parte de una serie de experimentos de cuantizacion (MLX 8-bit, MLX 4-bit y GGUF) con evaluacion de divergencia KL frente al modelo BF16 original.

El interes de esta ficha radica en que es un artefacto experimental de cuantizacion, no un modelo fundacional nuevo: su relevancia practica depende de la fidelidad respecto al BF16 y de su rendimiento en hardware Apple. Los datos publicados indican una divergencia KL media de 0,0818 y un 87,2 % de coincidencia en el token mas probable frente al BF16, con 86,2 tokens por segundo en un Apple M4 de 16 GB. La licencia es Apache 2.0 y el repositorio ocupa 2,7 GB.

Se trata de un modelo de nicho, con 59 descargas y sin datos publicados de parametros totales, contexto o idiomas mas alla del ingles declarado en las etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | minicpmv4_7 (vision-lenguaje, transformer multimodal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); el autor publica tambien variantes MLX 8-bit y GGUF |
| Idiomas soportados | ingles (segun etiqueta `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx`) |

## Arquitectura y entrenamiento

La arquitectura declarada en las etiquetas es `minicpmv4_7`, correspondiente a la familia MiniCPM-V 4.7 de modelos de vision-lenguaje. No se dispone de informacion en la model card sobre el numero de capas, dimensiones, mecanismos de atencion ni sobre el dataset de entrenamiento del modelo base. El modelo original (`minicpm-mermaid-heretic-trial65`) parece ser un ajuste fino experimental del autor, a juzgar por el sufijo `heretic-trial65`, pero no se documenta el procedimiento de entrenamiento ni si hubo RLHF o DPO.

La innovacion tecnica documentada en esta ficha es exclusivamente el proceso de cuantizacion: el autor emplea `mlx_vlm.convert` junto con la herramienta `lvw-calibrate` para generar la version 4-bit. La evaluacion se realiza midiendo la divergencia KL respecto al BF16 sobre un conjunto de texto reservado (`calibration/heldout.txt`), con 32 fragmentos de 512 tokens y puntuando la segunda mitad de cada uno (8.160 tokens en total), siguiendo la metodologia de `llama-perplexity` para GGUF. El repositorio incluye directorios `calibration/` y `training/` con conjuntos de calibracion, resultados y comandos, aunque su contenido no se detalla en la informacion proporcionada.

## Capacidades

- Generacion de texto a partir de imagenes y texto (pipeline `image-text-to-text`).
- Conversacion multiturno (etiqueta `conversational`).
- Procesamiento de diagramas e imagenes: el nombre del modelo sugiere especializacion en diagramas Mermaid, aunque la model card indica explicitamente que la calidad de lectura de diagramas no se ha medido.
- Capacidad multimodal de vision segun la arquitectura MiniCPM-V.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Modo de razonamiento extendido (thinking mode), audio u otras modalidades: no disponible.

## Casos de uso

- Generacion de diagramas Mermaid a partir de descripciones textuales: el modelo puede recibir una especificacion en lenguaje natural y producir codigo Mermaid, aprovechando el ajuste fino aparente del modelo base en este dominio. Requiere validacion manual, ya que no hay benchmarks publicados de esta tarea.
- Interpretacion de diagramas existentes: dado que el pipeline es `image-text-to-text`, el modelo puede recibir una imagen de un diagrama y generar una descripcion textual o codigo equivalente, util para documentar arquitecturas heredadas.
- Prototipado local en Apple Silicon: con 2,7 GB de pesos en 4 bits y 86,2 tokens/s en un M4 de 16 GB, es adecuado para pruebas de concepto en portatiles Mac sin GPU dedicada.
- Asistente conversacional multimodal en ingles: la etiqueta `conversational` y el pipeline de vision permiten construir un chatbot que responda a preguntas sobre imagenes en entornos de desarrollo local.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye conjuntos de calibracion y scripts de medicion de KLD, por lo que sirve como referencia para investigar el impacto de la cuantizacion 4-bit en modelos multimodales.
- Generacion de codigo auxiliar en pipelines de documentacion: el modelo puede integrarse en scripts que conviertan diagramas en texto o viceversa dentro de flujos de documentacion tecnica, siempre con revision humana por la tasa de coincidencia del 87,2 % frente al BF16.

## Benchmarks y rendimiento

Los unicos datos publicados son de fidelidad de cuantizacion y velocidad, medidos el 2026-12-08 sobre texto (no sobre imagenes):

| Variante | KLD media | Percentil 99 | Mismo token top | tok/s |
|---|---:|---:|---:|---:|
| MLX 8bit | 0,0014 | 0,009 | 98,1 % | 75,7 |
| MLX 4bit (este repo) | 0,0818 | 0,637 | 87,2 % | 86,2 |
| GGUF Q4_K_M (referencia) | 0,0714 | no disponible | no disponible | no disponible |
| GGUF Q4_K_M dinamico (referencia) | 0,0339 | no disponible | no disponible | no disponible |

La velocidad se midio generando 128 tokens nuevos en modo greedy sobre un Apple M4 con 16 GB, con MLX en GPU y OpenVINO en CPU como referencia. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 2,7 GB, por lo que la inferencia en 4 bits requiere aproximadamente 3 GB de memoria unificada o VRAM, mas overhead de activaciones y del codificador visual (no cuantificado en los datos disponibles).
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4) con al menos 16 GB de memoria unificada; el autor reporta 86,2 tokens/s en un M4 de 16 GB.
- Cabe en GPU de consumo: si, en Mac con memoria unificada de 16 GB o superior. No hay datos de ejecucion en GPU NVIDIA porque el formato es MLX, especifico de Apple Silicon.
- Opciones de despliegue: `mlx_vlm` (comando `mlx_vlm.generate`); el autor publica tambien variantes GGUF para llama.cpp, pero esta ficha concreta es solo MLX.
- Latencia y throughput: 86,2 tokens/s en modo greedy con 128 tokens nuevos en Apple M4 de 16 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| minicpm-mermaid-heretic-trial65-MLX-4bit (este) | no disponible | no disponible | MLX 4-bit | Apache 2.0 | KLD 0,0818; 86,2 tok/s |
| minicpm-mermaid-heretic-trial65-MLX-8bit | no disponible | no disponible | MLX 8-bit | Apache 2.0 | KLD 0,0014; 75,7 tok/s |
| minicpm-mermaid-heretic-trial65-GGUF (Q4_K_M) | no disponible | no disponible | GGUF | Apache 2.0 | KLD 0,0714 (plain), 0,0339 (dynamic) |
| minicpm-mermaid-heretic-trial65 (BF16) | no disponible | no disponible | safetensors | Apache 2.0 | Referencia de fidelidad |

No se dispone de datos para comparar con otros modelos de vision-lenguaje de tamano equivalente (por ejemplo, variantes de Qwen-VL o InternVL), ya que la informacion proporcionada no incluye sus especificaciones ni resultados.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce una divergencia KL media de 0,0818 y un percentil 99 de 0,637, con solo un 87,2 % de coincidencia en el token mas probable frente al BF16; esto implica degradacion perceptible en generacion sensible.
- La evaluacion de fidelidad se hizo solo sobre texto; no se ha medido la calidad de lectura de imagenes ni de diagramas en la version 4-bit.
- El modelo solo declara soporte de ingles; no hay datos de rendimiento en castellano.
- El modelo base es un ajuste fino experimental (`heretic-trial65`) sin documentacion de entrenamiento, por lo que su comportamiento en dominios fuera de Mermaid es incierto.
- Riesgo de alucinacion: no cuantificado; el smoke test greedy muestra una respuesta truncada ("This is a straightforward"), lo que sugiere que la generacion con pocos tokens puede no cerrar frases.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento no estan documentados, lo que puede afectar a la trazabilidad legal en produccion.
- El formato MLX limita el despliegue a Apple Silicon; para otros entornos hay que usar las variantes GGUF del mismo autor.
- El recuento de parametros no esta verificado y no debe inferirse el tamano a partir de los 2,7 GB del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic-trial65-MLX-4bit
- Modelo base: https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic-trial65
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic-trial65-GGUF
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
- Script de medicion KLD: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
