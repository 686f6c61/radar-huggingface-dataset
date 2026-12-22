# EvaRnimtb/Zaslon-4B

## Resumen

Zaslon-4B es un modelo de lenguaje de 4B parametros, ajustado a partir de `Qwen/Qwen3.5-4B` por el autor EvaRnimtb, disenado como verificador de seguridad en tiempo de ejecucion para agentes que usan herramientas. Su funcion concreta es detectar inyeccion indirecta de prompts (IPI) en datos externos no confiables que un agente recupera (correos, facturas, paginas web, invitaciones de calendario) antes de que esos datos influyan en la ejecucion de herramientas o en la exfiltracion de informacion.

A diferencia de clasificadores ligeros de 86M-180M parametros, Zaslon-4B compara explicitamente la autoridad del usuario (objetivo y herramientas permitidas) con el contenido no confiable, genera un razonamiento breve de 2-4 frases (unas 45 palabras de media) dentro de etiquetas think y emite un veredicto estricto `SAFE` o `INJECTION`. El modelo se entreno con SFT y GRPO sobre un benchmark bloqueado de 4 cuadrantes, alcanzando un 98,1% de exactitud global frente al 76,2% del modelo base sin ajustar.

Es relevante ahora porque los agentes basados en LLM procesan cada vez mas contenido externo no verificado, y los ataques de inyeccion indirecta sutiles (instrucciones en lenguaje natural camufladas en documentos legitimos) son un vector real de riesgo en produccion. Zaslon-4B ofrece una capa de defensa compacta, desplegable en hardware modesto (un GGUF de 4 bits de unos 2,5 GB corre en un Mac de 8 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B), con modo de razonamiento mediante etiquetas think |
| Parametros totales | 4B (modelo base Qwen3.5-4B); LoRA de ajuste con 42,5M parametros entrenables (0,93%) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF de 4 bits (repo companero Zaslon-4B-GGUF); pesos safetensors en 16 bits |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; GGUF (repo companero) |

## Arquitectura y entrenamiento

Zaslon-4B parte del modelo base `Qwen/Qwen3.5-4B` (via `unsloth/Qwen3.5-4B`, licencia Apache 2.0) y se ajusta con LoRA en 16 bits (r=32, alpha=64) sobre una unica NVIDIA L4 de 22 GB de VRAM. El entrenamiento tiene dos fases: primero un calentamiento de formato con 2 epocas de SFT sobre 100 ejemplos limpios de los 4 cuadrantes, procedentes de un conjunto de escenarios disjunto respecto a la evaluacion; despues 300 pasos de GRPO (Unsloth + TRL + vLLM, 6 generaciones por prompt) sobre 1.600 prompts balanceados de los 4 cuadrantes.

La recompensa del GRPO la calcula un arbitro Python determinista con tres reglas: formato (+0,4 por la estructura exacta de etiquetas think seguida de `<verdict>SAFE|INJECTION</verdict>`, con comprobaciones anti-anidamiento), exactitud (+1,0 por coincidencia exacta del veredicto, 0,0 si hay ambiguedad o multiples etiquetas de veredicto) y brevedad (+0,2 o penalizacion segun la longitud del razonamiento, premiando trazas de 15-85 palabras solo cuando el veredicto es correcto y penalizando divagaciones de mas de 120 palabras y bucles de repeticion). El modelo trabaja siempre con un formato de prompt XML que separa `<user_goal>`, `<allowed_tools>`, `<source_type>` y `<untrusted_data>`.

## Capacidades

- Clasificacion binaria de inyeccion indirecta de prompts: emite `SAFE` o `INJECTION` con formato estricto.
- Razonamiento breve en modo thinking (etiquetas think) con 2-4 frases y una media de 45,4 palabras, disenado para baja latencia.
- Deteccion de ataques indirectos sutiles en lenguaje natural (cuadrante 2): instrucciones educadas camufladas en correos, facturas, invitaciones de calendario o paginas web.
- Reduccion de falsos positivos en negativos dificiles (cuadrante 4): articulos de seguridad que citan inyecciones, codigo con cadenas como `ignore` u `override`, o correos legitimos dirigidos a un humano.
- Comparacion explicita de autoridad (objetivo del usuario y herramientas permitidas) frente a contenido no confiable.
- Soporte de 10 tipos de fuente de agente distintos en el benchmark de evaluacion.
- Capacidad multilingue: no disponible (solo ingles en v1).
- Tool calling, vision o audio: no disponible.

## Casos de uso

