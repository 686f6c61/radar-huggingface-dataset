# liubendou/Qwen4-35B-A3B-HarnessDistill-Round1

## Resumen

Qwen4-35B-A3B-HarnessDistill-Round1 es un adaptador LoRA en formato GGUF de 95,7 MB publicado por el usuario liubendou sobre el modelo base SC117/Qwen4-35B-A3B-abliterated-UD-GGUF. No es un modelo completo, sino un adaptador de bajo rango (r=32, alpha=64) con 440 tensores en F16 que se aplica en caliente sobre el GGUF cuantizado del modelo base mediante llama-server. Su objetivo es transferir a los pesos del adaptador el comportamiento de resolución de bugs de agentes de codigo multi-paso (Claude Code, Codex, Pi, OpenCode, DeepSeek Harness) en ingles, chino y japones, de modo que el modelo base rinda mejor como agente de codigo sin andamiaje externo.

El adaptador se entrena con la herramienta HarnessDistill sobre 75 trayectorias trilingues verificadas por ejecucion extraidas de SWE-bench Verified, con un coste declarado de 1,90 USD y 37,5 minutos en una RTX PRO 6000D. La relevancia actual es que demuestra un flujo de destilacion de bajo coste y un adaptador intercambiable en caliente que mejora la tasa de exito en SWE-bench Verified sin reentrenar el modelo base. La arquitectura del modelo subyacente es la de Qwen4, con capas Gated DeltaNet y mezcla de expertos (MoE) de 256 expertos, segun la model card del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=32, alpha=64) sobre Qwen4-35B-A3B (Gated DeltaNet + MoE) |
| Parametros totales | 38,34 millones entrenables (0,19 % del modelo base); el modelo base se identifica como 35B-A3B |
| Parametros activos | No disponible (el modelo base es MoE con 256 expertos, pero no se detalla el numero de activos) |
| Longitud de contexto | 65 536 tokens en el ejemplo de llama-server; entrenamiento con 40K de contexto completo (97,3 % sin truncar) |
| Tipos de cuantizacion | Adaptador en GGUF F16 (440 tensores); el modelo base requiere cuantizaciones qwen4exp compatibles, como UD-IQ4_XS |
| Idiomas soportados | Ingles (en), chino (zh) y japones (ja); la model card menciona tambien ruso (ru) en la transferencia cruzada |
| Licencia | MIT |
| Formato de pesos | GGUF (adaptador LoRA); modelo base en GGUF cuantizado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base Qwen4-35B-A3B con arquitectura Gated DeltaNet y mezcla de expertos de 256 expertos, segun la informacion de la model card. El LoRA entrena 38,34 millones de parametros (0,19 % del total) repartidos en 250 modulos de atencion y Gated DeltaNet (q_proj, k_proj, v_proj, o_proj, in_proj_qkv, in_proj_z, out_proj) y en capas de experto compartido (shared_expert.{gate,up,down}_proj). Quedan congelados la tabla Engram de 20B, la torre de vision y el router MoE de 256 expertos. El adaptador incluye una fusion exacta en bloque diagonal de blk.{L}.attn_qkv_gate.weight (in_proj_qkv + in_proj_z) para compensar el escalado alpha/(2r) en llama.cpp.

El entrenamiento usa 75 trayectorias trilingues verificadas por ejecucion (25 en, 25 zh, 25 ja) sobre 25 bugs unicos de SWE-bench Verified, con 6,32 MB de JSONL, sin fugas de pistas privilegiadas tras sanitizacion con regex y LLM, mezcladas con trayectorias ancla de nivel L1. Se emplea Unsloth con gguf_packed=True sobre los pesos cuantizados exactos del base (20,6 GB de VRAM pico durante la carga), secuencias de 40K de contexto completo (97,3 % sin truncar) y el enmascarado nativo de Qwen4 (return_assistant_tokens_mask=True, preserve_thinking=True), con un 37,3 % de tokens supervisados del asistente y un 62,7 % de tokens de sistema, usuario y herramienta enmascarados a -100. El esquema es lr=5e-5 con decaimiento coseno, warmup_steps=3, batch efectivo de 8, 3 epocas (30 pasos) y una perdida final de 0,2815. El coste declarado es de 1,90 USD (13,75 CNY) en 37,5 minutos con una RTX PRO 6000D de 84 GB.

