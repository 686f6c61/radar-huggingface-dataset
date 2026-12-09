# Emar7/qwen3-8b-quote-grounded-lora-stage1

## Resumen

qwen3-8b-quote-grounded-lora-stage1 es un adaptador LoRA (rank 32) entrenado sobre el modelo base Qwen/Qwen3-8B. Lo desarrolla el usuario Emar7 en el contexto de la competicion White Circle Halo, empleando GRPO offline mediante la herramienta Halo. Su objetivo es producir respuestas de un solo turno acompanadas de citas literales (verbatim quotes) extraidas de un contexto documental, una tarea tipica de sistemas de pregunta-respuesta con fundamentacion en fuentes.

El adaptador forma parte de una cadena de entrenamiento por etapas. Segun la model card, debe aplicarse exclusivamente sobre Qwen/Qwen3-8B y en ese orden; el resultado fusionado de la cadena completa es Emar7/qwen3-8b-grounded-agent, que es el artefacto que el autor recomienda usar en la practica. Por tanto, este repositorio contiene solo la primera etapa de un pipeline mayor.

El interes del modelo es metodologico: demuestra el uso de GRPO offline con LoRA sobre un modelo de 8.000 millones de parametros para forzar comportamiento de citacion fiel. Al ser un adaptador PEFT, el repo ocupa 1,4 GB y hereda la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-8B |
| Parametros totales | no disponible (adaptador LoRA rank 32; base de 8.000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-8B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del despliegue del modelo fusionado) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-8B, un transformer decoder-only de 8.000 millones de parametros. La innovacion del repositorio no esta en la arquitectura base sino en el procedimiento de ajuste: entrenamiento con GRPO (Group Relative Policy Optimization) en modo offline usando la libreria Halo, con rango LoRA 32. El objetivo declarado es la generacion de respuestas de un solo turno que incluyan citas literales del contexto proporcionado.

El dataset de entrenamiento es Emar7/quote-grounded-qa, orientado a pregunta-respuesta con fundamentacion en citas. No se detalla en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si hubo etapas adicionales de RLHF o DPO mas alla del GRPO descrito. El adaptador forma parte de una cadena por etapas cuyo resultado final es Emar7/qwen3-8b-grounded-agent.

## Capacidades

- Generacion de respuestas de un solo turno fundamentadas en un contexto documental.
- Produccion de citas literales (verbatim quotes) extraidas de las fuentes proporcionadas.
- Comportamiento alineado mediante GRPO para reforzar la fidelidad de las citas.
- Hereda las capacidades generales de Qwen3-8B (generacion de texto, razonamiento, codigo, matematicas y multilingue), aunque el adaptador esta especializado en la tarea de citacion.
- Soporte de tool calling y function calling: no disponible de forma especifica para el adaptador (depende del modelo base).
- Capacidades de agente multi-paso: no disponible en esta etapa; la cadena completa se distribuye como grounded-agent.

## Casos de uso

- Pregunta-respuesta sobre documentacion tecnica: el adaptador genera respuestas acompanadas de fragmentos literales del texto fuente, lo que facilita la verificacion manual por parte del usuario.
- Sistemas de atencion al cliente con base de conocimiento: permite responder consultas citando el articulo o parrafo exacto de la politica interna, reduciendo el riesgo de respuestas no fundamentadas.
- Analisis de contratos y documentos legales: extrae y cita clausulas textuales para que un revisor humano confirme la referencia antes de tomar decisiones.
- Verificacion de afirmaciones (fact-checking): el modelo devuelve la cita que respalda o contradice una afirmacion, util en pipelines de validacion editorial.
- Investigacion academica asistida: localiza y cita pasajes concretos de articulos o informes cargados en el contexto para agilizar revisiones bibliograficas.
- Generacion de informes auditables: en entornos donde se exige trazabilidad de las fuentes, el modelo produce respuestas con referencias textuales que pueden registrarse en un log.
- Base para el desarrollo de agentes documentales: al ser la primera etapa de la cadena qwen3-8b-grounded-agent, sirve como componente inicial para quien quiera reproducir o extender el pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio del modelo fusionado (Emar7/qwen3-8b-grounded-agent) para consultar los resultados de la cadena completa.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador requiere cargar el modelo base Qwen3-8B; en precision BF16 se estiman unos 16 GB de VRAM, en cuantizacion de 8 bits unos 8-9 GB y en 4 bits unos 5-6 GB (estimaciones estandar para un modelo de 8.000 millones de parametros; no confirmadas en la informacion disponible).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para despliegue en BF16 con contexto amplio; RTX 4090 (24 GB) suficiente para BF16 en contextos moderados.
- GPU de consumo: cabe en RTX 4090, RTX 3090 y, con cuantizacion de 4 bits, en GPUs de 8 GB como RTX 3070.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras fusionar el adaptador con el modelo base; PEFT para cargar el adaptador directamente.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-8b-quote-grounded-lora-stage1 | Adaptador LoRA sobre 8B | no disponible | Adaptador PEFT especializado en citas | apache-2.0 | Hugging Face |
| Qwen/Qwen3-8B | 8B | no disponible | Modelo base generalista | apache-2.0 | Hugging Face |
| Emar7/qwen3-8b-grounded-agent | 8B (fusionado) | no disponible | Cadena completa con agente fundamentado | no disponible | Hugging Face |

La comparativa con alternativas de la misma tarea (modelos especializados en QA con citas) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: solo funciona aplicado sobre Qwen/Qwen3-8B y en ese orden; no debe usarse de forma aislada.
- El autor recomienda usar el modelo fusionado Emar7/qwen3-8b-grounded-agent en lugar de esta etapa intermedia.
- Especializado en respuestas de un solo turno; el rendimiento en conversaciones multi-turno no esta documentado.
- Riesgo de alucinacion en las citas: aunque el entrenamiento con GRPO busca fidelidad, no hay datos publicados sobre la tasa de citas incorrectas o inventadas.
- Idiomas soportados no especificados; el comportamiento fuera del ingles (idioma probable del dataset) no esta validado.
- Sin descargas ni likes en el momento de la consulta: ausencia de validacion por parte de la comunidad.
- Sin benchmarks publicados para esta etapa; las garantias de calidad son limitadas.
- Licencia Apache 2.0 heredada del modelo base, lo que permite uso comercial, pero conviene verificar las condiciones del dataset Emar7/quote-grounded-qa.

## Enlaces

- Hugging Face: https://huggingface.co/Emar7/qwen3-8b-quote-grounded-lora-stage1
- Modelo fusionado: https://huggingface.co/Emar7/qwen3-8b-grounded-agent
- Write-up del proyecto: https://huggingface.co/spaces/Emar7/halo-grounded-agent
- Dataset: https://huggingface.co/datasets/Emar7/quote-grounded-qa
- Repositorio Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
