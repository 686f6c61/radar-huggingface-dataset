# mradermacher/Tenet-12B-Nemo-Unslop-v1-GGUF

## Resumen

Tenet-12B-Nemo-Unslop-v1-GGUF es la distribucion en formato GGUF del modelo Tenet-12B-Nemo-Unslop-v1, desarrollado originalmente por mr-andrey-isachenko y cuantizado por mradermacher. Se trata de un modelo de lenguaje denso de aproximadamente 12.250 millones de parametros, construido sobre una base tipo NeMo y afinado con tecnicas de RL (GRPO) y datos orientados a uso agentico, tool calling y generacion de codigo. El sufijo "Unslop" hace referencia a un proceso de entrenamiento destinado a reducir respuestas genericas y verbosas.

La relevancia de esta publicacion radica en que pone a disposicion de la comunidad un conjunto amplio de cuantizaciones estaticas (desde Q2_K hasta Q8_0), lo que permite ejecutar un modelo de 12B en hardware de consumo. El modelo base declara soporte para ingles, chino y ruso, e incluye etiquetas relacionadas con vLLM, OpenRouter, fp8 y agentic, lo que sugiere un enfoque practico hacia despliegues de produccion.

La licencia Apache 2.0 del modelo base y de la cuantizacion facilita su uso comercial, si bien conviene revisar las condiciones del modelo original. Esta ficha se centra en la version GGUF, aunque muchos de los datos tecnicos provienen del modelo base del que deriva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base tipo NeMo; detalles no disponibles) |
| Parametros totales | 12.247.782.400 (12,25 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); variantes imatrix en repo separado |
| Idiomas soportados | en, zh, ru (segun model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 12,25 mil millones de parametros, identificado en la model card como "Nemo", lo que apunta a una base derivada de la familia NeMo de NVIDIA, aunque no se detalla la configuracion exacta de capas, dimensiones ocultas ni atencion. El entrenamiento incluye una fase de RL con GRPO (Group Relative Policy Optimization), segun las etiquetas del repositorio, orientada a mejorar el comportamiento agentico, el uso de herramientas y la generacion de codigo.

Los datasets declarados son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que sugiere un enfasis en tareas de contraste, evaluacion tipo arena y generacion de SQL para incidentes. No se especifica el numero total de tokens de entrenamiento ni la composicion detallada del dataset. El proceso "Unslop" busca reducir la verbosidad y las respuestas plantilla, un problema habitual en modelos afinados con RLHF. No se dispone de informacion sobre decodificacion especulativa, atencion lineal ni otras innovaciones arquitectonicas.

## Capacidades

- Generacion de texto conversacional en ingles, chino y ruso.
- Razonamiento agentico y multi-step, segun las etiquetas agentic y grpo.
- Tool calling y function calling, con soporte declarado para integraciones tipo OpenRouter.
- Generacion de codigo y tareas de programacion (tag coding).
- Generacion de SQL orientada a incidentes (dataset Tenet-Incident-SQL-RLVR).
- Modo de conversacion con reduccion de respuestas genericas (Unslop).
- Compatibilidad con vLLM y endpoints compatibles (tag endpoints_compatible).
- No se declara soporte de vision, audio ni modo thinking explicito.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno en ingles, chino y ruso, con un tono menos generico gracias al entrenamiento Unslop, lo que reduce respuestas de relleno en produccion.
- Agentes autonomos con tool calling: su entrenamiento con GRPO y etiquetas agentic lo hace adecuado para orquestar llamadas a APIs y ejecutar flujos multi-paso en pipelines de automatizacion.
- Generacion de codigo en produccion: puede integrarse en asistentes de IDE o pipelines de CI/CD para sugerir parches y generar tests, con cuantizaciones Q4_K_M que caben en GPU de consumo.
- Analisis de incidentes y generacion de SQL: el dataset Tenet-Incident-SQL-RLVR sugiere uso en herramientas de observabilidad que traducen lenguaje natural a consultas SQL sobre logs y metricas.
- Despliegue en local para desarrollo: las cuantizaciones Q4_K_S y Q4_K_M (7,2-7,6 GB) permiten ejecutar el modelo en una RTX 4090 o incluso en GPUs de 8-12 GB con llama.cpp u Ollama.
- Evaluacion comparativa interna: el dataset Tenet-Unslop-Arena-Bench indica que el modelo fue disenado para ser evaluado en formato arena, util para equipos que comparan respuestas entre modelos.
- Servicio de inferencia con vLLM: la etiqueta vllm y fp8 sugiere que el modelo base puede servirse con cuantizacion FP8 en GPUs de datacenter para alto throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~4,9 GB.
  - Q3_K_M: ~6,2 GB.
  - IQ4_XS: ~6,9 GB.
  - Q4_K_M: ~7,6 GB.
  - Q5_K_M: ~8,8 GB.
  - Q6_K: ~10,2 GB.
  - Q8_0: ~13,1 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q6_K/Q8_0 con contexto amplio; RTX 3090/4080 (16-24 GB) para Q4_K_M/Q5_K_M; GPUs de 8-12 GB para Q3_K_M o IQ4_XS con contexto reducido.
- Cabe en GPU de consumo: si, desde Q2_K hasta Q8_0 en funcion de la VRAM disponible.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (para el modelo base en safetensors/fp8), TGI (previa conversion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-12B-Nemo-Unslop-v1-GGUF | 12,25 B | no disponible | apache-2.0 | GGUF | Enfoque agentico y Unslop; multilingue en/zh/ru |
| Mistral-Nemo-12B | 12 B | 128k (segun model card publica) | Apache 2.0 | safetensors, GGUF | Base ampliamente usada; ecosistema maduro |
| Gemma-2-9B | 9 B | 8k | Gemma license | safetensors, GGUF | Menor tamano, licencia mas restrictiva |
| Qwen2.5-14B | 14 B | 32k+ | Apache 2.0 | safetensors, GGUF | Mayor tamano, fuerte en codigo y multilingue |

No se dispone de datos de rendimiento comparativo del Tenet frente a estas alternativas.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks que permitan validar sus capacidades frente a modelos establecidos.
- Riesgo de alucinacion inherente a modelos de 12B; el entrenamiento Unslop reduce verbosidad pero no garantiza veracidad.
- Cobertura idiomatica limitada a ingles, chino y ruso; el castellano no esta declarado.
- Longitud de contexto no documentada, lo que dificulta planificar despliegues con ventanas largas.
- Las cuantizaciones Q2_K y Q3_K_S pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para produccion.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y de los datasets empleados antes de uso comercial.
- El modelo base tiene pocas descargas y likes, lo que limita la evidencia externa sobre su robustez en produccion.
- No se declara soporte de vision, audio ni modo thinking explicito.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tenet-12B-Nemo-Unslop-v1-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-12B-Nemo-Unslop-v1
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Tenet-12B-Nemo-Unslop-v1-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Tenet-12B-Nemo-Unslop-v1-GGUF
- DOI: https://doi.org/10.5281/zenodo.24705758
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
