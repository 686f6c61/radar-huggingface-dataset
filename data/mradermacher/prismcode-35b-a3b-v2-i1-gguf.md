# mradermacher/PrismCode-35B-A3B-v2-i1-GGUF

## Resumen

PrismCode-35B-A3B-v2-i1-GGUF es la version cuantizada con imatrix del modelo PrismCode-35B-A3B-v2, desarrollado por el usuario flintglass y cuantizado por mradermacher. Se trata de un modelo de lenguaje especializado en generacion de codigo, construido sobre una arquitectura Qwen3 de tipo MoE (mixture of experts) con 35.505.251.456 parametros totales y aproximadamente 3.000 millones de parametros activos por token, segun indica el sufijo A3B del nombre. El modelo base fue entrenado con tecnicas de RLVR (reinforcement learning with verifiable rewards) y GRPO, y evaluado con EvalPlus, lo que lo orienta a tareas de programacion verificable.

Esta ficha cubre especificamente el repositorio de cuantizaciones GGUF generadas con imatrix (etiqueta i1), que incluye desde variantes IQ1_S de 8,5 GB hasta Q6_K de 29,5 GB. La relevancia practica de este repositorio es que permite ejecutar un modelo MoE de 35B en hardware de consumo mediante cuantizacion agresiva, manteniendo la posibilidad de desplegarlo con llama.cpp u Ollama. La licencia es Apache 2.0, lo que facilita su uso comercial.

El modelo esta orientado al ingles y a tareas de codigo, con soporte de Python como lenguaje destacado segun las etiquetas del repositorio. La model card del cuantizador es escueta y remite al modelo base para detalles de entrenamiento y evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE basado en Qwen3 |
| Parametros totales | 35.505.251.456 |
| Parametros activos | aproximadamente 3B (inferido del sufijo A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_M, i1-Q3_K_S, i1-IQ3_S, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_K_S, i1-Q4_0, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero imatrix separado para crear cuantizaciones propias) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture of experts (MoE) derivado de la familia Qwen3, con 35.505 millones de parametros totales y aproximadamente 3.000 millones activos por token. El entrenamiento del modelo base combino tecnicas de RLVR (reinforcement learning with verifiable rewards) y GRPO (group relative policy optimization), segun las etiquetas del repositorio, lo que sugiere un ajuste orientado a mejorar la correccion de codigo mediante recompensas verificables. El dataset de entrenamiento declarado es flintglass/PrismCode-Hard-Corpus.

La cuantizacion de este repositorio emplea el metodo i1 de mradermacher, que utiliza un fichero imatrix (importance matrix) generado a partir de datos de calibracion para ponderar la cuantizacion de cada tensor. Segun el autor, las cuantizaciones IQ suelen ser preferibles a las no-IQ de tamano similar. El repositorio incluye tambien un fichero imatrix de 0,5 GB para que terceros puedan generar sus propias cuantizaciones. La model card menciona que es un modelo de vision y que los ficheros mmproj, si existen, estarian en el repositorio estatico; no se confirma en la informacion disponible que este repositorio incluya capacidades multimodales reales.

## Capacidades

- Generacion de codigo, con enfasis en Python segun las etiquetas del repositorio.
- Razonamiento orientado a tareas de programacion verificable, derivado del entrenamiento con RLVR y GRPO.
- Evaluacion y mejora de codigo mediante tecnicas asociadas a EvalPlus (segun etiquetas).
- Conversacion multi-turno (etiqueta conversational).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (thinking mode, vision, audio): la model card menciona que es un modelo de vision, pero no se detalla ni se confirma en este repositorio.

## Casos de uso

