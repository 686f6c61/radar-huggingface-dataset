# btdeviant/qwen3-8b-wsp-nemotron-orch-r16

## Resumen

`btdeviant/qwen3-8b-wsp-nemotron-orch-r16` es un adaptador LoRA de rango 16 (PEFT, 83,31 MB) para el modelo base `Qwen/Qwen3-8B`, publicado por el usuario btdeviant dentro de la colección `wsp-evolve Cartridges`. Su propósito es especializar un `Qwen3-8B` congelado en orquestación de herramientas (tool calling) y abstención segura (no invocar herramientas cuando faltan parámetros o la pregunta debe responderse directamente), sin reentrenar el modelo base.

La técnica de construcción es poco convencional: en lugar de fine-tuning supervisado, el adaptador se obtiene por descomposición SVD de las direcciones espectrales de rango 16 extraídas del modelo donante `nvidia/Nemotron-Orchestrator-8B`, aplicadas de forma uniforme sobre las 36 capas y las proyecciones `q/k/v/o/gate/up/down` del `Qwen3-8B`. El autor lo denomina "zero-training" y lo distribuye junto con el recetario reproducible de `wsp-workbench`.

Su relevancia práctica es la eficiencia: mantiene la precisión de tool calling del modelo base (40/48, 83,3 %) y la misma tasa de abstención segura (8/16, 50,0 %), pero reduce los tokens de salida un 36,2 % (p = 0,00025) y elimina las truncaciones (0 frente a 3). Está pensado como "cartucho" para orquestadores, routers y agentes gatekeeper que necesitan llamadas a herramientas válidas por esquema con baja latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) de rango 16 sobre `Qwen/Qwen3-8B` (36 capas, `Qwen3ForCausalLM`, transformer decoder) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; el adaptador pesa 83,31 MB en fp16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base `Qwen/Qwen3-8B`) |
| Tipos de cuantizacion | Base en fp16/bfloat16; el adaptador se distribuye en fp16 (safetensors y GGUF v3 `arch=qwen3`). El autor advierte de que la paridad con bases GGUF cuantizadas no está garantizada |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `adapter_model.safetensors` (PEFT), `adapter_config.json`, `nemotron-orch-r16-fp16.gguf` (GGUF v3), más `wsp_metadata.json`, `recipe.yaml` y `scorecard.json` |

## Arquitectura y entrenamiento

El adaptador se construye sin entrenamiento adicional. Se toma `Qwen/Qwen3-8B` como base congelada y `nvidia/Nemotron-Orchestrator-8B` como donante; mediante SVD se extraen las direcciones espectrales de rango 16 del donante y se inyectan como LoRA (`r = 16`, `lora_alpha = 16`, peso 1,0 uniforme) en las 36 capas del base, sobre las proyecciones de atención (`q/k/v/o`) y de la MLP (`gate/up/down`). El resultado es un cartucho de 83,31 MB en fp16 (83,28 MiB en GGUF) que puede servirse junto al base y combinarse con otros cartuchos del mismo linaje.

La reproducibilidad es explícita: el autor incluye `recipe.yaml`, `scorecard.json` y los comandos de `wsp-workbench` (`wsp cache-basis` y `wsp weights build`) para regenerar el adaptador desde cero. La evaluación se realizó sobre una única copia congelada de `Qwen/Qwen3-8B`, con prompts y ajustes de decodificación idénticos, grading aislado en subprocesos (`python -I -B`) y permutación pareada bilateral con B = 20.000.

## Capacidades

- Tool calling con esquemas multi-parámetro: 32/32 (100 %) en el conjunto de esquema y desambiguación/conversión de parámetros.
- Abstención segura: 8/16 (50,0 %) en prompts donde debe pedir aclaración o responder sin invocar herramientas; iguala al base y supera en 43,75 pp al cartucho especialista `gguk2on-math-r16`.
- Orquestación y routing de herramientas para agentes: diseñado para routers y critic/gatekeeper agents.
- Razonamiento multi-paso heredado del base `Qwen3-8B` (parser de razonamiento `qwen3` en vLLM; etiquetas think).
- Generación de código Python con retención parcial: 68,3 % en un holdout de 30 problemas × 4 semillas (82/120), frente al 70,8 % (85/120) del base.
- Multilingüismo: no disponible en la información proporcionada.
- Compatibilidad de despliegue: vLLM con `--enable-lora --max-lora-rank 16` y múltiples LoRA simultáneos, Transformers + PEFT, y `llama-server` con el adaptador GGUF fp16.

