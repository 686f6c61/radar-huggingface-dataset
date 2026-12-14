# mradermacher/IteraCoder-0.8B-Adaptive-i1-GGUF

## Resumen

IteraCoder-0.8B-Adaptive-i1-GGUF es la distribucion en formato GGUF del modelo IteraCoder-0.8B-Adaptive, publicada por el cuantizador mradermacher. El modelo original lo desarrolla IteraCompute y se presenta como un modelo especializado en codigo, agentes de ingenieria de software (swe-agent), uso de herramientas y function calling, con un mecanismo de razonamiento adaptativo. La variante i1 emplea cuantizacion con matriz de importancia (imatrix), lo que suele mejorar la calidad respecto a cuantizaciones estaticas del mismo tamano.

El modelo parte de una arquitectura etiquetada como qwen3.5 / qwen3_5, con soporte multimodal (vision) y un componente MTP (multi-token prediction) segun las etiquetas de la model card. El entrenamiento se realizo sobre el dataset IteraCoder-Adaptive-Agent-SFT-ORPO, combinando SFT y ORPO, y se menciona tambien el uso de LoRA. Esta pensado para entornos de agentes que necesitan llamar funciones y resolver tareas de codigo de varios pasos.

Su relevancia practica esta en el tamano reducido (0.8B, segun el nombre) y en la disponibilidad de cuantizaciones GGUF de muy bajo peso (desde 0.5 GB), lo que permite ejecutarlo en hardware de consumo y en entornos con recursos limitados. La licencia Apache 2.0 facilita su adopcion comercial. Los idiomas declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en qwen3.5 (etiqueta qwen3_5), con MTP y soporte multimodal segun tags |
| Parametros totales | 0.8B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, IQ4_XS, IQ4_NL, Q5_K_S, Q5_K_M, Q6_K; estaticas en repositorio separado |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (transformers, gguf) |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como qwen3.5 / qwen3_5, lo que indica una arquitectura transformer derivada de la familia Qwen 3.5. Las etiquetas incluyen "multimodal" y "mtp", lo que sugiere soporte de vision y un mecanismo de prediccion multi-token. No se detalla en la informacion disponible el numero de capas, dimensiones ocultas ni la longitud de contexto nativa.

El entrenamiento se realizo sobre el dataset IteraCoder-Adaptive-Agent-SFT-ORPO, que combina una fase de SFT (supervised fine-tuning) con ORPO (odds ratio preference optimization). Se menciona el uso de LoRA, lo que apunta a un ajuste eficiente en parametros sobre un modelo base. El enfasis del dataset esta en agentes de codigo, uso de herramientas y razonamiento adaptativo. No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion exacta del dataset ni detalles sobre el pipeline de RLHF mas alla de ORPO.

## Capacidades

- Generacion de codigo en multiples lenguajes, orientada a tareas de ingenieria de software.
- Razonamiento adaptativo (adaptive-reasoning): el modelo puede ajustar el esfuerzo de razonamiento segun la tarea, segun la etiqueta del modelo.
- Uso de herramientas y function calling: soporte declarado para tool-use y function-calling.
- Comportamiento de agente SWE: disenado para flujos de trabajo de agentes de codigo de varios pasos.
- Capacidades multimodales (vision): el modelo se describe como vision model, con archivos mmproj en el repositorio estatico.
- Capacidades multilingues limitadas a ingles y chino.
- Conversacional: etiqueta conversational en Hugging Face.
- Prediccion multi-token (MTP) segun las etiquetas.

## Casos de uso

- Agente de codigo en pipelines de CI/CD: el modelo puede integrarse como agente que interpreta errores de build, propone parches y llama a herramientas del sistema, gracias a su soporte de function calling y su enfoque swe-agent.
- Asistente de autocompletado y refactorizacion en IDE: su tamano reducido permite ejecucion local con baja latencia, adecuado para sugerencias en tiempo real dentro del editor.
- Automatizacion de tareas de mantenimiento de repositorios: clasificacion de issues, generacion de descripciones de pull requests y triaje de errores, usando el modo conversacional y el razonamiento adaptativo.
- Ejecucion en dispositivos con recursos limitados: las cuantizaciones de 0.5-0.7 GB permiten desplegar el modelo en portatiles, Raspberry Pi o contenedores sin GPU dedicada.
- Prototipado rapido de agentes con tool calling: util para validar arquitecturas de agentes antes de escalar a modelos mayores, gracias a su licencia permisiva y bajo coste de inferencia.
- Analisis de capturas o diagramas de codigo: al ser un modelo con vision, puede procesar imagenes de interfaces o diagramas para generar codigo o explicaciones, usando los archivos mmproj del repositorio estatico.
- Educacion y formacion en programacion: asistente local que explica fragmentos de codigo y responde en ingles o chino sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 0.5 GB y 0.8 GB segun la cuantizacion i1 elegida (desde IQ1_S hasta Q6_K), segun los tamanos de archivo publicados.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1050, RTX 3050, RTX 4060, etc.); tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput: no disponible en la informacion proporcionada; por el tamano, se espera alta velocidad en hardware consumer, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| IteraCoder-0.8B-Adaptive-i1-GGUF | 0.8B | no disponible | apache-2.0 | GGUF | Especializado en codigo y agentes, vision, MTP |
| Qwen2.5-Coder-0.5B | 0.5B | 32K (segun familia) | apache-2.0 | safetensors, GGUF | Especializado en codigo, sin vision declarada |
| Qwen2.5-Coder-1.5B | 1.5B | 32K (segun familia) | apache-2.0 | safetensors, GGUF | Mayor capacidad, mas recursos |
| SmolLM2-1.7B | 1.7B | 8K (segun familia) | apache-2.0 | safetensors, GGUF | Generalista, no especializado en agentes |

Nota: los datos de los modelos comparables corresponden a conocimiento general de sus familias y no se han verificado en la informacion proporcionada; deben contrastarse antes de usarse en produccion.

## Limitaciones y advertencias

- El recuento de parametros (0.8B) procede del nombre del modelo y no esta verificado; no debe inferirse VRAM exacta a partir de el.
- No se dispone de datos sobre sesgos del modelo; al entrenarse en ingles y chino, el rendimiento en castellano puede ser limitado.
- Riesgo de alucinacion inherente a modelos de este tamano, especialmente en tareas de codigo donde puede generar APIs o funciones inexistentes.
- La longitud de contexto no esta documentada, lo que dificulta planificar tareas con ventanas largas.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base y del dataset de entrenamiento antes de un uso comercial.
- Las cuantizaciones de muy baja precision (IQ1, IQ2) degradan notablemente la calidad; para produccion se recomienda Q4_K_M o superior.
- El modelo es una cuantizacion de terceros (mradermacher), no la version oficial de IteraCompute; para maxima fidelidad usar el modelo base.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de rendimiento frente a alternativas.

## Enlaces

- Repositorio GGUF i1: https://huggingface.co/mradermacher/IteraCoder-0.8B-Adaptive-i1-GGUF
- Repositorio GGUF estatico: https://huggingface.co/mradermacher/IteraCoder-0.8B-Adaptive-GGUF
- Modelo base: https://huggingface.co/IteraCompute/IteraCoder-0.8B-Adaptive
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#IteraCoder-0.8B-Adaptive-i1-GGUF
