# KallokTherok1994/libellule-v3-champion

## Resumen

Libellule v3 Champion es un adaptador LoRA de tipo tool-calling desarrollado por KallokTherok1994 dentro de la campaña interna LIBELLULE_ECO_FT. No se trata de un modelo base completo, sino de un conjunto de tres adaptadores (seeds 11, 23 y 37) entrenados sobre Qwen/Qwen3.5-9B, una arquitectura Qwen3_5ForConditionalGeneration de 9 mil millones de parámetros. El repositorio público actúa como archivo de verificación: contiene el harness de evaluación con hashes SHA256 comprobados tras la subida, mientras que los pesos reales residen en repositorios privados por falta de cuota de almacenamiento público.

El modelo resuelve un problema muy concreto: mejorar la fiabilidad de las llamadas a herramientas (tool calling) en un pipeline de producción interno. Los adaptadores usan una receta LoRA con r=16, alpha=16, dropout=0 y 16 módulos objetivo de tipo all-linear, lo que supone 248 módulos LoRA cargados sobre la base. El tamaño de cada adaptador es de 173 188 512 bytes (unos 165 MiB), coherente con un rango moderado sobre un modelo de 9B.

Su relevancia actual es limitada fuera del contexto del autor: el veredicto del gate K7 fue NON_PROMU (v3 +4 neto frente a la base, p=0,3438), lo que significa que lo validado en producción es la capa de guarda (router_garde.py v2), no el propio LoRA. El repositorio es útil como ejemplo de ingeniería de evaluación reproducible (harness con hashes, gates pre-registrados, holdouts K7 y K8) más que como modelo listo para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Qwen3_5ForConditionalGeneration (base Qwen/Qwen3.5-9B) |
| Parametros totales | no disponible (adaptador de 173 188 512 bytes; base de 9B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit y 8-bit evaluados en los gates; GGUF descartado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen/Qwen3.5-9B, un transformer denso de 9B parámetros de la familia Qwen3.5. La configuración LoRA emplea r=16, alpha=16, dropout=0 y 16 target_modules de tipo all-linear, lo que resulta en 248 módulos LoRA inyectados. Esta receta difiere de la receta de referencia K8 bloqueada (r en {4,8}, solo q_proj y v_proj, dropout 0,05), según advierte el propio autor en la model card: v3 es un artefacto de producción, no la receta de referencia.

El entrenamiento se enmarca en la campaña LIBELLULE_ECO_FT, con 40 jobs auditados (19 COMPLETED, 17 ERROR, 4 CANCELED). No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La evaluación se realizó con un harness propio (router_garde, juge3, scorer_any) y holdouts K7 (sha256 8f945695…) y K8 (77 ítems, 52 MUST_CALL). El adaptador declara base_model_name_or_path = togethercomputer/Qwen3.5-9B, que devuelve 404; el autor aclara que se trata de un renombrado y que la base real es Qwen/Qwen3.5-9B, sobre la que el adaptador carga sin claves faltantes.

## Capacidades

- Tool calling / function calling: capacidad principal del adaptador, orientada a decidir qué herramienta invocar y con qué argumentos.
- Razonamiento multi-paso dentro de pipelines de agente, apoyado en el harness de guarda y el juez de evaluación.
- Generación de texto y conversación multi-turno heredadas del modelo base Qwen3.5-9B.
- Capacidad de código y matemáticas heredada de la base (no medida específicamente en los gates disponibles).
- Soporte multilingüe heredado de la base, aunque no se documenta en la información disponible.
- Integración con PEFT (PeftModel) y con vLLM mediante `--enable-lora`.
- No se documenta soporte de visión, audio ni modo thinking específico del adaptador.

## Casos de uso

- Automatización de agentes con herramientas: el adaptador decide cuándo llamar a una herramienta y cuándo no, con métricas de wrong_tool y no_call medidas sobre el holdout K8 (52 MUST_CALL). Adecuado para pipelines donde la precisión de la llamada importa más que la generación libre.
- Integración en producción con PEFT: cargar el adaptador sobre Qwen3.5-9B en 4-bit mediante PeftModel + router_garde.py v2, configuración validada en producción desde el 2026-11-14.
- Despliegue con vLLM multi-LoRA: servir el adaptador junto a la base usando `--enable-lora`, útil cuando se quieren comparar varios adaptadores (seeds 11, 23, 37) en el mismo servidor.
- Evaluación reproducible de adaptadores: reutilizar el harness archivado (router_garde, juge3, scorer_any, runner_eval_v4) para auditar nuevos adaptadores con hashes verificables y gates pre-registrados.
- Investigación sobre recetas LoRA: comparar la receta v3 (r=16, all-linear, dropout 0) frente a la receta K8 bloqueada (r∈{4,8}, q_proj+v_proj, dropout 0,05) en tareas de tool calling.
- Referencia de ingeniería de gates: usar los ficheros de gates (G3-propre, Quantize, G4 fusión) como plantilla para diseñar evaluaciones con umbrales y pre-registro en proyectos propios.
- Estudio de casos de fracaso en promoción de modelos: el veredicto NON_PROMU con p=0,3438 sirve como ejemplo documentado de cuándo no promover un adaptador a producción.

## Benchmarks y rendimiento

Los datos disponibles son evaluaciones internas sobre holdouts propios, no benchmarks públicos estándar (MMLU, HumanEval, GSM8K). Se presentan tal cual, con la advertencia de que los verdictos son comparativos internos y la comparabilidad histórica es aproximada.

| Evaluacion | Resultado | Contexto |
|---|---|---|
| K7 holdout | v3 +4 neto vs base, p=0,3438 → NON_PROMU | 46 ítems, scorer laxo |
| K8 holdout, base 4-bit variante a | 43/52 ok_any (wrong_tool 6, no_call 3) | 77 ítems, 52 MUST_CALL |
| G3-propre variantes | a=43, b=41, c=36 (±1 entre runs) | PAS_DE_GAIN confirmado |
| Quantize 8-bit vs 4-bit | 8-bit = 39 (−4; wrong_tool 10 vs 6) | RÉFUTÉ, prod se queda en 4-bit |
| G4 fusión α=0 | 43/52 | Reproduce exactamente la base |
| G4 fusión α=0,5 | 41/52 (−2; wrong_tool 8) | FUSION_NE_GAGNE_PAS |
| G4 fusión α=1,0 | 39/52 (−4; wrong_tool 10) | Degradación monotónica con α |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para una base de 9B en 4-bit se puede estimar en torno a 6-8 GB de pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: no documentadas en la información disponible; por tamaño de base, una RTX 4090 (24 GB) o A100/H100 son opciones razonables para 4-bit, pero no hay medición publicada.
- Cabe en GPU de consumo: probablemente sí en 4-bit sobre GPUs de 24 GB, aunque no se confirma en la información disponible.
- Opciones de despliegue: PeftModel + router_garde.py v2 (configuración de producción) o vLLM con `--enable-lora`. GGUF/Ollama descartado por el autor (Ollama no acepta adaptadores LoRA; el GGUF P7 era la base sin adaptador).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Libellule v3 Champion | adaptador sobre base 9B | no disponible | Sí (objetivo principal) | Apache 2.0 | Pesos en repos privados; harness público |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | Sí (nativo) | no disponible en la informacion | Público en Hugging Face |
| Receta K8 de referencia | adaptador sobre base 9B | no disponible | Sí | no disponible | Interna, no publicada |

La comparación directa con alternativas públicas de tool calling (por ejemplo, familias Qwen, Llama o Mistral con adaptadores equivalentes) no está disponible en la información proporcionada. El propio autor mide el adaptador contra su base y contra variantes de la misma receta, no contra modelos externos.

## Limitaciones y advertencias

- Veredicto de promoción negativo: K7 dio NON_PROMU (p=0,3438); lo validado en producción es la guarda, no el LoRA.
- Los pesos no son públicos: residen en repos privados por cuota de almacenamiento público agotada (403 en cualquier subida de pesos).
- La receta real (r=16, all-linear, dropout 0) difiere de la receta K8 bloqueada; no debe tratarse como referencia metodológica.
- El campo base_model_name_or_path del adaptador apunta a togethercomputer/Qwen3.5-9B, que devuelve 404; hay que sustituirlo manualmente por Qwen/Qwen3.5-9B.
- Los scores v1 (37/46 y 33/46) están obsoletos y no son comparables con los de v2.
- La fusión de adaptadores degrada el rendimiento de forma monotónica con alpha; no usar fusión como estrategia de mejora.
- La cuantización a 8-bit empeora el resultado frente a 4-bit (−4 en el gate Quantize), lo que contradice la intuición habitual.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplicables por herencia del modelo base.
- Idiomas soportados no documentados; el harness y la model card están en francés, lo que sugiere un enfoque francófono no declarado formalmente.
- Uso comercial: la licencia Apache 2.0 del adaptador no cubre automáticamente la licencia de la base Qwen3.5-9B, que debe verificarse por separado.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/KallokTherok1994/libellule-v3-champion
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Referencia declarada (404): https://huggingface.co/togethercomputer/Qwen3.5-9B
- Repo privado de pesos de sesión: https://huggingface.co/KallokTherok1994/libellule-v3-poids-session (privado)
- Repo privado de pesos champion: https://huggingface.co/KallokTherok1994/libellule-v3-champion-poids (privado)
- ML Intern: https://hf.co/chat?mode=ml-intern
