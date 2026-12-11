# mradermacher/Tenet-125B-A6B-Qwen3.8-Unslop-v3-GGUF

## Resumen

Tenet-125B-A6B-Qwen3.8-Unslop-v3 es un modelo de lenguaje de gran escala de tipo Mixture-of-Experts (MoE) desarrollado por mr-andrey-isachenko y cuantizado a formato GGUF por mradermacher. El modelo parte de una base Qwen3.8 y ha sido sometido a un proceso de ajuste denominado "Unslop v3", orientado a mejorar el comportamiento conversacional y la utilidad práctica, con especial énfasis en tareas agénticas, uso de herramientas (tool-use) y generación de código. La nomenclatura "125B-A6B" indica aproximadamente 125 mil millones de parámetros totales con unos 6 mil millones activos por token, si bien el recuento real de safetensors reporta 179.551.050.368 parámetros totales.

La relevancia de esta ficha radica en que se trata de la versión cuantizada del modelo original, publicada en formato GGUF para facilitar su despliegue en infraestructura local y en motores de inferencia como llama.cpp u Ollama, además de contar con soporte declarado para vLLM y decodificación especulativa mediante MTP (multi-token prediction). El modelo incorpora además un suplemento multimodal (mmproj) que sugiere capacidades de visión, y está etiquetado con rasgos como fp8, grpo, agentic y conversational.

La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales significativas. Los idiomas declarados son inglés, chino y ruso. El repositorio es de gran tamaño (1328,2 GB) debido a la multiplicidad de cuantizaciones disponibles, desde Q2_K hasta Q8_0 y f16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), base Qwen3.8; soporte de MTP y decodificacion especulativa |
| Parametros totales | 179.551.050.368 (segun safetensors); nomenclatura comercial 125B |
| Parametros activos | Aproximadamente 6B (indicado por el sufijo A6B); no confirmado en la informacion disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en Q8_0 y f16 |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (original), GGUF (cuantizado) |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura Transformer con mezcla de expertos (MoE), heredada de la familia Qwen3.8, con aproximadamente 179,5 mil millones de parametros totales y del orden de 6 mil millones activos por token segun la nomenclatura. Incorpora mecanismos de multi-token prediction (MTP) que habilitan decodificacion especulativa, lo que puede mejorar el throughput en inferencia. El modelo original esta etiquetado con fp8, lo que sugiere que los pesos de referencia se distribuyeron en precision de 8 bits.

