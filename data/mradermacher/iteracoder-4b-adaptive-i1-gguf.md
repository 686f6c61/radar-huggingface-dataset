# mradermacher/IteraCoder-4B-Adaptive-i1-GGUF

## Resumen

IteraCoder-4B-Adaptive-i1-GGUF es la version cuantizada en formato GGUF del modelo IteraCoder-4B-Adaptive, desarrollado por IteraCompute y convertido a GGUF por mradermacher. Se trata de un modelo especializado en generacion de codigo y tareas de agente (swe-agent, tool-use, function-calling) construido sobre una arquitectura de la familia Qwen 3.5, con un tamano nominal de 4B parametros. La version i1 corresponde a cuantizaciones con imatrix (importance matrix), que preservan mejor la calidad en tasas de compresion agresivas.

El modelo incorpora capacidades de razonamiento adaptativo (adaptive-reasoning), lo que implica que puede ajustar el esfuerzo de razonamiento segun la tarea, asi como soporte multimodal y de prediccion multi-token (MTP). Ha sido afinado mediante ORPO (Odds Ratio Preference Optimization) sobre un dataset de SFT y preferencias orientado a agentes (IteraCoder-Adaptive-Agent-SFT-ORPO), lo que lo orienta a flujos de trabajo agenticos y de ingenieria de software.

La relevancia de esta ficha radica en que ofrece una via de despliegue local y eficiente (via llama.cpp y derivados) de un modelo orientado a codigo y agentes, con licencia Apache 2.0 y soporte para ingles y chino. No obstante, la informacion publica disponible es muy limitada: no se detallan resultados de benchmarks ni especificaciones completas de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen 3.5 (segons tags del autor; detalles no disponibles) |
| Parametros totales | 4B (nominal); el campo safetensors del repo indica 1.550.888, dato no consistente con el nombre del modelo |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ3_XXS, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL (small), Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M (segun listado del autor) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |
| Tamano del repo | 0.0 GB (segun metadatos de Hugging Face) |

## Arquitectura y entrenamiento

La model card identifica el modelo como perteneciente a la familia Qwen 3.5 (tags `qwen3.5` y `qwen3_5`), lo que sugiere una arquitectura transformer con las innovaciones propias de esa generacion. Los tags adicionales indican soporte de razonamiento adaptativo, prediccion multi-token (MTP) y capacidades multimodales. Sin embargo, no se proporcionan detalles sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni configuracion exacta.

En cuanto al entrenamiento, el modelo base IteraCoder-4B-Adaptive fue afinado sobre el dataset IteraCoder-Adaptive-Agent-SFT-ORPO mediante una combinacion de SFT (supervised fine-tuning) y ORPO (Odds Ratio Preference Optimization), una tecnica de alineacion que combina el ajuste supervisado con la optimizacion de preferencias en un solo paso. El enfasis del dataset en tareas de agente, tool-use y function-calling orienta el modelo hacia flujos de trabajo de ingenieria de software y automatizacion. No se especifica el numero de tokens de entrenamiento ni la composicion detallada del dataset.

La version i1-GGUF ha sido generada por mradermacher utilizando cuantizacion con imatrix (importance matrix), un metodo que calcula la importancia de cada peso mediante un dataset de calibracion para preservar la calidad en cuantizaciones de baja precision. El autor indica que tambien existen cuantizaciones estaticas en un repositorio separado.

## Capacidades

- Generacion de codigo: el modelo esta especializado en tareas de programacion, con tags explicitos de `coding` y `swe-agent`.
- Razonamiento adaptativo: incorpora un modo de razonamiento que puede ajustarse segun la complejidad de la tarea (`adaptive-reasoning`).
- Tool calling y function calling: soporte nativo para invocacion de herramientas y funciones, orientado a integracion con APIs y agentes.
- Agentes multi-paso: disenado para flujos de trabajo agenticos, incluyendo tareas de ingenieria de software (swe-agent).
- Capacidades multimodales: el autor lo describe como modelo de vision; los archivos mmproj estarian en el repositorio estatico.
- Prediccion multi-token (MTP): segun tags, lo que puede mejorar el throughput de decodificacion.
- Multilinguee limitado: soporte para ingles y chino.
- Etiquetas think: la model card menciona razonamiento adaptativo, lo que implica el uso de etiquetas think para el modo de razonamiento.

## Casos de uso