- Asistente de programacion en local: el modelo puede desplegarse con llama.cpp u Ollama en una estacion de trabajo con GPU de consumo usando cuantizaciones i1-Q4_K_M (22,2 GB) o i1-Q4_K_S (20,5 GB), ofreciendo generacion de codigo Python sin depender de la nube.
- Generacion de tests unitarios: su entrenamiento con recompensas verificables y EvalPlus lo hace adecuado para producir casos de prueba que puedan validarse automaticamente en pipelines de CI.
- Revision de codigo automatizada: con la cuantizacion i1-Q5_K_M (25,7 GB) puede integrarse en un flujo de pull requests para detectar errores y proponer correcciones en ingles.
- Prototipado rapido en entornos con VRAM limitada: la variante i1-IQ3_S (16,3 GB) permite ejecutar el modelo en GPUs de 24 GB junto con el contexto, manteniendo calidad razonable segun las notas del autor.
- Educacion y tutoria de programacion: el modelo puede explicar fragmentos de codigo y resolver ejercicios en ingles, con despliegue local que evita enviar codigo del alumno a servicios externos.
- Automatizacion de tareas de refactorizacion: mediante conversaciones multi-turno, se le puede pedir que transforme funciones o migre codigo entre versiones de librerias, revisando el resultado con el fichero imatrix y las cuantizaciones de mayor calidad (i1-Q6_K, 29,5 GB) cuando la precision sea critica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del cuantizador no incluye tablas de MMLU, HumanEval, GSM8K ni EvalPlus, y solo menciona EvalPlus como etiqueta asociada al modelo base. No se deben asumir cifras no verificadas.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 8,5 GB (i1-IQ1_S) y 29,5 GB (i1-Q6_K); la variante recomendada i1-Q4_K_M ocupa 22,2 GB y la i1-Q4_K_S 20,5 GB.
- GPU recomendadas: A100 40/80 GB o H100 para las cuantizaciones mayores y contextos largos; RTX 4090 (24 GB) para i1-Q4_K_M o i1-Q4_K_S; RTX 3090 (24 GB) en las mismas condiciones; GPUs de 16 GB para i1-IQ3_S o i1-Q3_K_S.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) con cuantizaciones IQ3, y en GPUs de 12 GB solo con cuantizaciones IQ2, con perdida notable de calidad.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el repositorio esta etiquetado como endpoints_compatible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al ser un MoE con aproximadamente 3B parametros activos, se espera un throughput superior al de un modelo denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PrismCode-35B-A3B-v2 (este, cuantizado) | 35,5B totales, ~3B activos | no disponible | Apache 2.0 | GGUF | Especializado en codigo, RLVR/GRPO |
| Qwen3-30B-A3B | 30,5B totales, ~3B activos | no disponible | Apache 2.0 | safetensors, GGUF | Base de la familia; capacidades generales y de codigo |
| Qwen2.5-Coder-32B | 32,5B densos | no disponible | Apache 2.0 | safetensors, GGUF | Denso, mas VRAM por token generado |
| DeepSeek-Coder-V2-Lite | 15,7B totales, 2,4B activos | no disponible | DeepSeek License | safetensors, GGUF | MoE de codigo, licencia mas restrictiva |

Los datos de contexto y rendimiento de los modelos comparables no se han verificado en la informacion disponible; se indican como no disponibles para evitar cifras inventadas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse principalmente con datos de codigo en ingles, puede presentar sesgo hacia convenciones y librerias del ecosistema anglosajon.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; en codigo puede manifestarse como APIs inexistentes o firmas de funciones incorrectas, por lo que se recomienda validacion automatica.
- Limitaciones de contexto o idioma: solo se declara ingles; el rendimiento en castellano no esta garantizado. La longitud de contexto no se especifica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base flintglass/PrismCode-35B-A3B-v2 y de los datos de entrenamiento (flintglass/PrismCode-Hard-Corpus).
- Caveats para produccion: las cuantizaciones por debajo de Q4 pierden calidad de forma apreciable; el autor desaconseja IQ1 e IQ2 para uso serio. La model card menciona vision sin detallar los ficheros mmproj en este repositorio, por lo que no debe asumirse soporte multimodal hasta verificarlo en el repositorio estatico.
- El repositorio tiene 0 likes y unas 4.295 descargas, lo que indica una adopcion limitada y poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/PrismCode-35B-A3B-v2-i1-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismCode-35B-A3B-v2
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/PrismCode-35B-A3B-v2-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#PrismCode-35B-A3B-v2-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCode-Hard-Corpus
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