El entrenamiento incluye un proceso de ajuste denominado "Unslop v3", presumiblemente orientado a refinar el estilo conversacional y eliminar respuestas de baja calidad. Las etiquetas indican el uso de GRPO (Group Relative Policy Optimization) como tecnica de aprendizaje por refuerzo. Los datasets declarados incluyen Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que apunta a un entrenamiento con datos de contraste, evaluacion tipo arena y refuerzo especifico para tareas de SQL e incidentes. No se dispone de informacion detallada sobre el numero total de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y ruso.
- Razonamiento agéntico y multi-step reasoning, segun las etiquetas agentic y tool-use.
- Soporte de tool calling / function calling para integracion en pipelines automatizados.
- Generacion de codigo y tareas de programacion, con etiqueta explicita coding.
- Capacidades multimodales (vision) mediante el suplemento mmproj incluido en el repositorio GGUF.
- Decodificacion especulativa mediante MTP para acelerar la inferencia.
- Entrenamiento especifico en SQL e incidentes (dataset Tenet-Incident-SQL-RLVR), lo que sugiere competencia en consultas y analisis de datos estructurados.
- Compatibilidad con endpoints y despliegue en servicios tipo OpenRouter, segun las etiquetas.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en ingles, chino y ruso, con capacidad de tool calling para consultar sistemas internos y escalar incidencias, aprovechando su naturaleza conversacional y su entrenamiento en tareas de incidentes.
- Generacion de codigo en produccion: su etiqueta coding y el soporte de tool calling permiten integrarlo en pipelines de CI/CD para autocompletar, revisar y generar pruebas, con la ventaja de poder desplegarse en formato GGUF en infraestructura propia.
- Agentes autonomos de resolucion de tareas: el modelo esta disenado para razonamiento multi-paso y uso de herramientas, por lo que encaja en orquestadores de agentes que necesitan planificar, ejecutar y verificar acciones.
- Analisis y generacion de SQL: el entrenamiento con el dataset Tenet-Incident-SQL-RLVR lo hace adecuado para traducir lenguaje natural a consultas SQL, diagnosticar incidentes de bases de datos y generar informes.
- Asistente de documentacion tecnica multilingue: con soporte para en, zh y ru, puede redactar y traducir documentacion tecnica manteniendo coherencia terminologica.
- Procesamiento de documentos con vision: gracias al suplemento mmproj, puede emplearse en tareas de extraccion de informacion de imagenes o capturas, como la lectura de tableros o formularios.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_S y Q4_K_M (113,5 y 121,2 GB respectivamente) permiten ejecutar el modelo en servidores con varias GPU o en configuraciones de memoria unificada, facilitando su uso en laboratorios y equipos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Q2_K requiere aproximadamente 82 GB, Q4_K_M unos 121 GB, Q6_K unos 170 GB y Q8_0 supera los 200 GB. La version f16 original ronda los 360 GB.
- GPU recomendadas: para cuantizaciones Q4 en adelante se recomienda un nodo con multiples A100 (80 GB) o H100 (80 GB); por ejemplo, 2x A100 80 GB para Q4_K_M, 3x para Q6_K y 4x o mas para Q8_0.
- No cabe en GPU de consumo individual (RTX 4090 con 24 GB) en ninguna cuantizacion; seria necesario un sistema multi-GPU o memoria unificada de gran capacidad, como un servidor con 256 GB o mas de RAM para Q4.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (soporte declarado en las etiquetas), y servicios compatibles con endpoints como OpenRouter. El formato GGUF esta pensado para llama.cpp y derivados.
- Latencia y throughput estimados: no disponibles. La inclusion de MTP y decodificacion especulativa sugiere mejoras de throughput, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Tenet-125B-A6B-Qwen3.8-Unslop-v3 | 179,5B | ~6B | no disponible | Apache 2.0 | safetensors, GGUF |
| Qwen3 MoE de referencia (familia base) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas MoE de ~100-200B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa rigurosa con modelos de la misma categoria. La informacion proporcionada no incluye resultados de benchmarks ni especificaciones de contexto que permitan una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo ajustado sobre Qwen3.8, puede heredar sesgos de sus datos de entrenamiento, no especificados.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de gran escala; no se aportan evaluaciones de fidelidad factual.
- Limitaciones de contexto: la longitud de contexto no esta disponible, lo que impide garantizar su comportamiento en conversaciones o documentos muy largos.
- Limitaciones de idioma: solo se declaran en, zh y ru; el rendimiento en castellano no esta garantizado ni evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y de los datasets empleados, ya que algunos podrian tener licencias adicionales.
- Caveat para produccion: el modelo es una cuantizacion estatica; las cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad. Se recomienda Q4_K_M o superior para uso en produccion.
- El repositorio es muy grande (1328,2 GB), lo que implica requisitos de almacenamiento considerables y descargas por partes.
- No se dispone de informacion sobre el proceso de alineacion, evaluaciones de seguridad ni pruebas de red teaming.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/mradermacher/Tenet-125B-A6B-Qwen3.8-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-125B-A6B-Qwen3.8-Unslop-v3
- Pagina de descripcion del cuantizador: https://hf.tst.eu/model#Tenet-125B-A6B-Qwen3.8-Unslop-v3-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI de referencia: https://doi.org/10.5281/zenodo.24845085
- Guia de uso de GGUF (README de referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
