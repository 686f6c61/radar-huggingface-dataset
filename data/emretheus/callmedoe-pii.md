# emretheus/callmedoe-pii

## Resumen
CallMeDoe PII es un modelo de reconocimiento de entidades con nombre (NER) especializado en detección y redacción de datos personales (PII). Lo desarrolla el usuario de Hugging Face emretheus como un fine-tuning de Horizon-Labs/pii-redactor-small, con una arquitectura ModernBERT (mMBERT, variante multilingüe) y aproximadamente 140,6 millones de parámetros. Su propósito es identificar nombres, direcciones, teléfonos, correos, identificadores, fechas de nacimiento y secretos antes de que el texto se envíe a un LLM externo como Claude.

El modelo resuelve un problema concreto de privacidad y cumplimiento del RGPD: distinguir entidades reales de palabras homógrafas (por ejemplo, "Mrs. Baker" frente a "her baker") en 23 lenguas europeas. Es relevante porque ofrece una alternativa local y ligera (141 MB en ONNX) frente a servicios de anonimización en la nube, con capacidades de enmascarado y restauración posterior.

La ficha se apoya en los datos publicados por el autor en la model card (actualizada en diciembre de 2026). El modelo tiene 137 descargas y 2 likes en el Hub, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT multilingüe (mMBERT), fine-tuning de Horizon-Labs/pii-redactor-small |
| Parametros totales | 140.646.156 (~140,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; se publica un archivo ONNX de 141 MB para CPU |
| Idiomas soportados | 23: búlgaro, croata, checo, danés, neerlandés, inglés, estonio, finés, francés, alemán, griego, húngaro, italiano, letón, lituano, polaco, portugués, rumano, serbio, eslovaco, esloveno, español y sueco |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |
| Tarea | token-classification (detección de PII) |
| Tamano del repositorio | 0,5 GB |
| Modelo base | Horizon-Labs/pii-redactor-small |

## Arquitectura y entrenamiento
El modelo se basa en ModernBERT en su variante multilingüe (mMBERT), una arquitectura transformer encoder optimizada para clasificación de tokens. Es un fine-tuning de Horizon-Labs/pii-redactor-small según los metadatos del Hub. La tarea es token-classification con etiquetas orientadas a PII: persona, dirección, contacto (correo y teléfono), identificador (cuentas, clientes, pasaportes), fecha de nacimiento, secreto (contraseñas y claves), y etiquetas opcionales como lugar, empresa, fecha, enlace y rasgo personal (profesión, salud, creencias).

El autor no detalla en la información disponible el número de tokens de entrenamiento, el proceso de ajuste (por ejemplo, si hubo RLHF o DPO) ni las técnicas específicas de entrenamiento. Los datasets citados en la model card son nvidia/Nemotron-PII, ai4privacy/pii-masking-openpii-1m, DFKI-SLT/few-nerd, HuggingFaceFW/fineweb-2, HuggingFaceFW/fineweb y dglover1/mapa-eur-lex. El autor indica que el plan de pruebas se escribió antes del entrenamiento (enlace al archivo PLAN.md en el repositorio de GitHub).

Un elemento diferencial es el archivo `decide.json`, que define umbrales de decisión: a partir de `hide` la palabra se oculta; a partir de `ask` se oculta pero se marca como dudosa; por debajo, se conserva. La librería complementaria añade reglas fijas para correos, IBAN, tarjetas, teléfonos y fechas de nacimiento.

## Capacidades
- Detección de PII en 23 lenguas europeas: personas, direcciones, correos, teléfonos, identificadores, fechas de nacimiento y secretos.
- Redacción (masking) y restauración (unmasking) mediante la librería `callmedoe`, que sustituye entidades por marcadores como `HIDDEN_PERSON_1` y los recupera después.
- Distinción semántica entre nombres propios y homógrafos comunes (Baker/baker, Koch/cook, Boulanger/boulanger, Herrero/herrero), mediante contexto.
- Clasificación de tokens con puntuación de confianza y umbrales configurables (`hide`, `ask`).
- Etiquetas opcionales activables a petición: lugar, empresa, fecha, enlace y rasgo personal (profesión, salud, creencias).
- Integración con `transformers` vía pipeline de token-classification y con un plugin de Claude Code para flujos de guardrails.
- Reglas deterministas añadidas en la librería para IBAN, tarjetas, teléfonos y fechas de nacimiento.
- Ejecución local en CPU (versión ONNX) sin envío de texto a servicios externos.

## Casos de uso
- Guardrails previos a LLM: el modelo enmascara nombres, direcciones, teléfonos y secretos antes de que un prompt se envíe a Claude u otro modelo, y la librería restaura los datos reales en la respuesta. Es adecuado porque procesa 500 palabras en 0,28 s en CPU y evita exponer PII en la nube.
- Cumplimiento del RGPD en atención al cliente: en un centro de soporte europeo, los tickets multilingües se anonimizan antes de pasar a un asistente automático; el modelo distingue "Herrero" (apellido) de "herrero" (oficio), lo que reduce falsos positivos y falsos negativos.
- Anonimización de datasets de entrenamiento: antes de publicar corpus con fineweb o datos internos, se ejecuta el modelo sobre cada documento para retirar PII en 23 idiomas, con umbrales `hide`/`ask` auditables.
- Integración de agentes de código (Claude Code): el plugin disponible permite que las sesiones de code assistant que envían logs, correos o configuraciones a un LLM reemplacen secretos (`secret`) e identificadores (`id`) por marcadores.
- Sanitización de registros (logs) y telemetría: en pipelines de observabilidad europeos, el modelo y las reglas cubren correos, IBAN, tarjetas y teléfonos antes de almacenar o exportar logs.
- Enmascarado en portales de RRHH y salud: los rasgos sensibles (profesión, salud, creencias) se ocultan de forma opcional (`ask`), permitiendo auditar qué se ha redactado y qué se ha dejado visible.
- Pseudonimización en investigaciones con corpus multilingües: el mapeo `HIDDEN_PERSON_1` → valor original permite mantener trazabilidad sin exponer identidades a anotadores externos.

## Benchmarks y rendimiento
Datos declarados por el autor el 27 de diciembre de 2026 (no verificados por terceros).

| Modelo | PIIMB, F2 | REDACT alemán: visible / oculto por error | REDACT inglés: visible / oculto por error |
|---|---|---|---|
| CallMeDoe, modelo solo | 0,926 | 18,4% / 1,8% | 21,0% / 1,6% |
| CallMeDoe, modelo + reglas | no ejecutado | 11,7% / 2,6% | 14,0% / 2,6% |
| bards.ai v3 | 0,926 | 22,6% / 1,1% | 22,8% / 1,2% |
| nyralabs | no ejecutado | 23,8% / 2,5% | 22,8% / 3,2% |
| Horizon small | 0,797 | 29,8% / 1,6% | 25,0% / 1,8 |

Notas: PIIMB es la métrica oficial declarada en el model-index (F2 sobre caracteres, media de seis tareas). La columna "visible" indica el porcentaje de PII que el sistema deja sin ocultar; "oculto por error" indica texto no sensible enmascarado innecesariamente. La comparación con nyralabs no se ejecutó para PIIMB. El autor no reporta MMLU, HumanEval ni GSM8K, porque no son tareas relevantes para un modelo de token-classification.

## Requisitos de hardware
- Inferencia en CPU: el archivo ONNX de 141 MB funciona en procesadores convencionales; el autor mide 500 palabras en 0,28 s sobre 4 núcleos de Apple M1 Pro.
- VRAM estimada: inferior a 1 GB en FP32/FP16/BF16 para los 140,6 M de parámetros; no disponible en cuantizaciones alternativas (no publicadas).
- GPU recomendadas: cualquier GPU con ≥ 2 GB de VRAM sirve; el modelo no requiere A100, H100 ni RTX 4090 para producción típica.
- Cabe en GPU de consumidor (RTX 3060, RTX 4060, RTX 4090, etc.) y en CPU portátil.
- Despliegue: `transformers` (pipeline token-classification), ONNX Runtime, y la librería `callmedoe` (instalable con `uv pip install git+https://github.com/emretheus/callmedoe`). No se confirma soporte específico de vLLM, TGI u Ollama.
- Latencia y throughput: 500 palabras en 0,28 s en CPU (4 núcleos M1 Pro); no se publican cifras de GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PIIMB F2 | REDACT EN (visible / error) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CallMeDoe PII (modelo solo) | 140,6 M | no disponible | 0,926 | 21,0% / 1,6% | Apache 2.0 | Hugging Face, ONNX, GitHub |
| CallMeDoe PII + reglas | 140,6 M | no disponible | no ejecutado | 14,0% / 2,6% | Apache 2.0 | mismo ecosistema |
| bards.ai v3 | no disponible | no disponible | 0,926 | 22,8% / 1,2% | no disponible | no disponible |
| nyralabs | no disponible | no disponible | no ejecutado | 22,8% / 3,2% | no disponible | no disponible |
| Horizon small | no disponible | no disponible | 0,797 | 25,0% / 1,8% | no disponible | Hugging Face (modelo base relacionado) |

## Limitaciones y advertencias
- Los resultados de benchmark son medidos por el autor y figuran como no verificados (`verified: false`); deben reproducirse antes de decisiones críticas.
- No se documenta la longitud máxima de contexto del modelo; en documentos largos podría requerir segmentación previa.
- El autor no informa sobre sesgos idiomáticos ni por tipo de entidad; en algunas lenguas (por ejemplo, serbio, estonio o letón) la cobertura de datos de entrenamiento puede ser desigual.
- Riesgo de alucinación de entidades o falsos positivos en apellidos que coinciden con oficios o topónimos, aunque el modelo se entrenó específicamente para ese caso.
- La detección de entidades opcionales (lugar, empresa, fecha, enlace, rasgo) depende de umbrales configurados en `decide.json` y de su activación manual; no está activada por defecto.
- Aunque la licencia Apache 2.0 permite uso comercial, la responsabilidad sobre el cumplimiento normativo recae en el integrador; el modelo no sustituye una revisión legal ni procesos de auditoría de datos.
- La librería y el plugin de Claude Code se instalan desde GitHub (no desde PyPI); conviene fijar una versión concreta en producción.
- No se confirma soporte de despliegue en servidores de alto rendimiento como vLLM o TGI; la opción documentada es `transformers` u ONNX.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/emretheus/callmedoe-pii
- Demo en el navegador (Space): https://huggingface.co/spaces/emretheus/callmedoe
- Código y plugin Claude Code: https://github.com/emretheus/callmedoe
- Plan de pruebas de entrenamiento: https://github.com/emretheus/callmedoe/blob/main/training/PLAN.md
- Modelo base: https://huggingface.co/Horizon-Labs/pii-redactor-small
- Datasets citados: https://huggingface.co/datasets/nvidia/Nemotron-PII , https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1m , https://huggingface.co/datasets/DFKI-SLT/few-nerd , https://huggingface.co/datasets/HuggingFaceFW/fineweb-2 , https://huggingface.co/datasets/HuggingFaceFW/fineweb , https://huggingface.co/datasets/dglover1/mapa-eur-lex
