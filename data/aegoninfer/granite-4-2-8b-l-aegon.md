# AegonInfer/Granite-4.2-8B-L-aegon

## Resumen

Granite-4.2-8B-L-aegon es un paquete de pesos cuantizados del modelo base ibm-granite/granite-4.2-8b, publicado por AegonInfer en formato propietario `.aegon` v1 para su motor de inferencia en dispositivo Aegon, orientado a Android sobre GPU Adreno con Vulkan. El modelo subyacente es un decoder denso de tipo transformer con atención GQA y SwiGLU, de 40 capas, 8.000 millones de parámetros y vocabulario de 100.352 tokens.

La relevancia de este artefacto no está en la arquitectura del modelo, heredada íntegramente del upstream de IBM, sino en el empaquetado: cuantización simétrica de 4 bits por grupo de 32 elementos (Q4_G32, 4,5 bits por peso), tensores alineados a 128 bytes y config y tokenizer embebidos para arranque por `mmap` sin copias. El archivo único ocupa 4,95 GB (4,61 GiB).

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, se creó el 21 de diciembre de 2026 y se actualizó el 30 de diciembre de 2026. El único perfil de cuantización publicado es `q4` y el único backend verificado en la documentación del autor es Vulkan sobre Snapdragon 8 Gen 3; no hay ruta publicada para el NPU Hexagon v75.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decoder transformer denso con GQA y SwiGLU, 40 capas (32 cabezas Q / 8 cabezas KV, hidden size 4096, intermediate size 12800) |
| Parámetros totales | 8B (modelo base); el empaquetado no declara recuento exacto |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens en la configuración de benchmark publicada (`--max-ctx 2048`); contexto nativo del upstream no disponible en la información proporcionada |
| Tipos de cuantización | Un solo perfil: `q4` (Q4_G32, 4 bits simétricos por grupo de 32, 4,5 bits por peso, escalas FP16 alineadas a 128 bytes); pesos de RMSNorm en FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (incluye texto completo de la licencia en el repo) |
| Formato de pesos | `.aegon` v1 (archivo único `Granite-4.2-8B-L.aegon`, 4.948.584.448 bytes); no se publican GGUF ni safetensors en este repo |

## Arquitectura y entrenamiento

La arquitectura es la del upstream Granite 4.2 8B: un decoder denso de 40 capas con grouped-query attention (32 cabezas de consulta y 8 de clave/valor), bloque SwiGLU en las capas de alimentación (intermediate size 12800), hidden size 4096 y vocabulario de 100.352 tokens. No hay componentes MoE, SSM ni encoder de visión; el modelo es estrictamente de texto.

El empaquetado de AegonInfer parte de los safetensors BF16 oficiales de la revisión `a7042144125ce5ae64f89610e8289647fc000b9a` del repositorio upstream. Todas las proyecciones lineales del tronco se convierten a Q4_G32 (nibbles de 4 bits empaquetados con escalas FP16 por cada 32 elementos, alineadas a 128 bytes para cargas directas HVX/NEON/Vulkan), mientras que los pesos de RMSNorm se mantienen en FP32. Cada tensor queda alineado a 128 bytes y el archivo embebe config y tokenizer. No se aporta información sobre datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF o DPO; esa información corresponde al modelo base y no está en la documentación proporcionada.

En cuanto a técnicas de aceleración, el único mecanismo documentado es la decodificación especulativa por n-gramas integrada en el motor (`AEGON_SPECULATIVE=1`), sin drafter neuronal asociado. Los benchmarks del autor reportan mejoras sustanciales con esta técnica en tareas de tipo recuperación ("needle").

## Capacidades

- Generación de texto autoregresiva en inglés u otros idiomas según el modelo base, cuyo soporte idiomático no está declarado en este repositorio.
- Inferencia puramente local en dispositivo Android, sin SDK propietario de terceros y sin conversión GGUF en el dispositivo.
- Copia cero por `mmap` al arranque, gracias a la alineación a 128 bytes y a la inclusión de config y tokenizer en el archivo.
- Decodificación especulativa por n-gramas activable mediante la variable de entorno `AEGON_SPECULATIVE=1`.
- Ejecución sobre backend Vulkan (GPU Adreno), según la documentación, exclusivamente en Snapdragon 8 Gen 3.
- Verificación de integridad por SHA-256 mediante `manifest.json`.
- No incluye capacidades de visión, audio ni encoder multimodal.
- La documentación proporcionada no detalla soporte de tool calling, function calling ni razonamiento multi-paso; corresponden al modelo base y no se confirman aquí.

## Casos de uso

- Asistentes offline en teléfono Android: un modelo de 8B cuantizado a 4 bits que cabe en 4,86 GB de RSS pico permite dictado, resumen y respuesta a preguntas sin conexión en un S24 Ultra o dispositivo equivalente con al menos 6,1 GB de RAM libre.
- Recuperación sobre documentos locales con ventana de 2048 tokens: los benchmarks de tipo "needle" a 2048 tokens con especulación n-gram alcanzan 22,3-23,1 tok/s, lo que lo hace viable para lectura y respuesta sobre pasajes cortos extraídos de ficheros en el dispositivo.
- Generación de texto en modo avión o en entornos con restricción de privacidad, ya que no hay salida de red obligatoria: borradores de correo, reescritura y resumen de notas personales.
- Integración en aplicaciones Android mediante Aegon Bench o `aegon-cli`: descarga del `.aegon` con verificación SHA-256 y ejecución directa con `--backend vulkan`, simplificando el despliegue frente a pipelines GGUF.
- Prototipado de pipelines de inferencia on-device para evaluar el impacto de la cuantización Q4_G32 frente a BF16 upstream en tareas de longitud fija (2048 tokens).
- Evaluación de latencia y consumo en entornos de desarrollo: prefill medido en 69 tok/s y decode de 8,2 a 10,6 tok/s en prosa, datos útiles para dimensionar la política de caché y el límite de RAM del dispositivo.

