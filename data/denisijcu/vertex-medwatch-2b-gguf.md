# Denisijcu/vertex-medwatch-2b-gguf

## Resumen

Vertex-MedWatch-2B (GGUF) es un ajuste fino de `google/gemma-2-2b-it` desarrollado por Vertex Coders LLC (Denis Sánchez Leyva) y especializado en farmacovigilancia y cumplimiento regulatorio. El modelo toma reportes de retirada de productos sanitarios (Drug & Device Enforcement Recalls) del portal público OpenFDA / Data.gov y los transforma en objetos JSON estructurados con clasificación oficial de riesgo, puntuación de riesgo, bandera de cuarentena y protocolo de acción clínica. El ajuste se realizó mediante QLoRA con Unsloth sobre 1.000 pares SFT (500 de fármacos y 500 de dispositivos médicos).

Arquitectura transformer decoder-only de la familia Gemma 2, con 2.614.341.888 parámetros totales (2,6 B) y una ventana de contexto heredada del modelo base. El modelo se distribuye únicamente en formato GGUF cuantizado Q4_K_M, con un tamaño de repositorio de 1,7 GB, pensado para ejecución 100 % local en hardware de consumo con unos 6 GB de VRAM.

Su relevancia actual radica en el nicho: no compite como modelo generalista, sino como componente determinista de triage dentro de arquitecturas de agentes basadas en Model Context Protocol (MCP) conectadas a DuckDB. Está entrenado explícitamente contra inyección indirecta de prompts (OWASP LLM01) en campos de texto libre, un requisito habitual en entornos sanitarios regulados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), ajuste fino QLoRA |
| Parametros totales | 2.614.341.888 (2,6 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (GGUF); el modelo base usa bnb-4bit |
| Idiomas soportados | Espanol e ingles (segun metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de 1,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gemma-2-2b-it-bnb-4bit`, una version cuantizada en 4 bits del Gemma 2 Instruct de 2 B. Sobre esa base se aplico QLoRA con Unsloth con los siguientes hiperparametros: rango LoRA r=16, lora_alpha=16, 2 epocas, 250 pasos de entrenamiento, tasa de aprendizaje 2e-4 y optimizador adamw_8bit. El dataset de ajuste consta de 1.000 pares supervisados (SFT) construidos a partir de registros reales de retiradas de la FDA, con 500 ejemplos de categoria DRUG y 500 de categoria DEVICE.

La innovacion tecnica no esta en la arquitectura, sino en el diseno del dataset y del formato de salida: se entrena al modelo para emitir JSON estricto con campos fijos (`recall_id`, `category`, `fda_class`, `risk_score`, `requires_immediate_quarantine`, `recalling_firm`, `affected_lots`, `distribution_scope`, `clinical_summary`, `action_protocol`). Ademas, los datos se sanitizaron para reducir la vulnerabilidad a inyeccion indirecta de prompts en campos de texto libre, alineado con OWASP LLM01. No se documentan fases de RLHF o DPO posteriores al SFT.

## Capacidades

- Triage determinista en JSON: convierte reportes crudos de la FDA en objetos JSON estructurados con `risk_score`, clasificacion oficial (Class I, II, III) y bandera de cuarentena inmediata.
- Extraccion de entidades criticas: identifica lotes afectados (`code_info`), alcance geografico de distribucion y laboratorio responsable.
- Generacion de protocolos de accion inmediata: pasos operativos de mitigacion para clinicas, farmacias y directores medicos.
- Clasificacion de retiradas en dos categorias: DRUG y DEVICE.
- Robustez frente a inyeccion indirecta de prompts en campos de texto libre (hardening OWASP LLM01).
- Soporte de tool calling / function calling: no documentado explicitamente en la informacion disponible; la integracion con herramientas se plantea a traves de servidores MCP externos.
- Capacidades de agente multi-paso: no documentadas; el uso previsto es de una sola pasada de triage por registro.
- Capacidades multilingues: espanol e ingles segun metadatos, aunque el entrenamiento se realizo sobre datos de la FDA en ingles.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Triage automatizado de retiradas farmaceuticas: el modelo recibe el texto crudo de un aviso de retirada de la FDA y devuelve un JSON con clase oficial, puntuacion de riesgo y bandera de cuarentena, listo para ingesta en un sistema de gestion de calidad.
- Cuarentena y trazabilidad de lotes en farmacia hospitalaria: a partir de `affected_lots` y `distribution_scope`, el modelo permite cruzar el aviso con el inventario interno y bloquear la dispensacion de lotes afectados.
- Generacion de protocolos de actuacion clinica: el campo `action_protocol` produce pasos operativos (aislar inventario, suspender dispensacion, notificar al director clinico) que pueden incorporarse a procedimientos internos de farmacovigilancia.
- Auditoria en tiempo real con MCP y DuckDB: el modelo se conecta a traves de un servidor FastMCP (`vertex_medwatch_mcp.py`) que consulta una base DuckDB para contrastar lotes y mantener un registro auditable de cada triage.
- Despliegue offline en entornos sanitarios regulados: al ejecutarse en local con LM Studio y unos 6 GB de VRAM, permite procesar datos de recalls sin enviar informacion a servicios en la nube, lo que facilita el cumplimiento de requisitos de confidencialidad.
- Filtrado y priorizacion de alertas en dispositivos medicos: la clasificacion DRUG/DEVICE y el `risk_score` permiten ordenar la cola de revisiones de un equipo de calidad y dirigir primero los casos Class I.
- Evaluacion de robustez frente a prompt injection: al estar entrenado contra inyeccion indirecta en campos de texto libre, puede usarse como componente de referencia en pruebas de seguridad de pipelines LLM sanitarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6 GB con la cuantizacion Q4_K_M incluida en el repositorio (1,7 GB de pesos mas overhead de contexto y cache KV).
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4070); en el segmento profesional, A100 o H100 son sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en tarjetas con 6 GB o mas de VRAM; tambien puede ejecutarse en CPU mediante llama.cpp, con latencia mayor.
- Opciones de despliegue: LM Studio (flujo documentado por el autor con temperatura 0.1 para forzar JSON estricto), llama.cpp y cualquier runtime compatible con GGUF; vLLM y TGI no estan documentados para este artefacto.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Vertex-MedWatch-2B | 2,6 B | No disponible | Farmacovigilancia y recalls FDA | Apache 2.0 | GGUF Q4_K_M |
| google/gemma-2-2b-it | 2,6 B | No disponible | Proposito general, instrucciones | Gemma Terms | Safetensors, GGUF |
| unsloth/gemma-2-2b-it-bnb-4bit | 2,6 B | No disponible | Proposito general, base del ajuste | Gemma Terms | bnb-4bit |
| Alternativas de dominio sanitario | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- El modelo es una herramienta de apoyo operativo y triage informativo; no sustituye el criterio medico profesional ni las notificaciones legales oficiales ante autoridades sanitarias, tal como advierte el propio autor.
- Riesgo de alucinacion en campos como `recall_id`, `affected_lots` o `recalling_firm`: al ser un modelo de 2 B ajustado sobre 1.000 ejemplos, puede generar identificadores o lotes plausibles pero incorrectos; se recomienda validacion contra la fuente OpenFDA.
- El dataset de entrenamiento es reducido (1.000 pares SFT), lo que limita la cobertura de casos atipicos, categorias distintas de DRUG y DEVICE, y agencias reguladoras fuera de la FDA estadounidense.
- El entrenamiento se realizo sobre datos en ingles de la FDA; el rendimiento en espanol, aunque declarado en los metadatos, no esta validado en la informacion disponible.
- La longitud de contexto no esta documentada; no debe asumirse la ventana nativa de Gemma 2 sin verificacion.
- El uso de temperatura baja (0.1) es un requisito practico para obtener JSON estricto; a temperaturas mayores el formato de salida puede degradarse.
- La licencia Apache 2.0 del ajuste convive con los terminos del modelo base Gemma 2, que deben revisarse antes de un uso comercial.
- No se documentan evaluaciones independientes de sesgo, robustez ni calidad del JSON en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Denisijcu/vertex-medwatch-2b-gguf
- Modelo base: https://huggingface.co/unsloth/gemma-2-2b-it-bnb-4bit
- Gemma 2 2B Instruct original: https://huggingface.co/google/gemma-2-2b-it
- OpenFDA (portal de datos): https://open.fda.gov/
- Data.gov: https://data.gov/
- Vertex Coders LLC: https://vertexcoders.com
- Unsloth: https://github.com/unslothai/unsloth
- LM Studio: https://lmstudio.ai/
- Model Context Protocol: https://modelcontextprotocol.io/
- DuckDB: https://duckdb.org/
