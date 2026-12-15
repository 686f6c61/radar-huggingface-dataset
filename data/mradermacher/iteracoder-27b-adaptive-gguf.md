# mradermacher/IteraCoder-27B-Adaptive-GGUF

## Resumen

IteraCoder-27B-Adaptive-GGUF es la version cuantizada en formato GGUF del modelo IteraCoder-27B-Adaptive, desarrollado por IteraCompute y convertida por mradermacher. Se trata de un modelo de 27.000 millones de parametros orientado a programacion, agentes SWE (SWE-agent), uso de herramientas (tool-use), function calling y razonamiento adaptativo, segun las etiquetas declaradas en la model card. El modelo base esta construido sobre la familia Qwen 3.5, segun los tags `qwen3.5` y `qwen3_5`.

La relevancia de esta publicacion radica en que ofrece cuantizaciones estaticas en GGUF (desde Q2_K hasta Q8_0) que permiten ejecutar un modelo de 27B en hardware de consumo mediante llama.cpp u Ollama, algo inviable con los pesos originales en precision completa. La model card indica que el modelo fue ajustado con tecnicas ORPO y LoRA sobre un dataset propio de SFT y ORPO orientado a agentes, y que soporta capacidades multimodales (archivos mmproj) y MTP (multi-token prediction).

La informacion disponible es limitada: la model card del repositorio GGUF es una ficha de cuantizacion generada automaticamente y no incluye detalles de arquitectura, contexto, entrenamiento ni benchmarks. Los datos que no aparecen en la informacion proporcionada se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen 3.5 (segun tags `qwen3.5`/`qwen3_5`); detalles internos no disponibles |
| Parametros totales | 27B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS (mencionada en metadatos); mmproj Q8_0 y f16 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en safetensors via transformers |

## Arquitectura y entrenamiento

La model card del repositorio GGUF no describe la arquitectura interna del modelo base. Los metadatos indican que se trata de un modelo basado en Qwen 3.5, con etiquetas que mencionan `multimodal`, `mtp` (multi-token prediction), `lora` y `orpo`. El modelo fue ajustado sobre el dataset `IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO`, lo que sugiere una fase de supervised fine-tuning seguida de optimizacion por preferencias con ORPO (Odds Ratio Preference Optimization), aplicada mediante adaptadores LoRA.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la longitud de contexto nativa ni innovaciones tecnicas concretas mas alla de las etiquetas declaradas. El termino "Adaptive" en el nombre y la etiqueta `adaptive-reasoning` sugieren un modo de razonamiento ajustable, pero no se detalla su funcionamiento en la informacion proporcionada.

## Capacidades

- Generacion de codigo y asistencia a la programacion (etiqueta `coding`).
- Comportamiento como agente SWE: resolucion de tareas de ingenieria de software (etiqueta `swe-agent`).
- Uso de herramientas y function calling (etiquetas `tool-use`, `function-calling`).
- Razonamiento adaptativo (etiqueta `adaptive-reasoning`); el mecanismo concreto no esta documentado.
- Capacidades multimodales, evidenciadas por la presencia de archivos `mmproj` para el proyector multimodal en las cuantizaciones GGUF.
- Prediccion multi-token (etiqueta `mtp`).
- Soporte multilingue limitado a ingles y chino.
- Conversacional (tag `conversational`).

## Casos de uso

- Asistente de programacion en IDE: el modelo puede integrarse via llama.cpp u Ollama para autocompletar y generar codigo en ingles y chino, aprovechando su orientacion a coding y su tamano de 27B para tareas de refactorizacion complejas.
- Agente de resolucion de issues (SWE-agent): con soporte de tool calling y etiqueta `swe-agent`, puede orquestar llamadas a herramientas para navegar repositorios, ejecutar tests y proponer parches en pipelines de CI/CD.
- Automatizacion de function calling en backend: su soporte de `function-calling` permite integrarlo como capa de decision que invoca APIs externas en flujos de automatizacion.
- Analisis de capturas de pantalla o diagramas tecnicos: gracias a los archivos mmproj, puede procesar imagenes junto con texto para tareas como interpretar diagramas de arquitectura o capturas de errores.
- Chat tecnico multilingue ingles-chino: adecuado para equipos o documentacion bilingue, aunque no cubre castellano.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (17,1 GB) permiten ejecutar el modelo en GPUs de consumo de 24 GB, habilitando entornos de desarrollo sin conexion a la nube.
- Generacion de codigo con razonamiento adaptativo: la etiqueta `adaptive-reasoning` sugiere que el modelo puede ajustar el esfuerzo de razonamiento segun la tarea, util para equilibrar latencia y calidad, aunque el mecanismo no esta documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de cuantizacion, sin contar overhead de contexto):
  - Q2_K: ~11,4 GB
  - Q3_K_M: ~13,8 GB
  - Q4_K_S: ~16,0 GB
  - Q4_K_M: ~17,1 GB
  - Q5_K_M: ~19,8 GB
  - Q6_K: ~22,6 GB
  - Q8_0: ~29,2 GB
  - Proyector multimodal (mmproj): 0,7 GB (Q8_0) o 1,0 GB (f16)
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano de pesos, Q4_K_M cabe en GPUs de 24 GB (por ejemplo, RTX 4090) y Q8_0 requiere GPUs de 32 GB o superiores (por ejemplo, A100 40 GB o H100).
- Cabe en GPU de consumo: si, en cuantizaciones Q2_K a Q5_K_M en GPUs de 16-24 GB; Q6_K y Q8_0 requieren GPUs de gama profesional.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers y endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de detalles suficientes para establecer una comparativa rigurosa con alternativas de la misma categoria. La informacion proporcionada no incluye benchmarks ni especificaciones de modelos comparables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| IteraCoder-27B-Adaptive (GGUF) | 27B (sin verificar) | no disponible | Apache 2.0 | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card del repositorio GGUF es una ficha de cuantizacion automatica; no documenta arquitectura, contexto, datos de entrenamiento ni evaluaciones.
- El recuento de parametros (27B) no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el sin comprobar los archivos reales.
- Idiomas soportados limitados a ingles y chino; no se declara soporte de castellano.
- Riesgo de alucinacion no evaluado: no hay benchmarks publicados en la informacion disponible.
- Sesgos conocidos: no documentados.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset de entrenamiento antes de desplegar en produccion.
- Las cuantizaciones de baja precision (Q2_K, Q3_K) degradan la calidad; la propia model card recomienda Q4_K_S/Q4_K_M como opcion rapida y Q8_0 como mejor calidad.
- El mecanismo de "razonamiento adaptativo" y el soporte multimodal (mmproj) no estan documentados en detalle; su comportamiento en produccion requeriria validacion propia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/IteraCoder-27B-Adaptive-GGUF
- Modelo base: https://huggingface.co/IteraCompute/IteraCoder-27B-Adaptive
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Cuantizaciones imatrix (i1-GGUF): https://huggingface.co/mradermacher/IteraCoder-27B-Adaptive-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#IteraCoder-27B-Adaptive-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
