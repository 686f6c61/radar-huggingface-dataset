# Denisijcu/vertex-govsec-2b-gguf

## Resumen

Vertex-GovSec-2B es un ajuste fino (fine-tuning) del modelo `google/gemma-2-2b-it` especializado en inteligencia de amenazas (CTI), triage de SOC y respuesta a incidentes sobre el catálogo CISA KEV (Known Exploited Vulnerabilities). Lo desarrolla Vertex Coders LLC (autor Denis Sánchez Leyva) y se distribuye en formato GGUF con cuantización Q4_K_M para ejecución local completamente offline. Su función concreta es transformar reportes crudos de vulnerabilidades explotadas activamente en un objeto JSON estricto con puntuación de riesgo, alerta de ransomware, vector de ataque probable y playbook de mitigación.

El modelo parte de la arquitectura transformer decoder-only de Gemma 2 (2.614 millones de parámetros) y se ha adaptado mediante QLoRA con Unsloth sobre 1.000 registros sanitizados del catálogo CISA KEV (versión 2026.11.27). El resultado es un modelo pequeño (2B) que cabe en 6 GB de VRAM o incluso en CPU, lo que permite desplegarlo en entornos air-gapped o en estaciones de trabajo de analistas sin depender de APIs externas.

Su relevancia actual radica en la combinación de tres factores: especialización vertical (dominio CISA KEV), salida estructurada validada con Pydantic y huella de hardware mínima. No compite en capacidades generales con modelos de mayor tamaño, sino que resuelve una tarea acotada de automatización defensiva con un coste de inferencia muy bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), ajustado con QLoRA |
| Parametros totales | 2.614.341.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Gemma 2; no confirmada en la model card) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el base admite otras cuantizaciones GGUF no publicadas en este repo |
| Idiomas soportados | es, en |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (repo de 1,7 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del `google/gemma-2-2b-it`, un transformer decoder-only con atención multi-cabeza estándar y las innovaciones propias de la familia Gemma 2 (atención alternada local/global y logit soft-capping, según la arquitectura del base). El ajuste se realizó con QLoRA sobre la versión `unsloth/gemma-2-2b-it-bnb-4bit`, con rango `r=16` y `lora_alpha=16`, usando la librería Unsloth para acelerar el entrenamiento.

El dataset de SFT consta de 1.000 registros sanitizados del catálogo CISA KEV en su versión 2026.11.27. El entrenamiento se ejecutó durante 2 épocas (250 pasos) en una GPU Kaggle T4, con una duración aproximada de 21 minutos. La pérdida pasó de 2,256 a 0,159, lo que indica un ajuste muy agresivo al formato de salida esperado. La salida se valida con Pydantic para garantizar un JSON estricto. No se documenta uso de RLHF ni DPO; el proceso es exclusivamente SFT supervisado.

## Capacidades

- Generación de JSON estructurado a partir de reportes CISA KEV: puntuación de riesgo, alerta de ransomware, vector de ataque, CWEs, fecha límite CISA, resumen táctico y protocolo de mitigación.
- Triage defensivo de vulnerabilidades explotadas activamente en entornos SOC.
- Clasificación de riesgo y priorización de parcheo según fechas límite de CISA.
- Detección de asociación con campañas de ransomware a partir del campo "Known".
- Generación de playbooks de mitigación inmediata en varios pasos.
- Soporte bilingüe español/inglés (según la model card).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Triage automatizado en SOC: el modelo recibe el volcado de un feed CISA KEV y devuelve un JSON con `risk_score`, `ransomware_campaign` y `mitigation_protocol`, que puede ingerirse directamente en un SOAR para crear tickets priorizados.
- Enriquecimiento de alertas en SIEM: integrado como paso de post-procesado, convierte la descripción cruda de un CVE en campos estructurados (vector de ataque, CWE, fecha límite) que alimentan reglas de correlación.
- Generación de playbooks de respuesta: a partir de la acción requerida del fabricante, el modelo produce pasos concretos de mitigación (parcheo, auditoría de activos expuestos, aislamiento, validación de backups).
- Priorización de parcheo en gestión de vulnerabilidades: el `risk_score` y la alerta de ransomware permiten ordenar el backlog de remediación sin intervención manual.
- Despliegue air-gapped en entornos regulados: al ejecutarse con llama.cpp/Ollama/LM Studio en 6 GB de VRAM o CPU, puede operar en redes aisladas donde no se permite el envío de datos a APIs externas.
- Formación y simulación de analistas: el modelo sirve como generador de ejemplos de triage correcto para entrenar a personal junior de SOC.
- Automatización de informes ejecutivos: el resumen táctico y la fecha límite CISA se pueden volcar a un dashboard de cumplimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de entrenamiento (loss inicial 2,256, loss final 0,159, 2 épocas, 250 pasos), que no constituyen una evaluación de calidad en tareas de razonamiento o seguridad.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6 GB en Q4_K_M (según la model card); en CPU es viable con llama.cpp.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070); también A100/H100 para despliegues con mayor concurrencia.
- Cabe en GPU consumer: sí, en modelos con 6 GB o más de VRAM.
- Opciones de despliegue: LM Studio, Ollama, llama.cpp; también es compatible con endpoints (tag `endpoints_compatible`).
- Latencia y throughput: no disponibles. El entrenamiento se realizó en una T4 en unos 21 minutos, pero no se documentan métricas de inferencia.
- Parámetros recomendados: temperatura 0,1, repeat penalty 1,15, max tokens 512, system prompt vacío (las instrucciones se inyectan en el mensaje de usuario).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| Vertex-GovSec-2B | 2,6B | no disponible | CISA KEV / SOC | Gemma | GGUF Q4_K_M |
| google/gemma-2-2b-it | 2,6B | 8K (según el base) | Generalista | Gemma | safetensors, GGUF |
| Llama 3.2 3B Instruct | 3,2B | 128K | Generalista | Llama 3.2 | safetensors, GGUF |
| Qwen2.5 3B Instruct | 3,1B | 32K | Generalista | Apache 2.0 | safetensors, GGUF |

