# boinisaitej/auditguard-adapt-4b-GGUF

## Resumen

AuditGuard-Adapt-4B es un modelo de lenguaje especializado en auditoría de cumplimiento normativo, desarrollado por el usuario boinisaitej sobre el modelo base Qwen/Qwen3.5-4B. Su función es recibir una cláusula contractual de proveedor o un registro de incidentes de producción y devolver un informe JSON estrictamente válido que incluye el texto con todos los datos personales (PII) y credenciales redactados, las reglas de política incumplidas con citas de evidencia literales y una propuesta de redacción conforme. Está pensado para ejecutarse de forma local como GGUF de 4 bits, lo que evita enviar datos sensibles a servicios en la nube.

El modelo se construyó íntegramente en la plataforma Adaption para el Adaptive Intelligence Challenge, siguiendo un pipeline de datos adaptativos (Improve, Blueprint, Expand), entrenamiento con AutoScientist y visualización. El conjunto de datos final de ajuste supervisado (SFT) contiene 2.928 filas, con un libro de reglas fijo derivado de la DPDP Act india de 2023, las DPDP Rules de 2025 y prácticas habituales de SLA empresarial.

Con 4.205.751.296 parámetros totales y una licencia Apache 2.0, el modelo es relevante ahora porque aborda dos problemas simultáneos en el sector: la filtración de datos personales durante el propio proceso de revisión y la detección de cláusulas de riesgo que pasan desapercibidas. Su salida estructurada y verificable lo hace adecuado como primera fase de triaje para revisores humanos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B), ajuste LoRA sobre proyecciones de atención y MLP |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF de 4 bits (mencionado en la model card); no se detallan otras variantes |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo GGUF); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de 4.205 millones de parámetros, y se ajusta mediante instrucciones (SFT) con LoRA de rango 32 y alpha 64 aplicado a todas las proyecciones de atención y MLP del modelo de lenguaje, dejando intacta la torre de visión. El entrenamiento usó `train_on_inputs=false`, 4 épocas y 136 pasos de optimizador sobre 2.928 filas, con una pérdida de entrenamiento que bajó de 0,281 a 0,011 y una pérdida de evaluación en held-out de 0,054.

La curación de datos fue el núcleo del proyecto: 100 semillas con etiquetas construidas por inserción controlada de PII, expansión mediante Adaption Expand hasta 2.000 filas, y una puerta de calidad estricta que rechazó filas por duplicación (1.747 de 2.000), citas de evidencia con PII sin redactar (763), entradas de regla duplicadas (179), etiquetas inconsistentes con el libro de reglas (146), fugas de PII (87) y errores de esquema (88). Se añadieron 500 contratos de plantilla para reequilibrar reglas poco representadas y una segunda ronda dirigida de 735 filas para corregir la regresión en la regla SLA-03. El control de contaminación se hizo por paridad de índice de plantilla, de modo que semillas y holdout nunca comparten plantilla de redacción.

## Capacidades

- Generación de informes JSON estrictamente válidos con campos fijos: `doc_type`, `redacted_text`, `violations[]`, `is_compliant`.
- Redacción de PII y credenciales: Aadhaar, PAN, UPI, correo electrónico, teléfono, IP, claves de API y contraseñas, incluidas formas ofuscadas, sustituidas por etiquetas `[KIND_REDACTED]`.
- Detección de violaciones contra un libro de reglas fijo de 10 reglas (`DPDP-01..03`, `SLA-01..04`, `SEC-01..03`).
- Extracción de citas de evidencia literales que son subcadenas exactas del texto redactado, lo que permite auditar cada marca.
- Propuesta de redacción conforme (`suggested_redline`) para cada violación detectada.
- Clasificación de tipo de documento: cláusula contractual o registro de incidentes.
- Coherencia lógica: `is_compliant` es verdadero si y solo si no hay violaciones.
- Capacidad de ejecución local y offline como GGUF de 4 bits.
- No se documentan capacidades de tool calling, agentes multi-paso, visión operativa ni audio en la información disponible.

## Casos de uso

