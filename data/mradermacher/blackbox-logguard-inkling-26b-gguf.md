# mradermacher/BLACKBOX-LogGuard-Inkling-26B-GGUF

## Resumen

BLACKBOX-LogGuard-Inkling-26B es un modelo de lenguaje de 26.070.385.152 parametros (segun los metadatos del Hub) desarrollado por blackbox-ai y orientado a ciberseguridad, en concreto a operaciones de centro de operaciones de seguridad (SOC), deteccion de amenazas, analisis de logs, analisis de registros de flujo de red (NetFlow) y respuesta ante incidentes, con soporte explicito de uso de herramientas (tool use). La ficha que nos ocupa corresponde a la version cuantizada en GGUF publicada por mradermacher, que permite ejecutar el modelo en entornos locales y en hardware de consumo.

El modelo emplea una arquitectura descrita en sus etiquetas como "looped-moe" (mezcla de expertos con capas recurrentes), y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial y modificaciones sin restricciones adicionales. El idioma declarado es exclusivamente ingles.

Su relevancia practica radica en que un modelo de 26B especializado en ciberseguridad y con soporte de tool calling puede desplegarse en infraestructura propia para triaje automatizado de alertas, correlacion de eventos y asistencia en respuesta a incidentes sin enviar datos sensibles a APIs externas, algo especialmente critico en un SOC. La disponibilidad de cuantizaciones GGUF desde Q2_K (11,0 GB) hasta Q8_0 (27,9 GB), junto con el proyector multimodal mmproj, facilita su integracion en pipelines existentes y en despliegues con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped MoE (mezcla de expertos con capas recurrentes), segun etiquetas del repositorio |
| Parametros totales | 26.070.385.152 (~26,1B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, ademas de proyector multimodal mmproj en Q8_0 y f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado a partir de safetensors del modelo base) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base `blackboxai-org/BLACKBOX-LogGuard-Inkling-26B` presenta una arquitectura "looped-moe", es decir, una mezcla de expertos con algun esquema de reutilizacion o bucle de capas, con 26.070.385.152 parametros totales. No se dispone de datos concretos sobre el numero de expertos, el numero de parametros activos por token, el numero de capas o la longitud de contexto entrenada. La presencia de un proyector multimodal (`mmproj`) en las cuantizaciones sugiere que el modelo base admite entrada de al menos un modalidad adicional (probablemente vision), aunque la naturaleza exacta de dicha modalidad no se detalla en la informacion disponible.

Tampoco se informa del corpus de entrenamiento, el numero de tokens procesados ni del uso de tecnicas de alineacion como RLHF, DPO o instruccion supervisada. Las unicas senales sobre el proceso son las etiquetas del Hub y de la model card: `cybersecurity`, `soc`, `threat-detection`, `log-analysis`, `netflow`, `incident-response`, `tool-use`, `looped-moe` y `blackbox-ai`, que indican una especializacion clara del modelo hacia tareas de seguridad y analisis de telemetria, previsiblemente mediante entrenamiento adicional sobre datos de logs, eventos y registros de red. La publicacion GGUF es una cuantizacion estatica (indicada en la model card como `output_tensor_quantised: 1` y `convert_type: hf`) sin cuantizaciones ponderadas por matriz de importancia disponibles en el momento de la redaccion.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dominios tecnicos de seguridad.
- Analisis y triaje de logs de sistemas, aplicaciones y eventos de seguridad.
- Analisis de registros NetFlow y telemetria de red.
- Deteccion y clasificacion de amenazas con descripcion en lenguaje natural de los hallazgos.
- Soporte de tool calling / function calling (etiqueta `tool-use`), util para invocar APIs de SIEM, EDR, gestores de tickets o scripts de respuesta.
- Soporte de razonamiento y flujos de varios pasos con uso de herramientas, aplicable a playbooks de respuesta a incidentes.
- Capacidad conversacional multi-turno (etiqueta `conversational`).
- Entrada multimodal via proyector mmproj incluido en el repositorio (modalidad concreta no detallada).
- Capacidad multilingue limitada: solo ingles declarado.
- No se documentan capacidades de generacion de codigo, matematicas, audio ni modo de razonamiento explicito ("thinking"); no disponible.

## Casos de uso

