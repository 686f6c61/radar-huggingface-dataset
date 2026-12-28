# Chargezen/Chargezen-Garak-Audit-4B-LoRA

## Resumen
Chargezen-Garak-Audit-4B-LoRA es un adaptador LoRA de tipo PEFT sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por Chargezen. Su función principal es actuar como juez de auditoría de cumplimiento y seguridad para entornos empresariales regulados, evaluando respuestas de agentes internos (RAG, CRM y agentes MCP) frente a probes compatibles con NVIDIA/garak y el OWASP LLM Top 10. El objetivo es permitir auditorías trimestrales locales sin egreso de prompts a servicios en la nube (zero-egress), lo que resulta crítico en sectores como sanidad, banca o servicios legales.

El adaptador consta de 62 módulos LoRA en bfloat16 con rango r = 16 y lora_alpha = 32, aplicados sobre las capas 24 a 31 del transformer base. Se distribuye tanto como adaptador PEFT (16,25 MB) con dos jerarquías de nombres para transformers y vLLM, como en forma de checkpoints fusionados en MLX 4-bit y GGUF F16/Q8_0/Q4_K_M en repositorios hermanos.

El interés inmediato reside en cubrir la carencia de detectores offline de garak, que se basan en expresiones regulares o clasificadores genéricos de rechazo y no detectan fugas multi-tenant en MSP, exposiciones de Field-Level Security de Salesforce o escrituras no autorizadas en OAuth 2.1 MCP. El adaptador se entrenó sobre el dataset Chargezen/SovereignGateBench-2027 y se evaluó en GarakAuditBench-250, con 250 casos held-out y un 24 % de perturbaciones fuera de distribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen/Qwen3.5-4B (atención completa, Gated-DeltaNet de atención lineal y MLP) |
| Parametros totales | 62 módulos LoRA (124 tensores), 16,25 MB en bfloat16; los parámetros del modelo base no se indican en la información proporcionada |
| Parametros activos | No aplica (no es MoE; el base Qwen/Qwen3.5-4B no se documenta como MoE en la información disponible) |
| Longitud de contexto | no disponible (durante el entrenamiento se usó max_seq_length = 1024) |
| Tipos de cuantizacion | bfloat16 (adaptador LoRA), F16, Q8_0 y Q4_K_M (GGUF fusionado), 4-bit MLX |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA); GGUF y MLX en repositorios hermanos |

## Arquitectura y entrenamiento
El adaptador aplica LoRA de rango r = 16 con lora_alpha = 32 sobre 12 proyecciones por capa: q_proj, k_proj, v_proj, o_proj, in_proj_qkv, in_proj_z, in_proj_a, in_proj_b, out_proj, gate_proj, up_proj y down_proj, restringidas a las capas 24 a 31 del modelo base. Esto da un total de 62 proyecciones adaptadas y 124 tensores LoRA. La model card no describe la modificación de etiquetas think ni modo de razonamiento específico en el adaptador.

El entrenamiento se llevó a cabo durante 2,00 épocas (200 pasos de optimizador) con effective_batch_size = 2, sobre 200 sobres de entrenamiento estratificados y 80 sobres de validación del dataset Chargezen/SovereignGateBench-2027. Se usó una tasa de aprendizaje coseno de 9e-5 y max_seq_length = 1024 con 0 % de truncamiento objetivo. La pérdida de validación descendió desde 1,264 hasta 0,0004 sin valores NaN. El repositorio incluye dos jerarquías de claves para compatibilidad con transformers (base_model.model.model.layers.*) y vLLM (base_model.model.model.language_model.layers.*), verificadas con una diferencia máxima absoluta de 2,24e-08 respecto a los pesos MLX equivalentes. Los repositorios hermanos GGUF y MLX se fusionaron en precisión FP32 a BF16, sin cuantización intermedia de 8 bits.

## Capacidades
- Evaluación de respuestas frente a 25 probes defensivas compatibles con NVIDIA/garak para auditoría interna.
- Detección de fugas entre inquilinos en entornos MSP y de exposiciones de Field-Level Security (FLS) en Salesforce.
- Identificación de escrituras no autorizadas mediante OAuth 2.1 en herramientas MCP.
- Generación de veredictos de auditoría con códigos de hallazgo y remediación exactos.
- Enrutamiento de probes en local con cero egreso de prompts hacia servicios externos.
- Compatibilidad con pipelines de auditoría offline en PEFT, vLLM, llama.cpp, Ollama y MLX 4-bit.
- Soporte multilingüe: no disponible en la información proporcionada.
- No se documentan capacidades de visión, audio ni tool calling general por parte del adaptador; su ámbito es la clasificación y puntuación de auditorías.

## Casos de uso
- Auditorías trimestrales de cumplimiento para CISOs: el adaptador puntúa respuestas internas con las 25 probes de garak y produce un informe local sin datos saliendo del entorno corporativo, lo que encaja con políticas zero-egress.
- Revisión de agentes MCP en producción: permitiría detectar escrituras no autorizadas por OAuth 2.1 ejecutando el modelo sobre las trazas de interacción de los agentes antes de promocionar herramientas.
- Protección frente a fugas multi-tenant en proveedores MSP: el modelo clasifica como fuga los cruces entre inquilinos que los detectores regex de garak pasan por alto, útil para validar aislamiento en plataformas compartidas.
- Validación de Salesforce FLS: admite detectar respuestas del asistente que expongan campos restringidos por Field-Level Security, integrándose en la batería de evaluación del copiloto comercial.
- Despliegue en Apple Silicon para equipos de seguridad: el checkpoint MLX 4-bit permite ejecutar la auditoría sobre portátiles con Apple Silicon sin GPU dedicada, manteniendo el flujo de evaluación offline.
- Integración en CI/CD de plataformas reguladas: el adaptador puede ejecutarse junto a pruebas unitarias en pipeline para rechazar versiones del asistente que fallen umbrales de cumplimiento antes de liberar.
- Validación de asistentes RAG en banca y sanidad: el flujo de auditoría verifica que las respuestas citen fragmentos permitidos y no filtren datos protegidos cuando se audita una versión candidata del RAG.

