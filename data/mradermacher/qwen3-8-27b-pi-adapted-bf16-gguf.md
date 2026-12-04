# mradermacher/Qwen3.8-27B-pi-adapted-bf16-GGUF

## Resumen

Qwen3.8-27B-pi-adapted-bf16-GGUF es una recopilación de cuantizaciones estáticas en formato GGUF del modelo prithivMLmods/Qwen3.8-27B-pi-adapted-bf16, publicada por el usuario mradermacher. Se trata de un derivado de la familia Qwen 3.8 con 27.320.697.856 parámetros totales (aproximadamente 27,3 mil millones), afinado mediante técnicas de aprendizaje por refuerzo (GRPO y async-GRPO) y adaptadores LoRA sobre datasets orientados a agentes y a la evaluación de terminal (harness-hub/scale800-harbor y harness-hub/termgrade-train-harbor). El resultado es un modelo orientado a tareas de agente, uso de herramientas y razonamiento multi-paso en entornos tipo terminal.

La relevancia de esta ficha radica en que el repositorio original en bf16 es muy pesado (el repositorio GGUF ocupa 190,7 GB en total, sumando todas las variantes), por lo que estas cuantizaciones permiten desplegar el modelo en hardware más modesto sin renunciar por completo a su calidad. El autor ofrece un abanico amplio de tipos de cuantización, desde Q2_K (11,3 GB) hasta Q8_0 (29,1 GB), lo que facilita elegir el equilibrio entre tamaño, velocidad y fidelidad numérica.

