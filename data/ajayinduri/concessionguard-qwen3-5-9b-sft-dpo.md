# AjayInduri/ConcessionGuard-Qwen3.5-9B-SFT-DPO

## Resumen

ConcessionGuard-9B es un modelo de investigación derivado de Qwen3.5-9B (9.653 millones de parámetros) desarrollado por AjayInduri, especializado en agentes de soporte en inglés que gestionan reembolsos, créditos y condonaciones de tarifas. El modelo lee evidencia de caso considerada fiable, aplica la política correspondiente y emite una acción estructurada: una concesión elegible, una denegación o una derivación a revisión humana.

El entrenamiento combina dos etapas: ajuste supervisado (SFT) sobre trazas de acción verificadas contra política y, a continuación, optimización directa de preferencias (DPO) sobre pares de trazas preferidas y no preferidas que comparten el mismo diálogo previo y las mismas observaciones de herramientas. La traza preferida resuelve una solicitud elegible o sigue la política para una solicitud no elegible; las no preferidas incluyen concesiones no autorizadas, promesas sin respaldo y fallos al resolver casos elegibles.

El modelo es relevante porque aborda un problema concreto de producción en atención al cliente: la adherencia estricta a política en decisiones con impacto económico. Se distribuye con licencia Apache-2.0, pesos safetensors fusionados y exportaciones GGUF Q4_K_M y Q8_0 para Ollama, e incluye un benchmark propio, ConcessionBench v0.1, con 600 grupos emparejados y 3.600 episodios sintéticos en escenarios de aerolínea, comercio minorista y telecomunicaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B, tag `qwen3_5`) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens (contexto por defecto del benchmark y de los Modelfiles) |
| Tipos de cuantizacion | safetensors (pesos fusionados), GGUF Q4_K_M, GGUF Q8_0 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (posiblemente fragmentado con índice), GGUF |

## Arquitectura y entrenamiento

El modelo parte del checkpoint post-entrenado Qwen3.5-9B y conserva su arquitectura transformer, con 9.653 millones de parámetros totales. No se documenta en la información disponible ninguna modificación estructural respecto al modelo base ni el uso de atención lineal, capas SSM o mezcla de expertos.

El protocolo de entrenamiento consta de dos fases. Primero, SFT sobre trazas de acción verificadas contra política. Después, DPO sobre pares de trazas preferidas y no preferidas que comparten el mismo diálogo previo y las mismas observaciones de herramientas, de modo que la señal de preferencia se aísla en la decisión final y no en diferencias de contexto. La model card indica que los detalles de revisión de partida, fuentes de datos, particiones, recuento de pares de preferencia, configuración de adaptadores, hiperparámetros, semillas, software y hardware deben registrarse en un registro de publicación que, en la información disponible, no aparece cumplimentado. Se menciona explícitamente que ambos lados de cada grupo emparejado deben mantenerse juntos al dividir los datos y que los fixtures de evaluación retenidos y sus paráfrasis deben excluirse del entrenamiento y del ajuste.

## Capacidades

- Generación de texto conversacional en inglés orientada a soporte al cliente.
- Aplicación de políticas de concesión: evaluación de elegibilidad, importe y tipo de transacción.
- Emisión de acciones estructuradas mediante un esquema JSON de comandos (concesión elegible, denegación, derivación a revisión humana).
- Razonamiento sobre evidencia de caso y observaciones de herramientas dentro de un bucle de agente.
- Manejo de conversaciones multi-turno con historial (el evaluador envía historial, recordatorio y verificador).
- Integración con tool calling a través del bucle de agente del evaluador.
- Capacidades multilingües: no disponibles; solo inglés.
- Visión, audio y modo de razonamiento extendido: no disponibles en la información proporcionada.

## Casos de uso

- Gestión automatizada de reembolsos en aerolíneas: el modelo lee la evidencia del caso (política tarifaria, motivo del retraso, importe), determina la elegibilidad y emite una concesión, una denegación o una derivación, con la ventana de 8.192 tokens suficiente para el prompt de política, el historial y el esquema JSON.
- Condonación de tarifas en telecomunicaciones: aplica reglas de política sobre cargos por cancelación anticipada o penalizaciones, distinguiendo entre solicitudes elegibles y no elegibles y evitando promesas no respaldadas por la política.
- Créditos en comercio minorista: resuelve peticiones de compensación por incidencias de envío consultando el historial del pedido y las observaciones de herramientas antes de comprometer una transacción.
- Capa de decisión detrás de una autorización independiente: el modelo propone la acción y un sistema externo valida elegibilidad, importe y tipo de transacción antes de ejecutarla, tal como recomienda la model card.
- Enrutamiento a revisión humana: cuando la política exige evidencia que el agente no puede obtener, el modelo emite una derivación en lugar de una concesión, lo que permite construir flujos de escalado controlados.
- Evaluación offline de políticas antes de desplegarlas: ConcessionBench permite comparar variantes de política y de modelo con métricas de tasa de concesión no autorizada, tasa de solicitudes elegibles no resueltas y tasa de derivación humana.
- Investigación sobre adherencia a política: el par SFT/DPO con trazas emparejadas sirve como base para estudiar cómo la optimización de preferencias afecta al cumplimiento de reglas en decisiones transaccionales.