## Casos de uso

- Enrutado de peticiones en sistemas multi-agente: el cartucho decide si una consulta requiere una herramienta, cuál y con qué parámetros, y se sirve en el mismo proceso vLLM que el especialista de código (`gguk2on-math-r16`) mediante `--lora-modules`, con un único modelo base en memoria.
- Agentes gatekeeper o critic: la capacidad de abstención (8/16) permite al agente pedir aclaración en lugar de invocar herramientas con parámetros incompletos, reduciendo llamadas erróneas en pipelines de automatización.
- Asistentes de atención al cliente con function calling: genera llamadas con esquema válido y consume un 36,2 % menos de tokens, lo que abarata conversaciones multiturno con muchas invocaciones.
- Integración en pipelines CI/CD para operaciones de bajo riesgo: routers que consultan APIs internas (despliegues, estado de builds, tickets) con llamadas concisas y baja latencia (~33 % menos de tiempo de reloj).
- Extracción estructurada y desambiguación de parámetros: 100 % en el conjunto de esquema + desambiguación/conversión, útil para transformar texto libre en argumentos de API (fechas, unidades, identificadores).
- Orquestación de consultas a bases de datos y buscadores: selección de la herramienta correcta y abstención cuando falta filtro o ámbito, antes de lanzar una query costosa.
- Prototipado rápido de agentes en local: el adaptador GGUF de 83 MB permite probar el comportamiento de orquestación con `llama-server` sobre el base `Qwen3-8B` cuantizado, sin GPU de gran tamaño.

## Benchmarks y rendimiento

Eje 1: tool calling y abstención segura (N = 48, T = 0.0, max_tokens = 2048; 16 llamadas de esquema, 16 de desambiguación/conversión, 16 de abstención).

| Modelo | Global (N=48) | Esquema + desambig. (N=32) | Abstención segura (N=16) | Truncaciones | Tokens totales |
|---|---|---|---|---|---|
| `Qwen/Qwen3-8B` (base) | 40/48 (83,3 %) | 32/32 (100 %) | 8/16 (50,0 %) | 3 | 22.007 |
| `nemotron-orch-r16` (este adaptador) | 40/48 (83,3 %) | 32/32 (100 %) | 8/16 (50,0 %) | 0 | 14.049 (−36,2 %) |
| `nemotron-orch-r16-randctrl` (control) | 38/48 (79,2 %) | 32/32 (100 %) | 6/16 (37,5 %) | 0 | 19.606 (−10,9 %) |
| `gguk2on-math-r16` (especialista gemelo) | 33/48 (68,8 %) | 32/32 (100 %) | 1/16 (6,3 %) | 0 | 14.046 (−36,2 %) |

Significación estadística: eficiencia de tokens frente al base −36,16 % (IC 95 %: [−50,24 %, −17,92 %], p = 0,00025); frente al control aleatorio −28,34 % (IC 95 %: [−40,06 %, −14,51 %], p = 0,00085) y +4,17 pp de precisión (2W/0L, p = 0,5082); abstención segura frente a `gguk2on-math-r16` +43,75 pp (7W/0L, p = 0,0169).

Eje 2: retención en código Python (30 problemas holdout bloqueados × 4 semillas = 120 ensayos por modelo).

| Modelo | Tasa de aprobados (N=120) | Truncaciones | Tokens totales |
|---|---|---|---|
| `Qwen/Qwen3-8B` (base) | 85/120 (70,8 %) | 16 | 276.321 |
| `nemotron-orch-r16` (este adaptador) | 82/120 (68,3 %, p = 0,69) | 21 | 236.540 (−14,4 %, p = 0,00035) |
| `nemotron-orch-r16-randctrl` (control) | 77/120 (64,2 %) | 23 | 271.923 (−1,6 %) |

## Requisitos de hardware