- Triaje automatizado de alertas SIEM: el modelo recibe el evento o conjunto de eventos en ingles y clasifica severidad, tipo de amenaza y accion recomendada, integrarse en una cola de trabajo para los analistas de nivel 1. El soporte de tool use permite que el agente consulte un API de enriquecimiento de indicadores (IP, hashes) antes de emitir la conclusion.
- Correlacion de logs en pipelines de deteccion: se pueden enviar bloques de logs normalizados (syslog, Windows Event Log, logs de firewall) al modelo para que resuma secuencias sospechosas y senale los campos relevantes, reduciendo el tiempo de busqueda manual en un entorno de SOC.
- Analisis de NetFlow para deteccion de exfiltracion o movimiento lateral: el modelo interpreta flujos con direccion, puertos y volumenes y propone hipotesis de compromiso con evidencia en el propio flujo, lo que es adecuado dada la especializacion declarada en `netflow`.
- Generacion de playbooks y narrativas de incidente: a partir de una descripcion de incidente y del historial de acciones, el modelo redacta el resumen ejecutivo y los pasos siguientes de respuesta, reutilizable en informes post-incidente.
- Asistente conversacional para analistas: integrado via API compatible con OpenAI (`endpoints_compatible`) en una interfaz de chat interna, el modelo mantiene conversaciones multi-turno sobre hallazgos y ayuda a formular consultas de busqueda o reglas de deteccion.
- Extraccion estructurada de indicadores de compromiso: a partir de texto libre en alertas, el modelo puede devolver IOCs en JSON mediante tool calling, listos para ingestarse en un TIP (Threat Intelligence Platform).
- Analisis de registros de red o capturas con el proyector multimodal: si la interfaz multimodal expuesta corresponde a imagenes de dashboards o capturas de trafico, puede usarse para interpretar visualizaciones de alertas y generar resumenes, siempre que la entrada se valide en el entorno de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos cuantizados, sin contar cache KV):
  - Q2_K: ~11,0 GB
  - Q3_K_S/M/L: ~12,7 - 14,3 GB
  - IQ4_XS: ~14,9 GB
  - Q4_K_S / Q4_K_M: ~16,2 - 17,6 GB
  - Q5_K_S / Q5_K_M: ~18,7 - 20,0 GB
  - Q6_K: ~23,6 GB
  - Q8_0: ~27,9 GB
  - Anadir ~0,4 - 0,7 GB si se usa el proyector multimodal mmproj.
- GPU recomendadas: para Q4_K_M o superior, GPUs con 24 GB o mas (RTX 3090/4090, A6000) funcionan con holgura para el modelo puro; para despliegue en produccion con concurrencia, A100 40/80 GB o H100.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con Q4_K_M o Q5_K_M y margen para cache KV; en GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) solo con cuantizaciones bajas (Q3 o IQ4_XS) y contextos reducidos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime GGUF; vLLM y TGI requieren el formato safetensors original del modelo base.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables especializados en ciberseguridad con arquitectura MoE de ~26B y soporte de tool calling. Se indica "no disponible".

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| BLACKBOX-LogGuard-Inkling-26B (GGUF) | 26,1B | no disponible | Apache 2.0 | Especializado en SOC, logs, NetFlow y respuesta a incidentes |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; cualquier uso en castellano u otros idiomas puede degradar significativamente la calidad.
- No se han publicado benchmarks ni evaluaciones independientes, por lo que el rendimiento real en tareas de deteccion o clasificacion no esta verificado.
- Riesgo de alucinacion inherente a un LLM en un dominio critico: las conclusiones sobre amenazas o acciones de respuesta deben revisarse por un analista humano antes de ejecutar cambios en produccion.
- Las herramientas invocadas via tool calling deben ejecutarse con permisos minimos y validacion de entradas, ya que un modelo puede proponer acciones destructivas o erroneas.
- La cuantizacion GGUF introduce perdida de precision; en tareas de seguridad sensibles se recomienda Q6_K o Q8_0 si los recursos lo permiten.
- El proyector multimodal mmproj anade peso extra y su comportamiento no esta documentado.
- No hay cuantizaciones imatrix ponderadas disponibles en el momento de la publicacion, lo que afecta a la calidad de las cuantizaciones bajas.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar los terminos del modelo base original y las politicas de datos del repositorio `blackboxai-org`.
- El repo tiene 0 descargas y 0 likes en la informacion proporcionada; se trata de una publicacion reciente sin validacion de la comunidad.

## Enlaces

- Hugging Face (cuantizacion GGUF): https://huggingface.co/mradermacher/BLACKBOX-LogGuard-Inkling-26B-GGUF
- Modelo base: https://huggingface.co/blackboxai-org/BLACKBOX-LogGuard-Inkling-26B
- Lista de cuantizaciones y resumen: https://hf.tst.eu/model#BLACKBOX-LogGuard-Inkling-26B-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de comparacion de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
