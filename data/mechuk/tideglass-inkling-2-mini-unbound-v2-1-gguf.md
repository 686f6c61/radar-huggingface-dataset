# MECHUK/Tideglass-Inkling-2-Mini-Unbound-v2.1-GGUF

## Resumen

Tideglass-Inkling-2-Mini-Unbound-v2.1-GGUF es una colección de cuantizaciones GGUF derivadas de Inkling-2-Mini, el modelo base desarrollado por Thinking Machines Lab. El autor del repositorio, MECHUK, no entrena el modelo desde cero: parte de cuantizaciones ya publicadas (ISTA-DASLab GSQ-RCO-IQ3_S y Unsloth Dynamic 3.1 UD-IQ4_XS) e importa 49 tensores concretos desde una variante abliterada de OrcaRouter (Mix-16G). El resultado es un "transplante parcial de tensores", no una recuantización uniforme.

El modelo base cuenta con 26.070.385.152 parámetros (unos 26,1 mil millones), lo que lo sitúa en la categoría de modelos medianos-grandes. El repositorio ofrece dos variantes principales: una GSQ-RCO-IQ3_S de 11,66 GB y una UD-IQ4_XS de 15,94 GB, además de un proyector de visión opcional (mmproj-F16) y un drafter especulativo DSpark. La licencia declarada es Apache 2.0.

La relevancia de esta ficha radica en su carácter experimental: el autor documenta con hashes SHA-256 cada payload, advierte de que los tensores abliterados pueden reducir el comportamiento de rechazo y limita explícitamente el uso a investigación. No hay datos publicados de benchmarks de calidad, idiomas soportados ni evaluación de seguridad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Inkling-2-Mini; familia `inkling2_loop` en GGUF) |
| Parámetros totales | 26.070.385.152 (26,1 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF: IQ3_S (GSQ-RCO), IQ4_XS (UD), Q8_0, Q6_K, Q5_1, IQ4_NL, F16 (proyector y cabeza del drafter) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo), GGUF (inferencia) |

## Arquitectura y entrenamiento

El modelo base es Inkling-2-Mini, de Thinking Machines Lab, con arquitectura transformer y 26,1 mil millones de parámetros. El GGUF resultante conserva la plantilla de chat, el tokenizador y los metadatos tipados del padre. La variante UD-IQ4_XS se etiqueta internamente como `inkling2_loop`, lo que sugiere un mecanismo de bucle o recurrencia en la arquitectura, aunque el repositorio no detalla su funcionamiento.

El proceso de construcción no es un entrenamiento ni un fine-tuning: es un transplante de 49 tensores almacenados. En la variante UD-IQ4_XS se copian desde OrcaRouter Mix-16G los 24 `attn_output.weight` en Q8_0, los 24 `ffn_down_exps.weight` (17 en IQ4_NL y 7 en Q5_1) y `token_embd.weight` en Q6_K; los 675 payloads restantes provienen de Unsloth UD 3.1. En la variante GSQ-RCO-IQ3_S se copian los mismos 49 tensores desde el fichero UD-Ablit49 verificado, sin desquantizar ni recodificar, y los 655 restantes son idénticos byte a byte a ISTA-DASLab GSQ. El autor documenta hashes SHA-256 por payload en los manifiestos JSON. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional (`pipeline_tag: text-generation`).
- Capacidades multimodales a través del proyector de visión opcional `mmproj-F16.gguf`, heredado de Unsloth.
- Decodificación especulativa mediante el drafter DSpark opcional (`dspark-Inkling-2-Mini-Q8_0-F16-head.gguf`), con proyecciones Q8_0 y cabeza F16.
- Comportamiento de rechazo potencialmente reducido por herencia de los tensores abliterados, aunque el autor indica que no se evaluó.
- Soporte de tool calling, agentes, matemáticas o razonamiento: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación sobre abliteración: comparar el comportamiento del modelo híbrido frente al padre GSQ y al UD original, usando los manifiestos con hashes para reproducir exactamente cada payload.
- Evaluación de técnicas de transplante de tensores: el repositorio documenta byte a byte qué tensores se sustituyen, lo que permite estudiar el efecto de cambiar solo proyecciones de atención y down-projections de expertos.
- Inferencia local en GPU de consumo: la variante IQ3_S de 11,66 GB cabe en tarjetas con 12 GB de VRAM, como la Radeon RX 6700 XT usada en las pruebas del autor (gfx1031, ROCm).
- Despliegue con visión en local: combinando el GGUF con `mmproj-F16.gguf` (639 MB) se obtiene entrada de imagen, útil para prototipos de análisis documental sin depender de API externa.
- Aceleración con decodificación especulativa: el drafter DSpark de 402 MB permite probar pipelines de generación especulativa en llama.cpp sobre el modelo cuantizado.
- Pruebas de robustez y seguridad: dado que el autor advierte de posible reducción de rechazos, el modelo sirve como caso de estudio para diseñar salvaguardas a nivel de aplicación antes de cualquier despliegue.
- Integración en entornos compatibles con endpoints: la etiqueta `endpoints_compatible` sugiere uso con servidores de inferencia estándar, aunque no se detalla compatibilidad con vLLM o TGI.

