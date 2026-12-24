# AXERA-TECH/Qwen3.5-9B-BF16-AX8860-llama.cpp

## Resumen

AXERA-TECH/Qwen3.5-9B-BF16-AX8860-llama.cpp es un paquete de pesos GGUF en BF16 nativo de Qwen3.5-9B, preparado por AXERA-TECH para ejecutarse sobre el NPU AX8860 con llama.cpp (adaptación ggml-axera). Frente a las variantes MXFP4 y MXFP8 del mismo modelo, este paquete mantiene todas las proyecciones en BF16 sin cuantización ni escalas de bloque, a cambio de aproximadamente el doble de bytes de pesos que MXFP8 y cuatro veces más que MXFP4.

El interés practico esta en que permite inferencia multimodal (texto + imagen) de Qwen3.5-9B en un NPU de borde con contextual de 16384 tokens, a 14.9 tokens/s en decodificacion y 1475 tokens/s en prefill de 4k con BF16, sobre un contexto de 16k, y ofrece servidor compatible con OpenAI. Requiere hardware concreto (AX8860 con CMM >= 48 GiB) y SDK V0.5.1 o superior; no es una versión genérica para GPU.

Los pesos son un GGUF de 17.0 GB (md5 bf12cd288e21780296570b769b5afa58) mas un codificador visual de 921 MB. La licencia y los idiomas soportados no se indican en la información disponible de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Qwen/Qwen3.5-9B; llama.cpp + ggml-axera; kernels NPU precompilados) |
| Parametros totales | 9B (según el nombre del modelo base; recuento sin verificar, no se infiere tamaño de otro extremo) |
| Parametros activos | no disponible |
| Longitud de contexto | 16384 (configurable CTX=8192 para reducir memoria; los kernels están declarados para context: 16384) |
| Tipos de cuantizacion | BF16 nativo sin cuantización (este paquete); MXFP8 y MXFP4 en paquetes separados |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (Qwen3.5-9B-BF16.gguf 17.0 GB + mmproj-qwen3.5-9b-bf16.gguf 921 MB) |

Otros datos: llama.cpp; repo 1.2 GB (tamaño del repositorio); binarios estáticos para AX8860; 6 kernels NPU con manifiesto `model: qwen35_whole`, `context: 16384`.

## Arquitectura y entrenamiento

El paquete no define un entrenamiento propio: es una distribución de pesos de Qwen3.5-9B, con basemodel Qwen/Qwen3.5-9B, portados a llama.cpp y ajustados al NPU AX8860. Incluye un codificador visual (ViT) que permite entrada de imagen además de texto, y kernels NPU específicos: `qwen35_9b_prefill256_bf16_kvc_c16384_npu4` (prefill de 256 filas por llamada, bucle de bloques dentro del kernel), `qwen35_9b_group16_gggagggagggaggga_bf16_kvc_c16384_npu4` (grupo de decodificación de 16 capas, dos llamadas por token), `mul_mat_bf16_n248320_k4096_npu4` (salida BF16), `qwen35_9b_vit3072_npu4` (visión, igual que en los paquetes MXFP4/MXFP8) y dos kernels descriptores de E/S (`qwen35_gdn_bf16_npu1`, `qwen35_attn_bf16_kvc_c16384_npu1`).

Destaca el uso de BF16 nativo en todas las proyecciones y en el `lm_head`, con validación frente a referencia PyTorch BF16 (simulación CRUN) con coseno 1.0000023, y un coste de carga de unos 29 s porque los pesos se escriben directamente en CMM sin cuantización online de Q8_0 como en MXFP8. El tiempo de decodificación es de aproximadamente 1.75x el de MXFP8; el pipeline de 32 capas se reparte en 16+16, con un coste puro de NPU de 65.5 ms por token (dos llamadas de grupo de 28.63 ms + cabeza de salida de 8.20 ms). No hay información sobre datos de entrenamiento, composición del dataset ni ajuste por RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento (la información indica que el servidor desactiva el modo de razonamiento por defecto con `--reasoning off`).
- Entrada multimodal: texto + imagen, mediante el codificador visual `mmproj-qwen3.5-9b-bf16.gguf` (768 tokens de imagen por codificación).
- Generación de código probable heredada del modelo base, aunque no se documenta en la model card.
- Servidor compatible con OpenAI (`sh run.sh -s 8080`), modo chat (`-c`) y una sola petición simultanea (`-np 1`, ocupando los 4 núcleos NPU).
- Contexto largo de 16384 tokens con caché de prompt en memoria de host (4 GB por defecto; configurable a disco SSD con `CACHE_DIR`).
- Descodificación greedy en completado y descripción de imágenes en los ejemplos del paquete.
- Sin kernels MTP: `MTP=1` no tiene efecto, por lo que no hay decodificación especulativa disponible en este paquete.

## Casos de uso

- Descripción automática de imágenes en dispositivos de borde: el modelo acepta imagen a través del codificador ViT y genera descripción en texto con `sh run.sh -i bus.jpg "Describe this image." 256`; adecuado si se necesita inferencia local sobre NPU AX8860 sin nube.
- Asistencia conversacional con contexto largo: el servidor OpenAI mantiene chat con 16k tokens; útil en entornos offshore donde un cliente necesita conversaciones multi-turno sin salir del dispositivo.
- Clasificación o extracción sobre documentos extensos: con 16k tokens de contexto y 1475 tokens/s de prefill (4k prompt en 2.65 s), se puede pasar un documento completo y pedir extracción estructurada.
- Generación de código asistida en infraestructura de borde: si se requiere, el modelo hereda capacidad de generación de código del base; se usaría con el servidor OpenAI como endpoint local (no hay benchmarks ni evaluación de código en la información).
- Integración en pipelines con prompt cache: con la caché de prompt en SSD (`CACHE_DIR`), se pueden servir consultas repetitivas con prefijos comunes y shaving del prefill.
- Pruebas de precisión BF16 frente a cuantizada en borde: para validar si un caso de uso necesita precisión nativa, este paquete sirve de referencia frente a MXFP8 (26.0 tok/s) y MXFP4 (43.7 tok/s), a cambio de ~1.75x el tiempo de decodificación.
- Monitorización visual con descripción: la codificación de imagen y la generación corta son suficientes para cámaras o capturas en sistemas embebidos; 184 ms de primer token a 5 tokens en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Si se documentan mediciones internas de rendimiento:

