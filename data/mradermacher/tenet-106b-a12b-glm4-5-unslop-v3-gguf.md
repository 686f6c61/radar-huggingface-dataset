# mradermacher/Tenet-106B-A12B-GLM4.5-Unslop-v3-GGUF

## Resumen

Tenet-106B-A12B-GLM4.5-Unslop-v3 es un modelo de lenguaje de gran escala derivado de la familia GLM-4.5, con 110.468.824.832 parámetros totales según los pesos en safetensors. La nomenclatura "A12B" indica una arquitectura de mezcla de expertos (MoE) con aproximadamente 12.000 millones de parámetros activos por token, lo que sitúa al modelo en la categoría de modelos dispersos de gran capacidad pero coste de inferencia contenido. El autor del modelo base es mr-andrey-isachenko, mientras que esta ficha corresponde a la cuantización GGUF publicada por mradermacher.

El modelo está orientado a tareas agénticas, uso de herramientas (tool calling), generación de código y conversación multi-turno, según los tags declarados en la model card. Incorpora elementos de entrenamiento por refuerzo (GRPO), decodificación especulativa con multi-token prediction (MTP) y un proceso de ajuste denominado "unslop", apoyado en tres conjuntos de datos propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR.

Esta publicación concreta es una conversión a formato GGUF con cuantizaciones estáticas de tipo K-quant e IQ-quant, pensada para despliegue en llama.cpp y entornos de inferencia local o en servidores con GPU de memoria limitada. La licencia es Apache 2.0 y los idiomas declarados son inglés, chino y ruso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE derivada de GLM-4.5 (transformer disperso); detalles internos no disponibles |
| Parámetros totales | 110.468.824.832 (110,5 B) |
| Parámetros activos | ~12 B (según nomenclatura A12B; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estáticas, sin imatrix) |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a GLM-4.5, un transformer con mezcla de expertos. El sufijo A12B indica que se activan del orden de 12.000 millones de parámetros por token, lo que reduce el coste computacional frente a un modelo denso de 110 B. La model card menciona multi-token prediction (MTP) y decodificación especulativa como mecanismos de aceleración de inferencia, así como etiquetas think para modos de razonamiento explícito.

El entrenamiento del modelo base incluye una fase de refuerzo con GRPO (Group Relative Policy Optimization) y tres datasets propios del autor: Tenet-Contrast-TriAnchor (probablemente orientado a contraste y anclaje de respuestas), Tenet-Unslop-Arena-Bench (evaluación y ajuste contra respuestas de baja calidad) y Tenet-Incident-SQL-RLVR (entrenamiento con refuerzo verificable sobre SQL y resolución de incidentes). No se dispone de información sobre el número total de tokens de preentrenamiento ni de la composición detallada del corpus. Esta publicación no contiene los pesos originales, sino las conversiones GGUF estáticas generadas por mradermacher; no se han publicado cuantizaciones ponderadas por imatrix en el momento de la ficha.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino y ruso.
- Razonamiento explícito mediante etiquetas think (modo de pensamiento).
- Tool calling y function calling, según los tags agentic y tool-use.
- Razonamiento agéntico multi-paso y uso de herramientas en pipelines.
- Generación y edición de código (tag coding).
- Capacidades específicas de SQL y análisis de incidentes, derivadas del dataset Tenet-Incident-SQL-RLVR.
- Decodificación especulativa mediante MTP para acelerar la generación.
- Compatibilidad declarada con vLLM y OpenRouter en el modelo base (no necesariamente en la versión GGUF).

## Casos de uso

