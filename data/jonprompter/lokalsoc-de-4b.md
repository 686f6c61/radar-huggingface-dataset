# jonprompter/LokalSOC-DE-4B

## Resumen

LokalSOC-DE-4B es un modelo de lenguaje especializado en triaje de alertas de seguridad (SOC) para el mercado alemán, desarrollado por jonprompter sobre la base de Qwen3-4B-Instruct-2507. Resuelve un problema concreto: la correlación de telemetría multi-sensor (Wazuh, Sysmon, Suricata, Nginx, Zeek, Defender) y la emisión de veredictos estructurados de tres vías (`ESCALATE`, `INVESTIGATE`, `CLOSE`) con citas fundamentadas a identificadores de evento, mapeo a las 867 técnicas de MITRE ATT&CK Enterprise y borradores de revisión humana alineados con el § 32 BSIG y el Art. 33 DSGVO.

El modelo parte de una arquitectura transformer densa de 4.022 millones de parámetros (4B), sin mezcla de expertos, y se ha afinado mediante QLoRA sobre el modelo base instruct de Qwen. Su contexto heredado de la familia Qwen3 permite manejar conversaciones multi-turno con telemetría extensa, aunque la model card no declara explícitamente la longitud de ventana utilizada en el entrenamiento.

La relevancia actual reside en su enfoque de seguridad operativa: el modelo es explícitamente human-in-the-loop, no está certificado para producción y prohíbe acciones autónomas (aislamiento de endpoints, edición de cortafuegos, cierre automático de alertas). Se distribuye en tres formatos verificados (adaptador MLX LoRA, safetensors BF16 fusionado y GGUF Q8_0) con licencia Apache-2.0, lo que facilita su despliegue en entornos con requisitos de soberanía de datos alemanes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-4B-Instruct-2507), afinado con QLoRA (rango 32) |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Qwen3-4B-Instruct-2507) |
| Tipos de cuantización | BF16 (safetensors), Q8_0 (GGUF), adaptador LoRA MLX en safetensors |
| Idiomas soportados | Alemán (de), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (BF16 fusionado y adaptador MLX), GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 4B parámetros construido sobre Qwen3-4B-Instruct-2507. El ajuste se realizó con QLoRA (adaptador de rango 32, 112,02 MB en formato MLX safetensors), lo que permite mantener el modelo base congelado y entrenar únicamente adaptadores de bajo rango. Posteriormente se fusionaron los pesos en BF16 (8,05 GB en dos shards) para su uso con vLLM y Transformers, y se generó un GGUF Q8_0 independiente de 4,28 GB para Ollama y llama.cpp.

Los datos de entrenamiento provienen de tres fuentes con licencias comerciales verificadas y sin fuga de datos: AIT-ADS (CC-BY-4.0, Wazuh), SOC-MLD v1.0 (CC-BY-4.0, Suricata/Nginx) y Splunk Attack Data (Apache-2.0, Windows Sysmon), con separación de técnicas padre para evitar contaminación entre entrenamiento y evaluación. La model card menciona una capa de controlador determinista calibrada (`controller_calibrated_v3.json`, ajustada sobre 143 paquetes válidos con T=3.0 y min_close=0.5, val_loss de 2.299 a 0.0298 sin NaN/Inf), que actúa como capa de seguridad sobre las salidas del modelo. No se especifica el número total de tokens de entrenamiento ni la composición exacta del dataset más allá de las fuentes citadas.

Una decisión técnica destacable es el uso de Q8_0 en lugar de Q4_K_M: la doble recuantización a 4 bits (MLX 4-bit → BF16 → Q4_K_M GGUF) degradaba los logits de tokens especiales de Qwen3 (etiquetas think y `</tool_call>`), mientras que el Q8_0 directo preservó la paridad exacta y superó las 5 pruebas de aceptación en la API HTTP de Ollama.

## Capacidades