| Metrica | BF16 | MXFP8 | MXFP4 |
|---|---:|---:|---:|
| Decode (tokens/s) | 14.9 | 26.0 | 43.7 |
| Prefill 4k (tokens/s) | 1475 (3908 tokens en 2.65 s) | 2142 (3908 tok en 1.82 s) | 2959 (3908 tok en 1.32 s) |
| Primer token (5 tokens) | 184 ms | 129 ms | 0.11 s |
| Carga (s) | 29 | 87 | 30 |
| Contexto | 16384 | 16384 | hasta 262144 |

Desglose de NPU documentado (`ax_run_model`, 4 núcleos): grupo de decodificación (16 capas) 28.63 ms (243.5 GB/s, 90.1% MBU), prefill (256 filas x 8 bloques = 32 capas) 152.81 ms (1675 tok/s, 72.9% MFU), cabeza de salida 8.20 ms (248.1 GB/s, 91.8% MBU); por token: 65.5 ms de NPU puro. Verificación: "The capital of France is" -> "Paris."; RSS máximo de host de 2.13 GiB en 4k; coseno 1.0000023 del `lm_head` BF16 frente a referencia PyTorch en simulador CRUN.

## Requisitos de hardware

- Plataforma obligatoria: NPU AXERA AX8860 con CMM >= 48 GiB; SDK V0.5.1 o superior.
- VRAM/NPU: no expresado en VRAM en la model card; se indica requisito de CMM >= 48 GiB. Los pesos suma aproximadamente 17.0 GB (modelo) + 921 MB (codificador visual) antes de cargarse en CMM.
- Memoria de host: RSS máximo observado de 2.13 GiB en 4k; la caché de prompt vive en 4 GB de memoria de host por defecto (configurable a disco SSD con `CACHE_DIR`).
- GPU recomendadas: no aplica; el paquete es específico de NPU AX8860. No se documenta ejecución en GPU consumer ni de datacenter con este paquete.
- Despliegue: llama.cpp con adaptación `Nnow2024/llama.cpp` rama `feat/qwen35-9b-bf16` @ `87770e053`; kernels en `Nnow2024/ax-dsl-kernels` rama `feat/qwen35-9b-bf16` @ `607f008`. Binarios estáticos en `bin/`; servidor OpenAI con `run.sh -s 8080`, `-np 1` y los 4 núcleos NPU dedicados en exclusiva.
- Latencia/throughput: 14.9 tokens/s decode, 1475 tokens/s prefill 4k, 184 ms al primer token (5 tokens) y 29 s de carga en BF16; `llama-bench` funciona con `-b 4096 -ub 4096`.

## Comparativa con modelos similares

| Modelo | Precisión | Contexto | Decode (tok/s) | Prefill 4k (tok/s) | Carga (s) | Licencia |
|---|---|---:|---:|---:|---:|---|
| Qwen3.5-9B BF16 (este) | BF16 nativo | 16384 | 14.9 | 1475 | 29 | no disponible |
| Qwen3.5-9B MXFP8 (AXERA-TECH) | MXFP8 | 16384 | 26.0 | 2142 | 87 | no disponible |
| Qwen3.5-9B MXFP4 (AXERA-TECH) | MXFP4 | hasta 262144 | 43.7 | 2959 | 30 | no disponible |

No se dispone de comparativas de rendimiento de tareas ni de modelos alternativos de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- Acoplamiento hardware muy fuerte: requiere AX8860 con CMM >= 48 GiB y SDK V0.5.1+; el paquete no es utilizable en GPU convencional.
- El NPU se reserva en exclusiva a los 4 núcleos y el servidor corre con `-np 1` (una petición cada vez).
- Contexto limitado a 16384 tokens; `CTX=8192` reduce memoria, pero no hay necesidad/indicación de contexto mayor en esta variante.
- No hay kernels MTP, por lo que `MTP=1` no tiene efecto y no se dispone de decodificación especulativa.
- Modo de razonamiento desactivado por defecto en el servidor (`--reasoning off`); completado y descripción de imágenes usan greedy.
- Licencia no disponible en la ficha: hay que consultar la del modelo base antes de uso comercial.
- Idiomas no documentados; no se puede asumir cobertura multilingüe específica.
- El codificador visual y los ejemplos NO se han validado contra benchmarks de calidad; la única verificación numérica es el coseno 1.0000023 frente a PyTorch BF16 y una prueba de prompt corta.
- Los archivos HF no traen permisos de ejecución: hay que invocar los scripts con `sh`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3.5-9B-BF16-AX8860-llama.cpp
- Paquete MXFP4: https://huggingface.co/AXERA-TECH/Qwen3.5-9B-AX8860-llama.cpp
- Paquete MXFP8: https://huggingface.co/AXERA-TECH/Qwen3.5-9B-MXFP8-AX8860-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- llama.cpp (fork): https://github.com/Nnow2024/llama.cpp (rama `feat/qwen35-9b-bf16` @ 87770e053)
- Kernels NPU: https://github.com/Nnow2024/ax-dsl-kernels (rama `feat/qwen35-9b-bf16` @ 607f008)