- Asistente de programacion en IDE: el modelo puede autocompletar y generar codigo en multiples lenguajes, integrarse en extensiones de editor y aprovechar su especializacion en codigo para sugerencias contextuales.
- Agente de resolucion de issues (swe-agent): puede recibir un issue de GitHub, explorar el repositorio, proponer cambios y ejecutar herramientas para validar la solucion, gracias a su entrenamiento especifico en tareas de agente.
- Automatizacion de pipelines CI/CD: mediante tool calling, el modelo puede invocar comandos, interpretar resultados de tests y proponer correcciones en un bucle agentico.
- Generacion de tests unitarios: a partir de codigo existente, el modelo puede generar casos de prueba y ejecutarlos via function calling para verificar su validez.
- Despliegue local en estaciones de trabajo: al estar cuantizado en GGUF, puede ejecutarse en llama.cpp u Ollama en equipos sin GPU dedicada de gama alta, lo que facilita su uso en entornos con requisitos de privacidad.
- Prototipado de agentes de codigo: investigadores pueden usar el modelo como base para experimentar con flujos de razonamiento adaptativo y MTP sin depender de APIs externas.
- Traduccion tecnica ingles-chino: su soporte bilinguee permite asistir en la traduccion de documentacion tecnica y comentarios de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo nominal de 4B parametros, las cuantizaciones Q4_K_M ocuparian aproximadamente 2,5-3 GB; Q8_0 en torno a 4,5 GB; las cuantizaciones IQ1/IQ2 podrian reducirse por debajo de 2 GB, con perdida de calidad.
- GPU recomendadas: para cuantizaciones Q4-Q6, una RTX 3060 (12 GB) o superior es suficiente; una RTX 4090 o A100 permitiria cargar el modelo en precision alta y con mayor contexto.
- Cabe en GPU de consumo: si, en la mayoria de GPUs consumer con 8 GB o mas para cuantizaciones medias; las cuantizaciones IQ1/IQ2 podrian caber en 4 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; para el modelo base en safetensors, vLLM o TGI (no confirmado para esta arquitectura).
- Latencia y throughput: no disponible. La presencia de MTP podria mejorar el throughput de decodificacion, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| IteraCoder-4B-Adaptive-i1-GGUF | 4B (nominal) | no disponible | Apache 2.0 | GGUF | Especializado en codigo y agentes; multimodal; MTP |
| Qwen2.5-Coder-3B | 3B | 32K (tipico) | Apache 2.0 | safetensors, GGUF | Modelo de codigo de referencia de la familia Qwen; sin capacidades agenticas especificas |
| DeepSeek-Coder-1.3B | 1.3B | 16K (tipico) | DeepSeek License | safetensors, GGUF | Modelo de codigo ligero; sin soporte multimodal ni agentico |

Nota: los datos de los modelos comparables son orientativos y pueden variar; no se dispone de informacion verificada sobre el contexto real de IteraCoder-4B-Adaptive.

## Limitaciones y advertencias

- Informacion publica muy limitada: no se detallan benchmarks, contexto, composicion del dataset ni configuracion de entrenamiento, lo que dificulta evaluar su calidad real.
- Inconsistencia en metadatos: el campo de parametros del repo (1.550.888) no concuerda con el nombre del modelo (4B), lo que genera incertidumbre sobre el tamano real.
- Riesgo de alucinacion: como todo modelo generativo, puede producir codigo incorrecto o APIs inexistentes; se recomienda validacion en produccion.
- Sesgos: no se documentan sesgos conocidos; el entrenamiento bilinguee (en/zh) puede limitar el rendimiento en otros idiomas.
- Limitaciones de idioma: solo se declaran ingles y chino; el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base y de los datos de entrenamiento.
- Cuantizaciones agresivas: las variantes IQ1/IQ2 pueden degradar notablemente la calidad; el autor recomienda IQ sobre cuantizaciones no-IQ de tamano similar.
- Modelo multimodal: los archivos mmproj no estan en este repositorio, sino en el estatico; para vision hay que descargarlos por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/IteraCoder-4B-Adaptive-i1-GGUF
- Modelo base: https://huggingface.co/IteraCompute/IteraCoder-4B-Adaptive
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/IteraCoder-4B-Adaptive-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#IteraCoder-4B-Adaptive-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Reflexiones de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos del autor: https://huggingface.co/mradermacher/model_requests
