# mradermacher/Tenet-8B-Qwen3-Unslop-v2-i1-GGUF

## Resumen

Tenet-8B-Qwen3-Unslop-v2-i1-GGUF es la version cuantizada en formato GGUF del modelo Tenet-8B-Qwen3-Unslop-v2, desarrollado por mr-andrey-isachenko y cuantizado por mradermacher. Se trata de un modelo de 8.190.735.360 parametros construido sobre la base de Qwen3, orientado a razonamiento, uso de herramientas (tool-use), codigo y flujos agenticos. La cuantizacion emplea el metodo i1 (imatrix) de mradermacher, que genera calibraciones ponderadas para preservar la calidad en tasas de bits bajas.

El modelo incorpora tecnicas de alineacion como GRPO (Group Relative Policy Optimization) y hace uso de las etiquetas think, propias de los modelos con modo de razonamiento explicito. Su licencia Apache 2.0 permite uso comercial sin restricciones adicionales, lo que lo hace atractivo para despliegues en produccion. El repositorio incluye un conjunto amplio de cuantizaciones que van desde IQ1_S (2,2 GB) hasta Q6_K (6,8 GB), cubriendo tanto entornos con recursos muy limitados como configuraciones que priorizan calidad.

La relevancia actual del modelo radica en su combinacion de tamano contenido (8B), soporte para razonamiento y tool calling, y una licencia permisiva, lo que lo posiciona como candidato para despliegues locales en GPU de consumo y para pipelines agenticos en produccion. El repositorio acumula 7.602 descargas y fue creado en noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3 (derivado, con modo de razonamiento) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-IQ4_NL, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | en, zh, ru (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3, un transformer decoder-only con atencion por capas y soporte nativo para modo de razonamiento mediante etiquetas think. El modelo base (mr-andrey-isachenko/Tenet-8B-Qwen3-Unslop-v2) fue afinado a partir de Qwen3 y posteriormente alineado mediante GRPO, una variante de aprendizaje por refuerzo con politicas relativas de grupo. Los tags del repositorio mencionan tambien el uso del dataset Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que sugiere un entrenamiento orientado a contraste de respuestas, evaluacion tipo arena y tareas de SQL/incidentes.

La cuantizacion i1 de mradermacher utiliza ficheros imatrix (importance matrix) para ponderar la importancia de cada tensor durante la cuantizacion, lo que mejora la calidad respecto a cuantizaciones estaticas del mismo tamano. El repositorio incluye el fichero imatrix (0,1 GB) por si el usuario desea generar sus propias cuantizaciones. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento ni la composicion exacta del dataset en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y ruso.
- Razonamiento explicito con etiquetas think (modo thinking), adecuado para tareas que requieren cadena de pensamiento.
- Tool calling y function calling, orientado a integraciones con APIs y agentes.
- Flujos agenticos multi-paso (agentic), segun los tags del repositorio.
- Generacion de codigo y tareas de programacion (tag coding).
- Tareas de SQL y manejo de incidentes (dataset Tenet-Incident-SQL-RLVR).
- Capacidades de razonamiento reforzadas mediante GRPO.
- Compatible con endpoints (tag endpoints_compatible) y con vLLM (tag vllm) para el modelo base; el GGUF se usa con llama.cpp y derivados.

## Casos de uso

- Asistente de codigo en local: con cuantizaciones Q4_K_M (5,1 GB) o Q5_K_M (6,0 GB) el modelo cabe en GPU de consumo de 8-12 GB y puede integrarse en editores o CLI para autocompletado y explicacion de codigo, aprovechando su entrenamiento en tareas de programacion.
- Agente de automatizacion con tool calling: el soporte de function calling y flujos agenticos permite construir agentes que consulten APIs, ejecuten consultas SQL y encadenen pasos, con la ventaja de desplegarse en infraestructura propia gracias a la licencia Apache 2.0.
- Analisis de incidentes y consultas SQL: el dataset Tenet-Incident-SQL-RLVR sugiere especializacion en generar y depurar consultas SQL ante incidentes, util para equipos de SRE o data engineering que necesiten asistencia en triaje.
- Razonamiento con cadena de pensamiento en entornos con recursos limitados: las cuantizaciones IQ3_M (4,0 GB) o IQ4_XS (4,7 GB) permiten ejecutar el modo thinking en GPUs de 6-8 GB, util para prototipado de agentes razonadores sin infraestructura cloud.
- Atencion al cliente multilingue: al soportar en, zh y ru, puede desplegarse en chatbots de soporte para mercados de habla inglesa, china y rusa, con cuantizaciones Q4_K_S (4,9 GB) para servidores modestos.
- Procesamiento por lotes en CPU: las cuantizaciones IQ2_M (3,2 GB) o Q3_K_M (4,2 GB) permiten ejecucion en CPU con llama.cpp para tareas de clasificacion, resumen o extraccion de informacion donde la latencia no es critica.
- Evaluacion e investigacion de alineacion: al estar entrenado con GRPO y publicado con licencia permisiva, sirve como base para experimentos de RLHF/GRPO y comparativas de razonamiento en modelos de 8B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y longitud de contexto):
  - IQ1_S (2,2 GB) a IQ2_M (3,2 GB): 3-4 GB de VRAM, apto para GPUs de 4 GB.
  - IQ3_XS (3,7 GB) a Q3_K_L (4,5 GB): 5-6 GB de VRAM.
  - IQ4_XS (4,7 GB) a Q4_K_M (5,1 GB): 6-7 GB de VRAM.
  - Q5_K_M (6,0 GB) a Q6_K (6,8 GB): 7-9 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090 para cuantizaciones altas con contexto largo; A100/H100 para despliegues concurrentes o contexto extendido.
