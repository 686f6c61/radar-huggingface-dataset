# Lazm0/Marrow-1.5-30B-Citri-Uniform-Q4_K-GGUF

## Resumen

Marrow-1.5-30B-Citri-Uniform-Q4_K-GGUF es una cuantizacion GGUF en formato Q4_K uniforme del modelo multimodal meepen/Marrow-1.5-30B, publicada por el usuario Lazm0. No es un modelo nuevo, sino una conversion especifica de pesos pensada para ejecutarse en el motor Citri Vulkan sobre GPUs AMD RDNA3 (en concreto RX 7900 XTX, gfx1100). El modelo base es un transformer multimodal de 30B con torre de vision Muse-Glimmer 1.5 y capacidad image-text-to-text.

El valor diferencial de esta cuantizacion reside en la disposicion uniforme de bloques de 256 pesos con un unico par (scale, min) por superbloque, en lugar de los 8 subescalas de un Q4_K estandar. Esto permite que las 417 matrices de pesos superen la verificacion citri_row_strips y aprovechen la ruta rapida de matrices cooperativas INT8 de 16 filas (v_wmma_i32_16x16x16_iu8) en Citri Vulkan, con entorno de 16 propuestas en decodificacion especulativa en lugar de 7.

El repositorio incluye tambien un drafter DFlash-2 cuantizado (meepen/Marrow-1.5-30B-assistant) para decodificacion especulativa, y fija sliding_window a 3072 en los metadatos para evitar un fallo conocido de tool calling con etiquetas atem:parameter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con torre de vision Muse-Glimmer 1.5 y atencion con sliding window; el modelo base se describe como Marrow-1.5-30B |
| Parametros totales | 2.772.159.744 (metadatos del Hub; el nombre del modelo indica 30B, discrepancia no aclarada en la informacion disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262K (mencionado en la model card); sliding_window fijado a 3072 en los metadatos |
| Tipos de cuantizacion | Q4_K uniforme de bloques de 256 pesos, 4.125 bits por peso, calibrado con imatrix; token_embd.weight en BF16 mmap; drafter DFlash-2 en Q4_K uniforme |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria gguf) |

## Arquitectura y entrenamiento

La informacion disponible corresponde a la cuantizacion, no al entrenamiento original. El modelo base meepen/Marrow-1.5-30B es un transformer multimodal con torre de vision Muse-Glimmer 1.5 sin modificar y atencion con sliding window. La cuantizacion convierte desde el commit BF16 9ce6d2dddea4 y aplica varias transformaciones tecnicas: permutacion de filas de q_proj y k_proj del layout rotary NEOX de HF al LLAMA_ROPE_TYPE_NORM de GGUF/Citri (el drafter DFlash-2 se mantiene en NEOX), suma de +1.0 en las cuatro RMSNorm por capa (attn_norm, post_attention_norm, ffn_norm, post_ffw_norm), output_norm sin desplazar, y sintetizacion de attn_q_norm = 3.87 y attn_k_norm = 1.0.

Cada superbloque de 256 pesos codifica un unico (scale, min) compartido por los 8 subbloques (scales[12] = [1,1,1,1,1,1,1,1,17,17,17,17]), y esos valores se resuelven mediante descenso coordenado MSE iterativo ponderado por imatrix usando la matriz de calibracion de 417 tensores de Unsloth. Los embeddings de entrada (token_embd.weight) se mantienen en BF16 porque Citri los mapea desde disco con coste cero de VRAM. Se ablo un variante con output.weight en Q6_K: la ponderacion imatrix por si sola capturaba el 87% de la reduccion de KLD mediana (0.0611 a 0.0398 frente a 0.0381 con Q6_K) y el 88% de la media (0.1261 a 0.0996 frente a 0.0963), mientras que Q6_K en output.weight sacaba al target y al drafter de las rutas muse_rows8, con una perdida de velocidad de decodificacion del 20% al 35% y +0.35 GiB de VRAM a cambio de solo -0.043 de PPL. Por eso se mantienen las 417 matrices en Q4_K uniforme.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline image-text-to-text, tag conversational).
- Comprension de imagenes mediante la torre de vision Muse-Glimmer 1.5, usando un mmproj externo Q8_0 o INT4.
- Tool calling y function calling: la model card documenta una prueba con 18 herramientas y un prompt de 14,3K tokens, que pasa 3/3 con SWA=3072 y falla 0/3 con SWA=4096 por etiquetas atem:parameter malformadas.
- Decodificacion especulativa con drafter DFlash-2 (incluido en el repo) y con el drafter stock dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf.
- Contexto largo de hasta 262K tokens segun la model card.
- Modo thinking: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.
- Multilingue: solo ingles declarado.

## Casos de uso

