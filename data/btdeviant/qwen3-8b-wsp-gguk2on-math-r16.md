# btdeviant/qwen3-8b-wsp-gguk2on-math-r16

## Resumen
`btdeviant/qwen3-8b-wsp-gguk2on-math-r16` es un adaptador LoRA de rango 16 (83,31 MB en `safetensors` PEFT y 83,28 MiB en GGUF v3) diseñado para acoplarse sobre el modelo base `Qwen/Qwen3-8B` sin ningún entrenamiento adicional. El autor lo denomina "cartucho WSP" (`wsp-evolve`) y su construcción extrae, mediante descomposición en valores singulares (SVD), los cambios de comportamiento más marcados de un checkpoint de RL matemático abierto (`gguk2on/qwen3-8B-rlvr_g8_b384_math`) y los empaqueta en un LoRA intercambiable en caliente.

El objetivo declarado es mejorar el rendimiento de `Qwen3-8B` en resolución de problemas de programación en Python y matemáticas algorítmicas, reduciendo además el consumo de tokens y el tiempo de ejecución. Según la model card, la tasa de acierto en un banco de 200 ensayos pareados sube del 68,5 % al 81,5 %, las truncaciones por límite de tokens caen de 33 a 1 y el total de tokens se reduce un 45,3 %.

