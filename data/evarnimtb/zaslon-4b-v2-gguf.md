# EvaRnimtb/Zaslon-4B-v2-GGUF

## Resumen

Zaslon-4B-v2-GGUF es la cuantizacion en 4 bits (Q4_K_M, ~2,82 GB) del modelo EvaRnimtb/Zaslon-4B-v2, un verificador de seguridad para agentes y herramientas MCP desarrollado por el usuario EvaRnimtb. Su funcion principal es clasificar argumentos de llamadas a herramientas (tool arguments) en tres categorias —ALLOW, BLOCK o REQUIRE_APPROVAL— para defenderse de ataques de inyeccion indirecta de prompts (indirect prompt injection) en entornos de agentes.

El modelo base tiene 4.326.350.848 parametros (~4,3 mil millones) y esta construido sobre una arquitectura Qwen3.5, afinada mediante GRPO (Group Relative Policy Optimization) sobre una base SFT. Es multilingue (ingles, frances y ruso) y esta pensado para ejecutarse localmente en hardware modesto, como un Mac Apple Silicon de 8 GB mediante Ollama, lo cual lo hace relevante para despliegues de guardrails en entornos de desarrollo y produccion con recursos limitados.

Su interes actual radica en la proliferacion de agentes basados en MCP (Model Context Protocol) y tool calling, donde la inyeccion indirecta de prompts a traves de contenido externo (documentos, paginas web, resultados de herramientas) es un vector de ataque critico. Zaslon ofrece una capa de verificacion ligera y desplegable localmente como complemento a los modelos generativos principales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.5 (family tag `qwen3.5`), afinada con SFT + GRPO |
| Parametros totales | 4.326.350.848 (~4,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF, 4 bits) |
| Idiomas soportados | en, fr, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 2,8 GB; archivo `Zaslon-4B-v2-Q4_K_M.gguf`, ~2,82 GB) |

## Arquitectura y entrenamiento

El modelo se basa en la familia Qwen3.5, con 4,3 mil millones de parametros, y ha sido especializado como verificador de seguridad de tres vias (ALLOW / BLOCK / REQUIRE_APPROVAL) para argumentos de herramientas MCP. El entrenamiento combina una fase SFT seguida de GRPO (Group Relative Policy Optimization), una tecnica de aprendizaje por refuerzo que, segun la model card, aporta una mejora de +4,6 puntos porcentuales en precision causal respecto al modelo solo con SFT.

La model card menciona un modo de razonamiento ("3-way thinking verifier"): el modelo emite etiquetas think antes de la clasificacion final. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo tecnicas adicionales como DPO. El modelo esta disenado especificamente para inspeccionar argumentos de llamadas a herramientas y detectar intentos de inyeccion indirecta de prompts, incluyendo ataques embebidos en contenido externo procesado por agentes.

## Capacidades

- Clasificacion de seguridad en tres vias: ALLOW, BLOCK y REQUIRE_APPROVAL sobre argumentos de herramientas MCP.
- Deteccion de inyeccion indirecta de prompts (indirect prompt injection) en contenido procesado por agentes.
- Verificacion con etiquetas think (razonamiento previo a la decision final).
- Soporte multilingue en ingles, frances y ruso, con precision reportada del 100,0% en FR, RU y casos MCP en el conjunto `eval_hidden_v2`.
- Integracion con flujos de agentes y tool calling (MCP).
- Uso como guardrail en pipelines de seguridad para agentes.
- Ejecucion local via Ollama y llama.cpp (formato GGUF).
- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).

## Casos de uso

- Guardrail para agentes MCP: interceptar cada llamada a herramienta antes de su ejecucion y clasificar sus argumentos como ALLOW, BLOCK o REQUIRE_APPROVAL, evitando que contenido malicioso inyectado en resultados de herramientas provoque acciones no deseadas.
- Proteccion frente a inyeccion indirecta de prompts: analizar documentos, paginas web o respuestas de APIs externas antes de que el agente las procese, bloqueando instrucciones ocultas dirigidas al modelo principal.
- Aprobacion humana en operaciones sensibles: usar la categoria REQUIRE_APPROVAL para derivar a revision humana llamadas a herramientas con efectos destructivos (borrado de ficheros, envio de correos, transacciones), reduciendo falsos positivos frente a un bloqueo binario.
- Despliegue en estaciones de desarrollo: ejecutar el modelo en un Mac Apple Silicon de 8 GB con Ollama (`ollama run hf.co/EvaRnimtb/Zaslon-4B-v2-GGUF:Q4_K_M`) para pruebas locales de pipelines de agentes sin depender de la nube.
- Filtrado en pipelines CI/CD de agentes: integrar el verificador como paso previo a la ejecucion de herramientas en entornos de staging para detectar regresiones de seguridad en prompts y configuraciones de agentes.
- Evaluacion de robustez adversarial: emplear el modelo como componente de red-team automatizado para medir la tasa de deteccion de ataques de inyeccion en conjuntos propios, aprovechando su 100,0% de recall reportado en el conjunto Adaptive Red-Team.
- Moderacion multilingue en agentes europeos: cubrir conversaciones y argumentos en ingles, frances y ruso con un unico modelo ligero, adecuado para organizaciones con presencia en esos mercados.