- Asistente multimodal en escritorio con GPU AMD: ejecutar Citri Vulkan en una RX 7900 XTX con el target de 16,41 GiB y un mmproj Q8_0 de 1,91 GiB, dejando 2,86 GiB libres a 262K con share_drafter activado y vision siempre caliente, para consultas sobre imagenes y texto en local.
- Tool calling en produccion: el sliding_window de 3072 fijado en metadatos evita el fallo de etiquetas atem:parameter observado a 4096 en prompts de 14,3K tokens con 18 herramientas, lo que lo hace adecuado para agentes que invocan APIs.
- Agentes multi-paso con contexto largo: la ventana de 262K permite mantener historiales extensos y documentos largos sin reentrenar el pipeline.
- Analisis de documentos con imagenes: capturas, diagramas o paginas escaneadas junto con texto, usando el pipeline image-text-to-text y el mmproj.
- Aceleracion de inferencia en RDNA3: con el drafter DFlash-2 incluido (1,76 GiB) y las 417/417 matrices en la ruta rapida de 16 filas, la decodificacion especulativa pasa de 7 a 16 propuestas, lo que reduce la latencia por token en RX 7900 XTX.
- Despliegue en entornos con VRAM limitada: la variante con mmproj INT4 (1,55 GiB) libera 0,39 GiB adicionales, util para mantener vision caliente junto al modelo y al drafter.
- Evaluacion de cuantizaciones: el repo sirve como referencia reproducible de uniform-256-block Q4_K con imatrix y de las permutaciones de RoPE y RMSNorm necesarias para Citri.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo incluye una evaluacion de calidad de cuantizacion sobre un pasaje held-out multidisciplinar de 445 tokens (prosa y sistemas), cuyos valores completos no aparecen en el extracto, y los datos de KLD y PPL citados en la seccion de arquitectura.

## Requisitos de hardware

- VRAM aproximada: target Q4_K de 16,41 GiB, drafter DFlash-2 de 1,76 GiB (opcional), mmproj Q8_0 de 1,91 GiB o INT4 de 1,55 GiB. Con mmproj Q8_0, 262K de contexto y share_drafter activado quedan 2,86 GiB libres; con mmproj INT4 quedan 3,25 GiB. token_embd.weight en BF16 se mapea desde disco con coste cero de VRAM.
- GPU recomendada: AMD RX 7900 XTX (gfx1100, RDNA3) con Citri Vulkan, que es el objetivo de esta cuantizacion.
- GPU consumer: si, en GPUs AMD RDNA3 con al menos 24 GiB de VRAM como la RX 7900 XTX. No es la cuantizacion adecuada para CUDA con llama.cpp.
- Opciones de despliegue: Citri Vulkan (kazuho/citri-museglimmer15-rx7900xtx, stack Enigma LABZ) para esta build; para llama.cpp, LM Studio u Ollama se recomienda mradermacher/Marrow-1.5-30B-i1-GGUF; para ExLlamaV3 o TabbyAPI, Lazm0/Marrow-1.5-30B-EXL3-4.0bpw-H6-V16.
- Latencia y throughput: no hay cifras absolutas en la informacion disponible; la model card indica que el Q6_K en output.weight penaliza la decodificacion entre un 20% y un 35% respecto a esta build.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor objetivo |
|---|---|---|---|---|---|
| Lazm0/Marrow-1.5-30B-Citri-Uniform-Q4_K-GGUF | 30B (nombre); metadatos 2.772.159.744 | 262K, SWA 3072 | Q4_K uniforme 4.125 bpw + imatrix | Apache 2.0 | Citri Vulkan (RX 7900 XTX) |
| mradermacher/Marrow-1.5-30B-i1-GGUF | 30B | no disponible | Q4_K_M / IQ estandar con 8 subescalas | no disponible en este extracto | llama.cpp, LM Studio, Ollama |
| Lazm0/Marrow-1.5-30B-EXL3-4.0bpw-H6-V16 | 30B | no disponible | EXL3 4.0 bpw H6 V16 | no disponible en este extracto | ExLlamaV3 / TabbyAPI (CUDA o ROCm) |

Las tres builds parten del mismo modelo base y se diferencian por el formato y el motor de inferencia; no hay datos de rendimiento comparativo entre ellas en la informacion disponible.

## Limitaciones y advertencias

- Solo ingles declarado; el rendimiento en castellano u otros idiomas no esta documentado.
- La cuantizacion esta disenada para Citri Vulkan en RDNA3: en llama.cpp estandar las 8 subescalas de Q4_K_M o IQ dan mejor resultado, por lo que usar este GGUF fuera de Citri puede degradar la calidad.
- El tool calling falla con etiquetas atem:parameter malformadas si el sliding window supera 3072; la build lo fija en metadatos, pero un motor que ignore ese valor volvera a exponer el fallo.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La longitud de contexto de 262K mencionada convive con un sliding window de 3072 efectivo; no hay aclaracion sobre el alcance real de la atencion.
- Discrepancia entre el nombre del modelo (30B) y los parametros de metadatos del Hub (2.772.159.744), sin aclarar en la informacion disponible.
- Repositorio con 0 descargas y 1 like; el soporte de la comunidad y la validacion posterior son minimos.
- Licencia Apache 2.0 permite uso comercial, pero los modelos base y drafter de terceros deben verificarse por separado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Lazm0/Marrow-1.5-30B-Citri-Uniform-Q4_K-GGUF
- Modelo base: https://huggingface.co/meepen/Marrow-1.5-30B
- Commit BF16 del modelo base: https://huggingface.co/meepen/Marrow-1.5-30B/commit/9ce6d2dddea496cc5b4b78dcdc0580baca35ade6
- Drafter base: https://huggingface.co/meepen/Marrow-1.5-30B-assistant
- GGUF alternativo para llama.cpp: https://huggingface.co/mradermacher/Marrow-1.5-30B-i1-GGUF
- Build EXL3: https://huggingface.co/Lazm0/Marrow-1.5-30B-EXL3-4.0bpw-H6-V16
- Motor Citri Vulkan: https://github.com/kazuho/citri-museglimmer15-rx7900xtx
- mmproj Q8_0: mmproj-Muse-Glimmer-1.5-30B-Q8_0.gguf, del repositorio GGUF de Unsloth para Muse-Glimmer-1.5-30B (URL no disponible)
- mmproj INT4: mmproj-Muse-Glimmer-1.5-30B-INT4.gguf (URL no disponible)
