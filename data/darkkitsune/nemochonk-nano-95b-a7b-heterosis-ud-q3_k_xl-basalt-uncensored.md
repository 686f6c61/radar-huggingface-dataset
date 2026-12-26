# DarkKitsune/NemoChonk-Nano-95B-A7B-Heterosis-UD-Q3_K_XL-Basalt-Uncensored

## Resumen

NemoChonk-Nano-95B-A7B-Heterosis-UD-Q3_K_XL-Basalt-Uncensored es un empaquetado en un único archivo `.basalt` de un modelo Mixture of Experts (MoE) de aproximadamente 95.000 millones de parámetros totales y unos 7.000 millones activos, derivado de `botBehavior/NemoChonk-Nano-95B-A7B-Heterosis`, que a su vez es una variante con rechazo ablacionado (uncensored) de `mistralai/NemoChonk-Nano-95B-A7B-Preview`, conocido como Mistral-5-Nano-Preview. Lo publica el usuario DarkKitsune en Hugging Face con fecha del 22 de diciembre de 2026.

El modelo emplea arquitectura MoE con capacidades de visión (pipeline `image-text-to-text`, codificador Pixtral) y una ventana de contexto entrenada de 1.048.576 tokens. Esta versión concreta es una cuantización híbrida: las matrices de expertos del tronco mantienen en su mayoría formato MXFP4 bit-exacto (43 de 56 matrices), mientras que 9 proyecciones *down* se cuantizan a IQ3_S y 4 a IQ3_XXS usando una imatrix propia; las partes densas, de visión y MTP se copian en su formato nativo MXFP8 sin pasar por GGUF con pérdida.

Es relevante ahora porque combina tres tendencias del ecosistema open source de finales de 2026: modelos MoE de 95B pensados para ejecutarse con huella de memoria reducida, cuantizaciones híbridas de alta precisión (Q3_K_XL con MXFP8 denso), y un formato de packing específico (Basalt / Basalt-Ada) con decodificación especulativa MTP integrada y servidor propio. La model card reporta pruebas reales en una RTX 4070 SUPER de 12 GB, con carga de 49,7 GiB y decodificación de ~21–25 tok/s activando el drafter MTP.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con rama de visión Pixtral y drafter MTP; base Mistral-5-Nano-Preview |
| Parámetros totales | ~95B (95B según el nombre del modelo; recuento exacto no disponible) |
| Parámetros activos | ~7B (A7B en el nombre del modelo) |
| Longitud de contexto | 1.048.576 tokens (entrenado) |
| Tipos de cuantización | Híbrida: MXFP4 (43 de 56 matrices expertas del tronco), IQ3_S (9 proyecciones down), IQ3_XXS (4 proyecciones down), MXFP8 nativo en denso/visión/MTP; imatrix propia; empaquetado en un solo archivo `.basalt` |
| Idiomas soportados | Inglés (en) |
| Licencia | no disponible |
| Formato de pesos | `.basalt` (Basalt / Basalt-Ada); derivado de safetensors del modelo base |

## Arquitectura y entrenamiento

El modelo base es Mistral-5-Nano-Preview en su arquitectura MoE, con expertos del tronco y expertos MTP (Multi-Token Prediction) además de un codificador de visión Pixtral. La variante Heterosis de botBehavior aplica una ablación del comportamiento de rechazo (refusal ablation) para eliminar las negativas del modelo original. Esta ficha cubre la cuantización de DarkKitsune, que reorganiza y cuantiza las matrices: 43 de las 56 matrices expertas del tronco se mantienen en MXFP4 bit-exacto (las 28 *up* y 15 *down*), mientras que 9 proyecciones *down* se rebajan a IQ3_S y 4 a IQ3_XXS; los expertos MTP conservan su MXFP4 original.

La innovación técnica principal de esta versión reside en la imatrix: se calibró sobre una mezcla diversa de texto wiki y web, código, matemáticas, textos de negocios, documentos y tokens reales extraídos de sesiones de agente con contexto largo del autor (incluidos tokens de control ChatML). Además, los tensores densos, de visión y MTP no se re-cuantizan a Q6_K/Q8_0 como hace Unsloth en su `UD-Q3_K_XL`, sino que se copian en su MXFP8 nativo desde los safetensors de Heterosis, evitando el round-trip con pérdida por GGUF. No se describe en la información proporcionada el esquema de entrenamiento (tokens, composición del dataset pre-entrenamiento, RLHF/DPO), más allá de que el base es una ablación de un modelo de Mistral.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Razonamiento con niveles de esfuerzo configurables (`low` / `high` / `max`) y modo de "pensamiento" (etiquetas *think*).
- Programación y tareas de código, con el modelo etiquetado como `coding`, `coder` y `reasoning`.
- Input multilingüe limitado a inglés según la etiqueta de idioma.
- Entrada de imagen junto con texto (pipeline `image-text-to-text`), con codificador Pixtral integrado mediante la opción `--vision dynamic`.
- Comprensión de contexto largo: ventana entrenada de 1.048.576 tokens; la model card menciona calidad de código y razonamiento retenida "a plena longitud de 1 millón".
- Decodificación especulativa integrada mediante drafter MTP (`--spec 4`), desactivable con `--spec 0`.
- Uso agéntico y de conversación, etiquetado como `agentic` y `conversation`.
- Es un modelo *uncensored* (*abliterated*): se ha ablacionado el mecanismo de rechazo, por lo que responde a instrucciones que el modelo original rechazaría.

## Casos de uso