La comparativa se limita a modelos de tamaño similar, ya que no se han identificado en la información disponible otros fine-tunes públicos especializados en CISA KEV con los que contrastar rendimiento. Los datos de contexto del base Gemma 2 no están confirmados en la model card de este fine-tune.

## Limitaciones y advertencias

- El ajuste se realizó sobre solo 1.000 registros y 250 pasos, con una caída de loss muy pronunciada (2,256 a 0,159); existe riesgo de sobreajuste al formato y de degradación de capacidades generales del base.
- Riesgo de alucinación en campos como `risk_score` o `attack_vector`: el modelo puede inventar valores plausibles si el reporte de entrada está incompleto o es ambiguo.
- La salida JSON está validada con Pydantic durante el entrenamiento, pero no se garantiza el cumplimiento estricto del esquema en producción sin un validador externo.
- El modelo no sustituye la validación de un equipo de respuesta a incidentes ni los boletines oficiales de cada fabricante (advertencia explícita del autor).
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribución; debe revisarse antes de un despliegue en producto.
- Idiomas limitados a español e inglés; no se documenta soporte de otros idiomas.
- No se documentan capacidades de tool calling, agentes multi-paso ni visión, lo que limita su integración en pipelines que requieran esas funciones.
- El contexto máximo no está confirmado en la model card; conviene verificar el límite real del base antes de enviar reportes largos.
- El modelo está entrenado sobre una versión concreta del catálogo CISA KEV (2026.11.27); vulnerabilidades posteriores pueden no estar cubiertas.

## Enlaces

- Hugging Face: https://huggingface.co/Denisijcu/vertex-govsec-2b-gguf
- Repositorio GitHub: https://github.com/Denisijcu/vertex-govsec
- Sitio del autor: https://vertexcoders.com
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Catálogo CISA KEV: https://www.cisa.gov/known-exploited-vulnerabilities-catalog
- Unsloth: https://github.com/unslothai/unsloth
