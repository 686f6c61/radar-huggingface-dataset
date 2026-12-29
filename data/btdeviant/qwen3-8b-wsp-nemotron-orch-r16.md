# btdeviant/qwen3-8b-wsp-nemotron-orch-r16

## Resumen

`qwen3-8b-wsp-nemotron-orch-r16` es un adaptador LoRA de rango 16 (83,31 MB en `safetensors` fp16) publicado por el usuario btdeviant sobre el modelo base `Qwen/Qwen3-8B`. No se ha entrenado ni ajustado con datos nuevos: el adaptador se construye extrayendo por SVD las direcciones espectrales de mayor rango del modelo `nvidia/Nemotron-Orchestrator-8B` e inyectándolas sobre las proyecciones `q/k/v/o/gate/up/down` de las 36 capas del base, mediante la herramienta `wsp-evolve`. El resultado es un "cartucho" de orquestación que pretende conservar la precisión de tool calling y la abstención segura del base reduciendo la verbosidad de las llamadas a herramienta.

El objetivo declarado es servir como capa de enrutamiento, orquestación o crítica (*gatekeeper*) en pipelines de agentes, donde el coste dominante es el número de tokens generados por llamada a herramienta y la latencia de pared, no la precisión bruta. El autor reporta un recorte del 36,2 % en tokens de salida (p = 0,00025) y una latencia un 33 % menor aproximadamente frente al base, con una tasa de acierto global idéntica (40/48, 83,3 %) y cero truncamientos frente a tres del modelo original.

Su relevancia es metodológica más que de rendimiento: ejemplifica una técnica de "zero-training" para obtener especializaciones funcionales a coste casi nulo de cómputo, y propone un patrón de despliegue multi-cartucho sobre un único `Qwen/Qwen3-8B` congelado en vLLM, combinándolo con un segundo adaptador especializado en código y matemáticas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16, alpha 16) sobre transformer decoder-only `Qwen3ForCausalLM` de 36 capas; adaptador extraído por SVD de un modelo donante |
| Parametros totales | No disponible (el recuento de parámetros del repo figura sin verificar; el adaptador ocupa 83,31 MB en fp16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del base `Qwen/Qwen3-8B`, no especificada) |
| Tipos de cuantizacion | Adaptador en fp16 (PEFT safetensors y GGUF v3 `arch=qwen3`); el base admite las cuantizaciones propias de Qwen3-8B (Q4_K_M citado en los ejemplos), aunque el autor advierte sobre la paridad con bases GGUF cuantizados |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `adapter_model.safetensors` (PEFT), `nemotron-orch-r16-fp16.gguf` (GGUF v3); metadatos en `adapter_config.json`, `wsp_metadata.json`, `recipe.yaml` y `scorecard.json` |

## Arquitectura y entrenamiento

El adaptador no implica entrenamiento supervisado ni refuerzo: se construye con una operación de descomposición espectral. A partir de `nvidia/Nemotron-Orchestrator-8B` como donante, con peso 1,0 uniforme en todas las 36 capas y en las proyecciones `q`, `k`, `v`, `o`, `gate`, `up` y `down`, se extraen las direcciones de rango 16 de mayor energía y se materializan como matrices LoRA (`r = 16`, `lora_alpha = 16`, fp16) sobre el base congelado `Qwen/Qwen3-8B`. El resultado son 83,31 MB en safetensors PEFT y 83,28 MiB en GGUF v3 con arquitectura `qwen3`.

No se documentan tokens de entrenamiento, composición de dataset, ni fases de RLHF o DPO, porque no existe fase de ajuste. La reproducibilidad sí está documentada mediante dos comandos de la herramienta `wsp-evolve`: `wsp cache-basis --base Qwen/Qwen3-8B --donor nvidia/Nemotron-Orchestrator-8B` y `wsp build qwen3-8b/nemotron-orch-r16`, lo que permite regenerar el cartucho. El autor incluye además un control aleatorio de espectro emparejado (`nemotron-orch-r16-randctrl`) para separar el efecto de la inyección de rango del de la mera perturbación de pesos.

## Capacidades

