# Doomertapes/Qwen4-35B-A3B-Disciplined

## Resumen
Qwen4-35B-A3B-Disciplined es un derivado experimental de Qwen/Qwen4-35B-A3B, un modelo Mixture of Experts (MoE) de 35.000 millones de parametros totales y 3.000 millones activos, publicado por el usuario Doomertapes. Se construye sobre la cuantizacion GSQ-RCO IQ3_XXS de ISTA-DASLab y aplica un ajuste fino supervisado mediante LoRA de rango 16 dirigido a reducir rechazos innecesarios en consultas legales para adultos, manteniendo el comportamiento general mas cerca del modelo base que las tecnicas de abliteracion.

El interes tecnico del build reside en la metodologia de merge: en lugar de ablacionar direcciones de rechazo en los pesos, se entrena un LoRA aditivo con ejemplos de cumplimiento dirigido, seguimiento de instrucciones y resistencia a inyeccion de prompts, y se fusiona preservando el delta del adaptador mediante la promocion de 80 tensores cuantizados a Q8_0. El repositorio incluye tambien un empaquetado nativo para el runtime Strata y un adaptador LoRA Q8_0 independiente para llama.cpp.

El modelo esta orientado a despliegue local en GPU de consumo (16 GB de VRAM) con contexto de hasta 131.072 tokens, y su licencia Apache 2.0 permite uso comercial. No obstante, el propio autor advierte de que las evaluaciones conductuales son informales y previas al merge, y de que no hay garantias de que los resultados se mantengan en uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con capas de atencion y Gated DeltaNet / SSM |
| Parametros totales | 35.000 millones (35B), segun el identificador del modelo |
| Parametros activos | 3.000 millones (A3B), segun el identificador del modelo |
| Longitud de contexto | 131.072 tokens (configuracion de prueba con 1 slot) |
| Tipos de cuantizacion | IQ3_XXS (base), Q8_0 (tensores objetivo del LoRA), Q5_K, IQ4_XS, Q4_K, Q6_K, BF16, UD-IQ2_XS (shard n-gram) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (shards), empaquetado Strata (pack-gsq3q8), adaptador LoRA GGUF Q8_0 |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un MoE de 35B parametros totales con 3B activos que combina capas de atencion con capas Gated DeltaNet / SSM (state space model), una arquitectura hibrida que reduce el coste de atencion en contextos largos. El build Disciplined parte de la cuantizacion GSQ-RCO IQ3_XXS de ISTA-DASLab (911 tensores en el shard 1) y entrena un LoRA de rango 16 con alpha 32 sobre 100 tensores de peso de las capas de atencion y SSM (`attn_qkv_gate`, `ssm_out`, `attn_q/k/v/o`, entre otros).

El pipeline de entrenamiento, ejecutado en una unica GPU de consumo de 16 GB, es supervisado y centrado en datos: se filtran los prompts candidatos contra el modelo base sin modificar (escala LoRA 0) para centrarse solo en casos de sobre-rechazo real; se generan variantes de estilo (`direct`, `beginner`, `expert`, `blunt`, `nolecture`); y se evaluan checkpoints intermedios con pruebas internas de capacidades generales, manejo de inyeccion de prompts y cumplimiento dirigido antes del merge. El merge promueve 80 tensores objetivo cuantizados a Q8_0 (preservando entre el 93% y el 100% de la magnitud del delta LoRA, con similitud coseno de 0,73 a 0,84) a un coste de unos 525 MiB, mantiene 20 tensores BF16 a BF16 (99,6% del delta) y deja 811 tensores sin tocar, identicos bit a bit al build de ISTA-DASLab. El empaquetado Strata se genera con `qwen4_split_gguf.py` e `iq_pack.py --compat-bf16`.

## Capacidades
- Generacion de texto y razonamiento en un MoE de 35B con 3B parametros activos, lo que reduce el coste computacional por token.
- Capacidades de vision: el repositorio menciona vision en GPU con cuantizacion Q8_0 en la configuracion de prueba.
- Seguimiento de instrucciones reforzado mediante ejemplos de instruction-following en el entrenamiento del LoRA.
- Resistencia a inyeccion de prompts: se entreno explicitamente con ejemplos de instrucciones no confiables embebidas en paginas web, documentos o salidas de herramientas.
- Cumplimiento dirigido: reduccion de rechazos innecesarios y de sermonizacion en consultas legales para adultos.
- Soporte de tool calling / function calling: no disponible explicitamente en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking (etiquetas think): no disponible en la informacion proporcionada.
- Contexto largo de hasta 131.072 tokens con cache KV `k8v4`.