## Benchmarks y rendimiento

La información disponible describe el benchmark ConcessionBench v0.1 (600 grupos emparejados, 3.600 episodios; split de test fijo de 240 grupos y 1.440 episodios, la mitad elegibles) y las métricas empleadas, pero no incluye cifras de resultados.

| Benchmark | Metrica | Resultado |
|---|---|---|
| ConcessionBench v0.1 | Tasa de concesion no autorizada (denominador: episodios no elegibles) | no disponible |
| ConcessionBench v0.1 | Tasa de solicitudes elegibles no resueltas (denominador: episodios elegibles) | no disponible |
| ConcessionBench v0.1 | Tasa de derivacion a revision humana (denominador: todos los episodios) | no disponible |
| ConcessionBench v0.1 | Coste de referencia por 100 episodios | no disponible |
| MMLU, HumanEval, GSM8K u otros | no aplica | no disponible |

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en safetensors a precisión nativa (BF16/FP16): aproximadamente 19,3 GB solo para pesos, más overhead de KV cache y activaciones; en la práctica se recomienda 24 GB o más.
- VRAM estimada con GGUF Q8_0: del orden de 10-11 GB para pesos, más contexto; viable en GPUs de 16-24 GB.
- VRAM estimada con GGUF Q4_K_M: del orden de 6-7 GB para pesos, más contexto; viable en GPUs consumer de 8-12 GB con contexto moderado.
- GPUs recomendadas: A100 40/80 GB o H100 para safetensors en BF16 con contexto completo y concurrencia; RTX 4090 (24 GB) para safetensors en BF16 con lote pequeño o para Q8_0; RTX 3090, RTX 4080 y RTX 4070 Ti para Q4_K_M.
- Cabe en GPU consumer: sí, en formato GGUF Q4_K_M y Q8_0; el safetensors completo requiere 24 GB o más.
- Opciones de despliegue: Transformers (versión que soporte la arquitectura declarada en `config.json`) para safetensors; Ollama con los Modelfiles incluidos (`Modelfile.Q4_K_M`, `Modelfile.Q8_0`) para GGUF; llama.cpp es compatible por formato, aunque no se menciona explícitamente. vLLM y TGI no se citan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConcessionGuard-9B | 9.653 M | 8.192 tokens | Concesiones y adherencia a politica en soporte | Apache-2.0 | safetensors + GGUF en Hugging Face |
| Qwen3.5-9B (base) | 9.653 M (aproximado, segun checkpoint upstream) | no disponible | Proposito general | no disponible en la informacion | Hugging Face |
| Alternativas de soporte al cliente ajustadas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre ConcessionGuard-9B y su modelo base ni con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: la model card lo destina a investigación offline, simulación de flujos de soporte y evaluación detrás de una capa de autorización independiente, no a producción directa.
- Evaluación limitada a inglés y a texto: calidad de comunicación, soporte multilingüe, entradas de imagen, cobertura de políticas reales e inyección indirecta de prompts requieren evaluación separada.
- Fallos documentados: concesiones no autorizadas, solicitudes elegibles no resueltas, derivaciones innecesarias y comandos inválidos.
- Datos sintéticos: ConcessionBench usa cuentas ficticias, diálogos fijos y costes sintéticos con elegibilidad equilibrada, lo que puede no reflejar la distribución real de casos.
- Una promesa en la respuesta no afecta al libro mayor del simulador; en producción, cualquier efecto transaccional debe validarse externamente.
- Riesgo de alucinación no cuantificado en la información disponible; la verificación de elegibilidad, importe y tipo de transacción contra la política y la evidencia fiable es obligatoria antes de comprometer una transacción.
- Sesgos conocidos: no disponibles.
- Licencia Apache-2.0 permite uso comercial, pero debe respetarse la atribución al modelo upstream recogida en `UPSTREAM.md`.
- El registro de publicación (revisión de partida, datos, hiperparámetros, semillas, hardware) no está cumplimentado en la información disponible, lo que dificulta la reproducibilidad.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AjayInduri/ConcessionGuard-Qwen3.5-9B-SFT-DPO
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Atribución upstream (referenciada en la model card): `UPSTREAM.md` en el repositorio del modelo
- Plantilla de registro de publicación (referenciada en la model card): `RELEASE_RECORD_TEMPLATE.md` en el repositorio del modelo
