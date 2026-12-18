# mradermacher/IteraCoder-27B-Adaptive-i1-GGUF

## Resumen

IteraCoder-27B-Adaptive-i1-GGUF es la distribucion en formato GGUF con cuantizacion ponderada mediante imatrix del modelo IteraCoder-27B-Adaptive, desarrollado por IteraCompute y cuantizado por mradermacher. Se trata de un modelo orientado a programacion, agentes de software (SWE-agent), uso de herramientas y function calling, con una arquitectura derivada de la familia Qwen 3.5 y capacidad multimodal declarada en sus etiquetas.

El modelo parte de un ajuste fino sobre IteraCoder-27B-Adaptive mediante el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO, que combina SFT con ORPO (optimizacion de preferencia sin modelo de recompensa) y tecnicas de LoRA. Incorpora "razonamiento adaptativo" (adaptive reasoning), lo que sugiere un modo de pensamiento configurable segun la tarea, y etiquetas de prediccion multi-token (MTP).

Su relevancia practica radica en que ofrece una version cuantizada en GGUF ejecutable en hardware de consumo mediante llama.cpp, Ollama o motores compatibles, con un rango amplio de niveles de cuantizacion (desde 7,9 GB en IQ1_S hasta 22,6 GB en Q6_K) bajo licencia Apache 2.0, lo que facilita su adopcion comercial y su despliegue local en flujos de desarrollo asistido por IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen 3.5 (etiquetas qwen3.5, qwen3_5); detalles internos no disponibles |
| Parametros totales | 27B (segun nombre del modelo); recuento exacto no verificado |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (variantes i1 con imatrix) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (imatrix ponderada); version estatica disponible en repositorio separado |
| Tamano del repositorio | 311,1 GB (incluye todas las cuantizaciones) |
| Descargas / likes | 4757 descargas, 1 like |
| Fecha de creacion | 2026-12-15 |

## Arquitectura y entrenamiento

La arquitectura base corresponde a la familia Qwen 3.5, segun las etiquetas del repositorio (qwen3.5, qwen3_5), con un total de 27B parametros. La model card no detalla el numero de capas, dimensiones ocultas, mecanismo de atencion ni si emplea atencion lineal o hibrida. Las etiquetas indican soporte multimodal (multimodal) y prediccion multi-token (MTP), lo que sugiere una torre de vision integrada y una cabeza de prediccion multi-token para acelerar la decodificacion.

El entrenamiento se realizo sobre el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO, que combina ajuste supervisado (SFT) con ORPO, un metodo de optimizacion de preferencias que integra la alineacion directamente en el objetivo de entrenamiento sin necesidad de un modelo de recompensa separado. Se empleo LoRA en el proceso de ajuste. El modelo declara capacidades de "razonamiento adaptativo" (adaptive reasoning), es decir, un modo de pensamiento que se activa o desactiva segun la complejidad de la tarea, y esta especializado en tareas de codigo, agentes de software, tool use y function calling. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni detalles del pipeline de RLHF/DPO.

La cuantizacion i1 de mradermacher utiliza una matriz de importancia (imatrix) generada especificamente para este modelo, lo que mejora la calidad de las cuantizaciones de baja precision (IQ1 a IQ3) respecto a las cuantizaciones estaticas equivalentes. El repositorio incluye el fichero imatrix para que los usuarios puedan generar sus propias cuantizaciones.

## Capacidades

- Generacion de codigo y asistencia de programacion en contexto de desarrollo.
- Razonamiento adaptativo: modo de pensamiento configurable segun la tarea (etiquetas think gestionadas por el modelo).
- Uso de herramientas y function calling, orientado a integracion con APIs externas.
- Soporte de agentes de software (SWE-agent) y razonamiento multi-paso.
- Capacidades multimodales declaradas en las etiquetas (vision); los ficheros mmproj, si existen, se encuentran en el repositorio estatico.
- Prediccion multi-token (MTP) para acelerar la generacion.
- Capacidades multilingues limitadas a ingles y chino.
- Conversacional, compatible con endpoints y transformers.

## Casos de uso

