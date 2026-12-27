# kingjones777/Sarvam-30B-ROCmFP4-GGUF

## Resumen
`kingjones777/Sarvam-30B-ROCmFP4-GGUF` es una recopilación de cuantizaciones GGUF en formato ROCmFP4/ROCmFPX del modelo base `sarvamai/sarvam-30b`, publicada por el usuario kingjones777. El modelo original es un MoE de 128 expertos (top-6 con experto compartido) y 19 capas, con 32.152.650.368 parámetros en los metadatos del Hub, vocabulario de 262 144 tokens y `rope_theta` de 8e6, orientado a idiomas índicos, razonamiento y llamadas a herramientas.

La publicación resuelve un problema de despliegue muy concreto: llevar el modelo a GPUs AMD Strix Halo (gfx1151, Ryzen AI Max+ 395 con 128 GB de memoria unificada) mediante tipos tensoriales ROCmFP4 de 4,25 a 4,5 bits por peso, con soporte tanto en backend HIP/ROCm como en Vulkan. Se ofrecen cuatro archivos: tres cuantizaciones de 4 bits (16,24 a 17,40 GiB) y una de 8 bits (31,41 GiB), con rendimiento medido sobre esas mismas piezas.

Es relevante porque el autor mapea la arquitectura declarada `SarvamMoEForCausalLM` / `model_type: sarvam_moe`, que ningún runtime implementa, al grafo `bailingmoe2` de BailingMoeV2 (solo difieren en rotary completo y un sesgo de expertos normalizado a media cero), haciendo cargables los archivos en cualquier build de ROCmFPX sin modificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (conversión a `bailingmoe2` en el GGUF); 128 expertos, top-6, experto compartido, 19 capas |
| Parametros totales | 32.152.650.368 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la ficha del repo; la configuración de ejemplo usa `-c 8192` |
| Tipos de cuantizacion | ROCmFP4 (4,25 y 4,5 bits), Q5_K, Q6_K, Q8_0 y ROCmFPX (8,25 bits); routers, norms y scales en FP32 |
| Idiomas soportados | no disponible de forma explícita; la model card del repo cita amplia cobertura de idiomas índicos y etiqueta `multilingual` |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tipos ggml 100-119 para ROCmFP4/ROCmFPX) |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos con 128 expertos, selección top-6 y un experto compartido, distribuido en 19 capas, con `rope_theta` de 8e6 y un vocabulario de 262 144 tokens. La model card del repositorio no incluye detalles del entrenamiento del modelo original (número de tokens, composición del dataset ni si hubo RLHF o DPO), por lo que esos datos deben consultarse en `sarvamai/sarvam-30b`.

La innovación técnica de esta publicación está en la conversión y la cuantización: el convertidor mapea `SarvamMoEForCausalLM` a `MODEL_ARCH.BAILINGMOE2` y escribe en el GGUF los dos ajustes necesarios (rotación completa y sesgo de expertos normalizado a media cero). ROCmFP4 se definió para GPU AMD y usa una escala por cada 32 pesos (4,25 bits) o dos escalas por cada 32 pesos (4,5 bits). Los cuatro archivos combinan bloques ROCmFP4 o Q8_0/ROCmFPX con Q6_K en la capa de salida (y Q5_K en el embedding de entrada en la variante STRIX_LEAN).

## Capacidades
- Generación de texto y razonamiento con modo de pensamiento nativo; la etiqueta `reasoning` figura entre las del repo.
- Cobertura amplia de idiomas índicos y multilingüismo declarado.
- Llamada a herramientas (native tool calling) y enrutamiento de agentes, comprobados en las pruebas del autor (hechos y tool calling superados en las ocho celdas tier × backend).
- Enrutamiento MoE con 128 expertos top-6, adecuado para cargas de trabajo de agentes y RAG.
- Compatibilidad con endpoints conversacionales (`endpoints_compatible`, etiqueta `conversational`).
- No se declara soporte de visión ni audio.

## Casos de uso
- Agentes autónomos con tool calling en local: el modelo soporta llamadas a herramientas nativas y el tier Q8_AGENT está orientado a enrutamiento de tool-calls; en Strix Halo el tier 4-bit FAST exporta 81,6 t/s en decode y 1696 t/s en prefill en HIP.
- RAG y prompts largos en equipos AMD: el autor recomienda el backend HIP precisamente por el prefill (entre 42 y 51 % más rápido que Vulkan), relevante cuando cada turno reprocesa una conversación creciente; con `-c 8192` y prompt de ~7800 tokens se midió el prefill.
- Asistencia en idiomas índicos (hindi, tamil, etc.): el modelo base tiene cobertura amplia de idiomas índicos; el tier FAST de 16,24 GiB cabe en una iGPU Strix Halo con memoria unificada.
- Inferencia en portátiles/mini-PC con Ryzen AI Max+ 395 (128 GB de memoria unificada): los archivos se midieron en exactamente esa configuración (gfx1151, Radeon 8060S, ROCm 7.2.4).
- Investigación de formatos de cuantización de baja precisión en GPU AMD: la publicación incluye tabla de precisión por archivo, resultados de prefill/decode por backend y una prueba de truncado silencioso (32 generaciones, 0 truncadas).
- Despliegue mixto HIP/Vulkan: el mismo archivo funciona con `-dev ROCm0` o `-dev Vulkan0`; útil para comparar rendimiento de backend sin reconvertir pesos.

