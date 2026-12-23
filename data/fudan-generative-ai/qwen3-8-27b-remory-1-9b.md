# fudan-generative-ai/Qwen3.8-27B-REMORY-1.9B

## Resumen

REMORY para Qwen3.8-27B es un modulo de memoria residual de 1.861.268.485 parametros (aproximadamente 1,9B) desarrollado por el grupo fudan-generative-ai, disenado para comprimir el contexto de conversaciones largas en representaciones latentes reutilizables. No es un modelo de lenguaje autonomo: se acopla al lector oficial Qwen3.8-27B, que le suministra los estados causales normalizados del historial de conversacion y, en una pasada separada, los del resumen de texto. Cinco lecturas de atencion cruzada producen un embedding residual por cada token del resumen, de modo que cada consulta puede atender al historial completo sin arrastrar todos los tokens originales en el prompt.

El checkpoint distribuido contiene unicamente los pesos del modulo de memoria (49 tensores en FP32, snapshot del paso 1387, 23 de diciembre de 2026), no el modelo base. Su relevancia practica esta en el problema de la compactacion de contexto: en lugar de descartar informacion al resumir, REMORY restaura memoria residual que se inserta inmediatamente despues del cuerpo del resumen y antes de sus tokens de cierre, permitiendo que el modelo recupere detalles de turnos anteriores en la siguiente compactacion.

