# 0x5446/Velora-Polish-4B-v7.2-OSS-mlx-6bit

## Resumen

Velora-Polish-4B-v7.2-OSS-mlx-6bit es una cuantizacion MLX de 6 bits del modelo Velora-Polish-4B-v7.2-OSS, un ajuste fino basado en Qwen/Qwen3-4B-Instruct-2507 desarrollado por 0x5446. Su proposito es actuar como pulidor de transcripciones de voz en dispositivo, traductor de dos pasos y gestor de comandos de voz para la aplicacion Velora 2.0 en Apple Silicon. El modelo resuelve un problema concreto: limpiar dictados ASR (eliminar muletillas, aplicar autocorrecciones a mitad de frase, estructurar en parrafos y listas), recuperar terminos mal transcritos por fonetica y decidir acciones de entrega (`replace`, `insert`, `notify`).

El modelo se presenta como una cuantizacion MLX de 6 bits (`q_bits=6`, `group_size=64`) del checkpoint base de 4B, con un footprint en disco de aproximadamente 3,1 GB y un requisito recomendado de 24 GB o mas de memoria unificada en Apple Silicon. Su relevancia actual radica en que esta disenado especificamente para inferencia local en Mac con decodificacion especulativa (Speculative Self-Drafting), un contrato de prompt XML etiquetado y licencia Apache 2.0, lo que lo hace adecuado para flujos de privacidad en el dispositivo.