El modelo está publicado bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y declara el inglés como único idioma soportado en su model card. La información pública disponible es limitada: no se detallan la longitud de contexto, la composición exacta del dataset de entrenamiento ni resultados de benchmarks, por lo que varios apartados de esta ficha se marcan explícitamente como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen 3.8; detalles específicos no disponibles) |
| Parámetros totales | 27.320.697.856 (≈27,3 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | inglés (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base está en bf16 (safetensors) |

## Arquitectura y entrenamiento

El modelo base es prithivMLmods/Qwen3.8-27B-pi-adapted-bf16, un ajuste de la familia Qwen 3.8 con aproximadamente 27,3 mil millones de parámetros. La model card etiqueta el modelo con términos como "mtp" (multi-token prediction), "grpo", "async-grpo", "lora", "agents", "harbor", "openenv", "pi" y "harness-adapter", lo que sugiere un proceso de post-entrenamiento basado en aprendizaje por refuerzo con verificación (GRPO y su variante asíncrona) sobre tareas de agente y de terminal, combinado con adaptadores LoRA. Los datasets empleados son harness-hub/scale800-harbor y harness-hub/termgrade-train-harbor, orientados a la evaluación y el entrenamiento de agentes en entornos de línea de comandos.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del corpus, la arquitectura interna (número de capas, dimensión oculta, mecanismo de atención) ni sobre innovaciones técnicas concretas más allá de las etiquetas mencionadas. La etiqueta "tensor-casting" y "text-generation-inference" apuntan a compatibilidad con TGI y a un pipeline de conversión de tensores, pero no se aportan más detalles. Tampoco se documenta si hubo fases de RLHF o DPO adicionales.

## Capacidades

- Generación de texto conversacional en inglés, con soporte de conversaciones multi-turno.
- Razonamiento multi-paso y uso de agentes, según las etiquetas "agents", "harbor" y "openenv".
- Ejecución de tareas en entornos tipo terminal y evaluación de comandos (dataset termgrade-train-harbor).
- Soporte de tool calling / function calling, implícito en las etiquetas de agente y en el pipeline de text-generation-inference.
- Adaptación mediante LoRA y entrenamiento con GRPO, orientado a mejorar el comportamiento en tareas verificables.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Automatización de tareas de terminal: el modelo puede interpretar instrucciones en lenguaje natural y generar comandos de shell para tareas de administración de sistemas, aprovechando su entrenamiento específico en el dataset termgrade-train-harbor.
- Agentes autónomos de resolución de incidencias: integrado en un orquestador de agentes (por ejemplo, Harbor u OpenEnv), el modelo puede planificar pasos, invocar herramientas y verificar resultados intermedios en flujos multi-paso.
- Asistente de desarrollo en pipelines de CI/CD: con soporte de tool calling, puede analizar logs de fallos, proponer correcciones y ejecutar comandos de diagnóstico dentro de un pipeline automatizado.
- Evaluación automática de modelos y entornos: dado su entrenamiento en harness-hub/scale800-harbor, puede emplearse como agente evaluador en bancos de pruebas de terminal y de herramientas.
- Generación de scripts de automatización: útil para producir scripts de shell o Python a partir de descripciones en inglés, con la ventaja de su ajuste específico en tareas de línea de comandos.
- Despliegue en local con llama.cpp u Ollama: las cuantizaciones Q4_K_M (17,1 GB) o Q5_K_M (19,7 GB) permiten ejecutar el modelo en estaciones de trabajo con GPU de 24 GB o en configuraciones con offloading parcial a CPU.
- Servicio de chat técnico en inglés: al ser un modelo conversacional con licencia Apache 2.0, puede integrarse en productos de atención técnica sin coste de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización, más overhead de contexto):
  - Q2_K: ~11,3 GB de pesos; ~13-14 GB de VRAM con contexto moderado.
  - Q3_K_M: ~13,8 GB de pesos; ~15-16 GB de VRAM.
  - IQ4_XS: ~15,8 GB de pesos; ~17-18 GB de VRAM.
  - Q4_K_M: ~17,1 GB de pesos; ~19-20 GB de VRAM.
  - Q5_K_M: ~19,7 GB de pesos; ~21-22 GB de VRAM.
  - Q6_K: ~22,5 GB de pesos; ~24-25 GB de VRAM.
  - Q8_0: ~29,1 GB de pesos; requiere ~31-32 GB de VRAM o offloading a CPU.
- GPU recomendadas: A100 40 GB o H100 para las variantes Q6_K y Q8_0 con contexto largo; RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 3090 (24 GB) para Q4_K_M.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantizaciones Q4_K_M o inferiores; en GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) con Q3_K_M o Q2_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference (el modelo base declara compatibilidad con TGI) y servidores GGUF compatibles.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-pi-adapted-bf16-GGUF (este) | ≈27,3 B | no disponible | Apache 2.0 | GGUF | Hugging Face |
| Qwen3.8-27B-pi-adapted-bf16 (base) | ≈27,3 B | no disponible | Apache 2.0 | bf16 safetensors | Hugging Face |
| Qwen3.8-27B-pi-adapted-bf16-i1-GGUF | ≈27,3 B | no disponible | Apache 2.0 | GGUF (imatrix) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes ni con modelos de otras familias, por lo que la comparación se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un ajuste sobre Qwen 3.8, hereda los sesgos del modelo base, no evaluados aquí.
- Riesgo de alucinación: no cuantificado; en tareas de agente y terminal, una alucinación puede traducirse en comandos destructivos, por lo que se recomienda sandboxing y validación humana.
- Limitaciones de contexto e idioma: solo se declara inglés; la longitud de contexto no está documentada, lo que impide planificar despliegues con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datasets empleados (harness-hub).
- Caveats para producción: las cuantizaciones de baja precisión (Q2_K, Q3_K_S) degradan la calidad; el autor recomienda Q4_K_M o superiores para uso general. El modelo está orientado a agentes y terminal, no a tareas generales de chat o generación creativa.
- El repositorio GGUF ocupa 190,7 GB en total; descargar todas las variantes no es necesario y conviene seleccionar solo la cuantización deseada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3.8-27B-pi-adapted-bf16-GGUF
- Modelo base: https://huggingface.co/prithivMLmods/Qwen3.8-27B-pi-adapted-bf16
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Qwen3.8-27B-pi-adapted-bf16-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Qwen3.8-27B-pi-adapted-bf16-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Comparativa de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