- Asistentes de código en producción: el modelo puede integrarse en pipelines de CI/CD para revisión de parches, generación de tests y refactorización, apoyándose en tool calling para invocar linters o ejecutar pruebas.
- Automatización de atención al cliente multi-turno: adecuado para conversaciones largas en inglés, chino o ruso, con capacidad de invocar herramientas de consulta de pedidos o bases de conocimiento.
- Agentes de operaciones e incidencias: el ajuste sobre Tenet-Incident-SQL-RLVR lo hace apropiado para diagnosticar incidentes y generar consultas SQL de investigación sobre sistemas de monitorización.
- Generación de SQL analítico: traducción de preguntas en lenguaje natural a consultas SQL verificables, con razonamiento intermedio para descomponer preguntas complejas.
- Despliegue local con cuantización Q4_K_M: en entornos con una o dos GPU de 48 GB se puede servir una variante de 73 GB con calidad razonable para prototipado y evaluación interna.
- Evaluación comparativa de modelos abiertos: útil como referencia MoE de gran tamaño en pruebas de razonamiento, código y agentes dentro de un banco de evaluación propio.
- Procesamiento documental multilingüe (en/zh/ru): resumen y extracción de información en esos tres idiomas, con la cautela de que no se declaran capacidades de visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~45 GB, Q3_K_S ~52 GB, IQ4_XS ~61 GB, Q4_K_M ~73 GB, Q5_K_M ~84 GB, Q6_K ~99 GB, Q8_0 ~118 GB (tamaños de fichero; la VRAM real debe cubrir pesos más caché KV y overhead).
- GPU recomendadas: para Q4_K_M en una sola GPU, A100 80 GB o H100 80 GB; para Q8_0 se requiere agregar memoria (por ejemplo, 2× A100 80 GB o H100 con NVLink). En consumer, una RTX 4090 (24 GB) no puede alojar el modelo completo; sería necesario repartir capas en CPU con llama.cpp, con throughput muy reducido.
- Configuraciones multi-GPU: 2× RTX 4090 (48 GB) permiten Q2_K o Q3_K_S con contexto corto; 2× A6000 (96 GB) permiten Q4_K_M con margen.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio, KoboldCpp) para GGUF; vLLM y TGI requieren los safetensors del modelo base, no estos GGUF. Los tags del modelo base mencionan compatibilidad con vLLM y OpenRouter.
- Latencia y throughput: no disponibles. Como referencia estructural, un MoE con ~12 B activos sobre 110 B totales suele ofrecer un throughput sustancialmente mayor que un denso de 110 B, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Tenet-106B-A12B-GLM4.5-Unslop-v3 (esta ficha) | 110,5 B | ~12 B | no disponible | Apache 2.0 | GGUF / safetensors |
| GLM-4.5 (base de la familia) | no disponible en esta ficha | no disponible | no disponible | no disponible | safetensors |
| Modelos MoE abiertos de escala similar (p. ej. Qwen3-235B-A22B, DeepSeek-V3) | 235 B / 671 B | 22 B / 37 B | no disponible | licencias propias | safetensors / GGUF |

No se dispone de datos de rendimiento comparado para establecer una comparación cuantitativa fiable. La comparativa anterior es estructural y debe tratarse como orientativa.

## Limitaciones y advertencias

- Sesgos: no se documentan evaluaciones de sesgo ni de alineación en la información disponible; el ajuste "unslop" sugiere un entrenamiento contra respuestas genéricas, pero no equivale a una evaluación de seguridad.
- Alucinación: al ser un modelo de razonamiento y agentes, puede generar tool calls o consultas SQL sintácticamente válidas pero semánticamente incorrectas; se recomienda validación externa en producción.
- Contexto: la longitud de contexto no está declarada en esta ficha; no se debe asumir la ventana de GLM-4.5 sin verificarla en el modelo base.
- Idiomas: solo se declaran inglés, chino y ruso; el rendimiento en castellano no está garantizado.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base GLM-4.5, ya que puede imponer condiciones adicionales.
- Cuantizaciones: las versiones Q2_K y Q3_K_M degradan la calidad de forma notable; para producción se recomienda Q5_K_M o superior. No hay cuantizaciones imatrix disponibles en esta publicación.
- Formato: estos GGUF no son directamente compatibles con vLLM ni TGI; para esos motores hay que usar los safetensors del modelo base.
- Repo de gran tamaño (792,3 GB) y ficheros Q8_0 partidos en tres partes; la descarga y el almacenamiento requieren planificación.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tenet-106B-A12B-GLM4.5-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-106B-A12B-GLM4.5-Unslop-v3
- Página de resumen de cuantizaciones del autor: https://hf.tst.eu/model#Tenet-106B-A12B-GLM4.5-Unslop-v3-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI de referencia: https://doi.org/10.5281/zenodo.24845085
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización del autor: https://huggingface.co/mradermacher/model_requests