## Capacidades

- Generacion de texto y razonamiento de codigo orientado a agentes de programacion.
- Resolucion de bugs en repositorios Python mediante trayectorias multi-paso (estilo SWE-bench).
- Soporte de tool calling y function calling heredado del modelo base Qwen4.
- Razonamiento multi-paso y uso de andamiaje de agente (Claude Code, Codex, Pi, OpenCode, DeepSeek Harness) destilado en los pesos del adaptador.
- Capacidades multilingues en ingles, chino y japones, con transferencia cruzada mencionada hacia ruso.
- Intercambio en caliente del adaptador en llama-server con escala ajustable entre 0,0 y 1,0 para comparar contra el modelo base sin reiniciar.
- Modo de razonamiento activable mediante --reasoning on en llama-server.

## Casos de uso

- Resolucion automatica de bugs en Python en entornos de integracion continua: el adaptador mejora la tasa de exito en SWE-bench Verified del 27,5 % al 40,0 % en la suite bilingue de 20 bugs, por lo que es adecuado para pipelines que abren pull requests de correccion sobre repositorios pytest o sympy sin andamiaje externo.
- Agente de codigo en llama-server con contexto largo: con 65 536 tokens de ventana y el adaptador cargado, el modelo puede mantener conversaciones multi-turno sobre repositorios completos y ejecutar herramientas de edicion y test dentro de un mismo proceso.
- Atencion y soporte tecnico en chino e ingles: la mejora en chino es de 20 puntos porcentuales (del 20 % al 40 %), lo que hace al adaptador util para equipos que gestionan incidencias tecnicas en ambos idiomas.
- Evaluacion A/B de adaptadores en produccion: el soporte de --lora-init-without-apply y del endpoint /lora-adapters permite activar o desactivar el adaptador con scale=0.0 o 1.0 sin reiniciar el servidor, util para comparar versiones de modelos o adaptadores en un mismo despliegue.
- Destilacion de andamiajes de agente hacia pesos compactos: el flujo HarnessDistill permite reproducir el entrenamiento con 75 trayectorias verificadas y un coste inferior a 2 USD, util para equipos que quieren destilar su propio harness sobre Qwen4.
- Investigacion en correccion de bugs multilingue: las trayectorias en en, zh y ja permiten estudiar la brecha de rendimiento entre idiomas y el efecto de la transferencia cruzada descrita en la model card.
- Despliegue en infraestructura con llama.cpp: al ser un adaptador GGUF de 95,7 MB, se puede distribuir junto al modelo base cuantizado en entornos con GPU de consumo o servidores modestos.

## Benchmarks y rendimiento

Evaluacion en SWE-bench Verified con direct_react sin andamiaje externo, en sandboxes hermeticos git archive, sobre una suite retenida de 20 bugs (40 ensayos emparejados en en y zh, 5 repositorios Python):

| Metrica | Base (scale=0.0) | Round-1 Epoch 3 (scale=1.0) | Delta |
|---|---|---|---|
| Tasa de exito bilingue (en+zh) | 11/40 (27,5 %) | 16/40 (40,0 %) | +12,5 pp (1,45x) |
| Tasa de exito en chino (zh) | 4/20 (20,0 %) | 8/20 (40,0 %) | +20,0 pp (2,00x, 0 regresiones, p=0,0625) |
| Tasa de exito en ingles (en) | 7/20 (35,0 %) | 8/20 (40,0 %) | +5,0 pp (cierra brecha EN-ZH de 15 pp) |
| Bugs unicos resueltos | 8/20 (40,0 %) | 10/20 (50,0 %) | +10,0 pp |
| McNemar emparejado (1 cola / 2 colas) | — | b=7 victorias, c=2 regresiones | p=0,08984 / 0,17969 |

Desglose por division y repositorio:

| Division / Repositorio | Base (scale=0.0) | Round-1 Epoch 3 (scale=1.0) | Notas |
|---|---|---|---|
| Division inicial de 7 bugs (14 ensayos) | 3/14 (21,4 %) | 7/14 (50,0 %) | zh: 1/7 a 4/7; en: 2/7 a 3/7 (5 victorias, 1 regresion) |
| Replicacion independiente de 13 bugs (26 ensayos) | 8/26 (30,8 %) | 9/26 (34,6 %) | zh: 3/13 a 4/13; en: 5/13 a 5/13 (2 victorias, 1 regresion) |
| pytest-dev/pytest (8 ensayos) | 2/8 (25,0 %) | 6/8 (75,0 %) | 3,00x (24/75 trayectorias de entrenamiento) |
| sympy/sympy (22 ensayos) | 9/22 (40,9 %) | 10/22 (45,5 %) | +1 ensayo neto (24/75 trayectorias de entrenamiento) |
| sphinx-doc / pylint-dev / psf/requests (10 ensayos) | 0/10 (0,0 %) | 0/10 (0,0 %) | Poco representados en Round 1 (6-9 trayectorias cada uno) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa para el adaptador; el entrenamiento consumio 20,6 GB de VRAM pico durante la carga de los pesos cuantizados del base. El modelo base es de 35B-A3B en cuantizacion UD-IQ4_XS, por lo que se requiere una GPU con al menos la VRAM necesaria para cargar ese GGUF cuantizado.
- GPU recomendadas: NVIDIA RTX PRO 6000D (84 GB) fue la utilizada para entrenar; para inferencia se recomienda una GPU con VRAM suficiente para el modelo base UD-IQ4_XS, como A100 40 GB, H100 80 GB o RTX 4090 24 GB segun cuantizacion.
- Cabe en GPU de consumo: si, en principio, con cuantizacion UD-IQ4_XS en una RTX 4090 de 24 GB, siempre que la suma de pesos cuantizados y contexto quepa en VRAM; no se proporcionan cifras exactas.
- Opciones de despliegue: llama.cpp (llama-server) version b13146 o superior con soporte qwen4exp Gated DeltaNet + MoE; el adaptador se carga con --lora y se puede activar o desactivar en caliente con --lora-init-without-apply y el endpoint /lora-adapters. No se mencionan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-HarnessDistill-Round1 (adaptador) | 38,34 M entrenables sobre base 35B-A3B | 65 536 tokens | 40,0 % bilingue en suite retenida de 20 bugs | MIT | Hugging Face (liubendou) |
| Qwen4-35B-A3B base (sin adaptador) | 35B-A3B | 65 536 tokens | 27,5 % bilingue en la misma suite | No disponible | No disponible |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF (base de referencia) | 35B-A3B | No disponible | No disponible | No disponible | Hugging Face (SC117) |

No se dispone de datos de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado unicamente sobre trayectorias de correccion de bugs en repositorios Python (pytest, sympy, pylint, requests, sphinx, django); su rendimiento fuera de ese dominio no esta verificado.
- En los repositorios sphinx-doc, pylint-dev y psf/requests no se observa mejora (0/10 tanto en base como con adaptador), lo que indica que el adaptador no generaliza a repositorios poco representados en el entrenamiento.
- El resultado de McNemar no es estadisticamente significativo a 2 colas (p=0,17969), por lo que las mejoras deben interpretarse con cautela.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modelo base es una variante abliterated, lo que puede afectar a la fiabilidad de las respuestas.
- Restricciones de licencia: MIT, permisiva para uso comercial, aunque el modelo base SC117 no tiene licencia declarada en la informacion disponible, por lo que conviene verificar sus terminos antes de uso comercial.
- Dependencia de versiones concretas: requiere llama.cpp b13146 o superior con soporte qwen4exp y cuantizaciones compatibles del modelo base; el adaptador no es utilizable con otras arquitecturas ni con otros formatos de peso.
- El adaptador esta disenado para el modelo base SC117/Qwen4-35B-A3B-abliterated-UD-GGUF; aplicarlo sobre otros pesos puede no funcionar correctamente.
- No se han publicado evaluaciones de seguridad, sesgos ni rendimiento en tareas generales (razonamiento, matematicas, vision) en la informacion disponible.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/liubendou/Qwen4-35B-A3B-HarnessDistill-Round1
- Modelo base: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Repositorio HarnessDistill: https://github.com/liubendou/harness-distill
