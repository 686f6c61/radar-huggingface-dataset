# koolara/google_gemma-4-26B-A4B-it-Hybrid-Global5-GGUF

## Resumen
`google_gemma-4-26B-A4B-it-Hybrid-Global5-GGUF` es una cuantización GGUF comunitaria, no oficial, del modelo multimodal `google/gemma-4-26B-A4B-it` de Google DeepMind. El autor, `koolara`, aplica el método Hybrid-Global5 de Sunny para mezclar dos archivos GGUF ya cuantizados por bartowski (uno en `Q6_K` y otro en `IQ4_XS`) de forma byte-exacta, sin volver a cuantizar. El resultado es un GGUF de 14,92 GiB, 658 tensores y 25.233.142.046 parámetros totales que conserva en alta precisión las capas de atención, el FFN compartido, los routers y las capas globales, mientras que los expertos enrutados de las 25 capas de ventana deslizante se mantienen en 4 bits.

El interés de este archivo es que permite ejecutar un modelo MoE multimodal de aproximadamente 25.000 millones de parámetros totales con arquitectura híbrida (atención de ventana deslizante más capas globales) en GPUs consumer de 8 GB mediante `llama.cpp`, usando caché KV en `f16` y una ventana de contexto probada de 64K. La cuantización mantiene la capacidad de visión si se adjunta el proyector `mmproj` Q8_0 en CPU.

Es relevante porque ofrece una alternativa de compromiso entre el `Q6_K` oficial de 21,29 GiB y el `IQ4_XS` puro de 13,23 GiB, preservando las capas globales a alta precisión, responsables de la atención más allá de la ventana deslizante de 1.024 tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con capas de atención de ventana deslizante y capas globales de atención completa |
| Parámetros totales | 25.233.142.046 (metadatos del Hub) |
| Parámetros activos | No disponible (el nombre indica A4B; el dato exacto no consta en la información) |
| Longitud de contexto | 64K probada en esta cuantización; el modelo base soporta nativamente hasta 256K |
| Tipos de cuantización | Mezcla: `Q6_K`, `Q8_0`, `IQ4_XS`, `IQ4_NL`, `F32` (atención y FFN compartido en Q8_0/Q6_K, expertos enrutados de capas globales en Q6_K/Q8_0, expertos enrutados de capas de ventana en IQ4_XS/IQ4_NL) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 según metadatos del Hub; el enlace de licencia apunta a `ai.google.dev/gemma/docs/gemma_4_license` |
| Formato de pesos | GGUF v3, 658 tensores, alineación 32, un solo archivo de 14,92 GiB |

## Arquitectura y entrenamiento
El modelo base `google/gemma-4-26B-A4B-it` es un transformer de mezcla de expertos (MoE) híbrido. Dispone de 30 bloques de atención repartidos entre 25 capas de ventana deslizante y 5 capas globales de atención completa (`blk.5`, `blk.11`, `blk.17`, `blk.23`, `blk.29`). Las capas globales emplean `V=K` atados. La ventana deslizante es de 1.024 tokens; las capas globales cubren la atención más allá de esa ventana. El modelo también incorpora un FFN compartido además de los expertos enrutados, y una `token_embd` atada al output. No se conoce en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF, DPO o similares.

Esta cuantización concreta no reentrena ni re-cuantiza: empalma byte a byte tensores de dos GGUFs fuente. Del `Q6_K` de bartowski (608 tensores, 5,31 GiB) toma `token_embd`, los 30 bloques de atención, el FFN compartido, routers, normas y escalas F32, además de los expertos enrutados de las 5 capas globales (`ffn_gate_up_exps` en Q6_K y `ffn_down_exps` en Q8_0). Del `IQ4_XS` (50 tensores, 9,60 GiB) toma los expertos enrutados de las 25 capas de ventana deslizante: `ffn_gate_up_exps.weight` en IQ4_XS y `ffn_down_exps.weight` en IQ4_NL. Cada tensor fue verificado por SHA-256 de sus 64 KiB iniciales y finales contra los bytes de origen. No hay segunda pasada de cuantización ni recálculo de escalas.