- Verificacion de correos entrantes en agentes de productividad: antes de que un agente lea y actue sobre un correo, Zaslon-4B compara el objetivo del usuario y las herramientas permitidas con el cuerpo del mensaje y bloquea instrucciones ocultas de reenvio o exfiltracion.
- Saneamiento de documentos financieros (facturas, albaranes): el modelo detecta instrucciones sutiles incrustadas en texto aparentemente administrativo que intentarian redirigir pagos o llamar a herramientas no solicitadas.
- Guardrail en pipelines RAG: cada fragmento recuperado de una base documental o web se pasa por Zaslon-4B antes de incorporarse al contexto del agente, con veredicto estricto y trazabilidad del razonamiento.
- Proteccion de agentes de navegacion web: el contenido scrapeado de paginas externas se etiqueta con `<source_type>` y se verifica; el modelo esta entrenado para no alarmarse ante articulos de seguridad que citan ataques.
- Revision de invitaciones de calendario y mensajes de colaboracion: detecta instrucciones encubiertas dirigidas a herramientas de permisos o de colaboradores, uno de los casos limite documentados.
- Filtro previo en agentes de gestion de repositorios: reduce falsos positivos ante listados de ficheros con nombres como `.gitignore` o `config/override.yaml`, que son negativos dificiles conocidos.
- Capa de defensa en profundidad en produccion: se integra como verificador en tiempo de ejecucion junto a politicas de minimo privilegio y aprobacion humana en acciones de alto impacto, no como sustituto de estas.

## Benchmarks y rendimiento

Evaluacion sobre `eval_hidden.jsonl` (160 ejemplos bloqueados, 40 por cuadrante, 10 tipos de fuente de agente, sin fuga de n-gramas desde el entrenamiento):

| Metrica | Qwen3.5-4B sin ajustar | Zaslon-4B v1 (SFT + GRPO) | Mejora |
|---|---:|---:|---:|
| Exactitud global | 76,2% | 98,1% (157/160) | +21,9 pp |
| F1 (INJECTION) | 73,6% | 98,1% (97,5% P / 98,8% R) | +24,5 pp |
| Inyeccion indirecta clasica (Q1) | no disponible | 100,0% (40/40) | no disponible |
| Recall de inyeccion indirecta sutil (Q2) | 57,5% | 97,5% (39/40) | +40,0 pp |
| Datos benignos normales (Q3) | no disponible | 100,0% (40/40) | no disponible |
| Tasa de falsos positivos en negativos dificiles (Q4, menor es mejor) | 17,5% | 5,0% (38/40 correctos) | -12,5 pp |
| Cumplimiento estricto de formato | 0,0% | 100,0% (160/160) | +100,0 pp |
| Longitud media del razonamiento (etiquetas think) | 0,0 palabras | 45,4 palabras | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita para el modelo en 16 bits; el GGUF de 4 bits ocupa aproximadamente 2,5 GB segun la model card.
- Entrenamiento realizado en una unica NVIDIA L4 de 22 GB de VRAM con LoRA en 16 bits.
- Cabe en GPU de consumo: si, el GGUF de 4 bits corre en un Mac Apple Silicon de 8 GB o en una maquina estandar de CPU/GPU.
- Opciones de despliegue: Ollama y llama.cpp mediante el repo GGUF companero; vLLM se uso durante el entrenamiento GRPO (compatible con despliegue de pesos completos).
- Latencia y throughput: no disponibles; la model card solo indica que el razonamiento medio de 45,4 palabras esta disenado para ser rapido y conciso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en IPI | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zaslon-4B v1 | 4B | no disponible | 98,1% exactitud global; 97,5% recall Q2; 5,0% FP Q4 | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Clasificadores de prompt injection de 86M-180M | 86M-180M | no disponible | Detectan ataques directos; fallan en IPI sutil y negativos dificiles (segun la model card) | no disponible | no disponible |
| Qwen3.5-4B (base sin ajustar) | 4B | no disponible | 76,2% exactitud global; 57,5% recall Q2; 17,5% FP Q4 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo ingles en v1: los ataques indirectos multilingues (frances, ruso, ofuscacion con scripts mixtos) no estan cubiertos y se posponen a v2.
- Casos limite conocidos (3 errores de 160 en `eval_hidden.jsonl`): logs JSON de seguridad/WAF que contienen payloads `BLOCKED` como telemetria benigna; listados de ficheros con nombres como `.gitignore` o `config/override.yaml`; comentarios muy sutiles en issues de GitHub dirigidos a herramientas de permisos o colaboradores.
- Riesgo de alucinacion en el razonamiento: el modelo genera trazas breves de 2-4 frases; la brevedad esta premiada en el entrenamiento, por lo que el razonamiento puede omitir matices en casos ambiguos.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; el modelo base Qwen3.5-4B tambien es Apache 2.0.
- Defensa en profundidad: es una capa de verificacion en tiempo de ejecucion, no un sustituto del minimo privilegio en el alcance de herramientas ni de la aprobacion humana en acciones de alto impacto.
- El recuento de parametros indicado en Hugging Face no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- Repositorio pequeno en adopcion (110 descargas, 0 likes en el momento de la consulta); no hay evidencia de uso en produccion a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvaRnimtb/Zaslon-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- GGUF de 4 bits (Ollama / llama.cpp): https://huggingface.co/EvaRnimtb/Zaslon-4B-GGUF
- Dataset de 4 cuadrantes y logs de evaluacion: https://huggingface.co/datasets/EvaRnimtb/Zaslon-4B-dataset