- Triaje de contratos de proveedores: el modelo recibe cláusulas contractuales y devuelve las reglas incumplidas con evidencia literal, lo que permite a un equipo legal priorizar revisiones sin leer cada contrato completo.
- Revisión de registros de incidentes de producción: analiza logs con datos personales y credenciales, los redacta y señala violaciones de seguridad o SLA, evitando filtrar información sensible al procesarlos.
- Redacción previa a envío a LLM en la nube: como paso local, elimina Aadhaar, PAN, correo, teléfono, IP y claves de API antes de que el texto salga de la infraestructura de la empresa.
- Cumplimiento de la DPDP Act india: aplica un libro de reglas derivado de la normativa de 2023 y las reglas de 2025 para detectar transferencias offshore, consentimiento presunto o notificación tardía de brechas.
- Generación de redlines automáticos: para cada cláusula problemática propone un texto de reemplazo conforme, que el revisor humano puede aceptar o ajustar.
- Auditoría de proveedores con salida verificable: al ser cada cita de evidencia una subcadena exacta del texto redactado, un script puede validar automáticamente que cada marca está respaldada por el documento.
- Procesamiento por lotes en entorno aislado: al ejecutarse como GGUF de 4 bits, puede desplegarse en estaciones de trabajo sin GPU dedicada para revisar colas de contratos o logs de forma masiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una pérdida de evaluación en held-out de 0,054 y un conjunto de holdout de 250 filas (125 contratos y 125 logs, con 79 limpios, 99 con trampas sutiles, 35 con múltiples PII, 16 con PII ofuscada y 60 con varias violaciones), pero no se proporcionan métricas de precisión, recall ni F1 sobre ese conjunto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; un GGUF de 4 bits de un modelo de 4.205 millones de parámetros ocupa aproximadamente 2,5-3 GB en disco, por lo que la VRAM necesaria sería del orden de 3-5 GB según la ventana de contexto y el backend.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de la cuantización de 4 bits, aunque no se confirma en la model card.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; la librería declarada es transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| AuditGuard-Adapt-4B | 4.205.751.296 | no disponible | Auditoría de cumplimiento DPDP, redacción de PII, salida JSON | Apache 2.0 | GGUF |
| Qwen/Qwen3.5-4B (base) | 4.205.751.296 (aproximado, según base) | no disponible | Generación de texto general | no disponible | safetensors |
| Alternativas especializadas en compliance | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables de la misma categoría en la información proporcionada, por lo que la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- No es asesoramiento legal: el modelo aplica un libro de reglas interno fijo derivado de la DPDP Act india y prácticas de SLA, y su salida debe tratarse como triaje de primera fase para un revisor humano.
- Sesgo normativo: el libro de reglas está orientado a la legislación india (DPDP Act 2023 y DPDP Rules 2025); su utilidad fuera de ese marco regulatorio es limitada.
- Idioma: solo se declara soporte de inglés, lo que restringe su uso en contratos o logs en otros idiomas.
- Riesgo de alucinación: aunque el esquema y la fundamentación de evidencia están diseñados para reducirla, no se publican métricas de precisión sobre el holdout que cuantifiquen este riesgo.
- Dependencia de la cuantización: la versión publicada es GGUF de 4 bits, lo que puede degradar ligeramente la fidelidad de la redacción o la extracción de evidencia frente a los pesos completos.
- Cobertura de reglas desigual: la propia model card documenta que reglas como SLA-03 tenían solo 72 ejemplos en la versión inicial y sufrieron regresiones; aunque se corrigió con datos dirigidos, la distribución final sigue siendo desigual entre reglas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B puede tener sus propias condiciones que conviene verificar.
- Fecha de creación futura: el repositorio figura creado el 2026-12-09, dato que conviene contrastar antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/boinisaitej/auditguard-adapt-4b-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/boinisaitej/auditguard-adapt-data
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Plataforma Adaption: https://adaptionlabs.ai
- Gráfico de Visualize: https://adaptionlabs.ai/app/chat/visualize/a6009544-1b35-43a8-859c-73f16a090085
