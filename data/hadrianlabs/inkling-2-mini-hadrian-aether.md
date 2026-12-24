# HadrianLabs/Inkling-2-Mini-Hadrian-Aether

## Resumen

Inkling-2-Mini-Hadrian-Aether es una cuantización en formato nativo NVFP4 del modelo multimodal `thinkingmachines/Inkling-2-Mini`, publicada por Hadrian Labs (Nueva Zelanda) para su motor de inferencia open source Hadrian Aether. El paquete `.aether` (AETHERMF v2) integra en un único archivo los pesos cuantizados del transformer MoE, un borrador especulativo DFlash 2, la torre de visión `inkling2v` en BF16 y un tronco denso en Q8_0, manteniendo la ventana de contexto completa de 1.048.576 tokens del modelo base.

El valor diferencial está en la combinación de tres piezas: cuantización NVFP4 bit-exact en las capas `L00-L19`, precisión mixta calibrada en el bloque Coda BF16 (`L20-L23`) con una reducción del 29,7 % al 35,9 % en el error de reconstrucción frente a RTN ingenuo, y decodificación especulativa embebida con aceleraciones de 1,88x a 2,00x. Según las métricas declaradas por el autor, la variante NVFP4 alcanza una perplejidad de 6,4754 en WikiText-2, por debajo del paquete de referencia `UD-Q8_K_XL` (6,4828).

