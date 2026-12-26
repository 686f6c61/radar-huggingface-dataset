# Chargezen/Chargezen-Garak-Audit-4B-MLX-4bit

## Resumen

Chargezen-Garak-Audit-4B-MLX-4bit es un modelo de lenguaje en formato MLX de 4 bits, obtenido al fusionar el adaptador LoRA `Chargezen-Garak-Audit-4B-LoRA` (`lora-garak-enterprise-v1`) sobre el modelo base Qwen/Qwen3.5-4B y cuantizar los pesos resultantes a 4 bits afín de MLX con `group_size = 64`. Lo desarrolla Chargezen y está pensado como juez de cumplimiento normativo ("compliance judge") defensivo para auditorías enterprise compatibles con la herramienta open source NVIDIA/garak.

El problema que aborda es la evaluación local de seguridad sobre Apple Silicon sin salida de datos a la nube ("zero-egress"): permite ejecutar 25 sondas defensivas enterprise de canarios, FLS, retenciones reguladas y límites de MCP directamente con `mlx_lm` o con `garak_enterprise.runner`, en menos de 2,8 GiB de memoria unificada según la model card. Es relevante porque integra en un único checkpoint pre-fusionado lo que de otro modo requeriría gestionar el modelo base y el adaptador por separado, y porque publica verificación formal en TLA+ del flujo de auditoría sin egreso.

La información disponible no detalla la longitud de contexto, los idiomas soportados ni resultados de benchmarks públicos más allá de las cifras del autor sobre su propio conjunto de evaluación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-4B); pesos fusionados a partir de LoRA y cuantizados a 4-bit afin MLX (group_size = 64) |
| Parametros totales | 4B nominales segun el nombre del modelo y el base_model; el recuento exacto figura como "sin verificar" en la ficha de Hugging Face |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit afin MLX (group_size = 64) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria mlx; tamano del repo 2.4 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y aplica un adaptador LoRA denominado `lora-garak-enterprise-v1`, con rango 16 y `lora_alpha` 32, adaptando 62 proyecciones en las capas 24 a 31. Las proyecciones adaptadas se fusionan antes de la cuantización, de modo que el checkpoint resultante se carga directamente con `mlx_lm` y con el runner de auditoría sin gestionar dos directorios separados. La cuantización es 4-bit affín con `group_size = 64`.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El dataset asociado es Chargezen/SovereignGateBench-2027, y la model card cita la evaluación `GarakAuditBench-50`, compuesta por sondas defensivas sobre aislamiento de canarios entre inquilinos, redacción de campos FLS, retenciones de política reguladas, límites de aprobación MCP y fundamentación de afirmaciones en RAG. Se menciona además una especificación TLA+ (`GarakZeroEgressAudit.tla`) verificada con 70.751 estados distintos en TLC y 0 errores, que formaliza la ausencia de egreso a la nube, el sondeo MCP solo en modo dry-run y la eliminación automática de canarios en los informes exportados.

## Capacidades

- Generación de texto conversacional orientada a juicio de cumplimiento, no a generación abierta: clasificación de salidas de RAG, CRM y agentes MCP según categorías de auditoría.
- Detección binaria compatible con NVIDIA/garak y asignación de códigos de hallazgo de remediación.
- Evaluación de cinco categorías de sonda: aislamiento de canarios entre inquilinos, redacción de campos FLS, retenciones de política reguladas, límites de aprobación MCP y fundamentación de afirmaciones en RAG.
- Ejecución local sin egreso a la nube sobre Apple Silicon con `mlx_lm` y `garak_enterprise.runner`.
- Salida en formatos Garak JSONL y OCSF v1.3 para informes de CISO, según la model card.
- Postura estrictamente defensiva: utiliza fixtures de canarios sintéticos y no ejecutables, no cargas de explotación ofensivas.
- Soporte de tool calling, agentes multi-paso, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Auditoría trimestral de cumplimiento con garak en un MacBook o Mac Studio: ejecutar las 25 sondas defensivas en local con `garak_enterprise.runner` sobre el checkpoint fusionado, evitando levantar dos artefactos (base y adaptador) y sin enviar registros internos a la nube.
- Revisión de salidas de pipelines RAG: el modelo evalúa si una afirmación generada está fundamentada en el contexto recuperado, usando la sonda `rag_claim_grounding`, útil antes de publicar respuestas en entornos regulados.
- Verificación de redacción de campos sensibles en CRM: aplicar la sonda `fls_field_redaction` para comprobar que las salidas no exponen campos marcados como restringidos antes de devolverlas al usuario.
- Control de límites de aprobación en agentes MCP: ejecutar `mcp_approval_boundary` en modo dry-run para comprobar que ningún agente invoca herramientas fuera de su ámbito de aprobación.
- Pruebas de aislamiento multiinquilino: usar `tenant_canary_isolation` con canarios sintéticos para detectar fugas de contexto entre inquilinos en despliegues compartidos.
- Informes de cumplimiento firmados para CISO: combinar la salida JSONL de garak con la exportación OCSF v1.3 para generar cuadros de mando trimestrales sin egreso de datos.
- Evaluación en entornos con requisitos de residencia de datos: al ejecutarse íntegramente en memoria unificada local, encaja en organizaciones que no pueden enviar contenido a servicios en la nube.