La ficha se basa exclusivamente en la informacion publicada en la model card y los metadatos de Hugging Face; los datos no presentes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modulo de memoria residual con atencion cruzada (5 lecturas) sobre estados causales normalizados de Qwen3.8-27B; no es un transformer completo |
| Parametros totales | 1.861.268.485 (modulo de memoria); el modelo base Qwen3.8-27B se distribuye por separado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del lector Qwen3.8-27B; el modulo procesa historial y resumen de longitud variable) |
| Tipos de cuantizacion | no disponible (checkpoint en FP32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (49 tensores FP32) y PyTorch; tamano del repo 46,8 GB |

Dimension del estado oculto: 5120. Formas documentadas: history states `[batch, history length, 5120]`, summary states `[batch, summary length, 5120]`, residual embeddings `[batch, summary length, 5120]`.

## Arquitectura y entrenamiento

REMORY es un adaptador de memoria (relacion `base_model_relation: adapter`) que opera sobre las representaciones internas de Qwen3.8-27B. El lector genera dos conjuntos de estados causales finales normalizados: uno para el historial de conversacion y otro para el texto de resumen. El modulo de memoria aplica cinco lecturas de atencion cruzada desde los tokens del resumen hacia el historial completo y emite un embedding residual con la misma forma que el resumen. En inferencia, esos embeddings se colocan justo despues del cuerpo del resumen y antes de sus tokens de cierre, conservando el prefijo original de sistema y herramientas; en la siguiente compactacion, la memoria restaurada se incluye en el historial causal.

El checkpoint corresponde al paso 1387 del entrenamiento y sustituye a una arquitectura anterior (paso 250) incompatible: el autor indica que debe iniciarse un almacen de memoria nuevo al cambiar de arquitectura. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Como innovacion tecnica destacable, el modulo permite "soft memory" o memoria residual: recuperar informacion del historial sin almacenar los tokens originales, lo que reduce el coste de contexto en conversaciones largas.

## Capacidades

- Compresion de contexto de conversaciones largas mediante embeddings residuales reutilizables.
- Restauracion de memoria en compactaciones sucesivas: la memoria previa se incorpora al historial causal de la siguiente ronda.
- Atencion cruzada sobre el historial completo: cada consulta del resumen ve toda la historia, no solo una ventana local.
- Compatibilidad con el flujo nativo `r-codex` y el lector Qwen3.8-27B (ver guia de despliegue en GitHub).
- Generacion de texto en ingles a traves del modelo base (el modulo no genera texto por si mismo).
- Soporte de prefijos de sistema y herramientas preservados durante la compactacion.
- Verificacion determinista: las salidas en CPU coincidieron exactamente con el modulo de referencia en tres entradas sinteticas, incluidos 257 tokens de resumen cruzando un limite de chunk de consulta.
- No se documentan capacidades de vision, audio, tool calling propio ni modo de razonamiento del modulo; dependen del lector Qwen3.8-27B.

## Casos de uso

- Agentes conversacionales de larga duracion: el modulo comprime el historial en embeddings residuales de 5120 dimensiones por token de resumen, de modo que un asistente puede mantener coherencia entre cientos de turnos sin reenviar todo el historial al lector.
- Atencion al cliente multi-turno: al compactar, los detalles de la conversacion (pedidos, incidencias) se conservan como memoria residual insertada tras el resumen, evitando que el agente olvide informacion critica.
- Pipelines de resumen jerarquico: cada compactacion incorpora la memoria restaurada al historial causal, lo que permite cadenas de resumenes sucesivos sin perdida acumulativa de contexto.
- Asistentes de codigo con sesiones largas: el prefijo de sistema y herramientas se preserva intacto, y la memoria residual mantiene el estado de la tarea entre compactaciones en flujos tipo `r-codex`.
- Investigacion en compresion de contexto: el modulo es un componente aislado y verificable (49 tensores FP32, checksums publicados) que puede evaluarse sobre estados sinteticos antes de integrarlo en un lector completo.
- Despliegue en entornos con presupuesto de contexto limitado: al sustituir tokens del historial por embeddings residuales, se reduce el numero de tokens de entrada al lector y con ello el coste de inferencia en conversaciones extensas.
- Analisis de documentos largos con preguntas de seguimiento: el resumen comprimido mas la memoria residual permiten responder consultas que requieren detalles de secciones anteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el modulo de memoria: no disponible de forma exacta; el checkpoint contiene 49 tensores FP32 y el repo ocupa 46,8 GB, aunque el autor advierte que el recuento de parametros no debe usarse para inferir el tamano de los pesos ni la VRAM.
- El modulo puede ejecutarse en CPU: el ejemplo de la model card lo carga con `device="cpu"` y verifica coincidencia exacta con el modulo de referencia.
- GPU recomendadas: no disponibles en la informacion proporcionada; el requisito dominante sera el del lector Qwen3.8-27B, no el del modulo de memoria.
- Opciones de despliegue: carga via `remory.load_compressor` con PyTorch y Safetensors; guia de despliegue completa del lector y flujo `r-codex` en el repositorio de GitHub. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables de la misma categoria (modulos de memoria residual o compresion de contexto para LLM).

## Limitaciones y advertencias

- Solo se distribuyen los pesos del modulo de memoria; es imprescindible disponer de Qwen3.8-27B como lector, por lo que el coste real de despliegue es el del modelo base.
- El checkpoint del paso 1387 es incompatible con la arquitectura anterior del paso 250: al cambiar de version debe iniciarse un almacen de memoria nuevo.
- Idioma soportado declarado: unicamente ingles.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al tratarse de un modulo de compresion, la fidelidad de la memoria restaurada depende del lector y del resumen.
- La colocacion de los embeddings residuales es critica (justo despues del cuerpo del resumen y antes de los tokens de cierre, preservando el prefijo de sistema y herramientas); un uso incorrecto degrada la recuperacion de memoria.
- Licencia MIT para el modulo; deben verificarse por separado las condiciones de licencia del modelo base Qwen3.8-27B antes de uso comercial.
- El recuento de parametros figura como no verificado en Hugging Face; no debe inferirse tamano de pesos ni VRAM a partir de el.
- No se documentan sesgos conocidos, limites de contexto concretos ni resultados de evaluacion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/fudan-generative-ai/Qwen3.8-27B-REMORY-1.9B
- Snapshot anterior (paso 250): https://huggingface.co/fudan-generative-ai/Qwen3.8-27B-REMORY-1.9B/tree/5ada60e61d5425012b92a7c2b2796fc0b0f29241
- arXiv: https://arxiv.org/abs/2610.11287
- GitHub: https://github.com/fudan-generative-vision/Remory
- Guia de despliegue: https://github.com/fudan-generative-vision/Remory/blob/main/docs/deployment.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
