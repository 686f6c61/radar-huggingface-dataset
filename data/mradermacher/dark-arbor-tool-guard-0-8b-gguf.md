# mradermacher/dark-arbor-tool-guard-0.8b-GGUF

## Resumen

`dark-arbor-tool-guard-0.8b-GGUF` es la version cuantizada en formato GGUF del modelo `Trelis/dark-arbor-tool-guard-0.8b`, publicado por el usuario mradermacher. Se trata de un modelo pequeno (752 millones de parametros, etiquetado como 0.8b) orientado a la seguridad de agentes: su proposito declarado es actuar como guardia de llamadas a herramientas (tool-call guard) y barrera de seguridad (guardrails) en agentes de programacion. La model card lo etiqueta con `agent-security`, `tool-call-guard`, `guardrails` y `coding-agents`.

El modelo esta pensado para validar o filtrar las invocaciones a herramientas que generan agentes LLM antes de que se ejecuten, un punto critico en pipelines de codigo autonomo donde una llamada maliciosa o erronea puede tener consecuencias graves. Al ser un modelo de 0.8b, su interes practico esta en la eficiencia: puede desplegarse en CPU o en GPU de consumo como capa de control de baja latencia delante de un modelo principal mas grande.

La licencia es Apache 2.0, lo que permite uso comercial sin restricciones significativas. El repositorio fue creado en diciembre de 2026 y acumula 1.466 descargas. La informacion disponible procede unicamente de los metadatos del Hub y de la model card del cuantizador; no hay model card del autor original ni datos de entrenamiento o benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 752.393.024 (~0,75B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (segun metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base `Trelis/dark-arbor-tool-guard-0.8b`: no consta si es un transformer denso, MoE o hibrido, ni el numero de capas, dimensiones o tipo de atencion. Tampoco hay datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o fine-tuning supervisado.

Lo unico documentado es el proceso de cuantizacion realizado por mradermacher: cuantizaciones estaticas generadas con `convert_type: hf` y `output_tensor_quantised: 1`. El autor indica que no ha generado cuantizaciones ponderadas/imatrix y que podrian solicitarse mediante discusion comunitaria. El repo ocupa 7,5 GB en total, repartido entre las doce variantes GGUF listadas.

## Capacidades

- Clasificacion y filtrado de llamadas a herramientas generadas por agentes LLM, segun los tags `tool-call-guard` y `guardrails`.
- Deteccion de invocaciones peligrosas o no autorizadas en agentes de programacion (`coding-agents`, `agent-security`).
- Formato conversacional (tag `conversational`), adecuado para ser invocado como turno de validacion dentro de un pipeline de agente.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling: no disponible como capacidad generativa documentada; el modelo actua como guardia de tool calls, no como generador de los mismos.
- Capacidades multilingues: no disponible; la model card solo declara ingles.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Validacion previa a la ejecucion de comandos en agentes de codigo: el modelo se situa entre el LLM principal y el entorno de ejecucion, recibiendo la tool call propuesta y devolviendo una decision de permitir o bloquear. Su tamano de 0.8b permite ejecutarlo en la misma maquina o incluso en CPU sin anadir latencia apreciable al bucle del agente.
- Guardia de seguridad en pipelines CI/CD con agentes autonomos: antes de que un agente aplique un parche o ejecute un script en produccion, se pasa la accion por el modelo para detectar operaciones destructivas (borrado de ficheros, cambios de permisos, exfiltracion de secretos).
- Filtrado de llamadas a APIs externas en asistentes empresariales: el modelo revisa los argumentos de las tool calls (URLs, parametros, credenciales) y bloquea aquellas que apuntan a dominios no permitidos o contienen datos sensibles.
- Capa de defensa en profundidad frente a prompt injection: si un agente de programacion lee contenido no confiable (issues, ficheros de un repositorio) y genera una tool call influida por ese contenido, el guardia puede interceptarla antes de que se ejecute.
- Evaluacion offline de trazas de agentes: procesar logs de conversaciones con tool calls y etiquetar automaticamente cuales habrian sido bloqueadas, para auditar el comportamiento de un agente en produccion.
- Despliegue en entornos con recursos limitados: al disponer de cuantizaciones desde Q2_K (0,5 GB) hasta f16 (1,6 GB), puede integrarse en portatiles, contenedores pequenos o dispositivos edge donde no cabe un modelo guardia de mayor tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,5 GB (Q2_K) y 1,6 GB (f16) solo para los pesos; con overhead de contexto y KV cache, el consumo real sera algo mayor, pero en cualquier caso inferior a 2-3 GB en las cuantizaciones recomendadas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada moderna lo ejecutan sin problemas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer de los ultimos anos (GTX 1050 en adelante, con cuantizaciones Q4_K_M o inferiores).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo TGI o vLLM, aunque no se documenta explicitamente.
- Latencia y throughput estimados: no disponibles; dado el tamano (0,75B parametros), se espera una latencia muy baja en GPU y aceptable en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la misma categoria (guardias de tool calls de ~0,8B). Los modelos de guardrails mas conocidos (por ejemplo, Llama Guard de Meta) tienen tamanos y licencias distintos, pero no se han proporcionado datos que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| dark-arbor-tool-guard-0.8b-GGUF | ~0,75B | no disponible | Apache 2.0 | GGUF en Hugging Face |
| Alternativas de guardrails | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No hay model card del autor original (`Trelis/dark-arbor-tool-guard-0.8b`), por lo que se desconocen datos de entrenamiento, sesgos y evaluacion de falsos positivos/negativos.
- El modelo solo declara soporte de ingles; su comportamiento en castellano u otros idiomas no esta documentado.
- Al ser un modelo de 0,8B, su capacidad de razonamiento es limitada y puede fallar en tool calls complejas o con argumentos largos; no se han publicado tasas de acierto.
- Riesgo de alucinacion en la clasificacion: sin benchmarks, no se puede garantizar que distinga correctamente llamadas benignas de maliciosas.
- La cuantizacion Q2_K y Q3_K pueden degradar notablemente la calidad; el autor recomienda Q4_K_M o superiores para uso real.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar la licencia del modelo base original antes de integrarlo en produccion, ya que la informacion disponible solo cubre el repo cuantizado.
- No se han publicado cuantizaciones ponderadas/imatrix, que suelen ofrecer mejor calidad a igual tamano.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/dark-arbor-tool-guard-0.8b-GGUF
- Modelo base: https://huggingface.co/Trelis/dark-arbor-tool-guard-0.8b
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#dark-arbor-tool-guard-0.8b-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de calidad de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
