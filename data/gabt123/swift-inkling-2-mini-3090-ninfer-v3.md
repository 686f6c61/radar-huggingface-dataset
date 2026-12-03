# Gabt123/Swift-Inkling-2-Mini-3090-Ninfer-v3

## Resumen

Swift-Inkling-2-Mini-3090-Ninfer-v3 es un artefacto de inferencia en formato `.ninfer` v3 derivado de `ukisai/Swift-Inkling-2-Mini`, un modelo multimodal de tipo image-text-to-text con arquitectura de expertos mezclados (MoE) y un mecanismo de bucle interno denominado Inkling2 loop. Lo publica el usuario Gabt123 como importación para el motor NInfer-3090, una build de NInfer orientada a GPUs con arquitecturas `sm_70`, `sm_80`, `sm_86` y `sm_89`, es decir, generaciones Ampere y Ada Lovelace. No es una cuantización nueva: los expertos en NVFP4 (capas 0-19) y MXFP8 (capas 20-23) del checkpoint original se conservan sin recuantizar y solo cambia el contenedor.

El artefacto pesa 24,2 GB en un único fichero e incluye tres componentes: el modelo de texto, un drafter DSpark para decodificación especulativa y el codificador de visión. La licencia es Apache-2.0, heredada del checkpoint base. La relevancia actual es acotada pero concreta: permite ejecutar un modelo multimodal MoE de gran tamano en una RTX 3090 de 24 GB aprovechando el almacenamiento en 4 bits de los expertos para reducir el ancho de banda de memoria, aunque el autor advierte que no se ha validado en hardware sm_86 real.