Su relevancia es de nicho pero concreta: es una de las primeras cuantizaciones optimizadas específicamente para GPUs Blackwell (`sm_120`/`sm_121`) con un formato cerrado al ecosistema Hadrian Aether, lo que la hace útil para despliegues de 16 GB de VRAM pero incompatible con `llama.cpp`, Ollama, LM Studio o GPUs RTX 40 o anteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base `thinkingmachines/Inkling-2-Mini`) con torre de visión `inkling2v` y borrador especulativo DFlash 2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 (cuerpo principal), Q8_0 (tronco denso), BF16 (embeddings, head, controladores de loop, torre de visión), F32 (routers, norms, biases); variante Compact con mezcla IQ2_S / IQ3_S / NVFP4 / IQ4_NL |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aether` (AETHERMF v2), empaquetado único autocontenido; tamaño del repositorio 33,8 GB |

## Arquitectura y entrenamiento

La base es `thinkingmachines/Inkling-2-Mini`, un transformer de mezcla de expertos con atención estándar y un diseño de "loop" (`inkling2_loop` referenciado en las etiquetas) sobre 24 capas, de las cuales `L20-L23` constituyen el bloque Coda mantenido en BF16 calibrado. Hadrian Labs no aporta entrenamiento adicional de los pesos base: el proceso es exclusivamente de cuantización y empaquetado. La liberación NVFP4 aplica precisión 4-bit nativa sobre `L00-L19` sin pérdida de re-cuantización, mientras que el bloque crítico Coda recibe una asignación de precisión calibrada para minimizar el error de reconstrucción de capa.

Los mecanismos auxiliares van embebidos en el mismo archivo: un borrador de bloques DFlash 2 (`incoai/Inkling-2-Mini-DFlash2`, 0,49 GiB de VRAM) para decodificación especulativa, y la torre de visión `inkling2v` en BF16 con 0 GiB de VRAM en reposo, que se carga dinámicamente cuando se envían imágenes. El tronco denso se mantiene en Q8_0 exacto junto con routers, norms y biases en F32, lo que conserva íntegro el control de `reasoning_effort` y la ventana de contexto.

La variante Compact adopta una receta escalonada por capas para cruzar por debajo del umbral de 16 GB de VRAM: `L0-5` en IQ2_S, `L6-11` en IQ3_S, `L12-23` en NVFP4 y down projections en IQ4_NL. No se dispone de datos sobre composición del dataset de preentrenamiento, número de tokens, ni si se aplicaron fases de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento con control explícito de esfuerzo (`reasoning_effort`), con etiquetas think internas para modos de razonamiento extendido.
- Generación y depuración de código; el autor reporta 95,12 % de pass@1 en HumanEval con ejecución estricta y `effort=0`.
- Comprensión de imagen y texto (`image-text-to-text`) mediante la torre de visión `inkling2v` integrada, sin necesidad de descargar archivos adicionales.
- Decodificación especulativa integrada mediante el borrador DFlash 2, con factor declarado de 1,88x a 2,00x en velocidad de decodificación.
- Contexto largo de hasta 1.048.576 tokens gracias a la preservación del tronco Q8_0 exacto y los embeddings BF16.
- Memoria conductual multi-turno: en las pruebas del autor sobre 200 casos, la variante Compact retiene 196 de 200 (98,0 %), y la variante NVFP4 supera las 8 pruebas *canary* y los 40 casos de terminología.
- Soporte exclusivo de inglés en el modelo base; no se declaran capacidades multilingües adicionales.
- No se documenta soporte de tool calling / function calling ni de ejecución de agentes, pese a que la base MoE podría habilitarlo a nivel de arquitectura.

## Casos de uso

- Atención al cliente con contexto extenso: la ventana de 1.048.576 tokens permite mantener historiales multi-turno o bases de conocimiento fragmentadas sin recortes previos, lo que reduce la pérdida de contexto en consultas sobre documentos largos.
- Asistente de programación local en GPU de 16 GB: la variante Compact (15,04 GiB) consigue 155,1 tok/s a 15K de contexto con 100 % de acierto de VRAM, lo que la hace adecuada para asistentes de autocompletado y revisión de código en un RTX 5060 Ti 16 GB.
- Análisis de imágenes con descripción textual: la torre `inkling2v` se carga dinámicamente solo cuando se envían imágenes y se descarga tras la inferencia, manteniendo 0 GiB de VRAM en reposo, útil en pipelines con consultas multimodales ocasionales.
- Inferencia de baja latencia con decodificación especulativa: el drafter DFlash 2 embebido multiplica por 1,88x-2,00x la velocidad de generación sin gestionar un modelo adicional, así que encaja en productos interactivos que requieren streaming por debajo del segundo de latencia percibida.
- Procesamiento por lotes en un único archivo autocontenido: el empaquetado `.aether` evita coordinar varios checkpoints (pesos, visión, drafter), lo que simplifica despliegues en contenedores con imágenes fijas y reproducción determinista.
- Evaluación de técnicas de cuantización NVFP4 en Blackwell: la receta calibrada del bloque Coda con reducción de error del 29,7 %-35,9 % es un artículo de referencia práctico para investigadores que comparen esquemas de cuantización en `sm_120`/`sm_121`.
- Auditoría de comportamiento y adherencia terminológica: la métrica de memoria conductual (196/200 en Compact) permite usar el modelo en tareas de seguimiento de instrucciones largas con verificación de consistencia.

## Benchmarks y rendimiento

Resultados declarados por el autor, ejecutados en una NVIDIA RTX 5060 Ti 16 GB (PCIe Gen 5), con `temperature=0`, `seed=42`, `effort=0` y sin caché de prompt.

| Metrica | NVFP4 | Compact | Referencia GGUF UD-Q8_K_XL |
|---|---:|---:|---:|
| Tamaño del archivo | 16,47 GiB | 15,04 GiB | 21,30 GiB |
| WikiText-2 Perplexity | 6,4754 | 6,5400 | 6,4828 (referencia) |
| WikiText-2 KL Divergence (nats) | 0,01194 | 0,02006 | 0,00000 |
| Top-1 Agreement | 95,70 % | 93,86 % | 100,0 % |
| HumanEval pass@1 (n=164) | 95,12 % (156/164) | 94,51 % (155/164) | no se ejecuta completo (spills) |
| IC95 % Wilson (HumanEval) | [90,7; 97,5] | [89,9; 97,1] | no disponible |
| Memoria conductual (n=200) | 8/8 canary, 40/40 term | 98,00 % (196/200) | no disponible |
| Visión + DFlash 2 | Sí (+0 MiB VRAM) | Sí (+0 MiB VRAM) | No |

Rendimiento adicional declarado para la variante Compact en RTX 5060 Ti 16 GB: 155,1 tok/s a 15K de contexto con 100 % de residencia en VRAM, 3.659 tok/s en prefill en frío con 16K (un 32 % más rápido que el paquete oficial de 19,6 GB) y mediana de 181,5 tok/s en HumanEval.

Comparativas incluidas en la model card con modelos cuantizados alternativos:

| Build | Formato | Tamaño | KLD | PPL WT2 | Top-1 |
|---|---|---:|---:|---:|---:|
| Hadrian Compact-IQ3_M (GGUF ref) | GGUF | 11,97 GiB | 0,02728 | 7,2925 | ~92,0 % |
| ISTA-DASLab GSQ-RCO | 4-bit pack | no disponible | 0,04001 | 7,2764 | 91,84 % |

No se han publicado resultados en la información disponible para MMLU, GSM8K ni otros benchmarks de razonamiento general.

## Requisitos de hardware

- GPU NVIDIA Blackwell exclusivamente: `sm_120` o `sm_121` (RTX 50-series y RTX PRO Blackwell). No funciona en RTX 40-series ni anteriores.
- VRAM recomendada: 24 GB o más (o multi-GPU) para la variante NVFP4 (16,47 GiB); 16 GB en un único GPU Blackwell con contexto corto para la misma variante.
- Variante Compact: encaja en un único GPU Blackwell de 16 GB con contexto de 16K a 64K, sin desbordamientos (100 % de acierto de VRAM a 15K).
- Borrador DFlash 2: 0,49 GiB adicionales de VRAM, ya embebidos en el `.aether`; la torre de visión no consume VRAM en reposo y se carga solo al recibir imágenes.
- Motores de despliegue compatibles: exclusivamente Hadrian Aether v1.0.2 o superior (releases precompilados para Windows y Linux que ya incluyen `inkling2`). No compatible con `llama.cpp`, Ollama, LM Studio, vLLM ni TGI.
- Rendimiento declarado: hasta 155,1 tok/s a 15K de contexto y 181,5 tok/s de mediana en HumanEval con la variante Compact en una RTX 5060 Ti 16 GB; 3.659 tok/s en prefill de 16K.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Hadrian-Inkling-2-Mini-NVFP4 | 16,47 GiB | 1.048.576 | PPL 6,4754; HumanEval 95,12 % | Apache 2.0 | Hugging Face (`.aether`) |
| Hadrian-Inkling-2-Mini-Compact | 15,04 GiB | 1.048.576 | PPL 6,5400; HumanEval 94,51 % | Apache 2.0 | Hugging Face (`.aether`) |
| Unsloth UD-Q8_K_XL | 21,30 GiB | no disponible | PPL 6,4828; KLD 0,0 | Apache 2.0 (base) | GGUF, ecosistema llama.cpp |
| Hadrian Compact-IQ3_M | 11,97 GiB | no disponible | PPL 7,2925; HumanEval 92,68 % | Apache 2.0 | GGUF de referencia |
| ISTA-DASLab GSQ-RCO | no disponible | no disponible | PPL 7,2764; Top-1 91,84 % | no disponible | 4-bit pack |

## Limitaciones y advertencias

- Restricción de hardware severa: la cuantización NVFP4 solo se ejecuta en GPUs Blackwell (`sm_120`/`sm_121`). En RTX 40-series, A100 u H100 el modelo no arranca.
- Bloqueo de ecosistema: no es compatible con `llama.cpp`, Ollama, LM Studio, vLLM ni TGI. Solo funciona con el motor Hadrian Aether v1.0.2+.
- Idiomas: el modelo base está marcado como `en`, sin capacidades multilingües declaradas; el uso en castellano arriesga calidad degradada.
- Riesgo de alucinación: los benchmarks publicados se limitan a perplejidad, KL y HumanEval; no hay evaluación de fidelidad factual, sesgos ni seguridad.
- Sesgos: no se han publicado análisis de sesgos del modelo base ni de la cuantización.
- Las cifras de benchmark están declaradas por el autor, no verificadas de forma independiente (`verified: false`), y han sido obtenidas en un único hardware (RTX 5060 Ti 16 GB).
- El tamaño del repositorio (33,8 GB) duplica el tamaño del archivo `.aether` individual (16,47 GiB), probablemente por incluir las dos variantes y artefactos auxiliares; conviene descargar solo el archivo `.aether` necesario.
- Licencia Apache 2.0 del paquete: no se especifica en la model card si los términos cubren también el borrador DFlash 2 o la torre `inkling2v`, que provienen de terceros (`incoai/Inkling-2-Mini-DFlash2`).
- El modelo base `thinkingmachines/Inkling-2-Mini` no documenta en esta ficha el origen del dataset ni si hubo RLHF o DPO; falta información para evaluar riesgos de contenido dañino.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HadrianLabs/Inkling-2-Mini-Hadrian-Aether
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Borrador DFlash 2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Motor Hadrian Aether: https://github.com/hadrianlabs/aether
- Organización Hadrian Labs en GitHub: https://github.com/hadrianlabs