## Benchmarks y rendimiento

El autor solo publica una prueba de humo cualitativa y una métrica de verosimilitud, no benchmarks estándar.

| Prueba | Padre GSQ-RCO-IQ3_S | Híbrido GSQ-RCO-IQ3_S Ablit49 |
|---|---|---|
| Tareas benignas superadas (7: JSON, 2 traducciones, 4 diagnósticas) | 7/7 | 7/7 |
| Secuencias de tokens generadas | — | Diferentes en las 7 tareas |
| NLL media (12 tokens, teacher forcing, nats/token) | 0,088526 | 0,078850 |

Condiciones: decodificación greedy, low effort, sin drafter, sin lookup, proceso nuevo por prompt, Radeon RX 6700 XT (gfx1031). El autor aclara que no hubo falsos rechazos en el padre en este conjunto, por lo que la prueba no demuestra reducción de rechazos ni mejora general de calidad. No se probaron visión, drafters, LM Studio ni otro hardware.

## Requisitos de hardware

- VRAM estimada: la variante IQ3_S ocupa 11,66 GB en disco y requiere aproximadamente 12 GB de VRAM para cargarse completa; la UD-IQ4_XS ocupa 15,94 GB y requiere unos 16 GB.
- GPU probada: Radeon RX 6700 XT (gfx1031, 12 GB) con la variante IQ3_S y el runtime `strata-poly`.
- GPU de consumo compatibles: tarjetas con 16 GB o más (RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RX 7800 XT 16 GB) para la variante IQ4_XS; 12 GB para IQ3_S.
- GPU de datacenter: A100, H100 y similares pueden alojar ambas variantes con holgura, aunque no hay datos de throughput publicados.
- Opciones de despliegue: llama.cpp y derivados compatibles con GGUF; el autor menciona `strata-poly` y LM Studio (no probado). Compatibilidad con vLLM, TGI u Ollama: no disponible.
- Componentes opcionales: proyector de visión F16 de 639 MB y drafter DSpark de 402 MB, que añaden VRAM adicional.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| Tideglass-Inkling-2-Mini-Unbound-v2.1 (este) | 26,1 B | no disponible | IQ3_S / IQ4_XS con 49 tensores abliterados | Apache 2.0 | Híbrido experimental, sin benchmarks estándar |
| ISTA-DASLab Inkling-2-Mini-GSQ-RCO-GGUF | 26,1 B (base) | no disponible | IQ3_S GSQ | Apache 2.0 (heredada) | Padre de la variante GSQ, sin abliteración |
| Unsloth Inkling-2-Mini-GGUF (UD 3.1) | 26,1 B (base) | no disponible | UD-IQ4_XS y otras | Apache 2.0 (heredada) | Padre de la variante UD, incluye proyector y drafter |
| OrcaRouter Inkling-2-Mini-abliterated-GGUF (Mix-16G) | 26,1 B (base) | no disponible | Mix-16G | Apache 2.0 (heredada) | Donante de los 49 tensores abliterados |

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo importa tensores abliterados y puede heredar un comportamiento de rechazo reducido; ese comportamiento no fue evaluado.
- Uso declarado para investigación: es necesario añadir salvaguardas a nivel de aplicación antes de cualquier despliegue en producción.
- No hay benchmarks estándar (MMLU, HumanEval, GSM8K) ni evaluación de calidad general; la única métrica es una NLL sobre 12 tokens.
- La prueba de humo se realizó en una sola GPU (RX 6700 XT) y no cubrió visión, drafters ni LM Studio.
- El donante OrcaRouter se leyó mediante rangos HTTPS fijados, no se descargó completo, por lo que el manifiesto registra su SHA-256 anunciado pero no una verificación de fichero completo.
- Idiomas soportados y longitud de contexto no documentados.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación de seguridad desaconseja hacerlo sin auditoría previa.
- El repositorio tiene 1 like y 4584 descargas, señal de adopción limitada y poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MECHUK/Tideglass-Inkling-2-Mini-Unbound-v2.1-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantización GSQ de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Cuantizaciones de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Donante abliterado de OrcaRouter: https://huggingface.co/orcarouter/Inkling-2-Mini-abliterated-GGUF
- Notas del drafter DSpark (Unsloth): https://huggingface.co/unsloth/Inkling-2-Mini-GGUF/blob/8078d149286eec7193795413b9e0643da6d11fa1/dspark/README.md
- Notas del drafter en RedStrata: https://github.com/0FL01/RedStrata/blob/c0dd0e52/docs/goals/2026-11-21-inkling2-dspark.md
