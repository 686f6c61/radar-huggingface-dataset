# mradermacher/titan-aegis-v2-GGUF

## Resumen

`mradermacher/titan-aegis-v2-GGUF` es la version cuantizada en formato GGUF del modelo `AIQResearch/titan-aegis-v2`, desarrollado por AIQResearch y especializado en ciberseguridad defensiva (blue team), operaciones de SOC, respuesta a incidentes y generacion de artefactos como reglas Sigma y firmas YARA. La cuantizacion la realiza mradermacher, autor habitual de conversiones GGUF en el ecosistema open source, y publica el paquete bajo licencia MIT.

El modelo base cuenta con 7.241.732.096 parametros (aproximadamente 7,24 mil millones), lo que lo situa en la categoria de modelos de ~7B, y segun las etiquetas de la model card deriva de la familia Zephyr/Mistral, con soporte de tool calling. El ajuste se ha realizado sobre datasets propios de AIQResearch (`cybersecurity-soc-agent-sft` y `cybersecurity-soc-agent-dpo`) mediante tecnicas de rslora, DPO y RPO, orientadas a tareas de agentes de SOC y analisis con MITRE ATT&CK.

Es relevante ahora porque ofrece una alternativa especializada y ejecutable localmente para equipos de seguridad que necesitan asistencia en triaje de alertas, correlacion de eventos y automatizacion de respuesta sin depender de APIs externas, con la ventaja de estar disponible en un amplio abanico de cuantizaciones (desde 2,8 GB hasta 14,6 GB) que permiten desplegarlo desde portatiles con GPU modesta hasta servidores. Su disponibilidad inicial es muy reciente (creado el 30 de diciembre de 2026) y no registra descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de la familia Zephyr/Mistral (segun etiquetas de la model card); no disponible el detalle exacto de capas y dimensiones |
| Parametros totales | 7.241.732.096 (~7,24B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (proporcionado por mradermacher); el modelo base se distribuye en formato Hugging Face/transformers |
| Tamano del repo | 63,9 GB (incluye todas las cuantizaciones) |
| Modelo base | AIQResearch/titan-aegis-v2 |
| Libreria | transformers |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base, pero las etiquetas indican que pertenece a la familia Zephyr/Mistral, lo que en la practica implica un transformer decoder-only con atencion por ventana deslizante y atencion completa, tipico de las arquitecturas Mistral de ~7B. El proceso de ajuste documentado en las etiquetas incluye rslora (rank-stabilized LoRA), DPO (Direct Preference Optimization) y RPO (Reward Preference Optimization), aplicados sobre dos datasets propios: `AIQResearch/cybersecurity-soc-agent-sft` para el ajuste supervisado y `AIQResearch/cybersecurity-soc-agent-dpo` para la alineacion con preferencias.

El contexto de entrenamiento y la composicion exacta del dataset no estan disponibles en la informacion proporcionada. El modelo esta orientado a tareas de agente de SOC, lo que incluye la generacion de reglas Sigma, firmas YARA y mapeo de tecnicas a MITRE ATT&CK. La cuantizacion publicada por mradermacher es de tipo estatico (no weight/imatrix segun la propia model card), con un rango que va desde Q2_K (2,8 GB) hasta f16 (14,6 GB); la propia ficha indica que las cuantizaciones ponderadas o imatrix "no parecen estar disponibles" en el momento de su publicacion y que, si no aparecen en aproximadamente una semana, probablemente no esten planificadas, aunque se pueden solicitar via Community Discussion.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento orientado a ciberseguridad defensiva (blue team) y operaciones de SOC.
- Analisis y respuesta a incidentes con mapeo a tecnicas de MITRE ATT&CK.
- Generacion y revision de reglas Sigma y firmas YARA.
- Soporte de tool calling y function calling (etiqueta explicita `tool-calling`).
- Capacidad para actuar como agente en flujos multi-paso orientados a tareas de SOC.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- **Triaje automatizado de alertas en SOC**: el modelo puede clasificar y priorizar alertas de SIEM, explicar el contexto de cada incidente y sugerir los siguientes pasos, reduciendo el tiempo medio de triaje del analista de nivel 1.
- **Generacion de reglas Sigma para deteccion**: a partir de una descripcion textual de un comportamiento sospechoso o de un incidente previo, el modelo puede redactar reglas Sigma validas que luego se prueban en pipelines de deteccion continua.
- **Creacion de firmas YARA para analisis de malware**: dado un conjunto de indicadores tecnicos o una descripcion de una familia de malware, el modelo puede proponer firmas YARA para su uso en escaneos y en flujos de analisis de muestras.
- **Enriquecimiento de incidentes con MITRE ATT&CK**: el modelo puede mapear los pasos observados en un incidente a tecnicas y tacticas concretas del framework MITRE ATT&CK, facilitando la documentacion post-incidente y los informes de cumplimiento.
- **Asistente de respuesta a incidentes con tool calling**: integrado en una plataforma de orquestacion (SOAR), el modelo puede invocar herramientas para consultar la linea de tiempo de un incidente, aislar endpoints o abrir tickets, encadenando varios pasos de forma autonoma con supervision humana.
- **Analisis de registros y generacion de informes**: el modelo puede resumir eventos de log, correlacionar alertas y generar borradores de informes tecnicos y ejecutivos para equipos de seguridad, manteniendo el contexto de multiples turnos de analisis.
- **Alineacion con playbooks internos**: mediante few-shot prompting, el modelo puede aprenderse las convenciones de escritura de reglas y reportes de un equipo concreto y aplicar ese estilo en las respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio GGUF no incluye ninguna tabla de MMLU, HumanEval, GSM8K ni similares, y la informacion proporcionada no recoge evaluaciones del modelo base `AIQResearch/titan-aegis-v2`. Tampoco se han encontrado datos de latencia o throughput medidos sobre estas cuantizaciones.

## Requisitos de hardware

- **VRAM estimada para inferencia** (segun el tamano del GGUF y el overhead tipico de llama.cpp, ~1-2 GB adicionales sobre el peso):
  - Q2_K (2,8 GB): ~4 GB de VRAM.
  - Q3_K_S a Q3_K_L (3,3-3,9 GB): ~5-6 GB de VRAM.
  - IQ4_XS (4,0 GB) y Q4_K_S (4,2 GB): ~6 GB de VRAM.
  - Q4_K_M (4,5 GB): ~6-7 GB de VRAM.
  - Q5_K_S y Q5_K_M (5,1-5,2 GB): ~7-8 GB de VRAM.
  - Q6_K (6,0 GB): ~8-9 GB de VRAM.
  - Q8_0 (7,8 GB): ~10-11 GB de VRAM.
  - f16 (14,6 GB): ~16-18 GB de VRAM.
- **GPU recomendadas**:
  - Consumer: RTX 3060 12 GB (cualquier cuantizacion hasta Q8_0), RTX 4070/4080 (Q5_K_M o superior), RTX 4090 24 GB (f16 con holgura).
  - Profesional/centro de datos: A100 40/80 GB y H100 80 GB; L4 (24 GB) y A10G (24 GB) tambien son suficientes para todas las cuantizaciones.
- **Cabe en consumer GPU**: si, la mayoria de cuantizaciones (Q4_K_S, Q4_K_M, Q5_K_M) caben con comodidad en GPUs consumer de 8-12 GB, y Q2_K/Q3_K_S pueden ejecutarse incluso en tarjetas de 6 GB o en CPU con RAM moderada.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, vLLM (con soporte GGUF), text-generation-webui (oobabooga) y cualquier runtime basado en llama.cpp. El modelo base esta etiquetado como compatible con transformers, por lo que tambien puede servirse con TGI o vLLM en formato original (no cuantizado) si se obtienen los pesos del modelo base.
- **Latencia y throughput estimados**: no disponibles. No se publican mediciones.

## Comparativa con modelos similares

No se han identificado en la informacion proporcionada modelos directamente comparables de la misma categoria (asistentes especializados en ciberseguridad defensiva de ~7B). Como referencia estructural, el modelo se situa en la misma categorIa que otros modelos de ~7B derivados de Mistral/Zephyr (como Zephyr-7B-beta o Mistral-7B-Instruct), pero la comparativa de rendimiento no es posible con los datos disponibles.

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| titan-aegis-v2 (este modelo) | ~7,24B | no disponible | Ciberseguridad defensiva, SOC, YARA/Sigma | MIT | HF (base y GGUF) |
| Zephyr-7B-beta | ~7,24B | no disponible en la ficha | Asistente general | MIT | HF |
| Mistral-7B-Instruct | ~7,24B | no disponible en la ficha | Asistente general e instrucciones | Apache 2.0 (segun version) | HF |

No se dispone de datos de rendimiento comparativos en los materiales proporcionados, por lo que no se ofrece una ordenacion por calidad.

## Limitaciones y advertencias

- **Sesgos y alucinaciones**: al estar ajustado sobre datasets propios de ciberseguridad, el modelo puede sobreajustarse a las convenciones de AIQResearch y mostrar preferencia por ciertos formatos de reglas Sigma/YARA; como todo LLM puede alucinar reglas, tecnicas MITRE o sintaxis YARA invalida, por lo que toda salida debe validarse en un entorno controlado antes de usarse en produccion.
- **Ambito de idioma**: solo se declara soporte de ingles; el uso en castellano u otros idiomas puede degradar significativamente la calidad.
- **Restricciones de licencia**: la licencia MIT permite uso comercial sin restricciones, pero conviene revisar los terminos de los datasets de entrenamiento originales (`AIQResearch/cybersecurity-soc-agent-sft` y `-dpo`) por si imponen condiciones adicionales.
- **Contexto no documentado**: no se especifica la longitud de contexto, por lo que no se puede garantizar el rendimiento en escenarios multi-turno con conversaciones largas o documentos extensos (analisis de logs masivos, informes completos).
- **Cuantizaciones static**: el autor indica que las cuantizaciones ponderadas/imatrix no estan disponibles y podria no planificarlas; conviene verificar la calidad de las cuantizaciones bajas (Q2_K, Q3_K) si el modelo se va a usar para tareas sensibles donde la precision importa.
- **Modelo muy reciente y sin validacion publica**: no existen benchmarks, descargas ni evaluaciones independientes, por lo que las afirmaciones de especializacion en SOC se basan unicamente en la model card del autor.
- **Uso dual**: aunque orientado a blue team, un modelo entrenado en ciberseguridad puede producir contenido sensible (indicadores de ataque, detalles de tecnicas adversarias); se recomienda politicas de uso aceptable y filtros adicionales en despliegues publicos.
- **Dependencia de tool calling**: las capacidades de agente dependen de que el runtime y las herramientas integradas implementen correctamente el protocolo de funcion; errores en la plantilla de chat pueden degradar sustancialmente la calidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/titan-aegis-v2-GGUF
- Modelo base: https://huggingface.co/AIQResearch/titan-aegis-v2
- Overview y lista de descargas del autor: https://hf.tst.eu/model#titan-aegis-v2-GGUF
- FAQ y solicitud de cuantizaciones: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guia comparativa de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
