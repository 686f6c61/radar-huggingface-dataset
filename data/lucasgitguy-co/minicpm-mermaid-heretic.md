# Lucasgitguy-co/minicpm-mermaid-heretic

## Resumen

MiniCPM-V 4.7 1B Mermaid Heretic es un ajuste fino del modelo vision-language MiniCPM-V 4.7 de 1B de parametros, orientado especificamente a la conversion de diagramas e imagenes en codigo Mermaid. Lo publica el usuario Lucasgitguy-co bajo licencia Apache 2.0 y se distribuye en formato Safetensors BF16 (3,1 GB) dentro del ecosistema Transformers, con la arquitectura `MiniCPMV4_7ForConditionalGeneration`. El modelo combina un backbone de lenguaje de aproximadamente 1.550 millones de parametros totales con un codificador visual, y hereda la pipeline `image-text-to-text` del modelo base.

El interes del checkpoint reside en su especializacion: no es un VLM generalista, sino un modelo afinado para la tarea concreta de traducir diagramas a sintaxis Mermaid, un formato de texto para generar diagramas de flujo, secuencias y clases en Markdown. El sufijo "Heretic" hace referencia a la herramienta de ablacion de alineamiento del mismo nombre, si bien la model card aclara que la licencia de dicha herramienta es independiente de la de los artefactos del modelo. El repositorio incluye pesos, tokenizer, chat template y configuracion de procesador, ademas de variantes GGUF y MLX.

La relevancia practica es acotada pero clara: cubre un nicho de automatizacion documental (diagramas a codigo) con un modelo pequeno que cabe en hardware de consumo, y sirve como ejemplo de fine-tuning de un VLM de 1B para una tarea de dominio. No obstante, la propia model card advierte de que no documenta datos de entrenamiento, procedimiento ni resultados de benchmark, por lo que la calidad medida no esta respaldada por evaluaciones publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPMV4_7ForConditionalGeneration (transformer vision-language, vision encoder + LLM decoder) |
| Parametros totales | 1.554.476.272 (aprox. 1,55 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos originales); variantes GGUF (cuantizaciones dinamicas calibradas) y MLX 4-bit / 8-bit |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); tambien GGUF y MLX |

## Arquitectura y entrenamiento

El modelo parte de la familia MiniCPM-V 4.7, una arquitectura vision-language que empareja un codificador de imagen con un decoder de lenguaje de tipo transformer; la configuracion declara la clase `MiniCPMV4_7ForConditionalGeneration` y requiere una version de Transformers que incluya dicha arquitectura (la model card menciona Transformers 5.18.0). El checkpoint se distribuye en BF16 con tokenizer, chat template y procesador incluidos, lo que permite su carga directa con la libreria `transformers`.

No hay informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card remite a un informe tecnico (`docs/paper.md` y PDF) y a directorios `training/` y `calibration/` para el procedimiento de entrenamiento y el conjunto de calibracion de las cuantizaciones GGUF, pero no se aportan cifras en el material inspeccionado. El autor vincula datasets relacionados (una coleccion de texto e imagenes de diagramas Mermaid y una coleccion de texto en ingles y neerlandes), aunque aclara que esos enlaces no establecen el split exacto de entrenamiento de cada checkpoint. El sufijo "Heretic" sugiere el uso de la herramienta de ablacion de alineamiento Heretic durante el proceso, sin que se detallen sus efectos.

## Capacidades

- Generacion de codigo Mermaid a partir de imagenes de diagramas (diagramas de flujo, secuencias y otros tipos soportados por Mermaid).
- Comprension de imagen y texto combinados (pipeline `image-text-to-text`).
- Generacion de texto conversacional en ingles.
- Razonamiento visual basico heredado del modelo base MiniCPM-V.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la metadata (`language: en`).
- Capacidades especiales (modo thinking, vision, audio): vision confirmada; thinking y audio no disponibles.

## Casos de uso