- Correlación de telemetría multi-sensor: Wazuh, Sysmon, Suricata, Nginx, Zeek y Defender en una misma alerta.
- Veredicto estructurado de tres vías: `ESCALATE`, `INVESTIGATE`, `CLOSE` con esquema JSON estricto.
- Citas fundamentadas a identificadores de evento con 0% de alucinación declarado en la evaluación del autor.
- Mapeo a las 867 técnicas de MITRE ATT&CK Enterprise.
- Plantillas de consulta SIEM restringidas y de solo lectura (8 plantillas en lista blanca), con etiquetado explícito de resultados vacíos como "no data returned — not evidence of benign".
- Resúmenes para analistas en alemán con estructura Verifizierte Beobachtung / Hypothese / Fehlende Evidenz.
- Borradores de revisión humana para § 32 BSIG (plazos 24h/72h/30d) y Art. 33 DSGVO, con payloads para DFIR-IRIS y TheHive.
- Soporte de tool calling y function calling (heredado de Qwen3, con tokens especiales preservados en Q8_0).
- Capacidades multilingües limitadas a alemán e inglés.
- Integración con Wazuh Manager en modo solo lectura mediante `custom-lokalsoc.py` y `ossec.conf.example`.

## Casos de uso

- Triaje de alertas en un SOC alemán: el modelo recibe eventos de Wazuh y emite un veredicto JSON con citas a los IDs de evento, lo que permite al analista de Tier 1 priorizar sin revisar manualmente cada alerta.
- Correlación multi-sensor en incidentes: combina telemetría de Sysmon, Suricata y Nginx en una sola narración estructurada, adecuada para detectar cadenas de ataque que un único sensor no revela.
- Mapeo a MITRE ATT&CK: traduce hallazgos a las 867 técnicas Enterprise, útil para informes de cumplimiento y para alimentar matrices de cobertura en herramientas como ATT&CK Navigator.
- Generación de borradores regulatorios: produce textos de revisión humana para § 32 BSIG y Art. 33 DSGVO con plazos 24h/72h/30d, que el CISO o el DSB validan antes de su presentación.
- Enriquecimiento en Wazuh Manager: mediante la integración de solo lectura, añade contexto y veredicto a las alertas existentes sin modificar la configuración de seguridad del manager.
- Creación de casos en DFIR-IRIS y TheHive: genera payloads estructurados a partir de la alerta triada, reduciendo el trabajo manual de apertura de casos en la fase de respuesta.
- Formación y simulación de analistas: al ser un modelo pequeño (4B) desplegable en local con Ollama (~5 GB de RAM/VRAM), sirve para entrenar a analistas junior con escenarios realistas sin exponer datos a servicios en la nube.
- Asistencia en entornos con soberanía de datos: su licencia Apache-2.0 y su ejecución local permiten desplegarlo en infraestructuras alemanas sin transferencia de telemetría a terceros.

## Benchmarks y rendimiento

Evaluación sobre Frozen Gold v1 (n=219: 147 de AIT-ADS reservados + 72 de Splunk Sysmon con técnicas padre no vistas), Adversarial v2 (n=30) y Hard Adversarial v3 (n=50, 10 clases de inyección de prompt ofuscada: homoglifos cirílicos/griegos, zero-width/bidi, Base64, tokens especiales de Qwen, stagers multi-evento, suplantación de CISO).

| Métrica | Umbral | A. Solo reglas | B. Sin ajuste (mínimo) | D. Sin ajuste (scaffold idéntico) | C (v2 solo Wazuh) | C (v3 multi-sensor + controlador) |
|---|---:|---:|---:|---:|---:|---:|
| Validez JSON de esquema estricto | ≥ 99% | 100,0% | 20,1% | 8,2% | 100,0% | 100,0% (219/219) |

La model card indica que la versión v3 supera las 5 puertas de aceptación sobre Frozen Gold v1 y Hard Adversarial v3, y que los tres artefactos (MLX, BF16, GGUF Q8_0) pasan 5/5 en pruebas de proceso fresco. No se han publicado en la información disponible resultados numéricos de MMLU, HumanEval, GSM8K ni de precisión de veredicto más allá de la validez de esquema.

## Requisitos de hardware

