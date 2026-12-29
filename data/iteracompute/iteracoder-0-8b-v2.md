# IteraCompute/IteraCoder-0.8B-v2

## Resumen

IteraCoder-0.8B-v2 es un ajuste fino (fine-tune) de Qwen/Qwen3.5-0.8B desarrollado por IteraCompute, orientado a generacion de codigo, tareas de agente SWE (software engineering) y uso estructurado de herramientas (tool calling / function calling). Su propuesta central es el "razonamiento adaptativo": reducir el coste en tokens de las etiquetas think en tareas de un solo paso (una reduccion del 28,8 % en el total y del 58,9 % en tareas de la categoria "fast") sin eliminar el razonamiento en tareas complejas.

El modelo parte de Qwen/Qwen3.5-0.8B, un modelo multimodal (pipeline image-text-to-text) con cabecera de decodificacion especulativa Multi-Token Prediction (MTP). IteraCoder-0.8B-v2 aplica LoRA sobre las 150 proyecciones del backbone de lenguaje y fusiona los deltas directamente sobre los shards de safetensors, preservando intactos los 153 tensores de la torre visual (model.visual.*) y los 15 tensores mtp.*. El resultado son 488 tensores y 1,63 GiB en BF16.

Su relevancia radica en que combina tres cosas poco habituales en un modelo de 0,8 B: capacidades multimodales conservadas, razonamiento adaptable para reducir latencia y un post-entrenamiento de tres etapas (LoRA SFT + ORPO ligero + RLVR con KL en linea). Se publica bajo licencia Apache-2.0, con variantes FP8 y GGUF, y esta disenado para despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basado en Qwen3.5 (Qwen3.5-0.8B), con torre visual y cabecera MTP |
| Parametros totales | 0,8 B (segun la denominacion del modelo; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (principal), FP8 [128x128] (variante oficial), GGUF Q4_K_M / Q6_K / Q8_0 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (488 tensores, 1,63 GiB en BF16) |
| Tamano del repo | 1,8 GB |
| Modelo base | Qwen/Qwen3.5-0.8B (commit 2fc06364715b967f1860aea9cf38778875588b17) |
| Metodo de ajuste | LoRA (r=16, alpha=16) sobre 150 proyecciones, fusionado sobre safetensors |
| Pipeline HF | image-text-to-text |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3.5-0.8B: un transformer de aproximadamente 800 millones de parametros con un codificador visual (153 tensores en model.visual.*) y una cabecera de decodificacion especulativa Multi-Token Prediction (15 tensores mtp.*). IteraCompute ajusta solo el backbone de lenguaje mediante LoRA con rango 16 y alpha 16 aplicado a 150 proyecciones, y fusiona los deltas directamente sobre los shards de safetensors en lugar de usar merge_and_unload().save_pretrained(), que segun la model card elimina silenciosamente los pesos mtp.* no instanciados. De este modo, la torre visual y la cabecera MTP se conservan bit a bit, lo que habilita la decodificacion especulativa tras el fine-tune.

El post-entrenamiento consta de tres etapas sobre el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO: 1445 ventanas de SFT, 505 pares contrastivos de ORPO para eficiencia de longitud y RLVR (RL con verificacion) con penalizacion KL en linea. La innovacion principal es la disciplina adaptativa de las etiquetas think: bajo la plantilla de chat con enable_thinking=True, el modelo cierra pronto la fase de razonamiento en invocaciones de herramienta de un solo paso (reduccion del 58,9 % de tokens think en tareas "fast" y del 28,8 % en global) manteniendo el razonamiento estructurado en correcciones SWE con multiples restricciones y tareas algoritmicas.

## Capacidades

- Generacion de codigo en ingles y chino, evaluada con EvalPlus (HumanEval, HumanEval+, MBPP, MBPP+).
- Razonamiento adaptativo: modo de pensamiento activable que se acorta en tareas simples y se mantiene en tareas complejas.
- Tool calling y function calling estructurado, evaluado con BFCL v3 (categorias simple, multiple, parallel, parallel_multiple e irrelevance).
- Comportamiento de agente SWE: correccion de errores sobre repositorios y tareas con multiples restricciones.
- Capacidades multimodales imagen-texto heredadas del modelo base (torre visual intacta).
- Decodificacion especulativa mediante la cabecera MTP conservada.
- Idiomas: ingles y chino.

## Casos de uso

- Asistente de codigo en IDE: el modelo completa funciones y sugiere correcciones con un presupuesto de latencia bajo gracias a la reduccion de tokens think en tareas de un solo paso (hasta un 58,9 % menos en la categoria fast), lo que permite respuestas casi instantaneas en autocompletado.
- Agente de correccion de bugs (SWE-agent): el razonamiento adaptativo mantiene la cadena de pensamiento en parches con multiples restricciones, y la ventana de contexto de Qwen3.5 permite incluir ficheros y mensajes de error relevantes.
- Pipeline de function calling en backend: el modelo emite llamadas a herramientas estructuradas (BFCL v3) y puede integrarse en orquestadores tipo LangChain o agentes propios para encaminar peticiones a APIs internas.
- Analisis de capturas e issues con imagen: al conservar la torre visual, puede recibir capturas de pantalla de errores o disenos de interfaz junto con texto para diagnosticar problemas o generar codigo de UI.
- Despliegue en edge o servidor modesto: con 1,63 GiB en BF16 y variantes GGUF Q4/Q6/Q8, cabe en GPU de consumo y en CPU con llama.cpp, ideal para herramientas locales de desarrollo en portatiles.
- Clasificacion y extraccion de entidades en codigo: su naturaleza conversacional y su soporte de tool calling permiten usarlo como primer filtro en revisiones de pull requests (deteccion de cambios sospechosos, generacion de resumenes de diffs).
- Servicio de decodificacion especulativa en produccion: al preservar los tensores mtp.*, puede usarse con motores que exploten MTP (vLLM) para aumentar el throughput en generacion de codigo.

## Benchmarks y rendimiento

La model card referencia evaluaciones oficiales con EvalPlus (HumanEval, HumanEval+, MBPP, MBPP+), BFCL v3 y LiveCodeBench bajo presupuesto estandar (max_new_tokens=4096), comparadas frente al modelo base Qwen/Qwen3.5-0.8B. Los resultados numericos concretos no aparecen en la informacion proporcionada. Tampoco se incluyen cifras del diagnostico interno de eficiencia de presupuesto acotado ("Bounded-Budget Efficiency Diagnostic").

Dato disponible de eficiencia (no de calidad): reduccion de tokens think del 58,9 % en tareas fast y 28,8 % en total respecto al comportamiento por defecto del modelo base.

## Requisitos de hardware

- VRAM estimada en BF16: ~1,6-2 GiB de pesos, mas overhead de KV cache y activaciones; en la practica cabe en cualquier GPU con 4 GB o mas.
- Variante FP8 [128x128]: entorno a 1 GiB de pesos; requiere GPUs con soporte FP8 (Hopper H100/H200, ADA RTX 4090 y posteriores).
- GGUF Q4_K_M: ~0,5-0,7 GiB; ejecutable en CPU y en GPUs muy modestas (RTX 3050, GTX 1660, incluso Apple Silicon con Metal).
- GPU recomendadas para produccion con MTP/vLLM: A100, H100, L40S, RTX 4090; para desarrollo local cualquiera con 8 GB o mas.
- Cabe en GPU de consumo: si, en todas las RTX actuales (3060 en adelante) y en portatiles con GPU integrada reciente.
- Opciones de despliegue: transformers (pipeline image-text-to-text), vLLM (aprovechando MTP), llama.cpp / Ollama con GGUF, TGI si soporta la arquitectura qwen3_5.
- Latencia y throughput: no disponibles de forma numerica; cualitativamente, la reduccion de tokens think debe traducirse en menor latencia percibida en tareas de un solo paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| IteraCoder-0.8B-v2 | 0,8 B | no disponible | si (torre visual) | si (BFCL v3) | Apache-2.0 | HF (BF16, FP8, GGUF) |
| Qwen/Qwen3.5-0.8B (base) | 0,8 B | no disponible | si | parcial (sin ajuste agente) | Apache-2.0 | HF |
| IteraCoder-0.8B-v2-FP8 | 0,8 B | no disponible | si | si | Apache-2.0 | HF |
| IteraCoder-0.8B-v2-GGUF | 0,8 B | no disponible | si (segun cuantizacion del vision projector) | si | Apache-2.0 | HF |

No se dispone de datos comparativos numericos frente a otros modelos de 0,8 B en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al heredar de Qwen3.5-0.8B, es plausible que arrastre los sesgos del modelo base (no verificable con la informacion dada).
- Riesgo de alucinacion: modelo de 0,8 B; la precision en codigo y llamadas a herramientas puede degradarse fuera de los dominios cubiertos por el dataset de entrenamiento.
- Idiomas: solo ingles y chino; no se garantiza buen rendimiento en castellano.
- Contexto: la longitud de contexto no viene documentada en la informacion disponible; conviene verificarla en la model card del modelo base antes de desplegar.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin restricciones copyleft; aun asi, conviene revisar las condiciones del modelo base Qwen3.5-0.8B (tambien Apache-2.0 segun la model card).
- El recuento de parametros (0,8 B) es "sin verificar" segun la propia model card; no conviene inferir tamanos de pesos o VRAM de el sin comprobar los archivos reales.
- La preservacion de los tensores mtp.* y de la torre visual requiere usar motores compatibles con qwen3_5 y MTP; algunos loaders pueden ignorar silenciosamente los pesos MTP si no se habilitan.
- El fine-tune se aplica solo sobre el backbone de lenguaje: las capacidades multimodales son las del modelo base sin ajuste especifico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-0.8B-v2
- Variante FP8: https://huggingface.co/IteraCompute/IteraCoder-0.8B-v2-FP8
- Variante GGUF: https://huggingface.co/IteraCompute/IteraCoder-0.8B-v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Coleccion IteraCoder Family: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-family-08b-2b-4b-9b-27b-6b18fca94c0b2c3f98c28deb
- Repo GitHub (codigo de entrenamiento y evaluacion): https://github.com/IteraCompute/iteracoder-4b-adaptive
- Web IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