- Conversion de diagramas a codigo en documentacion tecnica: a partir de una captura de un diagrama de flujo, el modelo genera el bloque Mermaid correspondiente para insertarlo en un README o wiki. Es adecuado por su especializacion y su tamano reducido.
- Automatizacion de pipelines de documentacion: integrar el modelo en un flujo que reciba imagenes de arquitectura y produzca ficheros `.md` con diagramas versionables en Git, validando la sintaxis Mermaid antes de publicar.
- Extraccion de diagramas desde PDFs o presentaciones: procesar paginas escaneadas, detectar el diagrama y transcribirlo a Mermaid para su edicion posterior.
- Asistencia a equipos de ingenieria: herramienta local que convierte bocetos de pizarra en diagramas de secuencia o de clases editables, sin enviar imagenes a servicios en la nube gracias a su tamano (1,55B parametros).
- Prototipado de interfaces de edicion visual: usar el modelo como backend de un editor que permita alternar entre imagen y codigo Mermaid, aprovechando la variante GGUF para despliegue en portatiles.
- Investigacion sobre fine-tuning de VLM pequenos: servir de referencia reproducible para experimentos de especializacion de MiniCPM-V en tareas de dominio con hardware de consumo.
- Generacion de diagramas para documentacion de onboarding: convertir diagramas de arquitectura corporativa en Mermaid para mantenerlos actualizados en repositorios internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los datos de evaluacion detallados no estan documentados en los artefactos inspeccionados y que los ejemplos de carga son orientativos, no una afirmacion de calidad medida.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,1 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica, entre 4 y 6 GB para contextos moderados.
- VRAM estimada en cuantizacion 4-bit (GGUF o MLX): del orden de 1 a 2 GB de pesos, lo que permite ejecucion en GPUs integradas y Apple Silicon.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas en BF16 (RTX 3060, RTX 4060, RTX 4090); A100 o H100 no son necesarias por el tamano del modelo.
- Cabe en GPU consumer: si, incluidas GPUs de gama media y portatiles con 8 GB.
- Opciones de despliegue: `transformers` (requiere version con `MiniCPMV4_7ForConditionalGeneration`), llama.cpp / Ollama mediante la variante GGUF, y MLX en macOS con las variantes 4-bit y 8-bit. vLLM y TGI: no confirmado en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-V 4.7 1B Mermaid Heretic | 1,55B | no disponible | Diagramas a Mermaid | Apache 2.0 | HF (safetensors, GGUF, MLX) |
| MiniCPM-V 4.7 (base) | no disponible en la informacion | no disponible | VLM generalista | no disponible | HF |
| Qwen2.5-VL 3B | ~3B | no disponible en la informacion | VLM generalista | no disponible en la informacion | HF |
| SmolVLM 2B | ~2B | no disponible en la informacion | VLM generalista ligero | no disponible en la informacion | HF |

La comparativa es orientativa: los datos del modelo base y de las alternativas no se han verificado en la informacion proporcionada. La diferencia principal frente a los VLM generalistas es la especializacion en Mermaid, no el rendimiento bruto.

## Limitaciones y advertencias

- Ausencia de benchmarks publicados: no hay evidencia medida de calidad en la conversion de diagramas; la model card lo advierte explicitamente.
- Riesgo de alucinacion en la sintaxis Mermaid: el propio autor recomienda validar el codigo generado antes de usarlo.
- Idioma: solo ingles segun la metadata; el rendimiento en castellano no esta documentado.
- Contexto: no se especifica la longitud de ventana, lo que impide planificar tareas con imagenes y textos largos.
- Datos de entrenamiento no documentados: no se puede evaluar la composicion del dataset ni posibles sesgos derivados de los datasets vinculados (texto en ingles y neerlandes, imagenes de diagramas).
- Licencia: Apache 2.0 permite uso comercial, pero deben conservarse los avisos de atribucion y las notas de terceros (ficheros LICENSE y NOTICE); la licencia de la herramienta Heretic es independiente.
- Madurez: 113 descargas y 0 likes en el momento de la consulta; es un checkpoint reciente y poco validado por la comunidad.
- Dependencia de version de Transformers: requiere una release que incluya la arquitectura `MiniCPMV4_7ForConditionalGeneration`, lo que puede complicar despliegues con versiones antiguas.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic-gguf
- Variante MLX 4-bit: https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic-MLX-8bit
- Coleccion Mermaid models: https://huggingface.co/collections/Lucasgitguy-co/mermaid-models-6aec32e19fcffdc51361686e
- Dataset de texto e imagenes de diagramas: https://huggingface.co/datasets/Lucasgitguy-co/mermaid-diagram-text-images
- Dataset de texto en ingles y neerlandes: https://huggingface.co/datasets/Lucasgitguy-co/mermaid-text-en-nl
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
