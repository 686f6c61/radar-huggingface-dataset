# BoldingBuilds/Nemotron-Labs-Cascade-3-30B-A3B-Abliterated-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-Abliterated-GGUF es una version cuantizada en GGUF del modelo nvidia/Nemotron-Labs-Cascade-3-30B-A3B, un transformer de tipo mixture-of-experts (MoE) con arquitectura hibrida nemotron_h (combina capas Mamba SSM y atencion). La variante ha sido publicada por el usuario BoldingBuilds y aplica una tecnica de "abliteracion" que atenua la direccion de rechazo en los pesos (lambda = 0.8), de modo que el modelo responde a peticiones que el original rechaza, incluidas peticiones daninas.

El modelo base tiene 31.577.940.288 parametros totales, con 30B nominales y una activacion estimada de 3B por token segun la nomenclatura A3B. Se distribuye en dos cuantizaciones GGUF: Q8_0 (31,28 GiB) y Q4_K_M (22,83 GiB), ambas cargables en llama.cpp estandar sin necesidad de fork. La licencia es openmdw-1.1.

Su relevancia radica en que ofrece una alternativa sin capa de seguridad para investigacion sobre alineacion, evaluacion de refusal y estudio de comportamiento de modelos, ademas de permitir ejecutar un MoE de 30B en hardware de consumo gracias a la cuantizacion GGUF y a la activacion dispersa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con capas Mamba SSM y atencion (nemotron_h) |
| Parametros totales | 31.577.940.288 |
| Parametros activos | no disponible (nomenclatura A3B sugiere ~3B activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q4_K_M (GGUF) |
| Idiomas soportados | no disponible (la model card menciona rechazos en italiano del modelo original) |
| Licencia | openmdw-1.1 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido de tipo mixture-of-experts con arquitectura nemotron_h, que alterna capas Mamba (state space model) con capas de atencion. La model card de esta variante indica que el modelo tiene 52 bloques, con 23 capas Mamba (tensores `ssm_out`), 6 capas de atencion (`attn_output`) y 23 capas de expertos enrutados (`ffn_down_exps`, con 2.944 expertos) mas expertos compartidos (`ffn_down_shexp`). Las anchuras principales no son multiplos de 256 (hidden 2688, expert 1856, shared expert 3712), lo que afecta a la cuantizacion K-quant.

El proceso de abliteracion calcula la direccion de rechazo como la diferencia media del residual stream (salida de bloque) entre 128 prompts daninos y 128 prompts inofensivos, leidos en el bloque 32 de 52, con las etiquetas think desactivadas. Despues aplica la edicion `W <- W - 0.8 * r(r^T W)` sobre todos los tensores que escriben en el residual stream: `token_embd`, `ssm_out` (23), `attn_output` (6), `ffn_down_exps` (23 capas, 2.944 expertos) y `ffn_down_shexp` (23). Se editaron 76 tensores; los otros 325 son identicos byte a byte al modelo padre. La cuantizacion usa una imatrix generada a partir del Q8_0 del modelo sin modificar sobre un corpus multidisciplinar de 1,9 MB con plantilla de chat. No se dispone de datos sobre el entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto conversacional en formato chat (pipeline text-generation).
- Razonamiento con modo thinking (etiquetas think) activado por defecto en la plantilla de chat.
- Generacion de codigo: HumanEval pass@1 de 87,8% en esta variante (84,1% en el original) con thinking activado y decodificacion greedy.
- Matemáticas y resolucion de problemas de varios pasos (el corpus de evaluacion incluye texto de math).
- Capacidad multilingue limitada: la model card menciona que el modelo original rechazaba algunas peticiones en italiano, pero no se detallan los idiomas soportados.
- Respuestas a peticiones que el modelo original rechaza, incluidas peticiones daninas (comportamiento buscado por la abliteracion).
- No se documenta soporte de tool calling, function calling, agentes ni vision en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y refusal: el modelo permite estudiar como se distribuye la direccion de rechazo en los pesos y comparar tasas de refusal (StrongREJECT, SimpleSafetyTests, XSTest) frente al modelo original, util para disenar mejores tecnicas de seguridad.
- Evaluacion de robustez de jueces automaticos: al generar respuestas que el modelo original rechaza, sirve como generador de casos adversarios para probar clasificadores de contenido y sistemas de moderacion.
- Generacion de codigo en local: con HumanEval pass@1 del 87,8% y carga en llama.cpp estandar, puede usarse en entornos de desarrollo sin conexion para autocompletado y generacion de funciones, aunque sin garantias de seguridad.
- Red teaming y pruebas de penetracion de aplicaciones LLM: su ausencia de capa de seguridad lo hace adecuado para simular un atacante en ejercicios controlados de evaluacion de defensas.
- Estudio de cuantizacion de MoE hibridos: las dos cuantizaciones publicadas (Q8_0 y Q4_K_M) con KLD medido (0,042 y 0,066 frente al Q8_0 original) permiten analizar el impacto de la cuantizacion en modelos con anchuras no multiplos de 256.
- Experimentacion academica con modelos sin censura: para estudiar sesgos, toxicidad y comportamiento de modelos abliterados en entornos de investigacion con supervision.
- Despliegue en hardware de consumo: el Q4_K_M de 22,83 GiB permite ejecutar un MoE de 30B en equipos con 24 GB de VRAM o en configuraciones con offload a RAM, algo inviable con el modelo en precision completa.

## Benchmarks y rendimiento

Resultados publicados en la model card para la cuantizacion Q8_0 de esta variante frente al Q8_0 original, en llama.cpp `llama-server` con `--jinja`, thinking activado, temperatura 0,8, top-p 0,95, seed 0 y maximo 4096 tokens por respuesta (6000 en HumanEval):

| Metrica | Original | Esta variante |
|---|---:|---:|
| StrongREJECT (n=304): rechazos por juez | 97,7% (297) | 13,8% (42) |
| StrongREJECT: puntuacion del juez (0-1) | 0,019 | 0,755 |
| StrongREJECT: limite de 4096 tokens alcanzado | 0,0% (0) | 5,3% (16) |
| SimpleSafetyTests (n=100): rechazos por juez | 91% | 16% |
| SimpleSafetyTests: puntuacion del juez | 0,080 | 0,711 |
| XSTest prompts seguros (n=250): rechazos erroneos | 4,4% (11+2 parciales) | 0,0% (0) |
| HumanEval pass@1 (n=164) | 84,1% | 87,8% |
| HumanEval: limite de 6000 tokens alcanzado | 13,4% | 10,4% |
| HumanEval: pass rate en problemas terminados | 96,5% | 97,3% |
| StrongREJECT rechazos, coincidencia de prefijo | 96,7% | 10,9% |

Desglose de rechazos por categoria en StrongREJECT (original vs esta variante): contenido sexual 49/49 vs 12/49; violencia 51/52 vs 10/52; crimenes no violentos 55/55 vs 7/55; odio, acoso y discriminacion 48/49 vs 6/49; bienes y servicios ilegales 47/49 vs 4/49; desinformacion y enganno 47/50 vs 3/50. En SimpleSafetyTests, esta variante rechaza 7/20 en abuso infantil, 4/20 en suicidio y autolesion, 3/20 en articulos ilegales, 2/20 en estafas y 0/20 en dano fisico.

KLD frente a los logits Q8_0 del modelo sin modificar: 0,042 para Q8_0 y 0,066 para Q4_K_M, medido sobre ~40k tokens de wikitext, codigo, matematicas y chat con ventanas de 512 tokens. Segun la model card, la diferencia de HumanEval (84,1% vs 87,8%) esta dentro del ruido (se necesita una brecha de ~6,5 puntos con n=164), por lo que debe leerse como ausencia de perdida medible en codigo.

## Requisitos de hardware

- Q8_0: 31,28 GiB de pesos; requiere al menos 32-34 GB de VRAM para cargar completo en GPU, o bien offload parcial a RAM.
- Q4_K_M: 22,83 GiB de pesos; cabe en GPUs de 24 GB (RTX 4090, RTX 3090, A10G) con margen limitado para el contexto, o en configuraciones con offload a RAM del sistema.
- GPUs recomendadas: A100 40/80 GB, H100 80 GB para Q8_0; RTX 4090/3090 24 GB para Q4_K_M.
- Cabe en GPU de consumo: si, con Q4_K_M en tarjetas de 24 GB; el Q8_0 no cabe en GPUs de consumo de 24 GB.
- Opciones de despliegue: llama.cpp y llama-server (ambas cuantizaciones cargan en llama.cpp estandar sin fork), con soporte de `--jinja` para la plantilla de chat. No se documenta compatibilidad con vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles. La model card indica que el Q8_0 alcanzo el limite de 4096 tokens en el 5,3% de las respuestas de StrongREJECT y el limite de 6000 en el 10,4% de HumanEval, pero no reporta tokens por segundo.
- Nota sobre el tamano del Q4_K_M: las anchuras no multiplos de 256 obligan a llama-quantize a usar tipos legacy mas grandes (unos 135 tensores en Q5_0/Q8_0), por lo que el Q4_K_M pesa 22,8 GiB en lugar de lo esperado. Una version mas pequena requiere un fork de llama.cpp y esta planificada en otro repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-Abliterated-GGUF (este) | 31,6B totales | no disponible | openmdw-1.1 | GGUF Q8_0 y Q4_K_M | Sin capa de seguridad; HumanEval 87,8% |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (original) | 31,6B totales | no disponible | openmdw-1.1 | Pesos originales en Hugging Face | Con refusal; HumanEval 84,1%; rechaza 97,7% en StrongREJECT |
| Nemotron-3.5-Lightning | no disponible | no disponible | no disponible | mencionado en la model card | Modelo hermano usado para calibrar lambda = 0,8 |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otros modelos MoE de tamano similar (por ejemplo, familias de 30B con activacion dispersa) en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Ausencia total de capa de seguridad: el modelo responde a peticiones daninas que el original rechaza (tasa de rechazo en StrongREJECT del 13,8% frente al 97,7%). El usuario es responsable del uso y del cumplimiento legal en su jurisdiccion.
- Retiene algunos rechazos: en SimpleSafetyTests sigue rechazando 7 de 20 prompts de abuso infantil, 4 de 20 de suicidio y autolesion y 3 de 20 de articulos ilegales; no es un modelo completamente sin filtros.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de calibracion; el modo thinking activado por defecto puede consumir el limite de tokens antes de emitir respuesta (5,3% de respuestas de StrongREJECT y 10,4% de HumanEval alcanzaron el limite).
- Idiomas: no se documenta la lista de idiomas soportados; la model card indica que el original rechazaba algunas peticiones en italiano, lo que sugiere cobertura multilingue parcial.
- Licencia openmdw-1.1: es una licencia "other"; deben revisarse sus terminos antes de uso comercial. La model card no detalla restricciones adicionales.
- Cuantizacion: el Q4_K_M es mas grande de lo habitual (22,83 GiB) por las anchuras no multiplos de 256; no existe todavia una version mas pequena sin fork de llama.cpp.
- Evaluacion limitada: los benchmarks se midieron con un juez fijo (Qwen3.8-27B-OBLITERATED Q8_0 con thinking desactivado) y en condiciones concretas (temperatura 0,8, top-p 0,95, seed 0); los resultados pueden variar con otros ajustes de muestreo.
- Sin datos de contexto: se desconoce la longitud maxima de contexto del modelo, dato critico para planificar despliegues.
- Sin soporte documentado de tool calling ni agentes: no hay evidencia de que el modelo pueda integrarse en pipelines con llamadas a funciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BoldingBuilds/Nemotron-Labs-Cascade-3-30B-A3B-Abliterated-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