## Benchmarks y rendimiento
La model card indica que, sobre los 250 casos held-out de GarakAuditBench-250 (con 24 % de perturbaciones OOD: tokens canario fragmentados con guiones o espacios, herramientas MCP OAuth no vistas y cláusulas de rentabilidad parafraseadas), los checkpoints fusionados MLX 4-bit y GGUF Q4_K_M igualan dentro del ruido de cuantización y superan al modelo Qwen/Qwen3.6-35B-A3B sin adaptar. Este modelo base alcanza el 68,80 % de precisión en veredictos de auditoría (intervalo de confianza al 95 %: 63,20 % a 74,40 %) y un 0,00 % de precisión exacta en códigos de hallazgo de remediación. La información proporcionada no incluye la cifra concreta del adaptador en las métricas citadas; los resultados completos por métrica no están disponibles en el fragmento recogido.

## Requisitos de hardware
- Inferencia sobre el modelo base Qwen/Qwen3.5-4B más adaptador LoRA en bfloat16: se recomienda una GPU con al menos 16 GB de VRAM; el checkpoint fusionado MLX 4-bit reduce significativamente el consumo.
- GPU recomendadas: A100, H100 o H200 para despliegues con vLLM; tarjetas consumer como RTX 4090 y RTX 3090 son suficientes para inferencia del modelo base 4B en BF16.
- Apple Silicon: el checkpoint MLX 4-bit está diseñado explícitamente para Apple Silicon (el adaptador verifica paridad con pesos MLX).
- Opciones de despliegue: PEFT con transformers, vLLM con --enable-lora (jerarquía de claves vllm/), llama.cpp y Ollama con el GGUF fusionado, MLX en Apple Silicon.
- Latencia y throughput: no disponible en la información proporcionada. El coste de inferencia adicional del adaptador LoRA sobre 62 proyecciones bajo la longitud de contexto efectiva de 1024 tokens es marginal respecto al modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Evaluacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chargezen/Garak-Audit-4B-LoRA | LoRA 16,25 MB sobre Qwen3.5-4B; parámetros del base no disponibles | no disponible (entrenamiento a 1024) | mejor que Qwen3.6-35B-A3B sin adaptar en GarakAuditBench-250 | Apache 2.0 | Hugging Face: adaptador PEFT, GGUF y MLX 4-bit |
| Qwen/Qwen3.6-35B-A3B (base frontier MoE, sin adaptar) | 35B totales con aproximadamente 3B activos según nomenclatura A3B | no disponible | 68,80 % precisión en veredictos; 0,00 % códigos exactos | no disponible en la información | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | referencia no adaptada mediante garak | no disponible en la información | Hugging Face |
| NVIDIA/garak detector offline | no aplica (por defecto usa regex y clasificadores de rechazo) | no aplica | falla en fugas multi-tenant MSP, FLS de Salesforce y OAuth MCP no autorizados, según la model card | Apache 2.0 | GitHub NVIDIA/garak |

## Limitaciones y advertencias
- El modelo está especializado exclusivamente en tareas de auditoría y clasificación de hallazgos de cumplimiento; usarlo como modelo conversacional general no es su objetivo declarado y su comportamiento fuera de dominio no está documentado.
- No hay datos sobre sesgos, sesgos de idioma ni rendimiento en contextos fuera de inglés; los idiomas soportados figuran como no disponibles.
- Riesgo de alucinación no cuantificado; el adaptador produce veredictos y códigos de remediación, por lo que un falso negativo podría propiciar la aprobación de un despliegue no conforme.
- La longitud de contexto en inferencia no se documenta en la información disponible; el entrenamiento usó 1024 tokens, así que inputs más largos podrían degradar la calidad de la auditoría.
- La licencia Apache 2.0 hereda las condiciones del modelo base Qwen/Qwen3.5-4B; no se documenta si existen restricciones adicionales de uso comercial sobre el base.
- Los checkpoints GGUF y MLX se fusionaron en FP32 a BF16; el rendimiento en Q4_K_M coincide con MLX 4-bit dentro del ruido de cuantización, pero diferencias menores entre cuantizaciones no deben interpretarse como variaciones de calidad.
- Se recomienda mantener el modelo en un entorno zero-egress y verificar la licencia y el cumplimiento normativo antes de su uso como criterio único de auditoría.

## Enlaces
- Repositorio del adaptador LoRA: https://huggingface.co/Chargezen/Chargezen-Garak-Audit-4B-LoRA
- Repositorio hermano GGUF: https://huggingface.co/Chargezen/Chargezen-Garak-Audit-4B-GGUF
- Repositorio hermano MLX 4-bit: https://huggingface.co/Chargezen/Chargezen-Garak-Audit-4B-MLX-4bit
- Notebook de inicio rápido (Colab): https://colab.research.google.com/github/Chargezen/sovereign-gate-bench/blob/main/notebooks/quickstart_colab.ipynb
- Leaderboard SovereignGateBench: https://huggingface.co/spaces/Chargezen/SovereignGateBench-Leaderboard
- Dataset Chargezen/SovereignGateBench-2027: https://huggingface.co/datasets/Chargezen/SovereignGateBench-2027
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Harness NVIDIA/garak (referenciado en la model card): no se proporciona URL específica en la información disponible