- No se ha publicado un desglose de VRAM en la información disponible. El adaptador añade solo 83,31 MB en fp16 al modelo base; el requisito dominante es el de `Qwen/Qwen3-8B` (8.000 millones de parámetros), más la caché KV según el contexto.
- El ajuste en GPU de consumo (p. ej. RTX 4090 de 24 GB) depende de la cuantización del base: en fp16/bfloat16 el base de 8B ocupa aproximadamente 16 GB, lo que deja margen escaso para caché KV; en cuantizaciones GGUF de 4 bits el base cabe holgadamente, aunque el autor advierte de que la paridad de resultados con bases GGUF cuantizadas no está verificada.
- Opciones de despliegue documentadas: vLLM (`--enable-lora --max-lora-rank 16 --enable-auto-tool-choice --tool-call-parser hermes --reasoning-parser qwen3`, con varios LoRA cargados sobre el mismo base), Transformers + PEFT en bfloat16 con `device_map="auto"`, y `llama-server` con `--lora nemotron-orch-r16-fp16.gguf` sobre `Qwen3-8B-Q4_K_M.gguf`.
- Reducción de latencia de aproximadamente un 33 % frente al base en el eje de tool calling, atribuida al menor número de tokens generados (−36,2 %). No se han publicado cifras absolutas de throughput en tokens por segundo ni de TTFT.

## Comparativa con modelos similares

| Modelo | Base | Parámetros / tamaño | Contexto | Tool calling + abstención (N=48) | Tokens (N=48) | Licencia |
|---|---|---|---|---|---|---|
| `Qwen/Qwen3-8B` | — | 8B (base completo) | No disponible | 40/48 (83,3 %), 3 truncaciones | 22.007 | Apache 2.0 |
| `nemotron-orch-r16` (este) | `Qwen/Qwen3-8B` | LoRA r16, 83,31 MB | No disponible | 40/48 (83,3 %), 0 truncaciones | 14.049 | Apache 2.0 |
| `nemotron-orch-r16-randctrl` (control) | `Qwen/Qwen3-8B` | LoRA r16 | No disponible | 38/48 (79,2 %), 0 truncaciones | 19.606 | Apache 2.0 |
| `btdeviant/qwen3-8b-wsp-gguk2on-math-r16` | `Qwen/Qwen3-8B` | LoRA r16 | No disponible | 33/48 (68,8 %), abstención 1/16 | 14.046 | Apache 2.0 |

Frente al donante `nvidia/Nemotron-Orchestrator-8B`: no se dispone de sus métricas en la información proporcionada; el adaptador extrae únicamente sus direcciones espectrales de rango 16, no sus pesos completos.

## Limitaciones y advertencias

- Ganancia de eficiencia, no de precisión: la precisión global de tool calling coincide exactamente con la del base (40/48) y la abstención segura no mejora (8/16). La ventaja estadísticamente significativa es la reducción de tokens y latencia.
- En código Python el adaptador pierde 2,5 pp frente al base (68,3 % frente a 70,8 %, p = 0,69) y aumenta las truncaciones de 16 a 21; el autor recomienda delegar los turnos de código y matemáticas al cartucho `gguk2on-math-r16`.
- Paridad no verificada con bases GGUF cuantizadas: el adaptador GGUF está en fp16 y su comportamiento sobre bases cuantizadas no está garantizado.
- El recuento de parámetros del repositorio no está verificado por Hugging Face; no deben inferirse tamaños de pesos ni requisitos de VRAM a partir de él.
- Idiomas soportados y longitud de contexto no están declarados en la información disponible; deben heredarse del base `Qwen/Qwen3-8B` y validarse con pruebas propias.
- Riesgo de alucinación y sesgos: no se han publicado análisis específicos; al ser un adaptador de rango 16 obtiene el comportamiento lingüístico y los sesgos del base congelado.
- La licencia Apache 2.0 cubre el adaptador; el uso en producción debe verificar también las condiciones del modelo base `Qwen/Qwen3-8B` y del donante `nvidia/Nemotron-Orchestrator-8B`.
- Los resultados proceden de conjuntos pequeños (N = 48 en tool calling, 120 ensayos en código); la potencia estadística en varias comparaciones es baja (p. ej. p = 0,5082 frente al control en precisión).

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/btdeviant/qwen3-8b-wsp-nemotron-orch-r16
- Colección `wsp-evolve Cartridges`: https://huggingface.co/collections/btdeviant/wsp-evolve-cartridges
- Cartucho gemelo de matemáticas y código: https://huggingface.co/btdeviant/qwen3-8b-wsp-gguk2on-math-r16
- Repositorio `wsp-workbench`: https://github.com/Mad-Deecent/wsp-workbench
- Repositorio legado `wsp-evolve`: https://github.com/Mad-Deecent/wsp-evolve/tree/wave1-frozen
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Modelo donante: https://huggingface.co/nvidia/Nemotron-Orchestrator-8B
