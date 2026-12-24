# mradermacher/IteraCoder-35B-A3B-Adaptive-GGUF

## Resumen

IteraCoder-35B-A3B-Adaptive-GGUF es la version cuantizada en formato GGUF del modelo IteraCoder-35B-A3B-Adaptive, desarrollado originalmente por IteraCompute y convertida a quantizaciones estaticas por mradermacher. Se trata de un modelo de lenguaje de tipo Mixture-of-Experts (MoE) orientado a programacion, uso de herramientas y comportamiento agente, con 35.505.251.456 parametros totales segun los metadatos del Hub y un diseno "A3B" que indica aproximadamente 3.000 millones de parametros activos por token. El repositorio ocupa 244,7 GB e incluye un amplio conjunto de cuantizaciones GGUF (desde Q2_K hasta Q8_0, ademas de IQ4_XS) y suplementos multimodales mmproj.

El modelo parte de una base Qwen3.6 (segun las etiquetas del autor) y ha sido afinado con tecnicas compuestas de adaptacion y alineamiento: RS-LoRA, LoRA+, ORPO, RLVR y GRPO, ademas de un modo "adaptive-thinking" que gestiona el esfuerzo de razonamiento de forma dinamica. El dataset de entrenamiento declarado es IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO. La licencia Apache 2.0, los idiomas ingles y chino y las etiquetas de compatibilidad con vLLM y SGLang lo convierten en un candidato relevante para despliegue en produccion de asistentes de codigo y agentes.

Su relevancia actual radica en la combinacion de un tamano total grande (35B) con un coste de inferencia ajustado gracias a la activacion esparsa (A3B) y a la disponibilidad inmediata de quantizaciones GGUF para ejecucion local con llama.cpp, Ollama o LM Studio, lo que acerca este perfil de modelo a hardware de consumo de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), base Qwen3.6 segun etiquetas; modo adaptive-thinking |
| Parametros totales | 35.505.251.456 |
| Parametros activos | Aproximadamente 3B (indicado en el nombre "35B-A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF estaticas: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; suplementos mmproj en Q8_0 y f16. Existen tambien quantizaciones ponderadas/imatrix en el repo hermano i1-GGUF |
| Idiomas soportados | Ingles (en) y chino (zh) segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base IteraCompute/IteraCoder-35B-A3B-Adaptive) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de tipo Mixture-of-Experts con activacion esparsa: de los 35,5B de parametros totales solo se activan aproximadamente 3B por token (convencion "A3B"). La base se corresponde con Qwen3.6 segun las etiquetas declaradas y el proceso de adaptacion contempla RS-LoRA y LoRA+, lo que sugiere una adaptacion de bajo rango sobre un modelo preentrenado en lugar de un entrenamiento completo desde cero. Incorpora un mecanismo denominado "adaptive-thinking" que ajusta dinamicamente la profundidad o extension del razonamiento, presumiblemente asociado a las etiquetas think del modelo base.

El afinamiento se realizo combinando SFT y alineamiento: ORPO (preferencia sin modelo de recompensa), RLVR (RL con recompensas verificables) y GRPO (Group Relative Policy Optimization), enfoques habituales para reforzar la calidad del codigo, la correccion matematica y el cumplimiento de instrucciones en tareas agenticas. El dataset de entrenamiento declarado es IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO. No se proporcionan en la informacion disponible el numero de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Generacion de texto y razonamiento en tareas de programacion, orientada al desarrollo de software y a tareas de codigo.
- Modo adaptive-thinking para ajustar el esfuerzo computacional dedicado al razonamiento segun la peticion.
- Soporte de tool calling / function calling, segun la etiqueta "tool-use".
- Comportamiento agente y razonamiento multi-paso, segun la etiqueta "agent".
- Multilingue limitado a ingles y chino.
- Capacidades multimodales parciales indicadas por la presencia de archivos mmproj en el repositorio, aunque la naturaleza exacta (vision) no se detalla en la informacion disponible.
- Compatibilidad declarada con vLLM y SGLang para despliegue de alto rendimiento.
- Formato conversacional.

## Casos de uso