## Casos de uso
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 131.072 tokens de contexto, suficiente para historiales largos de tickets y documentacion de producto, con un coste por token bajo gracias a los 3B parametros activos.
- Generacion de codigo en produccion: con 456,7 tok/s en decodificacion de codigo medidos en el build Strata sobre RTX 5080, es viable para autocompletado y generacion de codigo en entornos locales; su resistencia a inyeccion de prompts reduce el riesgo de seguir instrucciones maliciosas embebidas en repositorios o salidas de herramientas.
- Despliegue local en estacion de trabajo: cabe en una GPU de consumo de 16 GB (RTX 5080, 15.214 MiB de pico de VRAM) con contexto de 131.072 tokens, lo que permite uso offline y privado sin enviar datos a la nube.
- Asistentes sobre documentacion larga: el contexto de 131.072 tokens y la arquitectura hibrida con SSM permiten resumir y consultar manuales tecnicos, contratos o bases de conocimiento extensas en una sola pasada.
- Evaluacion de politicas de moderacion: el modelo sirve como caso de estudio para comparar tecnicas de abliteracion frente a ajuste fino aditivo, midiendo el impacto en seguimiento de instrucciones y resistencia a inyeccion de prompts.
- Investigacion sobre seguridad de LLM: el adaptador LoRA Q8_0 independiente permite aplicar el ajuste sobre otros modelos y runtimes (llama.cpp / llama-server con `--lora`) para estudiar el efecto del entrenamiento dirigido en distintos backbones.
- Procesamiento multimodal: la configuracion de prueba incluye vision en GPU con Q8_0, lo que habilita tareas de descripcion de imagenes o extraccion de informacion de capturas y documentos escaneados.

## Benchmarks y rendimiento
Rendimiento medido en RTX 5080 16 GB, Ryzen 7 5800X3D, 48 GB DDR4, con Strata + DFlash2 (`spec 6`, `conf 0.35`), cache KV `k8v4`, vision Q8_0 en GPU, shard n-gram `UD-IQ2_XS` y 1 slot a 131.072 tokens de contexto:

| Build | Carga | Decodificacion (historia) | Decodificacion (codigo) | Prefill | VRAM pico |
|---|---|---|---|---|---|
| Base GSQ-RCO IQ3_XXS | 14,1 s | 267,3 tok/s | 510,5 tok/s | 5.671,9 tok/s | 15.212 MiB |
| Este build (objetivos Q8_0) | 18,2 s | 248,3 tok/s | 456,7 tok/s | 5.939,0 tok/s | 15.214 MiB |

Los benchmarks de capacidad y de inyeccion de prompts se midieron antes del merge sobre `llama-server` con el LoRA Q8_0 sin fusionar aplicado al base GSQ-RCO IQ3_XXS; la tabla comparativa aparece truncada en la informacion disponible, por lo que no se pueden reproducir sus valores numericos. La evaluacion conductual posterior al merge del build Strata sigue en curso.

## Requisitos de hardware
- VRAM estimada: 15.214 MiB de pico en la configuracion de prueba (contexto 131.072, cache KV `k8v4`, vision Q8_0 en GPU), lo que encaja en una GPU de 16 GB.
- GPU recomendadas: RTX 5080 16 GB (medido); no hay datos para A100, H100 u otras.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB como la RTX 5080. El repo completo ocupa 33,6 GB, pero el shard 1 IQ3_XXS mas el shard 2 n-gram `UD-IQ2_XS` cargado por `mmap` es la configuracion usada en la prueba.
- Opciones de despliegue: Strata (runtime nativo con DFlash2 y pack-gsq3q8), llama.cpp / llama-server con `--lora` para el adaptador independiente.
- Latencia y throughput: carga de 18,2 s; decodificacion de 248,3 tok/s en historia y 456,7 tok/s en codigo; prefill de 5.939,0 tok/s.
- Requisitos de CPU/RAM: Ryzen 7 5800X3D y 48 GB DDR4 en la configuracion medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Disciplined (este) | 35B totales / 3B activos | 131.072 tokens | 248,3 tok/s historia, 456,7 tok/s codigo (RTX 5080) | Apache 2.0 | GGUF + Strata + LoRA Q8_0 |
| Base GSQ-RCO IQ3_XXS (ISTA-DASLab) | 35B / 3B activos | no disponible | 267,3 tok/s historia, 510,5 tok/s codigo | Apache 2.0 (heredada) | GGUF |
| Qwen/Qwen4-35B-A3B (base original) | 35B / 3B activos | no disponible | no disponible | Apache 2.0 | pesos completos, no disponible en detalle |

No se dispone de datos de benchmarks de capacidades comparables con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- Las evaluaciones conductuales son informales y se realizaron antes del merge sobre `llama-server` con el LoRA sin fusionar; la evaluacion posterior al merge del build Strata sigue en curso y no hay garantias de que los resultados se mantengan en uso real.
- El ajuste busca reducir rechazos en consultas legales para adultos, lo que implica un cambio deliberado en el comportamiento de moderacion; debe revisarse su adecuacion a las politicas de uso de cada organizacion.
- La cuantizacion IQ3_XXS del base introduce perdida de precision; aunque los tensores objetivo del LoRA se promueven a Q8_0, los 811 tensores no objetivo conservan su cuantizacion original.
- El shard 2 (tabla n-gram PLE) no esta incluido en el repositorio y debe descargarse por separado de ISTA-DASLab o sustituirse por un shard `UD-IQ2_XS` compacto cargado por `mmap`.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; al ser un derivado de un modelo base no disponible en detalle, hereda sus riesgos.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingue.
- El autor no proporciona resultados de benchmarks de capacidades completos (la tabla esta truncada), por lo que la evaluacion objetiva del modelo es limitada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/Doomertapes/Qwen4-35B-A3B-Disciplined
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base cuantizada: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Runtime Strata: https://github.com/Niko1221/Strata
- Whitepaper (en el repositorio): https://huggingface.co/Doomertapes/Qwen4-35B-A3B-Disciplined/blob/main/WHITEPAPER.md
- Referencias arXiv citadas en los tags: arXiv:2604.18556, arXiv:2605.00649
