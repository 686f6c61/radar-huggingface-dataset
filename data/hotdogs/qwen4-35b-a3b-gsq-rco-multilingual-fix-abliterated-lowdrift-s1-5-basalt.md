# hotdogs/Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-Abliterated-LowDrift-s1.5-Basalt

## Resumen

Paquete comunitario cuantizado y modificado del modelo Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parámetros totales y 3.000 millones activos por token. Lo publica el usuario hotdogs en Hugging Face partiendo de la cuantización oficial IQ3_XXS de ISTA-DASLab (GSQ-RCO), a la que se han fusionado dos adaptadores LoRA: el Multilingual Fix v3.2 de LPFchan, que corrige la contaminación de caracteres Hanzi en idiomas no asiáticos, y el Abliterated LowDrift s1.5 de blaschkelabs, que reduce el comportamiento de rechazo en las capas 8 a 33.

El resultado se empaqueta en formato Basalt (derivado de GGUF) con decodificación especulativa DFlash2, capa MTP embebida, tabla n-gram Q8_0 (o IQ4_NL en la variante reducida) y soporte de visión mediante el mmproj BF16 del release original. El objetivo es ofrecer un único archivo listo para servir con el motor Basalt, sin necesidad de cargar LoRA en tiempo de ejecución.

Es relevante porque combina tres intervenciones (corrección multilingüe, reducción de rechazos y cuantización agresiva IQ3_XXS) en un peso de 42,4 GiB, lo que permite ejecutar un MoE de 35B en hardware de gama alta de consumo o en una sola GPU de 48 GB. No obstante, el propio autor advierte de que no se han medido benchmarks del paquete combinado ni la interacción entre las dos ediciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según nomenclatura Qwen4; incluye capas de atención lineal y atención estándar, más MTP y DFlash2 como drafters) |
| Parámetros totales | 35B (35.000 millones, según el nombre del modelo) |
| Parámetros activos | 3B (A3B, según el nombre del modelo) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | IQ3_XXS (pesos base), Q8_0 (tensores QSA attn_k/attn_v, LoRA fusionados y tabla n-gram por defecto), IQ4_NL (variante PLE experimental), F16 (intermedio en la fusión de LoRA) |
| Idiomas soportados | No disponible (la model card menciona corrección multilingüe de Hanzi en grupos tailandés, asiáticos, europeos y de Oriente Medio) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`, derivado de GGUF); incluye mmproj BF16 para visión |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos. La model card del paquete no describe el entrenamiento original ni el número de tokens, la composición del dataset o si hubo RLHF/DPO; esa información no está disponible en la documentación proporcionada.

Sobre ese base, el paquete aplica dos fusiones LoRA secuenciales en pasadas separadas, con tensores objetivo disjuntos:

- **LowDrift s1.5 (abliteration):** rango 2, alpha 2, 78 tensores objetivo en capas 8 a 33 (`linear_attn.out_proj`, `self_attn.o_proj`, `down_proj` de expertos compartidos y `down_proj` de expertos enrutados), fuerza efectiva 1,5 y escala de fusión 1,0. Los 78 tensores se recuantizaron de F16 a Q8_0.
- **Multilingual Fix v3.2:** rango 37, alpha = rango = 37, escala 1,0, dirigido exclusivamente a `output.weight`, recuantizado de F16 a Q8_0. Según LPFchan, reduce la aparición de Hanzi en tailandés de 15/16 a 0/16, en grupos asiáticos de 48/271 a 0/269 y en grupos europeos y de Oriente Medio de 16/106 a 0/107, preservando inglés y código.

Los tensores QSA `attn_k.weight` y `attn_v.weight` (20 tensores BF16) se convirtieron a Q8_0 para Basalt. El paquete incluye además una sección DFlash2 y una capa MTP embebida como drafters de decodificación especulativa, y el `mmproj` BF16 del release de ISTA para visión. La verificación de conversión reporta 1.022 tensores con 0 diferencias frente al GGUF fusionado con QSA corregido.

## Capacidades

- Generación de texto en modo causal con pipeline `text-generation`.
- Razonamiento y matemáticas (el autor cita MMLU, GSM8K y MMLU-Pro como chequeos de capacidad del LoRA multilingüe, sin cifras concretas).
- Generación de código, preservado explícitamente por el Multilingual Fix.
- Capacidades multilingües, con corrección específica de contaminación Hanzi en tailandés, otras lenguas asiáticas y lenguas europeas y de Oriente Medio.
- Visión: incluye `mmproj` BF16 del release ISTA y el flag `--vision dynamic` en el comando de servicio.
- Decodificación especulativa mediante DFlash2 (por defecto si está presente) y MTP como alternativa (`--drafter mtp`), o desactivable con `--spec 0`.
- Comportamiento de rechazo reducido (abliterated) respecto al modelo base, con la advertencia de que debe evaluarse para el caso de uso previsto.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- **Asistente multilingüe en producción para lenguas asiáticas y europeas:** el Multilingual Fix elimina la fuga de caracteres Hanzi en tailandés, otras lenguas asiáticas y lenguas europeas, lo que lo hace adecuado para aplicaciones de atención al cliente o traducción donde la salida debe permanecer en el idioma del usuario.
- **Despliegue de un MoE de 35B en una sola GPU de 48 GB:** el archivo principal ocupa 42,4 GiB, por lo que cabe en una A6000, L40S o similar con margen para el contexto y la tabla n-gram si se pinnea en RAM (`--ple-io ram`, unos 20,3 GiB para Q8_0).
- **Inferencia en estación de trabajo con GPU de consumo:** la variante `-DFlash2-ple-iq4_nl` ocupa 32,8 GiB, lo que permite ejecutarlo en una RTX 5090 de 32 GB o en configuraciones de dos RTX 4090, a costa de una tabla n-gram con pérdida y experimental.
- **Generación de código asistida con decodificación especulativa:** el paquete incluye DFlash2 y MTP para acelerar la generación; el autor advierte de que las ediciones LowDrift y del head de salida pueden alterar la tasa de aceptación del drafter, por lo que conviene medirla en la GPU objetivo y usar MTP como respaldo.
- **Aplicaciones con requisitos reducidos de rechazo:** la edición abliterated disminuye el comportamiento de rechazo en capas 8 a 33, útil en entornos de investigación o generación creativa donde las negativas del modelo base resultan excesivas, siempre que se evalúe el impacto ético y de seguridad.
- **Tareas con entrada de imagen:** al incluir el `mmproj` BF16 y el flag `--vision dynamic`, el paquete puede servir para descripción de imágenes o extracción de información visual junto con el pipeline de texto.
- **Evaluación comparativa de técnicas de edición de pesos:** el paquete sirve como referencia para estudiar el efecto combinado de abliteration LowDrift y corrección de head multilingüe sobre un MoE cuantizado, dado que el autor publica contrapartidas sin LowDrift y con otra cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del paquete combinado en la información disponible. El autor indica explícitamente que no se ejecutó ningún benchmark del pack IQ3_XXS combinado en su host de compilación (solo CPU) ni pruebas de throughput o aceptación en GPU.

Los únicos datos cuantitativos citados son los del LoRA Multilingual Fix v3.2, medidos por su autor (LPFchan) sobre el modelo base, no sobre este paquete:

| Métrica | Antes | Después |
|---|---|---|
| Hanzi en tailandés | 15/16 | 0/16 |
| Hanzi en grupos asiáticos | 48/271 | 0/269 |
| Hanzi en grupos europeos y de Oriente Medio | 16/106 | 0/107 |
| MMLU, GSM8K, MMLU-Pro | — | Dentro del ruido |

No se han publicado cifras de MMLU, HumanEval, GSM8K ni de aceptación de DFlash2 para este paquete en la información proporcionada.

## Requisitos de hardware

- **VRAM estimada para inferencia:** el archivo principal ocupa 42,387 GiB (45.512.206.441 bytes) y la variante `-DFlash2-ple-iq4_nl` ocupa 32,849 GiB (35.271.813.239 bytes). A ello hay que sumar la caché KV (el comando de ejemplo usa `--kv int8`) y, si se pinnea, la tabla n-gram en RAM: unos 20,3 GiB para Q8_0 y unos 10,7 GiB para IQ4_NL.
- **GPU recomendadas:** para el archivo principal, GPU de 48 GB o más (A6000, L40S, A100 80 GB, H100). Para la variante reducida, GPU de 32 GB o más (RTX 5090, o dos RTX 4090 en configuración multi-GPU).
- **Cabe en GPU de consumo:** la variante `-DFlash2-ple-iq4_nl` cabe en una RTX 5090 de 32 GB; el archivo principal no cabe en ninguna GPU de consumo de un solo chip actual.
- **Opciones de despliegue:** el paquete está en formato Basalt y se sirve con el motor Basalt (`bin/basalt serve <archivo> --kv int8 --vision dynamic`). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- **Latencia y throughput estimados:** no disponibles. El autor no ejecutó pruebas de throughput ni de aceptación en GPU y recomienda medir la aceptación de DFlash2 en el hardware objetivo, con MTP como respaldo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (hotdogs, IQ3_XXS + LowDrift + Multilingual Fix) | 35B totales / 3B activos | No disponible | Sin benchmarks del pack combinado | Apache 2.0 | Hugging Face, formato Basalt |
| hotdogs/Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-Basalt | 35B / 3B | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face, formato Basalt |
| hotdogs/Qwen4-35B-A3B-TH-IQ3_XXS-Abliterated-LowDrift-s1.5-Basalt | 35B / 3B | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face, formato Basalt |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B / 3B | No disponible | Cuantización oficial GSQ-RCO | Apache 2.0 | Hugging Face, GGUF |
| Qwen/Qwen4-35B-A3B | 35B / 3B | No disponible | Modelo base oficial | Apache 2.0 | Hugging Face |

Las alternativas directas son las contrapartidas del mismo autor: la versión sin LowDrift (que conserva el comportamiento de rechazo original) y la versión TH/Wisp con otra cuantización. El modelo base Qwen4-35B-A3B y la cuantización oficial de ISTA-DASLab son las referencias sin ediciones de comportamiento.

## Limitaciones y advertencias

- **Sin benchmarks del paquete combinado:** el autor no midió el rendimiento del pack IQ3_XXS con las dos ediciones fusionadas, ni la interacción entre LowDrift y la corrección del head multilingüe.
- **Abliteration y seguridad:** el comportamiento de rechazo está reducido respecto al base; debe evaluarse para el caso de uso previsto antes de desplegarlo en producción.
- **Riesgo de alucinación:** no cuantificado en la información disponible; es inherente a los modelos de lenguaje y no hay mediciones específicas para este paquete.
- **Cuantización agresiva:** IQ3_XXS es una cuantización de baja precisión; la model card no reporta pérdida de calidad asociada, pero tampoco la descarta.
- **Variante PLE experimental:** el archivo `-DFlash2-ple-iq4_nl` cambia la tabla n-gram de Q8_0 a IQ4_NL con pérdida; solo difiere en esa tabla, pero se marca como experimental.
- **Aceptación de DFlash2:** el drafter se entrenó sobre Qwen4 estándar; las ediciones LowDrift y del head de salida pueden alterar la tasa de aceptación. El objetivo verifica cada borrador, pero conviene medir en la GPU propia y usar MTP si empeora.
- **Contexto e idiomas:** la longitud de contexto y la lista de idiomas soportados no están disponibles en la información proporcionada.
- **Licencia:** Apache 2.0 permite uso comercial, pero el paquete es una recopilación comunitaria no afiliada ni respaldada por los autores del modelo base, la cuantización, los LoRA, el drafter ni el motor.
- **Compatibilidad de motor:** el formato Basalt está ligado al motor Basalt; no se indica soporte en otros motores de inferencia.

## Enlaces

- [Hugging Face: hotdogs/Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-Abliterated-LowDrift-s1.5-Basalt](https://huggingface.co/hotdogs/Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-Abliterated-LowDrift-s1.5-Basalt)
- [Contrapartida sin LowDrift: hotdogs/Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-Basalt](https://huggingface.co/hotdogs/Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-Basalt)
- [Contrapartida TH/Wisp: hotdogs/Qwen4-35B-A3B-TH-IQ3_XXS-Abliterated-LowDrift-s1.5-Basalt](https://huggingface.co/hotdogs/Qwen4-35B-A3B-TH-IQ3_XXS-Abliterated-LowDrift-s1.5-Basalt)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Cuantización oficial: ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- [LoRA Multilingual Fix: LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA](https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA)
- [LoRA LowDrift: blaschkelabs/Qwen4-35B-A3B-Abliterated-LowDrift-LoRA](https://huggingface.co/blaschkelabs/Qwen4-35B-A3B-Abliterated-LowDrift-LoRA)
- [Drafter DFlash2: RadixArk/Qwen4-35B-A3B-Dflash2](https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2)
- [Conversor Basalt: github.com/jesdga95/basalt](https://github.com/jesdga95/basalt)
- Documentos incluidos en el repo: `DFlash2.md`, `PROVENANCE.md`, `SHA256SUMS`, `LICENSE`, `LICENSE-DFlash2`