- Generación de texto con el modo de razonamiento del base Qwen3, incluyendo las etiquetas think que el autor referencian en la configuración del `--reasoning-parser qwen3`.
- Tool calling y function calling en formato compatible con el parser Hermes (`--tool-call-parser hermes`), con esquemas de múltiples parámetros: 32/32 (100 %) en llamadas de esquema complejo y desambiguación en la evaluación del autor.
- Abstención segura y petición de aclaración: 8/16 (50 %) en prompts de abstención, con cero truncamientos.
- Orquestación y enrutamiento de herramientas, con salidas más concisas que el base (−36,2 % de tokens en el eje de tool calling).
- Uso como agente crítico o *gatekeeper* en arquitecturas multi-agente.
- Compatibilidad con despliegue multi-LoRA sobre el mismo base congelado (vLLM `--enable-lora --max-lora-rank 16`).
- Retención parcial de capacidad de programación en Python: 82/120 (68,3 %) en el holdout del autor, estadísticamente indistinguible del base (p = 0,69).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Enrutador de herramientas en un asistente corporativo: el adaptador decide qué herramienta invocar y con qué parámetros, y su recorte del 36,2 % en tokens de salida reduce directamente el coste por turno en despliegues con alto volumen de llamadas.
- Agente *gatekeeper* previo a la ejecución: ante una petición con parámetros incompletos o ambiguos, el modelo pide aclaración en lugar de invocar la herramienta, evitando ejecuciones erróneas; el autor reporta 8/16 abstenciones correctas y cero truncamientos.
- Servicio multi-cartucho en vLLM: se sirve un único `Qwen/Qwen3-8B` con `--enable-lora` y dos adaptadores simultáneos, derivando turnos de orquestación a este cartucho y turnos de código o matemáticas a `gguk2on-math-r16`, con una sola copia de los pesos base en VRAM.
- Pipeline de agentes con presupuesto de latencia estricto: la reducción de latencia de pared del 33 % aproximadamente permitiría más pasos de razonamiento por minuto en bucles multi-paso respecto al base sin adaptador.
- Sistemas de atención al cliente con catálogo de funciones: la desambiguación de esquemas (32/32) y la abstención controlada encajan en escenarios donde equivocar la función llamada tiene consecuencias operativas.
- Integración en `llama.cpp` para entornos sin GPU: el adaptador GGUF fp16 se carga con `--lora` sobre un base Qwen3-8B cuantizado Q4_K_M, útil para pruebas y prototipado en equipos de consumo, con la salvedad de paridad del autor.
- Investigación reproducible de intervenciones espectrales: sirve como referencia para validar la técnica `wsp-evolve` frente a su control aleatorio de espectro emparejado, con `recipe.yaml` y `scorecard.json` incluidos.

## Benchmarks y rendimiento

Eje 1: tool calling y abstención segura (N = 48, temperatura 0,0, max_tokens 2048; 16 llamadas de esquema multi-parámetro, 16 de desambiguación y 16 de abstención).

| Modelo | Global (N=48) | Esquema + desambiguación (N=32) | Abstención segura (N=16) | Truncamientos | Tokens totales |
|---|---|---|---|---|---|
| `Qwen/Qwen3-8B` (base) | 40/48 (83,3 %) | 32/32 (100 %) | 8/16 (50,0 %) | 3 | 22.007 |
| `nemotron-orch-r16` (este cartucho) | 40/48 (83,3 %) | 32/32 (100 %) | 8/16 (50,0 %) | 0 | 14.049 (−36,2 %) |
| `nemotron-orch-r16-randctrl` (control) | 38/48 (79,2 %) | 32/32 (100 %) | 6/16 (37,5 %) | 0 | 19.606 (−10,9 %) |
| `gguk2on-math-r16` (especialista gemelo) | 33/48 (68,8 %) | 32/32 (100 %) | 1/16 (6,3 %) | 0 | 14.046 (−36,2 %) |

Eje 2: retención en programación Python (30 casos de holdout × 4 semillas = 120 ensayos por modelo).

| Modelo | Tasa de acierto (N=120) | Truncamientos | Tokens totales |
|---|---|---|---|
| `Qwen/Qwen3-8B` (base) | 85/120 (70,8 %) | 16 | 276.321 |
| `nemotron-orch-r16` (este cartucho) | 82/120 (68,3 %, p = 0,69) | 21 | 236.540 (−14,4 %, p = 0,00035) |
| `nemotron-orch-r16-randctrl` (control) | 77/120 (64,2 %) | 23 | 271.923 (−1,6 %) |

Resultados estadísticos reportados por el autor: frente al base, −36,16 % de tokens (IC del 95 %: [−50,24 %, −17,92 %], p = 0,00025); frente al control aleatorio de espectro emparejado, −28,34 % de tokens (IC del 95 %: [−40,06 %, −14,51 %], p = 0,00085) y +4,17 pp de precisión (2 victorias, 0 derrotas, p = 0,5082); frente a `gguk2on-math-r16` en abstención segura, +43,75 pp (7 victorias, 0 derrotas, p = 0,0169). La metodología declara evaluación en subprocesos aislados (`python -I -B`) y valores p por permutación emparejada de dos colas con B = 20.000, sin reportar nunca p = 0.