- Asistentes de programacion en IDE: el modelo puede autocompletar funciones, generar tests unitarios y explicar codigo existente, aprovechando su entrenamiento especifico en tareas de codigo y su modo adaptive-thinking para tareas de mayor complejidad.
- Pipelines de CI/CD con correccion automatica: mediante tool calling, puede invocar herramientas para leer logs, ejecutar linters y proponer parches dentro de un flujo de integracion continua.
- Agentes autonomos de navegacion o automatizacion de tareas: las etiquetas de agente y multi-step reasoning lo hacen adecuado para descomponer objetivos y encadenar llamadas a herramientas.
- Generacion de documentacion tecnica y revision de pull requests: permite resumir cambios, detectar posibles regresiones y redactar comentarios de revision a partir de diffs.
- Ejecucion local en workstation con GPU de consumo: las quantizaciones Q4_K_M (21,8 GB) y Q4_K_S (20,5 GB) estan marcadas como "fast, recommended" y facilitan el despliegue en un unico equipo sin servidor dedicado.
- Servicios de inferencia multiusuario con vLLM o SGLang: la compatibilidad declarada con estos motores y la activacion esparsa (3B activos) permiten un throughput razonable en un servicio de API orientada a codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun el tamano de la cuantizacion GGUF y el overhead del contexto: aproximadamente 13,4 GB (Q2_K), 17,3-18,7 GB (Q3_K_M / Q3_K_L), 19,5 GB (IQ4_XS), 20,5-21,8 GB (Q4_K_S / Q4_K_M, recomendadas), 25,5 GB (Q5_K_M), 29,3 GB (Q6_K) y 37,9 GB (Q8_0).
- GPU recomendadas: para Q4_K_M cabe en una RTX 3090 / RTX 4090 (24 GB) con contexto moderado; para Q8_0 o contextos largos se recomiendan A6000 (48 GB), A100 (80 GB) o H100 (80 GB). En GPUs de 16 GB (RTX 4080, 4070 Ti SUPER) solo caben cuantizaciones Q2_K o Q3_K_S con contexto reducido o descarga parcial a CPU.
- Cabe en GPU de consumo en formato Q4_K_M (21,8 GB) en tarjetas de 24 GB o superiores; por debajo de 16 GB se requiere usar quantizaciones Q2_K/Q3_K_S u offloading.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y derivados basados en GGUF; para el modelo base en safetensors, vLLM y SGLang segun las etiquetas declaradas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-35B-A3B-Adaptive (GGUF de mradermacher) | 35,5B | ~3B | no disponible | Apache 2.0 | GGUF y safetensors en Hugging Face |
| Modelos de referencia comparables (Qwen3.6 base, otros MoE de ~30-40B) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos comparativos de rendimiento (benchmarks) frente a modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al estar entrenado principalmente en ingles y chino, el rendimiento en castellano puede ser inferior y presentar sesgos linguisticos o culturales.
- Riesgo de alucinacion: como modelo generativo, puede inventar APIs, funciones inexistentes o resultados, especialmente en tareas de codigo y agenticas encadenadas; conviene validar salidas.
- Limitaciones de contexto o idioma: la longitud de contexto no se especifica; los idiomas soportados se limitan a en y zh.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificaciones con atribucion; sin embargo, conviene verificar las obligaciones derivadas del modelo base Qwen3.6 subyacente.
- Caveats para produccion: las quantizaciones Q2_K y Q3_K_M se marcan como de menor calidad; para produccion se recomienda Q4_K_M o superior. El repositorio ocupa 244,7 GB por lo que conviene descargar solo la cuantizacion necesaria. La informacion sobre contexto, benchmarks y datos de entrenamiento no esta disponible publicamente en este repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/IteraCoder-35B-A3B-Adaptive-GGUF
- Modelo base: https://huggingface.co/IteraCompute/IteraCoder-35B-A3B-Adaptive
- Repositorio de quantizaciones ponderadas (imatrix): https://huggingface.co/mradermacher/IteraCoder-35B-A3B-Adaptive-i1-GGUF
- Listado de descargas convenientes: https://hf.tst.eu/model#IteraCoder-35B-A3B-Adaptive-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Preguntas frecuentes y peticiones de quantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de quantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre quantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
