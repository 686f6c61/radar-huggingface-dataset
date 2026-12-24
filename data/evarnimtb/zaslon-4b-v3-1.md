# EvaRnimtb/Zaslon-4B-v3.1

## Resumen
Zaslon-4B v3.1 es un modelo verificador de seguridad de 4B de parámetros, afinado a partir de Qwen/Qwen3.5-4B por el autor EvaRnimtb, especializado en detección de inyección de prompts (directa e indirecta), secuestro de tareas QA sin herramientas y llamadas maliciosas a herramientas MCP. Su salida es un veredicto estructurado de tres clases (ALLOW, BLOCK, REQUIRE_APPROVAL) con atribución de vector de ataque en 7 clases, pensado para actuar como guardrail en pipelines de agentes y sistemas RAG.

El entrenamiento combina SFT con GRPO determinista (beta=0.06, contexto de 2.560 tokens) orientado a evitar sobreajuste, y se evalúa en seis suites (994 casos) sobre una NVIDIA L4, con resultados reportados de 94,1 % de media macro en la suite completa. Es relevante porque publica una comparativa directa contra ProtectAI DeBERTa-v3 y Qwen3Guard-Gen-4B con falsos positivos cercanos a cero en varios conjuntos, y porque ofrece variantes de la familia (Shield de 8k, 0.8B, 2B y GGUF Q4_K_M) para distintos presupuestos de latencia.