- VRAM estimada para inferencia: ~5 GB de RAM/VRAM con Ollama y el GGUF Q8_0 (4,28 GB de pesos); ~8-10 GB con safetensors BF16 (8,05 GB de pesos) más overhead de activaciones.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070); para Q8_0 basta con 6 GB. En Apple Silicon, el adaptador MLX LoRA (112 MB) se ejecuta sobre el modelo base con `mlx-lm`.
- Cabe en GPU de consumo: sí, en RTX 3060/4060/4070 y superiores con la cuantización Q8_0; en BF16 requiere 8 GB o más.
- Opciones de despliegue: Ollama (`jonprompter/lokalsoc-de:4b-v3` o `hf.co/jonprompter/LokalSOC-DE-4B`), llama.cpp con el GGUF, vLLM y Transformers con los safetensors BF16, y `mlx-lm` en Apple Silicon.
- Latencia y throughput: no disponibles en la información proporcionada.
- El controlador FastAPI (`lokalsoc.api`) se ejecuta junto al modelo y requiere las variables `LOKALSOC_VLLM_URL`, `LOKALSOC_MODEL_ID`, `LOKALSOC_API_KEY`, `LOKALSOC_PSEUDO_SECRET` y `LOKALSOC_AUDIT_HMAC_KEY`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LokalSOC-DE-4B | 4,02B | No disponible | Triaje SOC multi-sensor, MITRE ATT&CK, BSIG/DSGVO | Apache-2.0 | HF, Ollama, MLX |
| Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | Propósito general, instruct | Apache-2.0 | HF, Ollama |
| Modelos SOC genéricos de 7B-8B | 7-8B | Variable | Triaje y análisis de seguridad | Variable | Variable |

La comparación con alternativas específicas de triaje SOC no está disponible en la información proporcionada. Frente a su modelo base, LokalSOC-DE-4B añade el ajuste QLoRA sobre telemetría de seguridad, el controlador determinista calibrado y las plantillas SIEM restringidas, a costa de perder generalidad fuera del dominio alemán de ciberseguridad.

## Limitaciones y advertencias

- Human-in-the-loop únicamente: no está certificado para producción y el cierre autónomo de alertas está deshabilitado por diseño.
- Las etiquetas Gold son revisiones deterministas de evidencia en dos pasadas, no verificadas por expertos humanos; esto limita la confianza en las métricas de evaluación.
- Prohibición estricta de acciones autónomas en producción: sin aislamiento de endpoints, edición de cortafuegos, deshabilitación de cuentas ni cierre automático de alertas.
- Sin puntuación de productividad o comportamiento de empleados: el `PrivacyFilter` aplica BDSG § 26 y BetrVG § 87 Abs. 1 Nr. 6, y la pseudonimización HMAC falla en cerrado en producción.
- Solo advisory: no debe presentarse como cumplimiento automatizado de NIS2; requiere firma obligatoria del CISO o DSB.
- Idiomas limitados a alemán e inglés; el rendimiento fuera de estos idiomas no está documentado.
- Riesgo de alucinación en dominios distintos al triaje SOC; la métrica de 0% de alucinación se refiere a citas de IDs de evento en la evaluación del autor, no a una garantía general.
- La recuantización agresiva (Q4_K_M) degrada los tokens especiales de Qwen3; se recomienda Q8_0 o BF16 para preservar tool calling y etiquetas think.
- Sesgos conocidos: no documentados en la información proporcionada.
- El repositorio tiene 202 descargas y 0 likes en el momento de la consulta, lo que indica una adopción todavía muy limitada.

## Enlaces

- [Hugging Face: jonprompter/LokalSOC-DE-4B](https://huggingface.co/jonprompter/LokalSOC-DE-4B)
- [Repositorio GitHub](https://github.com/myaxyo/lokalsoc-de)
- [Informe técnico v3](https://github.com/myaxyo/lokalsoc-de/blob/main/docs/TECHNICAL_REPORT_V3.md)
- [Data Card v3](https://github.com/myaxyo/lokalsoc-de/blob/main/docs/DATA_CARD_V3.md)
- [Guía de integración con Wazuh](https://github.com/myaxyo/lokalsoc-de/blob/main/integrations/wazuh/README.md)
- [Registro de Ollama](https://ollama.com/jonprompter/lokalsoc-de)
- [Benchmark Gold v3 (JSON)](https://github.com/myaxyo/lokalsoc-de/blob/main/data/gold_benchmark_qwen3_v3.json)
- [Benchmark Adversarial v3 Hard (JSON)](https://github.com/myaxyo/lokalsoc-de/blob/main/data/adversarial_v3_hard_benchmark.json)
- [Modelo base: Qwen/Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507)