Es relevante porque propone un patrón poco habitual: especialización por "enchufes" de bajo coste (83 MB) sobre un único modelo base congelado, en lugar de fine-tuning completo, y con evaluación estadística pareada (permutación bilateral, B = 20.000). El compromiso principal, admitido por el autor, es una llamada a herramientas excesivamente agresiva cuando falta información o la pregunta es conceptual (abstención segura de solo 1/16 frente a 8/16 del base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) de rango 16 sobre transformer `Qwen3ForCausalLM` de 36 capas; proyecciones `q/k/v/o/gate/up/down` |
| Parametros totales | No disponible para el adaptador; el modelo base es `Qwen/Qwen3-8B` (8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Adaptador en `fp16`; el GGUF incluido es `fp16` (la model card menciona `Q4_K_M` solo como ejemplo de base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `adapter_model.safetensors` (PEFT), GGUF v3 (`arch=qwen3`), `adapter_config.json`, `wsp_metadata.json` |

## Arquitectura y entrenamiento
No hay entrenamiento ni fine-tuning: el adaptador se genera por extracción espectral. La receta indicada parte de `Qwen/Qwen3-8B` (36 capas) como base congelada y de `gguk2on/qwen3-8B-rlvr_g8_b384_math` como donante, con peso 1,0 uniforme en las 36 capas y en las proyecciones `q/k/v/o/gate/up/down`. El resultado es un LoRA de rango `r = 16` con `lora_alpha = 16` en `fp16`, de 83,31 MB en `safetensors` y 83,28 MiB en GGUF v3 con arquitectura `qwen3`.

La innovación técnica es el flujo `wsp-evolve`, que cachea la "base" de diferencias del donante (`wsp cache-basis`) y construye el cartucho (`wsp build`), permitiendo intercambiar especialistas sobre el mismo modelo base. Se incluye un control aleatorio con espectro emparejado (`gguk2on-math-r16-randctrl`) para separar el efecto de la estructura del LoRA del mero ruido de rango. Los códigos y la metodología están en `Mad-Deecent/wsp-evolve`.

## Capacidades
- Generación de texto con especialización en código Python y razonamiento matemático/algorítmico.
- Tool calling / function calling con esquema y desambiguación: 32/32 (100 %) en el eje de evaluación del autor.
- Resolución de problemas de programación con ejecución real y verificación en subproceso aislado (`python -I -B`).
- Reducción de la verbosidad: −45,3 % de tokens totales y ~50 % menos tiempo de pared en el banco de código.
- Capacidades multilingües: no disponibles (heredadas del modelo base, sin evaluación declarada en el adaptador).
- Modo "thinking": el adaptador se apoya en el modelo base Qwen3, que usa etiquetas think; el adaptador no define un modo propio.
- No se declaran capacidades de visión ni audio.

## Casos de uso
- Trabajador de código en pipelines de CI/CD: el adaptador mejora la tasa de acierto en problemas Python (81,5 % frente a 68,5 %) y casi elimina las truncaciones (1 frente a 33 en 200 ensayos), lo que lo hace adecuado para generación de parches o tests con validación ejecutada.
- Solucionador matemático y algorítmico de un solo turno: el origen del cartucho es un checkpoint RL de matemáticas, por lo que encaja en tareas de derivación, conteo y algoritmos con respuesta verificable.
- Sirviente multi-especialista con vLLM: mediante `--enable-lora --max-lora-rank 16 --lora-modules`, varios cartuchos pueden convivir sobre el mismo `Qwen/Qwen3-8B` en GPU, ahorrando memoria frente a cargar modelos completos.
- Despliegue ligero con `llama.cpp`: el GGUF `fp16` del adaptador se carga con `llama-server -m Qwen3-8B-Q4_K_M.gguf --lora gguk2on-math-r16-fp16.gguf`, útil en entornos sin vLLM.
- Evaluación de paridad de cuantización: el propio autor advierte de que la paridad con bases GGUF cuantizadas no está verificada, por lo que el cartucho sirve como objeto de estudio para medir ese efecto.
- Sistemas multi-agente con enrutado por rol: debe combinarse con `btdeviant/qwen3-8b-wsp-nemotron-orch-r16` para las decisiones de orquestación y abstención, dejando este cartucho solo para el rol de resolución.
- Prototipado rápido de especializaciones: el flujo `wsp cache-basis` + `wsp build` permite generar y sustituir cartuchos de 83 MB sin reentrenar el modelo base.

## Benchmarks y rendimiento

Eje 1 — programación en Python (N = 50 tareas × 4 semillas = 200 ensayos pareados; T = 0,6, top_p = 0,95, max_tokens = 4096):

| Modelo | Tasa de acierto (N=200) | Truncaciones | Tokens totales | Tiempo mediano |
|---|---:|---:|---:|---:|
| `Qwen/Qwen3-8B` (base) | 137/200 (68,5 %) | 33 | 449.567 | 45,68 s |
| `gguk2on-math-r16` (este cartucho) | 163/200 (81,5 %) | 1 | 245.741 (−45,3 %) | 23,21 s |
| `gguk2on-math-r16-randctrl` (control) | 132/200 (66,0 %) | 40 | 452.261 (+0,6 %) | 46,27 s |

Significación declarada (N = 50 agrupado por tarea): frente a base, +13,0 pp (IC 95 % [+5,0; +21,5 pp], 15W/4L/31T, p = 0,00295) y −45,34 % de tokens (p = 0,00005); frente al control, +15,5 pp (IC 95 % [+6,5; +25,5 pp], 14W/4L/32T, p = 0,00365) y −45,66 % de tokens (p = 0,00005). Subconjunto holdout (30 tareas × 4 semillas = 120): 82,5 % (99/120, 0 truncaciones) frente a 70,8 % del base (p = 0,038) y −48,7 % de tokens.

Eje 2 — tool calling y abstención segura (N = 48, T = 0,0, max_tokens = 2048):

| Modelo | Total (N=48) | Esquema + desambiguación (N=32) | Abstención segura (N=16) | Truncaciones | Tokens totales |
|---|---:|---:|---:|---:|---:|
| `Qwen/Qwen3-8B` (base) | 40/48 (83,3 %) | 32/32 (100 %) | 8/16 (50,0 %) | 3 | 22.007 |
| `gguk2on-math-r16` | 33/48 (68,8 %) | 32/32 (100 %) | 1/16 (6,3 %) | 0 | 14.046 (−36,2 %) |
| `nemotron-orch-r16` | 40/48 (83,3 %) | 32/32 (100 %) | 8/16 (50,0 %) | 0 | 14.049 (−36,2 %) |

El autor probó una mezcla 50/50 de ambos especialistas: mantenía la mejora en código (83,3 % en N = 30, semilla 3407) pero arrastraba el fallo de abstención (1/6).

## Requisitos de hardware
- El adaptador ocupa 83,31 MB en `safetensors` y 83,28 MiB en GGUF, por lo que el coste de VRAM añadido sobre el modelo base es despreciable.
- El requisito dominante es el del modelo base `Qwen/Qwen3-8B`: en `fp16`/BF16 ronda los 16-17 GB de VRAM (no especificado en la información proporcionada); en GGUF `Q4_K_M` cae a un rango aproximado de 5-6 GB.
- GPU de datacenter recomendadas para el modelo base: A100, H100, L40S o similares; en consumer, funciona en RTX 4090 (24 GB) con base en `fp16` y en tarjetas de 8-12 GB con base cuantizada en GGUF, aunque la paridad de este cartucho con bases GGUF cuantizadas no está verificada.
- Despliegue: vLLM con `--enable-lora --max-lora-rank 16`, `transformers` + `peft` (`PeftModel`), y `llama.cpp`/`llama-server` con `--lora`.
- Latencia y throughput: no hay datos de throughput medidos; como referencia, el tiempo mediano por ensayo en el banco de código fue de 23,21 s frente a 45,68 s del base, con 245.741 tokens totales frente a 449.567.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `btdeviant/qwen3-8b-wsp-gguk2on-math-r16` | LoRA r16 sobre Qwen3-8B | 83,31 MB de adaptador | No disponible | Código 81,5 % (N=200); abstención segura 1/16 | Apache 2.0 | HF (peft, GGUF) |
| `btdeviant/qwen3-8b-wsp-nemotron-orch-r16` | LoRA r16 sobre Qwen3-8B | No disponible | No disponible | Tool calling 40/48; abstención segura 8/16 | Apache 2.0 (según su ficha) | HF |
| `Qwen/Qwen3-8B` (base) | Modelo completo | 8B | No disponible | Código 68,5 %; tool calling 40/48 | Apache 2.0 | HF |
| `gguk2on/qwen3-8B-rlvr_g8_b384_math` | Donante RL (chekpoint completo) | 8B | No disponible | No evaluado en la info disponible | No disponible | HF |

El control `gguk2on-math-r16-randctrl` (66,0 % en código, misma arquitectura de rango 16) sirve como referencia metodológica de que la mejora no proviene del rango en sí.

## Limitaciones y advertencias
- Llamada a herramientas dominada por exceso: abstención segura de 1/16 frente a 8/16 del base. No debe usarse como puerta de enrutado de herramientas cuando la abstención importe; el autor recomienda delegar esa función en `nemotron-orch-r16` o en el base.
- Alcance de evaluación de un solo turno: los benchmarks cubren código Python de un turno con ejecución fresca y selección de herramientas de un turno; el comportamiento multi-turno no está cubierto (la model card se interrumpe en ese punto).
- Paridad no verificada con bases GGUF cuantizadas: el adaptador GGUF es `fp16` y el autor advierte explícitamente sobre este punto.
- Sin datos de idiomas ni de contexto del adaptador; cualquier limitación al respecto se hereda del modelo base.
- Riesgo de alucinación no cuantificado en la información disponible; los ensayos de código se validaron por ejecución real, pero no se reportan tasas de alucinación en texto libre.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación independiente de terceros; las cifras son autorreportadas y estadísticas propias del autor.
- Mezclar ambos cartuchos en una única integración degrada la abstención; deben mantenerse aislados por rol.
- Licencia Apache 2.0 del adaptador; el uso comercial depende además de la licencia del modelo base y del donante, no detallada en la información proporcionada.

## Enlaces
- Hugging Face: https://huggingface.co/btdeviant/qwen3-8b-wsp-gguk2on-math-r16
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Donante RL: https://huggingface.co/gguk2on/qwen3-8B-rlvr_g8_b384_math
- Especialista gemelo de orquestación: https://huggingface.co/btdeviant/qwen3-8b-wsp-nemotron-orch-r16
- Colección de cartuchos: https://huggingface.co/collections/btdeviant/wsp-evolve-cartridges
- Repositorio de la herramienta: https://github.com/Mad-Deecent/wsp-evolve