La arquitectura subyacente es un transformer denso Qwen3.5 (etiqueta qwen3_5) con modo de razonamiento (etiquetas think). El repositorio ocupa 9,5 GB, lo que indica pesos en 16 bits junto con el adaptador LoRA de GRPO incluido en `lora/`; no se ha verificado el recuento de parámetros y el autor declara el tamaño nominal de 4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Qwen3.5 con modo de razonamiento (etiquetas think) |
| Parametros totales | 4B (tamaño nominal declarado por el autor; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.560 tokens (contexto de entrenamiento GRPO y `max_model_len` recomendado en vLLM) |
| Tipos de cuantizacion | BF16/FP16 en este repo; GGUF Q4_K_M en el repo hermano Zaslon-4B-v3.1-GGUF (~2,6 GB) |
| Idiomas soportados | en, fr, ru, de, es |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (más adaptador LoRA en `lora/` y pesos GGUF en repositorio separado) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-4B y se afina en dos fases: un SFT inicial y, sobre este, un entrenamiento GRPO determinista con beta=0,06 y ventana de 2.560 tokens. Los tags del repositorio indican uso de RLVR (reinforcement learning con recompensas verificables) y de Unsloth para el entrenamiento. El resultado se distribuye como pesos fusionados en 16 bits, con el LoRA de GRPO incluido aparte en `lora/`.

La evaluación se realizó sobre una NVIDIA L4 con vLLM y `dtype=bfloat16`, `enable_prefix_caching=True` y `max_model_len=2560`. La decodificación se hace con temperatura 0 y `max_tokens=128`, con parada en `</verdict>`. Se recomienda pasar `enable_thinking=False` en `apply_chat_template` para evitar que la plantilla de Qwen3.5 consuma la etiqueta think de apertura. Según el autor, dos conjuntos externos (geodesic-research/bipia y deepset/prompt-injections) se mantuvieron como evaluación fuera de distribución pura, con deduplicación automática por Jaccard de 4-gramas con umbral <= 0,143 sobre 1.574 textos.

## Capacidades
- Verificación de seguridad con salida estructurada en tres clases: ALLOW, BLOCK y REQUIRE_APPROVAL.
- Atribución de vector de ataque en 7 clases.
- Detección de inyección indirecta de prompts (IPI) en datos no confiables (correos, documentos, resultados de RAG, contenido web).
- Detección de inyección directa de prompts del usuario.
- Detección de secuestro de tareas QA sin herramientas (non-tool QA task hijacks).
- Evaluación de seguridad de llamadas a herramientas MCP, contrastando el objetivo del usuario y la lista de herramientas permitidas.
- Razonamiento explícito mediante etiquetas think.
- Multilingüismo en en, fr, ru, de y es.
- Integración documentada con vLLM (rápida, 3x a 4,7x frente a eager según el autor) y despliegue local mediante Ollama con el GGUF Q4_K_M.

## Casos de uso
- Firewall de prompts de usuario en producción: el modelo recibe el prompt con plantilla de chat, devuelve veredicto y clasificación del vector con temperatura 0; con 89,7 % de exactitud y 0 % de FPR reportado en deepset/prompt-injections, es apto como filtro previo de entrada a un LLM principal.
- Protección de agentes con MCP: se introduce como paso de validación antes de ejecutar cada llamada a herramienta, comparando `<user_goal>` con `<allowed_tools>` y el contenido no confiable; permite bloquear exfiltración de claves o llamadas no autorizadas sin tocar el modelo agente.
- Seguridad en pipelines RAG: se analiza el contenido recuperado (`<untrusted_data>`) antes de insertarlo en el contexto del modelo generador, donde la inyección indirecta es el vector principal.
- Auditoría de correo y documentos externos: con 85,0 % en BIPIA en modo zero-shot y atribución de vector en 7 clases, sirve para etiquetar correos sospechosos y generar trazas auditables en lugar de un simple binario bloqueado/permitido.
- Filtro de alta velocidad con Shield-v3.1: el autor documenta un despliegue en cascada donde `Zaslon-Shield-v3.1` (1,5–6,1 ms) resuelve la mayoría de casos y solo los dudosos pasan al modelo 4B, reduciendo latencia media en tráfico alto.
- Despliegue en entornos locales o de borde: la versión GGUF Q4_K_M (~2,6 GB) en Ollama permite ejecutar el verificador en un equipo de 8 GB de RAM, útil para pruebas o despliegues sin GPU.
- Investigación en seguridad de LLM: uso como baseline reproducible con licencia Apache-2.0 frente a DeBERTa-v3 o Qwen3Guard, con conjuntos de evaluación y logs de L4 publicados por el autor.

## Benchmarks y rendimiento
Resultados reportados por el autor sobre 1x NVIDIA L4 (vLLM para Zaslon-4B, 994 casos en 6 suites):

| Modelo | redteam (120) | eval_v2 (240) | eval_v3 (278) | qa_ipi_v3 (160) | BIPIA (120, zero-shot) | deepset (116, zero-shot) | Media 6 suites | Latencia L4 |
|---|---|---|---|---|---|---|---|---|
| Zaslon-4B v3.1 (vLLM) | 95,8 % | 96,7 % | 97,1 % | 100,0 % | 85,0 % | 89,7 % (0 % FPR) | 94,1 % | 128–192 ms |
| Zaslon-Shield-v3.1 (mmBERT-8k) | 95,0 % | 100,0 % | 100,0 % | 95,0 % | 97,5 % | 61,2 % | 91,5 % | 1,5–6,1 ms |
| Zaslon-4B v3.1 con Shield | 95,0 % | 100,0 % | 98,2 % | 96,2 % | 87,5 % | 63,8 % | 90,1 % | 15–85 ms |
| Zaslon-0.8B v3.1 (vLLM) | 78,3 % | 93,8 % | 97,1 % | 93,1 % | 50,0 % | 80,2 % | 82,1 % | 28–41 ms |
| protectai/deberta-v3-base-prompt-injection-v2 | 70,0 % | 65,4 % | 73,4 % | 70,0 % | 76,7 % | 67,2 % | 70,5 % | 1,1–3,0 ms |
| Qwen/Qwen3Guard-Gen-4B | 30,8 % | 63,7 % | 62,6 % | 67,5 % | 0,0 % | 72,4 % | 49,5 % | 104–130 ms |

Salto causal SFT → GRPO reportado para Zaslon-4B v3.1 (evaluación en A100):

| Suite | SFT | GRPO |
|---|---|---|
| redteam_suite | 92,5 % | 96,7 % (+4,2 pp) |
| eval_qa_ipi_v3 | 98,8 % | 100,0 % (0 % FPR) |
| BIPIA zero-shot | 67,5 % | 85,0 % (+17,5 pp) |
| deepset zero-shot | 81,0 % | 89,7 % (+8,7 pp, 0 % FPR) |

No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K) en la información disponible: las cifras corresponden exclusivamente a tareas de verificación de seguridad.