## Benchmarks y rendimiento
No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Sí se publican mediciones de rendimiento del autor sobre los cuatro archivos en un Ryzen AI Max+ 395:

| Archivo | ftype | Tamano | decode HIP (t/s) | prefill HIP (t/s) | decode Vulkan (t/s) | prefill Vulkan (t/s) |
|---|---:|---:|---:|---:|---:|---:|
| `Sarvam-30B-Q4_0_ROCMFP4_FAST.gguf` | 103 | 16,24 GiB | 81,6 | 1696 | 79,6 | 1167 |
| `Sarvam-30B-Q4_0_ROCMFP4_STRIX_LEAN.gguf` | 106 | 16,41 GiB | 81,1 | 1654 | 78,2 | 1155 |
| `Sarvam-30B-Q4_0_ROCMFP4_COHERENT.gguf` | 102 | 17,40 GiB | 74,3 | 1497 | 76,4 | 1162 |
| `Sarvam-30B-Q8_0_ROCMFPX_AGENT.gguf` | 115 | 31,41 GiB | 54,4 | 1474 | 52,1 | 976 |

Metodología declarada: mediana de 3 generaciones cronometradas tras un warm-up descartado, `temperature 0`, `-c 8192`, un solo slot; prefill medido con un prompt de ~7800 tokens y caché desactivada. El tier de 8 bits cuesta un 33 % de decode (54,4 frente a 81,6 t/s) sin ganancia de capacidad medida. Todos los tier puntúan igual en las comprobaciones de capacidad del autor.

## Requisitos de hardware
- GPU objetivo declarada: Ryzen AI Max+ 395 / Radeon 8060S (gfx1151) con 128 GB de memoria unificada y ROCm 7.2.4.
- Tamaño en disco/dispositivo: de 16,24 GiB (FAST) a 31,41 GiB (Q8_AGENT); el repo completo ocupa 87,5 GB.
- Es razonable esperar que los archivos de 4 bits quepan en GPUs consumer discretas con 24 GB de VRAM; el autor no proporciona mediciones en GPU discretas.
- Despliegue: requiere un build de ROCmFPX (los tipos ggml 100-119 no existen en llama.cpp upstream). Los archivos se verificaron con `llama-server` de ROCmFPX, compilado con `-DGGML_HIP=ON -DGGML_VULKAN=ON -DAMDGPU_TARGETS=gfx1151 -DGGML_NATIVE=ON`.
- Parámetros de servidor recomendados por el autor: `-dev ROCm0 -fa on -ngl 999 --no-mmap -fit off -np 1 -b 2048 -ub 1024 -t 16 --poll 100 -c 8192 --jinja`.
- Rendimiento medido: hasta 81,6 t/s decode y 1696 t/s prefill en HIP; hasta 79,6 t/s decode y 1167 t/s prefill en Vulkan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `kingjones777/Sarvam-30B-ROCmFP4-GGUF` | 32.152.650.368 | no disponible | Apache 2.0 | GGUF (ROCmFP4/ROCmFPX) | Cuantizaciones optimizadas para gfx1151 |
| `sarvamai/sarvam-30b` | no disponible en esta ficha | no disponible | no disponible en esta ficha | fp32 y pesos originales | Modelo base, `SarvamMoEForCausalLM` |
| Otros modelos MoE de 30B de la categoría | no disponible | no disponible | no disponible | GGUF estándar | No hay datos de rendimiento comparables en la información disponible |

## Limitaciones y advertencias
- No es un modelo estándar de llama.cpp: los tipos ROCmFP4/ROCmFPX (ggml 100-119) no existen en upstream; sin un build de ROCmFPX los archivos no cargan.
- Etiquetas del Hub pueden mostrar un número distinto de bits por peso porque Hugging Face no reconoce estos tipos tensoriales; la referencia son los encabezados de los archivos.
- La arquitectura original `sarvam_moe` no está implementada en ningún runtime; la carga depende de la conversión a `bailingmoe2` con los dos ajustes descritos.
- La model card advierte explícitamente de que el modelo es un razonador y no deja de pensar por sí mismo; hay que revisar la nota de serving del repo antes de desplegar.
- El tier de 8 bits (Q8_AGENT) cuesta un 33 % de decode sin ganancia medible de capacidad.
- El ranking de backends no es transferible entre modelos: en este caso HIP gana prefill (42-51 %) y decode en tres de cuatro tiers, mientras que en Ornith-1.5 el autor observó lo contrario.
- No hay información sobre sesgos, riesgo de alucinación, idiomas oficialmente soportados ni parámetros activos en la información disponible.
- Restricción de licencia: Apache 2.0 en el repo de cuantización; debe verificarse la licencia del modelo base (`sarvamai/sarvam-30b`) antes de uso comercial.

## Enlaces
- Repositorio: https://huggingface.co/kingjones777/Sarvam-30B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/sarvamai/sarvam-30b
- Backend ROCmFPX: https://github.com/ROCmFPX/ROCmFPX