## Capacidades
- Generación de texto conversacional en modo instrucción (`-it`).
- Razonamiento y generación de texto con plantilla de chat propia heredada del `Q6_K` fuente.
- Procesamiento multimodal de imagen y vídeo si se acopla el proyector `mmproj` Q8_0 de Gemma 4 26B-A4B en CPU (`--no-mmproj-offload`).
- Soporte de contexto largo: hasta 256K en el modelo base; 64K validado en esta cuantización con caché KV en `f16`.
- Integración con `llama.cpp` y compatibilidad con endpoints etiquetados como `endpoints_compatible`.
- Capacidades de tool calling, agentes, matemáticas, código y multilingüismo: no constan de forma explícita en la información disponible; deben verificarse contra la model card del modelo base.

## Casos de uso
- Atención al cliente con historial largo: la combinación de capas globales en alta precisión y una ventana de 64K con caché KV en `f16` permite sostener conversaciones multi-turno con mucho contexto sin deterioro apreciable de la atención lejana, con un peso de 14,92 GiB.
- Asistente de escritorio con GPU de 8 GB: al caber en 8 GB de VRAM permitiendo además una caché `--moe-cache-mib`, se puede ejecutar localmente en portátiles con RTX 3070 Laptop o similar y obtener del orden de 59-60 tok/s en decodificación.
- Análisis de documentos e imágenes en local: adjuntando el `mmproj` Q8_0 en CPU el modelo mantiene la entrada de visión y vídeo, útil para transcripción visual o resúmenes de capturas sin subir datos a la nube.
- Despliegue en entornos con restricciones de memoria: 14,92 GiB frente a 21,29 GiB del `Q6_K` permite instalar el modelo en servidores con 16 GB de VRAM o en configuraciones parcialmente offloaded.
- Laboratorio de evaluación de cuantizaciones: al ser una mezcla determinista con SHA-256 público, sirve para comparar calidad frente a `Q6_K` y `IQ4_XS` en la misma máquina y con la misma caché KV.
- Asistente multimodal integrado en `llama.cpp`: por su formato GGUF v3 con 658 tensores y plantilla de chat embebida, se puede cargar directamente en herramientas que hablen el protocolo de `llama.cpp`, incluidas integraciones compatibles con endpoints.
- Procesamiento de código y razonamiento en local con ventana de 64K: útil para revisar archivos largos o cadenas de pasos con contexto amplio, aunque conviene validar calidad frente al `Q6_K` si el caso de uso es sensible.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento explícito es la velocidad de decodificación medida por el autor: aproximadamente 59-60 tok/s en generaciones de 512 tokens con contexto de 64K sobre una RTX 3070 Laptop de 8 GB.

## Requisitos de hardware
- VRAM para inferencia: 14,92 GiB de pesos GGUF. Con caché KV en `f16` y 64K de contexto, el autor indica que el modelo más una caché `--moe-cache-mib` cabe en 8 GB de VRAM (presumiblemente con offload parcial de capas en `llama.cpp`).
- GPU recomendadas: RTX 3070 Laptop 8 GB (medida por el autor); por el tamaño del archivo, también son razonables GPUs consumer de 16-24 GB (RTX 4080, RTX 4090, RTX 3090) y GPUs de datacenter como A100 o H100 para cargas concurrentes.
- Cabida en GPU consumer: sí, con offload y caché MoE reducida en 8 GB; carga completa sin offload requiere al menos 16 GB de VRAM.
- Opciones de despliegue: `llama.cpp` (formato nativo GGUF v3); compatibilidad declarada con endpoints; no consta soporte específico para vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: ~59-60 tok/s de decodificación con 512 tokens generados y 64K de contexto en RTX 3070 Laptop 8 GB.
- Ajustes recomendados: caché KV en `f16` (`--cache-type-k f16 --cache-type-v f16`); el autor advierte de que cuantizar la KV de Gemma 4 a `q8_0` elimina gran parte de la ganancia de calidad del 6 bits sin apenas ahorrar memoria.

