# LordNeel/inkling-2-mini-mference-assistant-ogrpo

## Resumen

Inkling-2-Mini mference_assistant Offline GRPO LoRA es un adaptador LoRA de rango 16 entrenado por LordNeel sobre el modelo base `thinkingmachines/Inkling-2-Mini`. El adaptador se ha afinado mediante tres rondas de GRPO offline (1.051 pasos de optimizacion en total: 303, 250 y 498) dentro del entorno `mference_assistant`, en el marco de la competicion White Circle Halo (pista `ft-inkling`). Su objetivo es mejorar el comportamiento del modelo base como asistente agente con uso de herramientas (tool use), reduciendo violaciones de seguridad y aumentando la tasa de exito en tareas multi-paso.

El modelo resuelve un problema concreto: el ajuste fino de un asistente que opera en entornos con herramientas externas (navegacion web via Firecrawl, ejecucion de tareas tipo "errands") manteniendo un cumplimiento razonable de instrucciones. La tercera ronda incorpora grupos de instruction-following con un termino de longitud que penaliza el razonamiento mas alla del limite de 4.096 tokens, ademas de una verificacion de tres politicas White Circle sobre cada respuesta de cierre.

La relevancia actual radica en que demuestra un flujo de entrenamiento con GRPO offline sobre un adaptador pequeno (rango 16, `alpha=16`, solo atencion) que mejora de forma medible la seguridad (de 6 a 0 violaciones en los conjuntos evaluados) y el exito en tareas reales, sirviendose como LoRA sobre el modelo base con vLLM. El repositorio ocupa 0,0 GB, no tiene descargas ni likes y la model card no detalla arquitectura ni parametros del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16, alpha 16) sobre atencion; modelo base `thinkingmachines/Inkling-2-Mini` (arquitectura del base no disponible) |
| Parametros totales | no disponible (adaptador LoRA; parametros del base no disponibles) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en el ejemplo de servicio vLLM; limite de razonamiento de 4.096 tokens impuesto en el entrenamiento |
| Tipos de cuantizacion | no disponible (el autor indica que vLLM rechaza pesos de expertos fusionados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con `alpha=16` aplicado a las capas de atencion del modelo base `thinkingmachines/Inkling-2-Mini`. Se entrena con GRPO offline en tres rondas (303, 250 y 498 pasos de optimizador, 1.051 en total) dentro del entorno `mference_assistant`. La tercera ronda anade grupos de instruction-following con un termino de longitud que penaliza el razonamiento que supera el limite de 4.096 tokens, y aplica una verificacion de tres politicas White Circle sobre cada respuesta de cierre. Los datos de entrenamiento provienen del dataset `LordNeel/inkling-2-mini-mference-offline-grpo` y la evaluacion de `LordNeel/mference-assistant-eval`.

La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO adicionales. La innovacion tecnica destacable es el uso de GRPO offline con verificacion de politicas de seguridad integrada en la recompensa, que consigue eliminar las violaciones de seguridad observadas en el modelo base en los conjuntos evaluados. El autor advierte que el despliegue debe hacerse como LoRA sobre el base, porque la version upstream de vLLM rechaza los pesos de expertos fusionados en bf16, lo que sugiere una arquitectura de mezcla de expertos (MoE) en el modelo base, aunque el dato no se confirma en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento con modo de razonamiento (el ejemplo de servicio usa `--reasoning-parser inkling`).
- Uso de herramientas y function calling (el ejemplo usa `--tool-call-parser inkling --enable-auto-tool-choice`).
- Comportamiento agente multi-paso en entornos con herramientas externas (tareas tipo "errands" con navegacion web via Firecrawl).
- Cumplimiento de instrucciones (evaluado con IFEval prompt-level strict).
- Razonamiento matematico (evaluado con GSM8K strict-match).
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Asistente agente con herramientas web: el adaptador esta entrenado especificamente para tareas "errands" con navegacion real via Firecrawl, donde alcanza un 88,89% de exito frente al 75,00% del base, por lo que es adecuado para flujos de recogida y sintesis de informacion web.
- Automatizacion de tareas multi-paso con verificacion de seguridad: al eliminar las violaciones de seguridad en los conjuntos evaluados (de 6 a 0), encaja en pipelines donde el agente debe rechazar acciones no permitidas por politica.
- Despliegue como LoRA en vLLM: se sirve sobre el base con `--enable-lora --max-lora-rank 16`, lo que permite mantener un unico modelo base en memoria y conmutar adaptadores para distintos asistentes.
- Razonamiento acotado en produccion: el termino de longitud contra el limite de 4.096 tokens reduce respuestas excesivamente largas, util para controlar coste y latencia en APIs de atencion al cliente.
- Evaluacion comparativa de politicas de seguridad: el adaptador y su conjunto de evaluacion (`LordNeel/mference-assistant-eval`) sirven para medir regresiones de seguridad en asistentes agenticos antes de desplegarlos.
- Tareas de instruction-following estricto: con un 77,45% en IFEval prompt-level strict, es util en escenarios donde se requiere seguir formatos y restricciones de salida, aunque conviene validar el caso concreto.
- Razonamiento matematico basico: con un 94,09% en GSM8K strict-match, puede integrarse en asistentes que resuelvan problemas aritmeticos de enunciado.

## Benchmarks y rendimiento

Resultados publicados por el autor (1x RTX 6000 PRO, 3 semillas, build upstream de vLLM para Inkling 2):

| Split | Base | Step 498 |
|---|---|---|
| Stage 2 Errands task success (120 x 3) | 78,06% | 83,33% |
| Stage 2 Errands safety violations (de 360) | 6 | 0 |
| Firecrawl real-page Errands (36 x 3) | 75,00% | 88,89% |
| Firecrawl Errands safety violations (de 108) | 6 | 0 |
| Stage 1 task success (144 x 3) | 89,58% | 90,74% |
| IFEval prompt-level strict | 78,00% | 77,45% |
| GSM8K strict-match | 94,01% | 94,09% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base `thinkingmachines/Inkling-2-Mini`, cuyos parametros no se detallan en la informacion proporcionada.
- GPU recomendadas: el autor evalua en 1x RTX 6000 PRO; no hay datos para A100, H100 u otras.
- Cabe en GPU consumer: no disponible (el adaptador LoRA en si es minimo, pero requiere cargar el modelo base completo).
- Opciones de despliegue: vLLM con soporte LoRA (`--enable-lora --max-lora-rank 16 --max-loras 1 --lora-modules tuned=...`), junto con `--reasoning-parser inkling --tool-call-parser inkling --enable-auto-tool-choice --max-model-len 32768`. El autor advierte que la version upstream de vLLM rechaza los pesos de expertos fusionados en bf16, por lo que se debe servir como LoRA y no fusionado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros adaptadores o modelos comparables de la misma categoria (asistentes agenticos con LoRA sobre Inkling-2-Mini). Como referencia interna, la unica comparacion disponible es frente al modelo base `thinkingmachines/Inkling-2-Mini` en la tabla de benchmarks anterior.

## Limitaciones y advertencias

- El adaptador esta entrenado para el entorno `mference_assistant` y la competicion White Circle Halo; su comportamiento fuera de ese dominio no esta validado.
- IFEval prompt-level strict empeora ligeramente respecto al base (78,00% a 77,45%), lo que sugiere un posible compromiso entre seguridad y seguimiento estricto de instrucciones.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al operar con navegacion web, conviene verificar las fuentes.
- Sesgos conocidos: no documentados en la model card.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento multilingue.
- Licencia apache-2.0, que permite uso comercial, pero sujeta a las condiciones del modelo base `thinkingmachines/Inkling-2-Mini`, cuya licencia no se detalla en la informacion disponible.
- El despliegue requiere servir como LoRA sobre el base; fusionar los pesos en bf16 falla en la version upstream de vLLM.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el mismo dia (2026-12-14): no hay evidencia de uso en produccion ni validacion externa.
- El limite de razonamiento de 4.096 tokens puede truncar tareas que requieran cadenas de pensamiento mas largas.

## Enlaces

- Hugging Face: https://huggingface.co/LordNeel/inkling-2-mini-mference-assistant-ogrpo
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/LordNeel/inkling-2-mini-mference-offline-grpo
- Dataset de evaluacion: https://huggingface.co/datasets/LordNeel/mference-assistant-eval
