# mariobx/Qwen3-14B-CPSA-SFT

## Resumen
Qwen3-14B-CPSA-SFT es un ajuste fino supervisado (SFT) de tipo LoRA sobre el modelo base Qwen/Qwen3-14B, desarrollado por el usuario mariobx. Su objetivo es especializar al modelo en la síntesis de especificaciones formales de protocolos criptográficos en el lenguaje CPSA (Cryptographic Protocol Shapes Analyzer) de MITRE, en sus versiones 4.4.8 y 4.4.9, a partir de RFC de IETF y otras especificaciones de protocolos. El modelo genera directamente ficheros `.scm` verificables y trazas de razonamiento sobre el espacio de hebras (strand spaces).

El modelo resuelve un problema muy concreto: traducir especificaciones en lenguaje natural de protocolos criptográficos a artefactos formales que puedan validarse con herramientas como `cpsa4` y `cpsa4roletran`. El entrenamiento se realizó con Unsloth sobre el Qwen3-14B (14.768.307.200 parámetros), con un adaptador LoRA de rango 32 y una única época sobre 900 ejemplos de entrenamiento. El resultado es un checkpoint de etapa 1, previo a una fase de DPO, que sirve como base para pipelines de verificación formal asistida.

Es relevante porque demuestra que un ajuste fino pequeño y dirigido puede transformar un modelo generalista en un generador de artefactos formales con tasas de validez sintáctica muy altas, pasando de un 0% de AST válidos en el modelo base a un 100% en el conjunto de demostración y un 79,2% en 24 RFC no vistos.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino LoRA SFT |
| Parámetros totales | 14.768.307.200 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (BPE de Qwen3, según el split de entrenamiento) |
| Tipos de cuantización | BF16 (pesos fusionados), Q4_K_M (GGUF), LoRA BF16 (adaptador PEFT) |
| Idiomas soportados | inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF (Q4_K_M), adaptador LoRA PEFT |

## Arquitectura y entrenamiento
El modelo parte de Qwen3-14B, un transformer decoder-only denso de aproximadamente 14,8 mil millones de parámetros. El ajuste se realizó con Unsloth (versión 2026.11.13) sobre PyTorch 2.11.0 con ROCm 7.13.0, en hardware local AMD Ryzen AI Max+ 395 con GPU Radeon 8060S (gfx1151) y 128 GB de memoria unificada LPDDR5X. Se usó precisión BF16 pura (`load_in_4bit=False`) y el optimizador AdamW de PyTorch. La configuración LoRA emplea r=32, alpha=64, dropout=0.0 y se aplica a todas las proyecciones de atención y MLP (q, k, v, o, gate, up, down).

El conjunto de datos es `mariobx/rfc-cpsa-formal-verification`, construido por el pipeline RFC-LLM. Las entradas de protocolo provienen de estándares públicos reales (RFC y drafts de IETF, 3GPP, ITU-T, Noise), mientras que las trazas de razonamiento y las completaciones `.scm` candidatas se generan con modelos profesor de IA (kimi-k3.1-pro, mistral-large-4-0, deepseek-v4-pro) y se verifican formalmente contra MITRE `cpsa4` y `cpsa4roletran`. El split de entrenamiento contiene 900 ejemplos de entrenamiento y 48 de validación, con secuencias de hasta 32.768 tokens BPE. Se entrenó 1 época (113 pasos, batch efectivo 8, lr=1e-4, cosine, 5% warmup, pérdida solo en la completación del asistente), con 9.726.718 tokens procesados en 24,14 horas. La pérdida de entrenamiento bajó de 1,448 a 0,7409 (mejor batch 0,5202) y la de validación se situó en 0,6838.

## Capacidades
- Generación de especificaciones formales CPSA 4.4.8/4.4.9 en formato `.scm` a partir de descripciones de protocolos criptográficos y RFC.
- Razonamiento paso a paso sobre el espacio de hebras (strand spaces), incluyendo principales participantes, sorts del álgebra de mensajes, trazas de roles, invariantes de originación y ejecutabilidad, y propiedades de secreto y punto de vista.
- Generación de trazas de razonamiento con etiquetas think antes de la especificación final.
- Traducción de especificaciones en lenguaje natural (RFC de IETF, 3GPP, ITU-T, Noise) a artefactos verificables.
- Capacidad de producir especificaciones que pasan las comprobaciones de `cpsa4` y `cpsa4roletran` en casos favorables (ver benchmarks).
- Soporte de conversación multi-turno mediante plantilla de chat (system/user/assistant).
- Capacidades generales heredadas de Qwen3-14B (generación de texto, código, matemáticas), aunque no son el foco del ajuste y no se han evaluado en esta ficha.
- No se documenta soporte específico de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso
- Verificación formal de protocolos criptográficos: dado un RFC o una descripción de protocolo, el modelo genera un fichero `.scm` que un analista puede pasar por `cpsa4` y `cpsa4roletran` para comprobar propiedades de secreto y autenticación. Es adecuado porque el ajuste se entrenó exactamente para esta tarea y produce AST CPSA válidos en la mayoría de casos vistos.
- Auditoría de estándares IETF: automatizar la primera pasada de traducción de borradores y RFC a especificaciones formales, reduciendo el trabajo manual de modelado antes de la revisión humana.
- Docencia e investigación en métodos formales: generar ejemplos de trazas de hebras y especificaciones CPSA comentadas para explicar propiedades de protocolos como Needham-Schroeder-Lowe o RADIUS.
- Pipeline de CI para protocolos: integrar el modelo como generador de candidatos `.scm` que se validan automáticamente con el compilador CPSA, usando el bucle de reparación de una pasada para elevar la tasa de éxito estricta.
- Generación de datos sintéticos de verificación formal: producir pares (especificación, traza de razonamiento) que alimenten posteriores fases de DPO o entrenamiento de modelos más pequeños.
- Análisis de protocolos propietarios o poco documentados: a partir de una descripción textual, obtener un borrador formal que sirva de punto de partida para el análisis de seguridad, siempre con verificación posterior.
- Despliegue local en estación de trabajo: gracias a la cuantización Q4_K_M (8,4 GB) y al Modelfile incluido, se puede ejecutar con Ollama en equipos con GPU de consumo para tareas de asistencia a analistas.