- Asistente de programacion local: el modelo puede generar y revisar codigo en un IDE o CLI ejecutandose en una estacion de trabajo con GPU de consumo, usando cuantizaciones Q4_K_M (17,1 GB) o Q5_K_M (19,8 GB) para equilibrar calidad y velocidad.
- Agente de resolucion de incidencias (SWE-agent): su entrenamiento especifico en tareas de agente de software permite integrarlo en pipelines que leen un repositorio, localizan el fallo y proponen un parche, con soporte de tool calling para ejecutar tests.
- Automatizacion de pipelines CI/CD: el modelo puede invocar herramientas de compilacion, analisis estatico o ejecucion de tests mediante function calling y razonamiento multi-paso para diagnosticar errores.
- Atencion al cliente tecnica en ingles y chino: conversaciones multi-turno con soporte de herramientas para consultar sistemas internos, limitado a los dos idiomas declarados.
- Asistencia multimodal en entornos de desarrollo: si se carga el fichero mmproj, el modelo puede analizar capturas de pantalla de errores o diagramas de arquitectura junto con el codigo.
- Despliegue en entornos con privacidad de datos: al ejecutarse en local via GGUF, permite procesar codigo propietario sin enviar datos a servicios en la nube.
- Prototipado de agentes de razonamiento adaptativo: permite experimentar con modos de pensamiento variable para evaluar el coste/calidad en tareas de distinta complejidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de cuantizacion GGUF):
  - IQ1_S (7,9 GB) a IQ2_M (10,7 GB): apto para GPU de 12 GB con margen limitado.
  - IQ3_M (13,1 GB) a Q3_K_L (15,1 GB): requiere 16 GB de VRAM.
  - IQ4_XS (15,7 GB) a Q4_K_M (17,1 GB): requiere 20-24 GB de VRAM.
  - Q5_K_M (19,8 GB) y Q6_K (22,6 GB): requiere 24 GB o mas.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M/Q5_K_M; A100 40/80 GB o H100 para precisiones altas y mayor contexto; RTX 3090 (24 GB) como alternativa de consumo.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizaciones Q4_K_M o inferiores; en GPUs de 16 GB con IQ3_M o Q3_K_L; en GPUs de 12 GB solo con cuantizaciones IQ1/IQ2 de calidad reducida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier motor compatible con GGUF; la version original (no cuantizada) se despliega con vLLM o TGI usando transformers.
- Latencia y throughput estimados: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| IteraCoder-27B-Adaptive-i1-GGUF | 27B | No disponible | Apache 2.0 | GGUF (imatrix) | Especializado en codigo, agentes y tool use; multimodal declarado |
| IteraCoder-27B-Adaptive (base) | 27B | No disponible | Apache 2.0 | safetensors (transformers) | Version original sin cuantizar |
| Qwen 3.5 (familia base) | Variable | No disponible | No disponible | No disponible | Arquitectura de referencia segun etiquetas |
| Modelos GGUF de ~27B de otros autores | ~27B | No disponible | Variable | GGUF | Alternativas genericas; no se dispone de datos comparativos concretos |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al entrenarse principalmente en ingles y chino, el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: no se publican evaluaciones de fidelidad; como modelo de codigo y agentes, puede generar APIs o llamadas a funciones inexistentes.
- Limitaciones de contexto e idioma: solo se declaran ingles y chino; la longitud de contexto no esta especificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base IteraCompute/IteraCoder-27B-Adaptive y de los datasets empleados.
- Cuantizaciones de muy baja precision (IQ1, IQ2) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- El recuento de parametros de 27B proviene del nombre del modelo y no ha sido verificado; no debe inferirse VRAM a partir de el sin comprobar los tamanos reales de los ficheros.
- El repositorio ocupa 311,1 GB en total; descargar solo la cuantizacion necesaria.
- Para capacidades de vision es necesario descargar los ficheros mmproj del repositorio estatico, no incluidos en este repositorio i1.
- No se dispone de informacion sobre el contexto maximo efectivo ni sobre el comportamiento del modo de razonamiento adaptativo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/IteraCoder-27B-Adaptive-i1-GGUF
- Modelo base: https://huggingface.co/IteraCompute/IteraCoder-27B-Adaptive
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/IteraCoder-27B-Adaptive-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#IteraCoder-27B-Adaptive-i1-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