Arquitectura, autores y contexto: el modelo deriva de Qwen3-4B-Instruct-2507 (arquitectura transformer de Qwen3), se distribuye en formato MLX safetensors y soporta principalmente ingles y chino, con soporte secundario para japones y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (modelo base: Qwen/Qwen3-4B-Instruct-2507) |
| Parametros totales | No disponible (el recuento en Hugging Face figura como no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 6 bits (`q_bits=6`, `group_size=64`); el checkpoint original se publica en BF16 + LoRA |
| Idiomas soportados | en, zh, ja, ko (soporte secundario de ja/ko/fr/de/es heredado de Qwen3 segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (tamano de repo: 3,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer de 4B parametros, y se ajusta con LoRA sobre un contrato de prompt XML multi-tarea y etiquetado (`velora_format.txt = v7.2`). Este contrato define modos explicitos (`dictate`, `translate`, `command`), etiquetas de aplicacion (`<app>chat|code|doc|email|search|general</app>`) y etiquetas de terminos (`<terms>`) para condicionar el vocabulario activo. El resultado se fusiona en BF16 (`safetensors`) y posteriormente se cuantiza a MLX de 6 bits para inferencia en Apple Silicon.

El entrenamiento esta orientado a tareas de pulido de voz: correccion de autocorrecciones habladas, eliminacion de muletillas, formato topic-aware (listas 1./2./3. con negativos explicitos para evitar convertir prosa en vinetas), recuperacion de errores foneticos ASR y resistencia a distractores no pronunciados. Ademas, implementa modos de traduccion fiel de dos pasos (primario EN↔ZH y code-switching ZH-EN) y de comando de voz con acciones de entrega (`replace`, `insert`, `notify`). La model card indica que los splits publicos de ajuste se depuraron con un filtro doble de PII y entidades internas y se auditaron para evitar solapamiento entre entrenamiento y evaluacion. No se detallan el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

La cuantizacion MLX de 6 bits esta pensada para aprovechar la decodificacion especulativa (`PredictedOutputTokenIterator` en `0x5446/mlx-swift-lm`), que permite que el modelo se autoborre un borrador para acelerar la generacion en Metal.

## Capacidades

- Pulido de transcripciones de voz: elimina muletillas y tartamudeos, aplica autocorrecciones a mitad de frase y formatea parrafos y listas topic-aware.
- Adaptacion por aplicacion: modos `chat`, `code`, `doc`, `email`, `search` y `general`.
- Recuperacion de errores foneticos ASR mediante condicionamiento con `<terms>`, resistiendo ademas distractores no pronunciados.
- Traduccion fiel de dos pasos: EN↔ZH como tarea principal, con code-switching ZH-EN y soporte secundario JA/KO/FR/DE/ES heredado de Qwen3.
- Comandos de voz que generan acciones de entrega `<delivery>replace|insert|notify</delivery>` para reescritura in-place, borrador en cursor o tarjetas no destructivas.
- Generacion de texto conversacional, razonamiento y codigo heredados del base Qwen3-4B-Instruct-2507.
- No se documenta soporte de vision, audio de entrada (la entrada es texto transcrito) ni tool calling generico.

## Casos de uso

- Dictado de correo en Mac: el modelo recibe la transcripcion ASR y la reescribe en un correo coherente, aplicando autocorrecciones habladas y respetando el modo `email`; es adecuado porque su suite `E4` reporta 100% de retencion literal y 96,9% de similitud media de edicion.
- Actas y documentos largos: en modo `doc` convierte dictados extensos en prosa estructurada sin generar vinetas innecesarias; la model card reporta 100% de negativos sin lista en prosa larga.
- Reparacion de transcripciones tecnicas con jerga: al pasar una lista de terminos activos en `<terms>`, corrige errores foneticos como "coober netties" a "Kubernetes"; la suite `E2` reporta 95,8% de acierto en `<terms>`.
- Traduccion EN↔ZH en tiempo real dentro de Velora: el modo `translate` produce traducciones fieles de dos pasos con cero deriva en numeros, URLs y listas segun `E6`.
- Comandos por voz en aplicaciones: el modo `command` decide si reemplazar, insertar o notificar; `E7` reporta 100% (60/60) de acierto en `<delivery>`.
- Asistentes de notas privados en dispositivo: al ejecutarse sobre Apple Silicon con MLX 6 bits y 3,1 GB en disco, permite dictado y pulido local sin enviar transcripciones a la nube.
- Procesamiento de codigo-switch ZH-EN: util para usuarios bilingues que dictan mezclando chino e ingles, con evaluacion especifica en `E2` y la comprobacion de paridad `zh_en_codeswitch`.

## Benchmarks y rendimiento

Resultados publicados en la model card para la referencia BF16 (evaluacion determinista, `temp=0.0`, `enable_thinking=False`, en NVIDIA A10G, 386 elementos apartados):

| Suite de evaluacion | Puntuacion | Notas |
|---|---:|---|
| `E2` Tech Code-Switch & AEC (72 casos) | 85,4% exactitud positiva / 0,0% falsas ediciones en negativos | Contexto 75,0%, `<terms>` 95,8% |
| `E3` Format Structure (64 casos) | 93,3% List F1 / 100% negativos sin lista | Retencion literal 100%, ITN 100%, parrafos 66,7% |
| `E4` Short Work Dictation (60 casos) | 100% sin fuga de respuesta / 100% literal | Similitud media de edicion 96,9% |
| `E6` Two-Step Translate (60 casos) | 100% script / 100% estructura / 100% literal | Cero deriva en numeros, URLs y listas |
| `E7` Voice Command `<delivery>` (60 casos) | 100,0% (60/60) | `insert` 20/20, `notify` 20/20, `replace` 20/20 |
| `E_struct_v72` Hard Structure (40 casos) | 85,0% global / 100,0% precision en negativos | Multiparrafo y listas 1-2-3 con negativos de prosa pura |
| `E_en_dev_v72` Pure EN Dev (30 casos) | 93,3% global / 0,0% alucinacion por distractor | 100% recall de hotwords foneticas (6/6), 100% prosa larga sin lista (6/6) |

No se publican resultados de benchmarks generales como MMLU, HumanEval o GSM8K en la informacion disponible. Las metricas de latencia especulativa y paridad MLX 6 bits en Apple Silicon se remiten al repositorio hermano MLX.

## Requisitos de hardware

- Soporte prioritario: Apple Silicon con MLX. La model card indica un perfil de calidad recomendado de 24 GB o mas de memoria unificada.
- Footprint MLX 6 bits en disco: aproximadamente 3,1 GB (tamano de repo 3,3 GB).
- Footprint BF16 del checkpoint original: aproximadamente 8,1 GB.
- Verificacion reportada: Apple M1 (Virtual) con 7 GB de memoria unificada, superando 3/3 comprobaciones deterministas de paridad Metal (`en_self_correct_list`, `en_distractor_zero_halluc`, `zh_en_codeswitch`) con 0 fugas de etiquetas think.
- Despliegue: libreria `mlx`; integracion directa en Velora 2.0 (macOS 14+ en Apple Silicon, instalable via Homebrew Cask `0x5446/velora/velora`) y en `0x5446/mlx-swift-lm` para la decodificacion especulativa. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este repo.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card remite a las metricas estampadas en el repositorio MLX 6 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Velora-Polish-4B-v7.2-OSS-mlx-6bit | No disponible (base 4B) | No disponible | Pulido de dictado, traduccion y comandos de voz en dispositivo | Apache 2.0 | MLX 6 bits en Hugging Face |
| Velora-Polish-1.7B-v7.2-OSS-mlx-6bit | No disponible (base 1,7B) | No disponible | Mismo proposito para equipos de 8-16 GB | Apache 2.0 | MLX 6 bits en Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | No disponible en la informacion | Modelo instructivo general | Apache 2.0 | Hugging Face |

La comparativa con modelos generalistas de pulido de dictado ajenos a la familia Velora no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros en la plataforma figura como no verificado; no se debe inferir tamano de pesos ni VRAM a partir de dicho recuento.
- La longitud de contexto no esta documentada en la informacion disponible.
- El soporte fuerte de idiomas se limita a ingles y chino (mas code-switching ZH-EN); JA, KO, FR, DE y ES se heredan del modelo base y no se evaluan en las suites publicadas.
- Los benchmarks son especificos de las tareas Velora (E2-E7, E_struct_v72, E_en_dev_v72) y no reflejan rendimiento generalista en MMLU, HumanEval o GSM8K.
- Parte de las suites (`E2-E7`) se ejecutaron bajo un prompt de evaluacion legacy congelado `v7`, no `v7.2`, segun la propia model card.
- La evaluacion de referencia es BF16 en NVIDIA A10G; la paridad de la cuantizacion MLX 6 bits solo se verifico en 3 comprobaciones deterministas en un M1 virtual con 7 GB.
- El modelo esta disenado como componente de Velora 2.0 y depende de un contrato de prompt XML etiquetado (`velora_format.txt = v7.2`); usarlo fuera de ese contrato puede degradar su comportamiento.
- Riesgo de alucinacion en terminos no presentes en `<terms>`: aunque se evalua con 0,0% de alucinacion por distractor en `E_en_dev_v72`, no se garantiza en otros dominios.
- No hay documentacion sobre sesgos conocidos del ajuste; hereda los del modelo base Qwen3-4B.
- La licencia Apache 2.0 permite uso comercial, pero los derechos y avisos del modelo base Qwen deben respetarse.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/0x5446/Velora-Polish-4B-v7.2-OSS-mlx-6bit
- Repositorio BF16 de origen: https://huggingface.co/0x5446/Velora-Polish-4B-v7.2-OSS
- Version hermana 1.7B 8-16 GB: https://huggingface.co/0x5446/Velora-Polish-1.7B-v7.2-OSS-mlx-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Sitio web: https://velora.novabox.ai
- Codigo fuente de Velora: https://github.com/0x5446/velora
- Analisis de arquitectura (decodificacion especulativa MLX): https://velora.novabox.ai/blog/speculative-mlx/
- Repositorio `mlx-swift-lm`: https://github.com/0x5446/mlx-swift-lm