El punto crítico es que el artefacto se verificó únicamente cargando y generando con la build sm_86 sobre una GPU sm_120 (RTX PRO 4500 Blackwell), con JIT del PTX embebido. No hay medidas de velocidad, memoria ni comportamiento de scheduling en una 3090, ni se ejercitó la visión, el contexto largo ni el serving por lotes. Es, por tanto, un artefacto experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle Inkling2 (Inkling2ForConditionalGeneration) y drafter DSpark |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE, numero de expertos no indicado) |
| Longitud de contexto | hasta 65.536 tokens en la configuracion de ejemplo (`--max-context 65536`) |
| Tipos de cuantizacion | NVFP4 (expertos capas 0-19), MXFP8/BF16 (expertos capas 20-23), BF16 (atencion, embeddings, head, controladores), FP32 (routers, norms, queries, conv taps, escalas de clip) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ninfer` v3 (fichero unico de 24.159.612.672 bytes); GGUFs de origen publicados aparte |

## Arquitectura y entrenamiento

El modelo base es un transformer con expertos mezclados y un mecanismo de bucle interno (Inkling2 loop) cuyos controladores se almacenan en BF16 y FP32. La representación del artefacto es mixta: los expertos enrutados de las capas 0-19 se guardan como `ggml_rec_nvfp4_nvfp4`, con códigos E2M1, una escala de bloque UE4M3 cada 16 pesos y un multiplicador FP32 por experto (`amax / 2688`), lo que da 4,5 bits por peso. Los expertos de las capas 20-23 se guardan como bancos BF16, resultado de ensanchar los valores MXFP8 del checkpoint, operación exacta. Atención, embeddings, head y controladores del bucle van en BF16; routers, norms, queries, conv taps, escalas de clip y controles DSpark en FP32.

La innovación técnica principal es el uso de NVFP4 como formato de almacenamiento en Ampere: al no existir instrucciones FP4 MMA en sm_86, los kernels SM86 decodifican los códigos E2M1 en registros y ejecutan aritmética FP32/A16 en los núcleos CUDA, con A8 (`dp4a`) en las proyecciones en formato GGML. La ganancia es de ancho de banda: los 20 bancos NVFP4 ocupan 11,5 GB frente a 27 GB en BF16. El artefacto incorpora además un drafter DSpark para decodificación especulativa con 3 tokens de borrador por defecto. No se dispone de información sobre volumen de tokens de entrenamiento, composición del dataset ni etapas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat incluida (`chat_template.jinja`).
- Razonamiento y respuesta a instrucciones, heredados del checkpoint base.
- Procesamiento multimodal image-text-to-text mediante el componente de visión incluido en el artefacto.
- Decodificación especulativa con drafter DSpark (`--spec dspark --draft-tokens 3`) para acelerar la generación.
- Re-codificación en carga de los expertos MXFP8 a MXFP8 nativo (`--mxfp8-experts on`), sin pérdida y liberando unos 3,8 GB de memoria de dispositivo.
- Control de contexto hasta 65.536 tokens con KV en precisión configurable (`--kv-dtype`).
- Serving con API HTTP mediante `ninfer-serve`, con host y API key configurables.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local de un modelo multimodal en una RTX 3090: el artefacto está dimensionado para 24 GB de VRAM con visión y drafter cargados (unos 20,3 GB de pesos) y unos 2 GB para KV, lo que permite ejecutar image-text-to-text en hardware de consumo de gama alta.
- Prototipado de asistentes conversacionales con contexto largo: la ventana de 65.536 tokens permite mantener conversaciones extensas o procesar documentos largos en una sola sesión con `--max-context 65536`.
- Análisis de imágenes con descripción textual: el componente de visión permite tareas de image-text-to-text como captioning o respuesta a preguntas sobre imágenes, siempre que se valide el pipeline `--vision` en la tarjeta objetivo.
- Experimentación con decodificación especulativa: el drafter DSpark integrado permite medir la ganancia de throughput de la generación especulativa frente a la decodificación estándar en un entorno controlado.
- Evaluación de cuantización NVFP4 en Ampere: útil para investigadores que quieran medir el impacto de almacenar expertos en 4 bits y decodificarlos en registros, comparando con el checkpoint BF16 original.
- Serving interno con API HTTP: `ninfer-serve` expone un endpoint con API key, adecuado para integrar el modelo en herramientas internas de demostración o pipelines de investigación.
- Reproducción del pipeline de conversión: los comandos documentados (HF a GGUF con `INKLING2_NVFP4_NATIVE=1`, y GGUF a artefacto con la receta `inkling2_gguf`) permiten reconstruir el artefacto y adaptarlo a otras GPUs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se midieron velocidad, memoria ni comportamiento de scheduling en sm_86, y que no se ejecutaron contexto largo, serving por lotes ni perplejidad.

## Requisitos de hardware

- VRAM estimada: unos 20,3 GB de pesos con visión y drafter cargados, más unos 2 GB de KV para 65.536 tokens a una tasa de 32 KiB por token en KV global. Con `--mxfp8-experts on` se liberan aproximadamente 3,8 GB adicionales.
- GPU objetivo: arquitecturas sm_70, sm_80, sm_86 y sm_89 (build NInfer-3090). El caso de uso declarado es la RTX 3090 de 24 GB.
- Verificación real: solo se probó carga y generación en una GPU sm_120 (NVIDIA RTX PRO 4500 Blackwell) mediante JIT del PTX embebido. No hay validación en sm_70, sm_80, sm_86 ni sm_89.
- Cabe en GPU de consumo: sí, en teoría en una RTX 3090 de 24 GB; también en tarjetas con más VRAM. No confirmado en hardware real.
- Opciones de despliegue: motor NInfer-3090 con `ninfer-serve`. Los GGUFs de origen se publican aparte y podrían usarse con llama.cpp, pero no se documenta compatibilidad directa del artefacto `.ninfer` con otros motores.
- Latencia y throughput: no disponibles. El autor no midió rendimiento en 3090 y advierte que el comportamiento de scheduling no está caracterizado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Swift-Inkling-2-Mini-3090-Ninfer-v3 | no disponible (MoE) | 65.536 tokens | `.ninfer` v3 | Apache-2.0 | Artefacto experimental, sin validar en sm_86 |
| ukisai/Swift-Inkling-2-Mini (base) | no disponible (MoE) | no disponible | safetensors (checkpoint) | Apache-2.0 | Modelo original multimodal |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Artefacto sin validar en el hardware objetivo: la carga y generación solo se comprobaron en una GPU sm_120 con JIT de PTX; no hay verificación de corrección a nivel SASS ni medidas en sm_70, sm_80, sm_86 o sm_89.
- Visión no ejercitada: el pipeline `--vision` no se probó, por lo que las capacidades multimodales no están confirmadas en la práctica.
- Sin datos de contexto largo, serving por lotes ni perplejidad: el comportamiento en producción no está caracterizado.
- NVFP4 en sm_86 no usa tensor cores FP4: la decodificación se hace en registros con aritmética FP32/A16, lo que limita la ganancia a ancho de banda y no a cómputo.
- Riesgo de alucinación: no cuantificado para este artefacto; aplican los riesgos del modelo base, no documentados aquí.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el artefacto se distribuye "tal cual", sin garantía de ningún tipo, y el autor recomienda validarlo en la propia tarjeta antes de confiar en él.
- Dependencia de un fork concreto: la conversión requiere el fork `unslothai/llama.cpp` en la rama `mtp-fixes`, commit `8aa2f23`, que no está en `master`; la reproducibilidad depende de ese commit.
- El artefacto no es portable a otros motores de inferencia sin reconversión desde los GGUFs publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gabt123/Swift-Inkling-2-Mini-3090-Ninfer-v3
- Modelo base: https://huggingface.co/ukisai/Swift-Inkling-2-Mini
- Motor NInfer-3090: https://github.com/ashalliants/ninfer-3090
- Fork de llama.cpp usado en la conversión: https://github.com/unslothai/llama.cpp/tree/mtp-fixes
- Commit de referencia: https://github.com/unslothai/llama.cpp/commit/8aa2f23f6bbe0b2d23eb3ff676f318f96111d591
- PR de referencia: https://github.com/unslothai/llama.cpp/pull/390