- Servidor de razonamiento con contexto largo: con `max-context 1048576`, se pueden procesar documentos extensos o sesiones de agente con histórico larguísimo sin truncar; el formato `.basalt` gestiona el contexto largo sacrificando VRAM de la caché de expertos.
- Generación y refactorización de código en pipelines de CI/CD: el modelo etiqueta soporte de código/razonamiento y puede integrarse como servicio HTTP desde Basalt (`basalt serve ... --port 8080`) para revisar diffs o generar tests.
- Automatización agéntica en local: las sesiones con herramientas y control ChatML se usan como referencia en la imatrix, y el modelo se etiqueta como agéntico, por lo que encaja en agentes que encadenan herramientas y pasos de razonamiento.
- Análisis de imágenes con texto: la opción `--vision dynamic` carga el codificador Pixtral, permitiendo responder preguntas sobre capturas, diagramas o capturas de pantalla junto con instrucciones textuales.
- Investigación de seguridad y red-teaming: al ser una variante *abliterated* / *uncensored*, resulta adecuada para estudiar el comportamiento de modelos sin rechazo y comparar sesgos o respuestas frente al base mastral.
- Despliegue en un único nodo de 64–128 GB combinando VRAM y RAM: la propia model card indica 64 GB+ combinados como recomendado, lo que permite servir el modelo en una máquina única para prototiping y uso personal.
- Generación con decodificación especulativa para reducir latencia: con `--spec 4`, la MTP mejora el throughput; se midió 21–25 tok/s en una RTX 4070 SUPER de 12 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta una prueba cualitativa de visión ("blue-circle image test → Blue") y una medición de decodificación de ~21–25 tok/s con MTP en una RTX 4070 SUPER de 12 GB cargando 49,7 GiB en ~5 min y con 46/512 expertos por capa en VRAM a 512K de contexto.

## Requisitos de hardware

- Peso del paquete en el repositorio: 56,8 GB; en disco el archivo `.basalt` único.
- Model card indica que los pesos densos ocupan ~4,3 GiB en una tarjeta de 12 GB y que los contextos largos reducen el espacio disponible para la caché de expertos.
- Recomendado: 64 GB+ de VRAM/RAM combinados; 128 GB es la configuración "cómoda" según el autor.
- Verificado por el autor en RTX 4070 SUPER 12 GB: carga 49,7 GiB (probablemente con descarga a RAM), 46/512 expertos por capa residentes en VRAM a 512K, 21–25 tok/s de decode con MTP.
- Despliegue: servidor Basalt / Basalt-Ada (no soporta NVFP4). Comandos de ejemplo: `basalt serve ... --gpu 0 --max-context 1048576 --kv fp8 --vision dynamic --spec 4 --port 8080`, o configuración JSON equivalente.
- No se proporciona soporte explícito para vLLM, llama.cpp, Ollama o TGI; el formato `.basalt` es específico del servidor Basalt.
- Recomendaciones de precisión KV: `kv fp8`; `vram-reserve-mib: 512` en el config de ejemplo.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DarkKitsune/NemoChonk-Nano-95B-A7B-Heterosis-UD-Q3_K_XL-Basalt-Uncensored | MoE ~95B (~7B activos), híbrido Q3_K_XL/MXFP8 | 1.048.576 | no disponible | Hugging Face, formato `.basalt` |
| botBehavior/NemoChonk-Nano-95B-A7B-Heterosis (base) | MoE ~95B (~7B activos), safetensors abliterado | no disponible en la información | no disponible | Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (alias Mistral-5-Nano-Preview) | MoE ~95B (~7B activos) | no disponible en la información | no disponible | Hugging Face |
| Cuantizaciones UD-Q3_K_XL de Unsloth para este base | MoE ~95B mitigado, Q6_K/Q8_0 en denso + MXFP4 expertos | 1M (según la model card) | no disponible | Hugging Face (referencia citada, no incluida con datos) |

No se dispone de modelos comparables adicionales con datos medibles de benchmarks en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si se permite uso comercial ni qué condiciones impone; conviene verificar antes de producción.
- Es un modelo *uncensored* / *abliterated*: ha recibido una ablación del rechazo, lo que puede incrementar la probabilidad de respuestas dañinas y requiere filtros externos si se expone a usuarios.
- Riesgo de alucinación inherente a modelos de lenguaje de este tamaño y a cuantizaciones agresivas (Q3).
- Solo idioma inglés: no se soporta castellano ni otros idiomas según la etiqueta.
- Es una cuantización con pérdida: aunque la imatrix retiene calidad, hay reducción de precisión frente al base MXFP8 en 13 de las proyecciones expertas down.
- Contexto 1M entrenado, pero el rendimiento real en contextos extremos con 12 GB de VRAM dependerá de la caché de expertos fuera de VRAM, con penalización de latencia.
- Formato `.basalt` propietario del servidor Basalt/Basalt-Ada; no es portable a GGUF, vLLM ni Ollama sin reconversión.
- La model card indica 64 GB+ combinados de VRAM/RAM recomendados, por lo que en GPU consumer puede ser lento o inestable según el contexto.
- No se han publicado benchmarks objetivos (MMLU, HumanEval, GSM8K, etc.), por lo que la comparación cualitativa con alternativas no es verificable.
- El modelo base Heterosis proviene de una ablación; el comportamiento puede divergir del Mistral-5-Nano-Preview oficial, incluyendo capacidad de razonamiento y estabilidad.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/DarkKitsune/NemoChonk-Nano-95B-A7B-Heterosis-UD-Q3_K_XL-Basalt-Uncensored
- Modelo base: https://huggingface.co/botBehavior/NemoChonk-Nano-95B-A7B-Heterosis
- Modelo original de Mistral (alias Mistral-5-Nano-Preview): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview (no listado en la información proporcionada; referencia nominal)
