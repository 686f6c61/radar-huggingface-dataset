# mantrakp/Ardia-Swift-Qwen4-35B-A3B-Browser

## Resumen
Ardia-Swift-Qwen4-35B-A3B-Browser (Wave 45) es un adaptador LoRA entrenado mediante GRPO on-policy multi-turno sobre el modelo base ukisai/Swift-Qwen4-35B-A3B, un VLM MoE de 35B parametros totales y 3B activos. Lo desarrolla el usuario mantrakp y esta orientado a automatizacion de navegador web de largo horizonte en entornos reales, integrandose con el harness Ardia Browser y el servidor MCP persistente `ardia mcp`.

El adaptador se distribuye en dos formatos: pesos PEFT LoRA en safetensors para transformers/peft/vLLM, y un LoRA GGUF de 71 MB listo para usar con `llama-server` sobre el GGUF cuantizado del modelo base. La relevancia practica reside en que demuestra que un adaptador pequeno (r=32, alpha=64) puede llevar a un modelo de 3B activos a un rendimiento competitivo en tareas agenticas de navegador, con un coste estimado de 0,077 USD por tarea frente a 8,87 USD de una referencia propietaria.

El pipeline declarado es image-text-to-text, por lo que hereda capacidades de vision del modelo base, necesarias para interpretar capturas de pantalla durante la navegacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA PEFT sobre VLM MoE (Qwen4 35B-A3B); r=32, lora_alpha=64, lora_dropout=0.0 |
| Parametros totales | 35B (modelo base); el adaptador LoRA es de 71 MB en GGUF |
| Parametros activos | 3B (MoE del modelo base) |
| Longitud de contexto | No disponible en la ficha; el ejemplo de despliegue usa `-c 65536` (64K) con flash-attn |
| Tipos de cuantizacion | El adaptador se ofrece como LoRA GGUF (71 MB); el modelo base dispone de GGUF Q4_K_M y mmproj-BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (LoRA para llama.cpp) |

## Arquitectura y entrenamiento
El adaptador es un LoRA de rango 32 y alpha 64 aplicado sobre las proyecciones `v_proj`, `o_proj`, `out_proj` y sobre las proyecciones del experto compartido (`shared_expert.gate_proj`, `shared_expert.up_proj`, `shared_expert.down_proj`) del modelo base MoE. El entrenamiento se realizo con GRPO on-policy multi-turno en 178 pasos de optimizacion sobre 708 trayectorias multi-turno durante la Wave 45, con un `final_kl_ema` de 0,00885 y un pico de VRAM de 39,74 GB.

Las recompensas combinan un juez VLM de pesos abiertos (Gemma 4 26B-A4B-it) con verificadores programaticos deterministas que comprueban persistencia de ficheros, completitud de esquema y ausencia de fabricacion (grounding). Los datos de entrenamiento son tareas web clean-room sin solapamiento con BU_Bench_V2 ni Odysseys2, lo que reduce el riesgo de contaminacion de benchmark.

## Capacidades
- Automatizacion de navegador web de largo horizonte mediante el harness Ardia Browser y el servidor MCP `ardia mcp` (`browser_repl`, `browser_act`, `display()` inline, I/O de ficheros en workspace sandbox, autoguardado de estado REPL).
- Soporte de razonamiento multi-paso y trayectorias largas (hasta 166 pasos observados en tareas completadas).
- Capacidades de vision heredadas del modelo base (pipeline image-text-to-text), necesarias para interpretar capturas de pantalla.
- Tool calling y function calling a traves de la interfaz MCP expuesta por el harness.
- Capacidades multilingues: no disponible en la informacion.
- Modo thinking: no disponible en la informacion.

## Casos de uso
- Extraccion de datos web estructurados: el modelo puede navegar sitios, rellenar formularios y persistir resultados en ficheros del workspace sandbox, con verificadores programaticos que garantizan completitud de esquema.
- Automatizacion de flujos de compra o reserva multi-paso: las trayectorias de hasta 166 pasos observadas en el benchmark indican capacidad para tareas de largo horizonte con estado persistente entre pasos.
- Monitorizacion de portales publicos: el autoguardado de estado REPL y la capacidad de reanudar permiten ejecutar tareas periodicas sobre sitios con sesiones largas.
- Agente de investigacion web: combina vision (capturas) y tool calling MCP para recopilar informacion de multiples fuentes y consolidarla en ficheros.
- Testing end-to-end de aplicaciones web: el modelo puede ejecutar flujos de usuario reales sobre un navegador controlado y verificar resultados contra esquemas predefinidos.
- Despliegue local en GPU de 24 GB: con `--n-cpu-moe 30 -c 49152 -np 1` el adaptador puede ejecutarse en RTX 4090 o L4, adecuado para entornos con requisitos de privacidad o coste.