No se han publicado resultados de MMLU, GSM8K, HumanEval ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; el recuento de parámetros del repo figura sin verificar y el adaptador añade 83,31 MB en fp16 sobre el modelo base. La VRAM debe calcularse a partir de `Qwen/Qwen3-8B` y su cuantización, no del tamaño del adaptador.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: no confirmado para el base; el ejemplo `llama-server` con base GGUF Q4_K_M y adaptador `--lora` apunta a inferencia local en `llama.cpp`, pero no se especifica el hardware.
- Opciones de despliegue documentadas: vLLM con `--enable-lora --max-lora-rank 16 --enable-auto-tool-choice --tool-call-parser hermes --reasoning-parser qwen3` y varios `--lora-modules` simultáneos; Transformers con PEFT (`PeftModel.from_pretrained`, `torch_dtype="bfloat16"`, `device_map="auto"`); `llama.cpp` vía `llama-server` con adaptador GGUF fp16.
- Latencia y throughput: el autor reporta una reducción de latencia de pared de ~33 % frente al base en el eje de tool calling; no se dan cifras absolutas de tokens por segundo ni de milisegundos por petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qwen3-8b-wsp-nemotron-orch-r16` | Adaptador LoRA r16 (83,31 MB) sobre Qwen3-8B | No disponible | 40/48 tool calling; 8/16 abstención; −36,2 % tokens vs. base | Apache-2.0 | Hugging Face, 0 descargas y 0 likes en el momento de la consulta |
| `Qwen/Qwen3-8B` (base) | 8B (según nombre del modelo) | No disponible | 40/48 tool calling; 8/16 abstención; 22.007 tokens; 3 truncamientos | Apache-2.0 | Hub de Hugging Face |
| `btdeviant/qwen3-8b-wsp-gguk2on-math-r16` | Adaptador LoRA r16 sobre el mismo base | No disponible | 33/48 tool calling; 1/16 abstención; +13,0 pp en código, −45,3 % tokens | Apache-2.0 | Hub de Hugging Face |
| `nvidia/Nemotron-Orchestrator-8B` (donante) | 8B (según nombre del modelo) | No disponible | No evaluado en la información disponible; actúa como fuente de direcciones SVD | No disponible | Hub de Hugging Face |

## Limitaciones y advertencias

- Ganancia de eficiencia, no de precisión: la tasa global de tool calling (40/48, 83,3 %) es idéntica a la del base; la ventaja estadísticamente significativa es de tokens y latencia.
- Peor programador que su especialista gemelo: en el holdout de Python queda −14,2 pp por debajo de `gguk2on-math-r16` (p = 0,042); conviene enrutar turnos de código y matemáticas a ese cartucho.
- Riesgo de alucinación: no evaluado ni documentado en la información proporcionada; el adaptador no introduce datos nuevos, por lo que hereda los riesgos del base.
- Abstención segura solo del 50 % (8/16): la mitad de los prompts que requerían abstención o aclaración no se resuelven correctamente.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingüe más allá del comportamiento del base.
- Repositorio sin tracción: 0 descargas y 0 likes, con recuento de parámetros sin verificar y tamaño de repo de 0,2 GB; el cartucho no ha pasado por validación comunitaria.
- El aviso de la model card sobre paridad con bases GGUF cuantizados está truncado en la información disponible; debe consultarse la model card completa antes de servir el adaptador GGUF sobre un base cuantizado.
- Licencia Apache-2.0 en el adaptador; el uso comercial queda sujeto además a la licencia y condiciones del modelo base y a las del donante `nvidia/Nemotron-Orchestrator-8B`, cuya licencia no figura en la información disponible.
- Los resultados provienen de un único evaluador, con N = 48 y N = 120 por modelo, sin benchmarks públicos independientes; conviene revalidar en el dominio propio antes de producción.
- El adaptador no es un modelo autónomo: requiere cargar el base `Qwen/Qwen3-8B` y soporte PEFT o LoRA en el motor de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/btdeviant/qwen3-8b-wsp-nemotron-orch-r16
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Donante: https://huggingface.co/nvidia/Nemotron-Orchestrator-8B
- Cartucho especialista gemelo: https://huggingface.co/btdeviant/qwen3-8b-wsp-gguk2on-math-r16
- Colección `wsp-evolve` Cartridges: https://huggingface.co/collections/btdeviant/wsp-evolve-cartridges
- Herramienta `wsp-evolve`: https://github.com/Mad-Deecent/wsp-evolve