## Benchmarks y rendimiento

Datos medidos por el autor en Samsung Galaxy S24 Ultra (SM-S928U1), Snapdragon 8 Gen 3 (Adreno 750, Vulkan 1.3 + Hexagon v75), `--temp 0`, sin SDK propietarios, con 160 tokens nuevos y `--max-ctx 2048`. Las columnas de decodificación indican `plain / spec` en tokens por segundo con decodificación especulativa n-gram.

| Backend | Prose (tok/s) | Needle (tok/s) | Needle_long (tok/s) | Prefill needle (tok/s) | RSS pico |
|---|---|---|---|---|---|
| Vulkan | 8,2 / 10,6 | 8,2 / 22,3 | 9,7 / 23,1 | 69 | 4,86 GB |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: 4,6 GB de memoria GPU fijada en RAM para cargar los pesos; el guardián de memoria del motor (margen de seguridad por defecto de 1,5 GB) exige al menos 6,1 GB de `MemAvailable`.
- Backend obligatorio en Snapdragon 8 Gen 3: Vulkan sobre Adreno. El NPU Hexagon v75 no sirve porque los pesos de 8B exceden la ventana de direccionamiento de 32 bits.
- Dispositivo de referencia verificado: Samsung Galaxy S24 Ultra (SM-S928U1); el RSS pico medido es de 4,86 GB.
- No cabe en GPUs de consumo estándar con el runtime publicado: el formato `.aegon` solo lo consume el motor Aegon, orientado a Android. No se documenta ruta para llama.cpp, vLLM, Ollama ni TGI.
- Despliegue documentado: aplicación Aegon Bench en Android, que descarga el archivo y verifica SHA-256, o la herramienta `aegon-cli` con `--backend vulkan`.
- Rendimiento observado: 69 tok/s de prefill en tarea needle, 8,2-10,6 tok/s de decodificación en prosa y hasta 22,3-23,1 tok/s con especulación n-gram en tareas de recuperación. No se reportan latencias p50/p99 ni consumo energético.

## Comparativa con modelos similares

| Modelo | Parámetros / tipo | Contexto | Cuantización / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite-4.2-8B-L-aegon (este) | 8B denso, empaquetado del Granite 4.2 8B | 2048 en benchmark publicado | `.aegon` v1, Q4_G32 | Apache 2.0 | Repo en HF, runtime Aegon para Android |
| ibm-granite/granite-4.2-8b | 8B denso | No disponible | Safetensors BF16 | Apache 2.0 | Repo upstream en HF |
| Alternativas de 7-9B densas para inferencia local (formato GGUF) | 7-9B densas | No disponible | GGUF Q4 | Según modelo | Amplia disponibilidad en runtimes de escritorio |

No se dispone en la información proporcionada de datos comparativos de rendimiento con modelos de la misma categoría; las alternativas para móvil con motor comparable no están documentadas.

## Limitaciones y advertencias

- Dependencia total de un runtime propietario (Aegon) y de un formato propietario (`.aegon` v1): el checkpoints no es utilizable directamente en vLLM, llama.cpp, Ollama o TGI.
- Compatibilidad verificada únicamente en Snapdragon 8 Gen 3 con Vulkan; en otros SoC Adreno no se han publicado pruebas.
- Exclusión del NPU Hexagon v75 por límite de direccionamiento de 32 bits: no se aprovecha el acelerador neural en esta configuración.
- Requisito de memoria alto para un dispositivo móvil: 6,1 GB de `MemAvailable` mínimo; dispositivos con menos RAM libre rechazarán la carga.
- Ventana efectiva de 2048 tokens en los benchmarks del autor; prompts más largos no están verificados y el contexto nativo del upstream no se declara.
- Modelo solo texto: no hay encoder de visión pese a la ausencia de declaración de idiomas ni de capacidades multimodales.
- Riesgo de alucinación y sesgos propios del modelo base de 8B cuantizado a 4 bits: la cuantización Q4_G32 introduce una pérdida de precisión adicional respecto al BF16 upstream que no se cuantifica en la documentación.
- Repositorio sin tracción: 0 descargas y 0 likes, lo que reduce la garantía de mantenimiento y soporte de terceros.
- La licencia Apache 2.0 permite uso comercial de los pesos; el motor Aegon y su formato tienen licencia y condiciones propias no descritas en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AegonInfer/Granite-4.2-8B-L-aegon
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Sitio del motor Aegon: https://aegoninfer.dev
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Ficheros del repo mencionados en la model card: `LICENSE`, `manifest.json`, `BENCHMARKS.md` (no hay URL directa proporcionada)