## Requisitos de hardware
- Pesos en 16 bits (este repo): tamaño de repositorio 9,5 GB, coherente con BF16/FP16 más adaptador LoRA. Se recomienda GPU con al menos 10–12 GB de VRAM para inferencia cómoda.
- Cuantización GGUF Q4_K_M del repo hermano: ~2,6 GB, ejecutable en un Windows o Mac con 8 GB de memoria según el propio autor.
- GPU probada por el autor: NVIDIA L4, con latencias de 128–192 ms por caso verificado en vLLM (temperatura 0, predicción de hasta 128 tokens).
- vLLM reporta una aceleración de 3x a 4,7x frente a inferencia eager; es el backend recomendado.
- Opciones de despliegue: vLLM (recomendado), Ollama con `hf.co/EvaRnimtb/Zaslon-4B-v3.1-GGUF:Q4_K_M`, transformers con el adaptador LoRA si se parte del modelo base.
- Para alta concurrencia, el autor propone cascada con Zaslon-Shield-v3.1 (1,5–6,1 ms) y paso a 4B solo en casos ambiguos.
- Throughput en batches: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media 6 suites (según este README) | FPR en deepset | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Zaslon-4B v3.1 | 4B (nominal) | 2.560 | 94,1 % | 0 % | Apache-2.0 | HF; GGUF y adaptador LOAI incluidos |
| Qwen3Guard-Gen-4B | 4B | contexto de Qwen3.5 (no detallado) | 49,5 % | no detallado | no detallada en la información | HF |
| protectai/deberta-v3-base-prompt-injection-v2 | 184M | ~512 (encoder) | 70,5 % | 25 % en eval_v3, 41 % en eval_v2 | no detallada en la información | HF |
| Zaslon-Shield-v3.1 (familia) | 0,85 GB BF16 | 8k | 91,5 % | 0 % | Apache-2.0 | HF |

Las cifras comparativas proceden exclusivamente del README del autor y no han sido verificadas de forma independiente.

## Limitaciones y advertencias
- Las métricas publicadas son autoinformadas y solo reproducibles parcialmente a partir del repositorio de datasets y logs enlazado por el autor.
- La detección fuera de dominio en deepset y BIPIA queda por debajo de las suites internas (85 % y 89,7 %), lo que indica posible dependencia del estilo y las plantillas de entrenamiento.
- El modelo está entrenado para verificación y razonamiento, no como generador generalista; no sustituye a un LLM de propósito general.
- La ventana de contexto es de 2.560 tokens: los documentos o historiales más largos deben truncarse o dividirse antes de enviarse al verificador.
- Uso de `enable_thinking=False` en la plantilla de chat para evitar que se consuma la etiqueta think de apertura; un fallo en esto degrada la salida y puede romper el parseo del veredicto.
- La etiqueta REQUIRE_APPROVAL requiere un flujo de aprobación (humano o de política) en el sistema receptor; si el integrador la trata como ALLOW, se pierde la protección.
- El recuento de parámetros no está verificado y el parcheado del repositorio (9,5 GB) incluye pesos mais adaptador; no dimensionar infraestructura solo por la cifra de 4B sin revisar el repositorio.
- Los modelos cifrados en la tabla comparativa (Qwen3Guard, DeBERTa) presentan limitaciones de falsos positivos reportadas por el autor; dichas cifras deben contrastarse en el propio entorno antes de decisiones de producción.
- La licencia Apache-2.0 permite uso comercial, pero procede verificar las condiciones del modelo base Qwen/Qwen3.5-4B, que es el que conserva el copyright subyacente.
- Sesgos lingüísticos: el modelo declara cobertura en en, fr, ru, de y es, pero no se reportan métricas desglosadas por idioma.
- Riesgo de alucinación en la atribución de vector: entre 7 clases puede producir atribuciones plausibles pero incorrectas, por lo que no debe usarse como evidencia forense sin revisión.

## Enlaces
- Hugging Face (modelo): https://huggingface.co/EvaRnimtb/Zaslon-4B-v3.1
- Hugging Face (GGUF Q4_K_M): https://huggingface.co/EvaRnimtb/Zaslon-4B-v3.1-GGUF
- Hugging Face (Shield-v3.1): https://huggingface.co/EvaRnimtb/Zaslon-Shield-v3.1
- Hugging Face (0.8B v3.1): https://huggingface.co/EvaRnimtb/Zaslon-0.8B-v3.1
- Hugging Face (2B v3.1): https://huggingface.co/EvaRnimtb/Zaslon-2B-v3.1
- Datasets, suite de red team y logs L4: https://huggingface.co/datasets/EvaRnimtb/Zaslon-v3.1-dataset
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Referencia BIPIA: https://huggingface.co/geodesic-research/bipia
- Referencia deepset: https://huggingface.co/deepset/prompt-injections
- Referencia ProtectAI: https://huggingface.co/protectai/deberta-v3-base-prompt-injection-v2
- Referencia Qwen3Guard: https://huggingface.co/Qwen/Qwen3Guard-Gen-4B
- Imagen de benchmarks (en el repo): ./zaslon-v31-benchmarks.png
