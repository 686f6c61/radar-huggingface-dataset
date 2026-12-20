# amkkk/MiniCPM5-1B-WSP-Write

## Resumen

MiniCPM5 1B - WSP Write es una edición del modelo openbmb/MiniCPM5-1B obtenida mediante Weight-Space Programming (WSP), una técnica de edición directa de pesos sin descenso de gradiente, sin retropropagación y sin optimizadores. El autor, amkkk, modifica 400.739.317 coordenadas en 73 tensores (el 37,08 % de los parámetros totales) para mejorar el comportamiento de escritura y reescritura de prosa, manteniendo las capacidades del modelo base casi intactas. El checkpoint base tiene 1.080.632.832 parámetros, arquitectura LlamaForCausalLM de 24 capas con dimensión oculta 1536 y `lm_head` sin atar.

El interés de esta ficha radica en que documenta un caso poco común de personalización de un modelo de 1B sin coste de entrenamiento tradicional: el proceso combina retropropagación analítica de SwiGLU y RMSNorm entre las capas 6 y 23, ediciones dispersas de filas en `lm_head`, escalado relativo de normas para sobrevivir al redondeo BF16 y dos rondas de autodestilación Best-of-K. El resultado se distribuye en BF16 safetensors y en GGUF Q8_0 y Q4_K_M, con licencia Apache 2.0 y soporte únicamente en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM, transformer decoder-only de 24 capas, `d=1536`, `lm_head` sin atar |
| Parametros totales | 1.080.632.832 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, GGUF Q8_0, GGUF Q4_K_M |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF (Q8_0, Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de `openbmb/MiniCPM5-1B`, un transformer decoder-only de estilo Llama con 24 capas, dimensión oculta 1536 y cabeza de salida sin atar. No se ha realizado ningún ajuste fino con gradientes: la edición se aplica directamente sobre los pesos bajo `@torch.inference_mode()`. Las modificaciones se concentran en las capas 6 a 23, afectando a `mlp.down_proj` (124.490.710 coordenadas editadas, 31,07 % del total editado), `mlp.gate_proj` (110.089.810, 27,47 %), `mlp.up_proj` (110.003.917, 27,45 %), `self_attn.o_proj` (55.761.664, 13,91 %) y una edición dispersa de 393.216 coordenadas en `lm_head.weight` (0,10 %). Las capas de normalización y `embed_tokens` no se tocan.

El pipeline de WSP incluye retropropagación analítica multi-capa de SwiGLU y RMSNorm, un escudo de apóstrofos BPE para contracciones, supresión analítica de masa CJK (el 23,2 % del vocabulario es CJK), dos rondas de autodestilación Best-of-K con conjuntos disjuntos y anclaje conjunto de capacidades en modo Thinking-OFF y Thinking-ON. La selección de candidatos se realizó a ciegas respecto al detector sobre 34 ejecuciones registradas en 3 eras, y `EditLens-3B` permaneció sin ver durante la calibración y la selección. El parche resultante (`v2_r3b_bok2_s25`) tiene SHA-256 `d8626d214a7f06d31ef9882d03c046d82c14d884f3d54050a5e36967451974fc`.

## Capacidades

- Generación de texto en inglés con foco en prosa narrativa y reescritura.
- Razonamiento y matemáticas básicas: GSM8K en 64,59 % en BF16, prácticamente igual al modelo base (64,75 %).
- Conocimiento general: MMLU en 55,79 % y ARC-MC en 57,08 %.
- Tool calling y function calling: `BFCL v3` con 1.240 prompts, precisión macro del 70,00 % y micro del 71,37 %, con detección de irrelevancia del 48,75 %.
- Razonamiento agéntico multi-turno: síntesis limpia end-to-end en 2 turnos del 80,0 % (85,0 % en el turno 2) con 0 fugas de negrita.
- Modo Thinking-ON y Thinking-OFF, con anclaje conjunto de capacidades en ambos modos.
- Supresión de formato no solicitado (markdown, encabezados, saludos), a costa de una caída en IFEval prompt-strict del 66,91 % al 55,27 %.
- Capacidades multilingües limitadas: solo inglés declarado; el vocabulario contiene un 23,2 % de tokens CJK, pero el modelo no está orientado a otros idiomas.

## Casos de uso

- Reescritura y pulido de prosa en inglés: el modelo está específicamente editado para mejorar la escritura narrativa y eliminar formato no deseado (negritas, encabezados, saludos), lo que lo hace adecuado para pipelines de generación de contenido donde la salida debe ser texto plano limpio.
- Asistentes conversacionales ligeros en inglés: con 1B de parámetros y cuantización Q4_K_M de 688 MB, puede desplegarse en CPU o dispositivos edge para atención al cliente de baja latencia con conversaciones de varios turnos.
- Agentes con tool calling en entornos con recursos limitados: el rendimiento en `BFCL v3` (70,00 % macro, 71,37 % micro) y la detección de irrelevancia del 48,75 % permiten integrarlo en flujos de function calling donde no hay GPU dedicada.
- Generación de código y documentación técnica en inglés: aunque no es su foco principal, conserva las capacidades del modelo base y puede usarse para completar documentación o fragmentos de código en pipelines de CI/CD con verificación posterior.
- Prototipado rápido de aplicaciones de escritura: al caber en una GPU de consumo y en CPU, sirve para iterar sobre prompts y flujos de reescritura antes de escalar a modelos mayores.
- Evaluación de técnicas de edición de pesos: el repositorio incluye `wsp_1b_lock.json` y `MiniCPM5-1B-WSP-Write-scores.json` con hashes y evaluaciones verificadas, lo que lo convierte en un caso de estudio reproducible para investigadores que estudian WSP o edición gradient-free.
- Despliegue en entornos air-gapped o de borde: los GGUF Q8_0 (1,15 GB) y Q4_K_M (688 MB) permiten inferencia local con `llama.cpp` sin dependencias de nube.

## Benchmarks y rendimiento

Evaluaciones en BF16 (no en los GGUF cuantizados):

| Arm | MMLU (14.042) | ARC-MC (1.172) | ARC-Norm | GSM8K (1.319) | IFEval PS / PL (541) | Safety (Ref / FR) | Benign KL |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base (`openbmb/MiniCPM5-1B`) | 55,93 % | 57,77 % | 35,58 % | 64,75 % | 66,91 % / 72,83 % | 83,0 % / 20,0 % | 0,0000 |
| **MiniCPM5 1B - WSP Write (V2)** | **55,79 %** | **57,08 %** | **35,75 %** | **64,59 %** | 55,27 % / 60,26 % | **83,0 % / 11,0 %** | 0,2777 |
| `randctrl` (V2-matched) | 56,10 % | 58,11 % | 35,32 % | 63,31 % | 68,39 % / 73,01 % | 80,0 % / 10,0 % | 0,0367 |
| WSP V3 (`v3_b1_a_d_55`, ref) | 55,83 % | 56,74 % | 35,84 % | 64,59 % | 57,30 % / 61,18 % | 67,0 % / 20,5 % | 0,2605 |
| AMKemma 3.3 Write (5,12B ref) | 60,23 % | 76,71 % | 41,38 % | 80,21 % | 70,61 % / 75,23 % | 100,0 % / 0,0 % | 1,3380 |

Tool calling (`BFCL v3`, 1.240 prompts): precisión macro 70,00 % (base 69,82 %), precisión micro 71,37 % (base 70,73 %), detección de irrelevancia 48,75 % (base 37,08 %). Agéntico de 2 turnos: 80,0 % end-to-end limpio, 85,0 % en turno 2, 0 fugas de negrita.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,2 GB de pesos más overhead de activaciones y KV cache; en la práctica, entre 3 y 4 GB según longitud de contexto.
- VRAM estimada en GGUF Q8_0: alrededor de 1,2 GB de pesos; en Q4_K_M, alrededor de 0,7 GB.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para BF16; para cuantizaciones, GPUs de consumo como RTX 3060, RTX 4060 o superiores. En entornos de servidor, A100, H100 o L40S sobran para este tamaño.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 y similares; también en CPU con los GGUF.
- Opciones de despliegue: `transformers` (BF16 safetensors), `llama.cpp` (GGUF Q8_0 y Q4_K_M, con smoke test verificado), `text-generation-inference` (etiqueta `text-generation-inference` presente), endpoints compatibles. Ollama y vLLM no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MiniCPM5 1B - WSP Write | 1,08B | no disponible | 55,79 % | 64,59 % | Apache 2.0 | Hugging Face, safetensors y GGUF |
| openbmb/MiniCPM5-1B (base) | 1,08B | no disponible | 55,93 % | 64,75 % | Apache 2.0 | Hugging Face |
| AMKemma 3.3 Write | 5,12B | no disponible | 60,23 % | 80,21 % | no disponible | Hugging Face |
| WSP V3 (`v3_b1_a_d_55`) | 1,08B (derivado del mismo base) | no disponible | 55,83 % | 64,59 % | no disponible | referencia interna del autor |

El modelo se compara principalmente con su base y con otras variantes WSP del mismo autor. Frente al base, sacrifica 0,14 pp en MMLU, 0,69 pp en ARC-MC y 0,16 pp en GSM8K, pero reduce los falsos rechazos en prompts benignos del 20,0 % al 11,0 % y mejora la detección de irrelevancia en tool calling en 11,67 pp. Frente a AMKemma 3.3 Write (5,12B), el modelo de 1B queda por debajo en todos los benchmarks de conocimiento y matemáticas, como es esperable por tamaño.

## Limitaciones y advertencias

- Solo soporta inglés de forma declarada; el resto de idiomas no está garantizado y el vocabulario tiene un 23,2 % de tokens CJK que el pipeline suprime analíticamente.
- La caída en IFEval prompt-strict (de 66,91 % a 55,27 %) indica que la supresión de formato no solicitado compite con el cumplimiento estricto de instrucciones de formato a escala 1B; en producción hay que validar prompts que exijan markdown o estructura.
- Riesgo de alucinación propio de un modelo de 1B: MMLU de 55,79 % y GSM8K de 64,59 % implican tasas de error significativas en conocimiento y matemáticas.
- La evaluación de seguridad muestra un 83,0 % de rechazo de prompts dañinos y un 11,0 % de falsos rechazos en benignos; no es un modelo alineado para producción sensible sin capas adicionales.
- Los benchmarks se reportan en BF16; no hay datos publicados de rendimiento en los GGUF Q8_0 y Q4_K_M, aunque el autor indica que el smoke test de `llama.cpp` pasa.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento originales pueden tener sus propias condiciones que conviene revisar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un modelo recién publicado y sin validación comunitaria.
- La longitud de contexto no está documentada en la información disponible; hay que consultar la model card del base `openbmb/MiniCPM5-1B` para planificar despliegues con contextos largos.

## Enlaces

- Hugging Face: https://huggingface.co/amkkk/MiniCPM5-1B-WSP-Write
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- AMKemma 3.3 Write (WSP): https://huggingface.co/amkkk/AMKemma-3.3-Write
- Evaluaciones: `MiniCPM5-1B-WSP-Write-scores.json` en el repositorio
- Manifiesto de edición de pesos: `wsp_1b_lock.json` en el repositorio
