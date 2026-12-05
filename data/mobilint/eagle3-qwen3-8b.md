# mobilint/EAGLE3-Qwen3-8B

## Resumen

EAGLE3-Qwen3-8B es un paquete de decodificacion especulativa EAGLE-3 para el modelo Qwen3-8B, publicado por Mobilint y compilado especificamente para su acelerador NPU ARIES (dispositivo `aries-rb`). No es un modelo de lenguaje autonomo: combina un cuerpo objetivo cuantizado (Qwen3-8B en formato W4V8) con una cabeza borrador (draft head) de un bloque y una capa FC de proyeccion, todo empaquetado en ficheros `.mxq` propietarios para ejecutarse sobre la pila de aceleracion de Mobilint.

El objetivo es acelerar la generacion autoregresiva de Qwen3-8B mediante decodificacion especulativa: la cabeza borrador propone varios tokens candidatos por paso y el modelo base los verifica en paralelo, aceptando varios tokens por iteracion. Segun la model card, la aceptacion medida se situa entre 2,6 y 3,8 tokens por paso, lo que reduce el numero de llamadas al cuerpo objetivo.

El modelo es relevante para quienes despliegan Qwen3-8B sobre hardware NPU de Mobilint y buscan mejorar el throughput de decodificacion sin cambiar de modelo base. La licencia es Apache 2.0, heredada de Qwen3-8B. El uso esta fuertemente acoplado al entorno de Mobilint: requiere `trust_remote_code=True` y la libreria `mblt-model-zoo` con el extra de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificacion especulativa EAGLE-3 sobre Qwen3-8B (transformer denso como cuerpo objetivo + cabeza borrador de un bloque + capa FC), compilada para NPU ARIES |
| Parametros totales | 1.244.843.648 (pesos en safetensors del repo; el cuerpo objetivo Qwen3-8B se distribuye por separado en `.mxq`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (max sequence length del paquete compilado) |
| Tipos de cuantizacion | Cuerpo objetivo W4V8; borrador y FC en W4 |
| Idiomas soportados | No disponible (la model card menciona prompts de prueba en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxq` (cuerpo, borrador y FC) + `safetensors` (tablas de embeddings y mapas de vocabulario `d2t`/`t2d`) |

## Arquitectura y entrenamiento

El paquete implementa EAGLE-3, una tecnica de decodificacion especulativa en la que una cabeza borrador ligera predice varios tokens futuros que el modelo objetivo verifica despues en un solo paso. La cabeza borrador opera con presupuesto de arbol configurable: `eagle3_tree_top_k=8` y `eagle3_tree_depth=4` en `config.json`, y `num_assistant_tokens=26` en `generation_config.json`. Por cada paso de decodificacion, la cabeza ejecuta `depth` llamadas a la NPU y construye un pool de candidatos de `top_k + (depth-1) * top_k²` = 200 nodos, de los que se entregan `num_assistant_tokens - 1` al modelo base para verificacion.

El cuerpo objetivo es Qwen3-8B cuantizado a W4V8 y el borrador/FC a W4, todo compilado para el dispositivo `aries-rb` en modo `single` (un nucleo por grafo) y batch 1. No se detalla en la informacion disponible el proceso de entrenamiento de la cabeza borrador (numero de tokens, composicion del dataset, RLHF/DPO). Los hiperparametros del arbol se eligieron mediante un barrido de throughput de decodificacion sobre `aries-rb`, no heredados de la version de 4B: `top_k` apenas influye en el rango 5-8 (±0,7%), mientras que `depth` y `num_assistant_tokens` son los parametros determinantes; `depth=6` (valor de la version 4B) resulta entre un 6% y un 14% mas lento que `depth=4` en este modelo.

## Capacidades

- Generacion de texto conversacional y razonamiento, heredadas del cuerpo objetivo Qwen3-8B.
- Decodificacion especulativa con aceptacion de 2,6-3,8 tokens por paso, lo que acelera la generacion frente a la decodificacion autoregresiva estandar.
- Modo thinking de Qwen3 (activado por defecto en la plantilla de chat): la model card advierte que reduce el throughput alrededor de un 17% porque el texto de cadena de razonamiento es mas dificil de predecir para la cabeza borrador.
- Ajuste del presupuesto del arbol por llamada mediante `num_assistant_tokens` (por ejemplo, 16 en lugar de 26).
- Idiomas: no se documenta una lista oficial; las pruebas de throughput incluyen prompts en ingles y coreano.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision ni audio especificas de este paquete (dependerian del modelo base Qwen3-8B, no del wrapper EAGLE-3).

## Casos de uso

- Aceleracion de inferencia de Qwen3-8B en NPU Mobilint: el caso principal; se despliega sobre `aries-rb` para reducir el numero de llamadas al cuerpo objetivo y aumentar el throughput de decodificacion (8,5-10,1 tok/s medidos en una tarjeta ARIES).
- Servicio de chat conversacional de baja concurrencia: con batch 1 y contexto de 4096 tokens, encaja en asistentes interactivos donde la latencia por token importa mas que el throughput agregado.
- Generacion con thinking desactivado: para cargas donde prima la velocidad, desactivar el modo thinking y usar `depth=4` mantiene la mejor configuracion del arbol y evita la caida del 17% de throughput.
- Ajuste fino del arbol por carga de trabajo: permite sobrescribir `num_assistant_tokens` por llamada (por ejemplo, 16) para adaptar el equilibrio entre velocidad y aceptacion segun el tipo de prompt.
- Despliegue en ingles y coreano: los datos de aceptacion cubren ambos idiomas, por lo que es adecuado para aplicaciones en esos mercados sobre hardware Mobilint.
- Prototipado de decodificacion especulativa en produccion: sirve como referencia de configuracion de arbol EAGLE-3 (top_k, depth, num_assistant_tokens) para equipos que evaluen tecnicas de aceleracion sobre NPU.

## Benchmarks y rendimiento

La model card no publica benchmarks de calidad (MMLU, HumanEval, GSM8K). Si incluye mediciones de throughput de decodificacion en una sola tarjeta ARIES, greedy, 256 tokens de salida, promediadas sobre cuatro prompts en ingles y coreano:

| Configuracion | Thinking on | Thinking off |
|---|---|---|
| `depth=4`, `num_assistant_tokens=26` (por defecto) | 8,5 tok/s | 10,1 tok/s |

| Metrica | Valor |
|---|---|
| Aceptacion (tokens por paso, incluyendo el token propio del modelo base) | 2,6-3,8 segun idioma y modo thinking |
| Efecto de `top_k` en rango 5-8 | ±0,7% (practicamente nulo) |
| `depth=6` frente a `depth=4` | 6-14% mas lento |
| Thinking on frente a thinking off | ~17% menos throughput |
| `depth=3` con `num_assistant_tokens=16` (thinking on) | ~4% mas rapido que el valor por defecto |

Estos datos proceden de un unico host y un unico conjunto de prompts; el propio autor los califica de indicativos, no de especificacion.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint ARIES, dispositivo `aries-rb`, modo `single` (un nucleo por grafo), batch 1.
- VRAM estimada: no disponible (el paquete esta compilado para NPU, no para GPU; el repo ocupa 41,0 GB).
- GPU recomendadas: no aplica; el modelo no esta pensado para inferencia en GPU convencional (A100, H100, RTX 4090).
- Cabe en GPU consumer: no disponible; el formato `.mxq` y la dependencia de `mblt-model-zoo` impiden su uso fuera de la pila de Mobilint.
- Opciones de despliegue: `mblt-model-zoo` con el extra de transformers (`pip install "mblt_model_zoo[transformers]"`), cargando con `AutoModelForCausalLM.from_pretrained(..., trust_remote_code=True)`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 8,5 tok/s con thinking on y 10,1 tok/s con thinking off en una tarjeta ARIES, greedy, 256 tokens de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EAGLE3-Qwen3-8B (Mobilint) | 1.244.843.648 en safetensors (cuerpo Qwen3-8B aparte en `.mxq`) | 4096 | Decodificacion especulativa EAGLE-3 compilada para NPU ARIES | Apache 2.0 | Hugging Face, requiere `mblt-model-zoo` y hardware Mobilint |
| Qwen/Qwen3-8B | 8B | No disponible en esta ficha (modelo base) | Transformer denso con modo thinking | Apache 2.0 | Hugging Face, amplio soporte (transformers, vLLM, llama.cpp) |
| Version EAGLE-3 de 4B citada por el autor | No disponible | No disponible | EAGLE-3 con `depth=6` como valor por defecto | No disponible | No disponible |

La comparativa con alternativas EAGLE-3 para otros modelos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el cuerpo objetivo Qwen3-8B compilado y la pila `mblt-model-zoo`; sin hardware Mobilint ARIES no es utilizable.
- Contexto limitado a 4096 tokens en el paquete compilado, muy por debajo de lo que suele ofrecer Qwen3-8B en otras distribuciones.
- Batch fijo de 1 y modo `single`; no esta disenado para servir alta concurrencia.
- El modo thinking reduce el throughput ~17%; conviene desactivarlo o usar `depth=3` con `num_assistant_tokens=16` si prima la velocidad.
- Los datos de throughput y aceptacion provienen de un unico host y conjunto de prompts; pueden no reproducirse en otros entornos.
- Riesgo de alucinacion y sesgos: heredados de Qwen3-8B; la model card no documenta evaluaciones de sesgo ni de seguridad para este paquete.
- Idiomas: no se publica lista oficial; solo se confirman pruebas en ingles y coreano.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia de la pila propietaria de Mobilint y de los ficheros `.mxq` condiciona la portabilidad.
- No se documentan capacidades de tool calling, agentes o vision especificas de este paquete.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/EAGLE3-Qwen3-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-8B/blob/main/LICENSE
- Repositorio `mblt-model-zoo`: https://github.com/mobilint/mblt-model-zoo
- Web de Mobilint: https://mobilint.com