- Cabe en GPU de consumo: si, desde GPUs de 4 GB con cuantizaciones IQ1/IQ2 hasta 8-12 GB con Q5/Q6.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF; el modelo base admite vLLM y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-8B-Qwen3-Unslop-v2-i1-GGUF | 8,19B | no disponible | Apache 2.0 | GGUF (i1) | Razonamiento, tool-use, GRPO, multilingue en/zh/ru |
| Qwen3-8B | 8B | no disponible en esta ficha | Apache 2.0 | safetensors/GGUF | Modelo base de referencia; sin el ajuste Tenet |
| Llama 3.1 8B Instruct | 8B | 128K (segun documentacion publica) | Llama 3.1 Community License | safetensors/GGUF | Amplia adopcion, licencia con restricciones |
| Mistral 7B Instruct | 7,3B | 32K (segun documentacion publica) | Apache 2.0 | safetensors/GGUF | Menor tamano, sin modo thinking nativo |

La comparativa se limita a caracteristicas generales; no se dispone de datos de rendimiento del modelo Tenet en benchmarks publicos dentro de la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks que permitan verificar el rendimiento real frente a modelos comparables.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el modo thinking no elimina este riesgo y puede aumentar la longitud de las respuestas.
- Idiomas soportados limitados a en, zh y ru segun la model card; el rendimiento en castellano no esta documentado.
- La longitud de contexto no se especifica en la informacion disponible; conviene verificarla antes de desplegar en produccion con ventanas largas.
- Las cuantizaciones IQ1 e IQ2 estan marcadas por el propio autor como de baja calidad ("for the desperate", "mostly desperate"); no se recomiendan para produccion.
- El repositorio es una cuantizacion de terceros (mradermacher); la calidad final depende del modelo base y del proceso imatrix.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base Qwen3 y de los datasets utilizados por posibles restricciones adicionales.
- El modelo tiene 0 likes y fue creado recientemente (noviembre de 2026); la comunidad y el soporte son limitados.

## Enlaces

- Repositorio Hugging Face (GGUF i1): https://huggingface.co/mradermacher/Tenet-8B-Qwen3-Unslop-v2-i1-GGUF
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Tenet-8B-Qwen3-Unslop-v2-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Qwen3-Unslop-v2
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#Tenet-8B-Qwen3-Unslop-v2-i1-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del modelo: https://doi.org/10.5281/zenodo.24845085
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