## Benchmarks y rendimiento

| Modelo / Run | Eval Slice | Weighted Score | Strict 100% | Coste / tarea |
|---|---|---|---|---|
| Ardia-Swift-Qwen4-35B-A3B-Browser (Wave 45) | BU_Bench_V2 (bu2-001..010, 10 tareas) | 83,00% | 6/10 (60%) | 0,077 USD (Colab G4) |
| Ardia-Swift-Qwen4-35B-A3B-Browser (Wave 45) | BU_ODYSSEYS2 (40/40) | 72,07% raw / 76,46% ex-sleep | 14/40 (35%) | 0,077 USD (Colab G4) |
| GPT-6 Astra medium (referencia publicada) | BU_Bench_V2 corte historico | 80,63% | — | 8,87 USD |
| GPT-6 Sol medium (referencia publicada) | BU_Bench_V2 corte historico | 66,85% | — | 1,20 USD |

Notas de metodologia: el juez empleado es Gemma 4 26B-A4B-it (UD-Q4_K_M + mmproj-BF16). En BU_Bench_V2, el 91,78% corresponde a las 9 tareas sin crash (bu2-008 sufrio un crash del navegador con 4%). En Odysseys2, 3 tareas se vieron afectadas por suspension del host (lid-sleep); el 80,25% corresponde a las 35 tareas resolubles. Las filas de referencia propietaria proceden del leaderboard historico de 60 tareas de Browser Use Benchmark v2 con su metodologia original de juicio.

Desglose por tarea en BU_Bench_V2: bu2-001 100% (58 pasos), bu2-002 70% (28), bu2-003 100% (89), bu2-004 90% (166), bu2-005 100% (53), bu2-006 100% (58), bu2-007 66% (102), bu2-008 4% (90, crash), bu2-009 100% (76, timeout con entregables completos), bu2-010 100% (54).

## Requisitos de hardware
- VRAM estimada: pico de 39,74 GB durante el entrenamiento GRPO; en inferencia, el modelo base Q4_K_M con LoRA cabe en configuraciones de 24 GB offloadeando capas MoE a CPU.
- GPU recomendadas: A100/H100 para inferencia completa con contexto largo; L4 o RTX 4090 de 24 GB con `--n-cpu-moe 30 -c 49152 -np 1`.
- Despliegue: `llama-server` (llama.cpp) con `--lora`, `--mmproj` y `--flash-attn on`; tambien transformers + peft y vLLM segun la model card.
- Latencia y throughput: no disponibles; el coste estimado de 0,077 USD por tarea en Colab G4 sugiere una latencia moderada por tarea completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (BU_Bench_V2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ardia-Swift-Qwen4-35B-A3B-Browser | 35B totales / 3B activos (LoRA) | 64K en ejemplo de despliegue | 83,00% | Apache 2.0 | Hugging Face (pesos abiertos) |
| GPT-6 Astra medium (referencia) | No disponible | No disponible | 80,63% | Propietaria | API propietaria |
| GPT-6 Sol medium (referencia) | No disponible | No disponible | 66,85% | Propietaria | API propietaria |

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar del modelo base Qwen4 MoE, los sesgos del base se transfieren.
- Riesgo de alucinacion: el entrenamiento incluye verificadores de grounding y ausencia de fabricacion, pero el modelo sigue siendo un LLM y puede producir contenido incorrecto en tareas web no vistas.
- Limitaciones de contexto o idioma: la longitud de contexto no esta declarada explicitamente; los idiomas soportados no estan disponibles. El ejemplo de despliegue usa 64K tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base ukisai/Swift-Qwen4-35B-A3B debe verificarse por separado.
- Caveats para produccion: el adaptador requiere el modelo base y el mmproj (vision) para funcionar; el LoRA GGUF debe emparejarse con el GGUF Q4_K_M del base. El benchmark se evaluo con un juez de pesos abiertos (Gemma 4 26B-A4B-it) y no con el juez original del leaderboard, lo que impide comparacion estricta con las filas de GPT-6. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin verificacion de parametros por parte de la plataforma.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mantrakp/Ardia-Swift-Qwen4-35B-A3B-Browser
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- GGUF del modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