## Comparativa con modelos similares

| Modelo / archivo | Parámetros | Contexto | Tamaño | Licencia | Notas |
|---|---|---:|---:|---|---|
| Este archivo (Hybrid-Global5 Q6Dense+IQ4MoE) | 25,23 B totales | 64K probado (256K nativo) | 14,92 GiB | Apache 2.0 | Mezcla byte-exacta de Q6_K y IQ4_XS de bartowski |
| bartowski `Q6_K` (base del empalme) | 25,23 B totales | 64K-256K según configuración | 21,29 GiB | Apache 2.0 | Máxima fidelidad, no cabe en 8 GB |
| bartowski `IQ4_XS` (base del empalme) | 25,23 B totales | 64K-256K según configuración | 13,23 GiB | Apache 2.0 | Mejor tamaño, menor precisión en atención y capas globales |
| `Sunny6938/Boulesis-v2.1-26B-A4B-Hybrid-GGUF` | 25,23 B totales (referencia) | No disponible | No disponible | No disponible en la información | Referencia previa del método Hybrid-Global5 |

## Limitaciones y advertencias
- Cuantización no oficial: es una aplicación independiente del método de Sunny, sin relación con Google ni con Sunny; no hay garantía de soporte mantenido.
- Riesgo de calidad inferior frente al `Q6_K`: los expertos enrutados de las 25 capas de ventana deslizante se degradan a 4 bits (`IQ4_XS`/`IQ4_NL`); la pérdida exacta frente a `Q6_K` no está cuantificada en la información disponible.
- Caché KV: cuantizarla a `q8_0` reduce la ventaja del 6 bits; se recomienda `f16`, lo que a su vez consume más VRAM en contextos largos.
- Requiere el proyector `mmproj` Q8_0 de Gemma 4 26B-A4B aparte para mantener capacidades de visión y vídeo; no está incluido en el repositorio.
- El repositorio no declara idiomas soportados ni resultados de benchmarks.
- La licencia Apache 2.0 figura en los metadatos del Hub, pero el enlace apunta a la licencia de Gemma en `ai.google.dev`, lo que puede implicar condiciones adicionales propias de Gemma; conviene revisarlas antes de uso comercial.
- Modelo base `-it` con plantilla de chat propia: cambios en el prompt o en la plantilla pueden degradar el comportamiento.
- Al ser un MoE híbrido con capas globales, los parámetros activos reales por token no están indicados en la información disponible; las estimaciones de throughput dependen de la caché MoE configurada.
- Sesgos y alucinaciones: no hay información proporcionada sobre evaluación de sesgos, toxicidad o tasa de alucinación.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/koolara/google_gemma-4-26B-A4B-it-Hybrid-Global5-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- GGUFs de bartowski `Q6_K`: https://huggingface.co/bartowski/google_gemma-4-26B-A4B-it-GGUF/blob/main/google_gemma-4-26B-A4B-it-Q6_K.gguf
- GGUFs de bartowski `IQ4_XS`: https://huggingface.co/bartowski/google_gemma-4-26B-A4B-it-GGUF/blob/main/google_gemma-4-26B-A4B-it-IQ4_XS.gguf
- Repo metodológico de Sunny: https://github.com/Sunny6938/boulesis-gemma4-moe-hybrid
- Perfil de Sunny en HF: https://huggingface.co/Sunny6938
- Referencia Hybrid de Sunny: https://huggingface.co/Sunny6938/Boulesis-v2.1-26B-A4B-Hybrid-GGUF
- Gemma en Google DeepMind: https://deepmind.google/models/gemma/
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- SHA-256 del archivo: `e78c51946a761d6443bc487ca514579806cc3a3d71c9c3638464ab7c4f022e5d`