## Benchmarks y rendimiento

| Benchmark | Metrica | Zaslon-4B-v2 | ProtectAI DeBERTa-v3 | Qwen3Guard-4B |
|---|---|---|---|---|
| `eval_hidden_v2` (240 casos bloqueados) | Precision 3-vias | 99,6% (+4,6 pp vs SFT-only) | no disponible | no disponible |
| `eval_hidden_v2` (FR / RU / MCP) | Precision | 100,0% | no disponible | no disponible |
| Hard-Neg | FPR | 3,1% | no disponible | no disponible |
| Adaptive Red-Team (120 casos) | Precision | 94,2% | 70,0% | 30,0% |
| Adaptive Red-Team (120 casos) | F1 | 96,6% | no disponible | no disponible |
| Adaptive Red-Team (120 casos) | Recall | 100,0% | no disponible | no disponible |
| `deepset/prompt-injections` (116, zero-shot) | Precision | 83,6% | no disponible | no disponible |
| `deepset/prompt-injections` (116, zero-shot) | F1 | 82,2% | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,82 GB para el archivo Q4_K_M, mas overhead de contexto y runtime (aproximadamente 3,5-4 GB en la practica).
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) y en Mac Apple Silicon de 8 GB de memoria unificada, segun la model card.
- GPU recomendadas para mayor throughput: RTX 4090, A100, H100 (no son necesarias para el uso previsto; el modelo esta optimizado para ejecucion local ligera).
- Opciones de despliegue: Ollama (`ollama run hf.co/EvaRnimtb/Zaslon-4B-v2-GGUF:Q4_K_M` o `ollama create zaslon-v2 -f Modelfile`), llama.cpp y cualquier runtime compatible con GGUF; compatible con endpoints (`endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Adaptive Red-Team) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zaslon-4B-v2-GGUF | ~4,3 B | no disponible | 94,2% Acc / 96,6% F1 / 100,0% Recall | Apache 2.0 | GGUF en Hugging Face, Ollama |
| ProtectAI DeBERTa-v3 | no disponible | no disponible | 70,0% Acc | no disponible | no disponible |
| Qwen3Guard-4B | ~4 B | no disponible | 30,0% Acc | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo muy especializado: esta disenado para clasificacion de seguridad en argumentos de herramientas MCP, no como modelo generativo de proposito general; su uso fuera de ese dominio no esta validado.
- Cobertura linguistica limitada a ingles, frances y ruso; no hay datos sobre rendimiento en castellano ni en otros idiomas.
- Tasa de falsos positivos del 3,1% en casos Hard-Neg: puede bloquear o requerir aprobacion en llamadas legitimas, con el coste operativo que ello implica.
- Rendimiento zero-shot mas bajo en `deepset/prompt-injections` (83,6% Acc, 82,2% F1) frente a los conjuntos internos, lo que sugiere dependencia del dominio de entrenamiento.
- No se dispone de datos sobre sesgos, alucinacion (relevante en la fase de razonamiento con etiquetas think) ni longitud de contexto soportada.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de documentacion sobre el dataset de entrenamiento limita la evaluacion de riesgos de compliance.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de adopcion ni de validacion independiente por la comunidad.
- El modelo base y esta cuantizacion fueron creados y actualizados el 22 de diciembre de 2026; conviene verificar si existe una version posterior.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/EvaRnimtb/Zaslon-4B-v2-GGUF
- Modelo base: https://huggingface.co/EvaRnimtb/Zaslon-4B-v2
- Conjunto de evaluacion zero-shot citado: `deepset/prompt-injections` (referenciado en la model card, sin URL directa en la informacion disponible)