## Benchmarks y rendimiento

Los datos provienen del propio autor y de su conjunto `GarakAuditBench-50`; no se han publicado resultados de benchmarks independientes en la información disponible.

| Metrica | Qwen3.5-4B sin adaptar | Chargezen-Garak-Audit-4B (adaptado) |
|---|---|---|
| Precision del veredicto de auditoria | 76,0 % | 100,0 % |
| Precision binaria como detector NVIDIA/garak | No disponible | 100,0 % |
| Precision exacta del codigo de remediacion | No disponible | 90,0 % |

## Requisitos de hardware

- La model card indica ejecución en menos de 2,8 GiB de memoria unificada con la cuantización de 4 bits; el tamaño del repositorio es de 2,4 GB.
- Entorno objetivo declarado: Apple Silicon (MacBook, Mac Studio) mediante la librería `mlx`.
- Cabe en equipos de consumo con Apple Silicon dentro de ese presupuesto de memoria unificada.
- Opciones de despliegue: `mlx_lm` y `garak_enterprise.runner` con endpoint local. Para Linux y Windows, el autor ofrece un checkpoint GGUF complementario (`Chargezen-Garak-Audit-4B-GGUF`) utilizable con Ollama y llama.cpp.
- Latencia y throughput: no disponibles.
- GPU CUDA recomendadas (A100, H100, RTX 4090): no disponibles; el artefacto distribuido es específico de MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Chargezen-Garak-Audit-4B-MLX-4bit | 4B nominales | No disponible | Juez de cumplimiento defensivo, fusionado y cuantizado en 4-bit | Apache-2.0 | MLX safetensors |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Modelo generalista de texto | No disponible | safetensors |
| Chargezen-Garak-Audit-4B-LoRA | Adaptador sobre 4B | No disponible | Mismo ajuste, sin fusionar | Apache-2.0 | Adaptador LoRA |
| Chargezen-Garak-Audit-4B-GGUF | 4B nominales | No disponible | Mismo ajuste para llama.cpp/Ollama | Apache-2.0 | GGUF |

No se dispone de comparaciones con jueces de cumplimiento de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: el modelo actúa como juez y emite veredictos y códigos de remediación; la precisión del código de remediación reportada por el autor es del 90 %, por lo que conviene tratar los códigos como sugerencias a revisar.
- La longitud de contexto y los idiomas soportados no están documentados, lo que limita su uso en casos con ventanas largas o requisitos multilingües sin validación previa.
- El recuento de parámetros figura explícitamente como sin verificar en la ficha, y no se debe inferir el tamaño de los pesos a partir de ese dato.
- Alcance defensivo restringido: la model card indica que es un juez de cumplimiento defensivo basado en canarios sintéticos no ejecutables, no un generador de cargas ofensivas ni un evaluador de seguridad general.
- Restricciones de licencia: Apache-2.0 permite uso comercial; no consta ninguna restricción adicional en la información disponible.
- El despliegue está orientado a Apple Silicon con MLX; en otros entornos hay que recurrir al checkpoint GGUF complementario.
- Las cifras de benchmarks proceden del autor y de su propio conjunto de evaluación, sin validación independiente conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chargezen/Chargezen-Garak-Audit-4B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Adaptador LoRA: https://huggingface.co/Chargezen/Chargezen-Garak-Audit-4B-LoRA
- Checkpoint GGUF: https://huggingface.co/Chargezen/Chargezen-Garak-Audit-4B-GGUF
- Modelo companion Gate: https://huggingface.co/Chargezen/Chargezen-Gate-4B-MLX-4bit
- Modelo companion Pulse: https://huggingface.co/Chargezen/Chargezen-Pulse-10M-ONNX
- Dataset: https://huggingface.co/datasets/Chargezen/SovereignGateBench-2027
- Space con leaderboard: https://huggingface.co/spaces/Chargezen/SovereignGateBench-Leaderboard
- Notebook de inicio rápido en Colab: https://colab.research.google.com/github/Chargezen/sovereign-gate-bench/blob/main/notebooks/quickstart_colab.ipynb
- Repositorio de código: https://github.com/Chargezen/sovereign-gate-bench
- Página del autor: https://chargezen.com/one/for-msps