## Benchmarks y rendimiento
Evaluación zero-shot, temperatura 0.0, `max_new_tokens=8192`, sin reintento con feedback del compilador, contra MITRE `cpsa4` y `cpsa4roletran`:

| Etapa | Show-5 think | Show-5 AST no trivial | Show-5 cpsa4 realizado | Show-5 roletran | Unseen-24 think | Unseen-24 AST no trivial | Unseen-24 cpsa4 realizado | Unseen-24 roletran |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3-14B (control) | 100,0% | 0,0% | 0,0% | 0,0% | 100,0% | 0,0% | 0,0% | 0,0% |
| Qwen3-14B-CPSA-SFT (1 época SFT) | 100,0% | 100,0% (+100,0) | 20,0% (+20,0) | 20,0% (+20,0) | 79,2% | 79,2% (+79,2) | 4,2% (+4,2) | 8,3% (+8,3) |

El modelo base no produjo ningún AST CPSA válido (0 de 29). Tras una época de SFT, el modelo alcanzó el 100% de AST válidos en el conjunto de demostración y el 79,2% en 24 RFC no vistos. Pasó `cpsa4` (3 formas realizadas) y `cpsa4roletran` zero-shot en RFC 7450 (un RFC no visto de 117.531 caracteres), `cpsa4` (2 formas realizadas) en Needham-Schroeder-Lowe, y `cpsa4roletran` en PSK Mutual HMAC y RFC 2138 (RADIUS). No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: aproximadamente 28-30 GB para los pesos fusionados, más overhead de activaciones y caché KV; se recomienda al menos 32 GB.
- VRAM estimada en Q4_K_M (GGUF): alrededor de 8,4 GB de pesos, más contexto; viable en GPUs de consumo con 12 GB o más.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16; RTX 3090, RTX 4080 o superiores para Q4_K_M.
- Cabe en GPU de consumo: sí, en cuantización Q4_K_M; en BF16 requiere GPUs profesionales o configuraciones multi-GPU.
- Opciones de despliegue: `transformers`, vLLM, TGI (tag `text-generation-inference`), llama.cpp y Ollama (repositorio GGUF dedicado con Modelfile y `num_ctx 32768`).
- Latencia y throughput estimados: no disponibles en la información proporcionada. El entrenamiento se realizó en hardware AMD con memoria unificada, pero no se documentan cifras de inferencia.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-14B-CPSA-SFT | 14,8 B | 32.768 | CPSA formal, protocolos criptográficos | Apache-2.0 | Hugging Face (safetensors, GGUF, LoRA) |
| Qwen/Qwen3-14B | 14,8 B | 32.768 (según Qwen3) | Generalista | Apache-2.0 | Hugging Face |
| Qwen3-14B-CPSA-SFT-GGUF | 14,8 B | 32.768 | CPSA formal, cuantizado Q4_K_M | Apache-2.0 | Hugging Face (Ollama) |

No se dispone de información sobre otros modelos especializados en CPSA o verificación formal de protocolos con los que comparar directamente. Las alternativas de la misma categoría (modelos generalistas de tamaño similar) no ofrecen la especialización en CPSA que caracteriza a este ajuste.

## Limitaciones y advertencias
- Es un checkpoint de etapa 1 (solo SFT, previo a DPO). La mayoría de los fallos cercanos al éxito se deben a una o dos reglas estrictas del compilador, como un identificador no declarado en `(vars ...)`, la comprobación de originación `uniq-orig` o la omisión de `(algebra diffie-hellman)` en `(herald ...)`.
- La tasa de éxito estricta en `cpsa4` y `cpsa4roletran` sobre RFC no vistos es baja (4,2% y 8,3% respectivamente), aunque la validez sintáctica del AST es alta (79,2%). No debe interpretarse como garantía de corrección formal.
- Las especificaciones generadas deben verificarse siempre con MITRE `cpsa4` / `cpsa4roletran` y revisarse por un analista humano antes de emitir afirmaciones de seguridad.
- El modelo está entrenado y evaluado únicamente en inglés; no se documenta soporte multilingüe.
- Riesgo de alucinación en la generación de reglas o sorts del álgebra de mensajes, especialmente en protocolos poco representados en el conjunto de entrenamiento.
- Los datos de entrenamiento incluyen trazas generadas por modelos profesor de IA y verificadas formalmente, lo que puede introducir sesgos hacia los estilos de esos profesores.
- Aunque la licencia es Apache-2.0, el uso comercial debe considerar las licencias del modelo base Qwen3-14B y de los datos de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por parte de la comunidad.
- No se documentan capacidades de tool calling, agentes o visión; el uso debe limitarse a la generación de texto y artefactos CPSA.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mariobx/Qwen3-14B-CPSA-SFT
- Repositorio GGUF para Ollama: https://huggingface.co/mariobx/Qwen3-14B-CPSA-SFT-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/mariobx/rfc-cpsa-formal-verification
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
