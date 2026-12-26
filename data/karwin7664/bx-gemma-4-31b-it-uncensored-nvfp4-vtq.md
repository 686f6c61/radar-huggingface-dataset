# karwin7664/BX-Gemma-4-31B-it-Uncensored-NVFP4-VTQ

## Resumen

BX-Gemma-4-31B-it-Uncensored-NVFP4-VTQ es una version cuantizada en formato GGUF nativo para BlackwellXceed-Dense (`bxd`) del modelo llmfan46/gemma-4-31B-it-uncensored-heretic-v1, una variante "heretic" (sin censura) de Gemma 4 31B IT. Lo publica el usuario karwin7664 y esta orientado a inferencia en GPU NVIDIA Blackwell con cuantizacion NVFP4 (FP4 E2M1) y VTQ, junto con un drafter de decodificacion especulativa DFlash empaquetado. El peso completo declarado en los metadatos del Hub es de 30.697.345.751 parametros (aproximadamente 31B), en una arquitectura densa segun los tags del repositorio.

El problema que resuelve es doble: por un lado ofrece una variante sin filtros de contenido de un modelo de 31B; por otro, proporciona pesos pre-cuantizados en precision NVFP4 y variantes hibridas que caben en GPU de consumo de 16 GB (RTX 5070 Ti / 5080) y en RTX 5090 de 32 GB, con un drafter DFlash incluido para acelerar la generacion mediante decodificacion especulativa. Es relevante ahora porque el ecosistema de quantizers y runtimes propietarios (CUDAXceed, BlackwellXceed-Dense, VTQ) permite ejecutar modelos de ~31B en FP4 nativo sin pasar por el stack habitual de llama.cpp o vLLM.

El repositorio ocupa 34,0 GB e incluye cuatro artefactos GGUF: el modelo principal en NVFP4 (16,10 GiB), una variante hibrida Win16G (13,98 GiB), y dos drafters DFlash de 5 capas (824 MiB en NVFP4 y 756 MiB en VTQ_T4). El pipeline no esta declarado y la libreria asociada es `blackwellxceed-dense`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (tag `blackwellxceed-dense`, "Dense") sobre Gemma 4 31B IT |
| Parametros totales | 30.697.345.751 (segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (el ejemplo de arranque usa `--ctx 32768`, no se declara maximo oficial) |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1) nativo; hibrido NVFP4 + VTQ_T3P5; VTQ_T4 para el drafter |
| Idiomas soportados | No disponibles (la model card menciona verificacion en ingles y coreano) |
| Licencia | gemma |
| Formato de pesos | GGUF (familia GGUF v3 de VTQ) |

## Arquitectura y entrenamiento

La arquitectura base corresponde a Gemma 4 31B IT, un transformer denso de aproximadamente 31.000 millones de parametros, segun los metadatos y el tag `blackwellxceed-dense`. Este repositorio no reentrena el modelo: convierte los pesos del modelo base llmfan46/gemma-4-31B-it-uncensored-heretic-v1, a su vez una variante "uncensored / heretic" de Gemma 4 31B IT, a formatos GGUF cuantizados en NVFP4 y VTQ (lattice/vector, calibracion-free, GGUF v3). No se proporcionan datos sobre tokens de entrenamiento, composicion del dataset ni procesos de RLHF/DPO del modelo base.

La innovacion tecnica principal es la combinacion de cuantizacion NVFP4 nativa con decodificacion especulativa: el repositorio incluye un drafter DFlash de 5 capas (z-lab/gemma-4-31B-it-DFlash) en dos sabores (NVFP4 y VTQ_T4), con bloque B=16. La model card reporta una aceptacion E[tau] de 8,79 en codigo y 13,42 en structura, verificada en V100, y una verificacion sin perdida ("lossless speculative verification") en GPU fisica. Las variantes hileras `win16g` usan NVFP4 para atencion, GlobalFFN y cabeza, y VTQ_T3P5 para el LocFFN, lo que permite cargar todo en 13,98 GiB.

## Capacidades

- Generacion de texto en modelos densos de ~31B, con la capacidad general de la familia Gemma 4 IT.
- Modelo ajustado en modo instruccion (tag `-it`), orientado a seguir instrucciones.
- Variante "uncensored / heretic": los pesos base estan modificados para reducir rechazos por contenido.
- Decodificacion especulativa soportada con drafter DFlash empaquetado (5 capas, bloque 16) para reducir latencia.
- Verificacion de coherencia en ingles y coreano segun la model card; no se declara una lista oficial de idiomas.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling, function calling ni modo de razonamiento explicito (etiquetas think). La model card cita "coherent EN + KO generation" como prueba, no como lista de capacidades.

## Casos de uso

- Inferencia local en GPU de consumo de 16 GB: la variante `win16g_nvfp4_vtq` de 13,98 GiB permite cargar completamente el modelo en una RTX 5070 Ti o RTX 5080 de 16 GB y ejecutar generacion con decodificacion especulativa sin offload a RAM.
- Generacion en RTX 5090 de 32 GB: la variante principal NVFP4 de 16,10 GiB deja margen para KV cache de 64K y el drafter DFlash, segun la tabla de "Recommended GPU Fit" de la model card.
- Aceleracion de despliegue en entornos BlackwellXceed: con el comando `bxd serve --model ... --drafter ... --ctx 32768` se sirve el modelo en puerto 8080 con drafter DFlash; el objetivo declarado es E[tau] de 8,79 en codigo y 13,42 en tareas estructuradas.
- Aplicaciones que requieren respuestas sin filtros de contenido: el origen "uncensored / heretic" apunta a escenarios de generacion creativa, investigacion sobre safety o simulaciones donde los rechazos por contenido no son deseables (con las advertencias legales de la seccion siguiente).
- Inferencia multilingue limitada en ingles y coreano: la model card reporta pruebas de generacion coherente en ambos idiomas; puede usarse en asistentes para esos idiomas, aunque no se declara soporte oficial de idiomas.
- Evaluacion comparativa de cuantizaciones: el repositorio expone cuatro artefactos con tamaños distintos (16,10 GiB, 13,98 GiB, 824 MiB, 756 MiB) que permiten medir el impacto de NVFP4 frente a hibrdos NVFP4+VTQ y de drafters NVFP4 frente a VTQ_T4 en coherencia y throughput.

## Benchmarks y rendimiento

| Configuracion | Conjunto de prompt | Temp | Throughput (tok/s) | E[tau] / Notas |
|---|---|---|---|---|
| Blackwell sm_120a (NVFP4 + Win16G NVFP4-VTQ + DFlash) | Full-VRAM RTX 5070 Ti 16G / 5080 16G / 5090 32G | 0,0 / 0,7 | No se da cifra numerica ("Full-VRAM Native FP4 + VTQ") | Target E[tau]=8,79 (code) / 13,42 (struct) verificado en V100 |
| DFlash 5L B=16 | sparkDash EN y sparkDash-KO | 0,0 / 0,7 | No disponible | Mejor de 3; la casilla de throughput no presenta valor numerico en la model card |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las unicas metricas reportadas son la aceptacion media de la decodificacion especulativa (E[tau]) por tipo de tarea y la verificacion de coherencia end-to-end en ingles y coreano. No hay cifras numericas de throughput en la tabla de la model card.

## Requisitos de hardware

- VRAM estimada: la variante principal NVFP4 pesa 16,10 GiB en disco, por lo que requiere mas de 16 GB de VRAM para cargarse completa con KV cache; la variante hibrida Win16G baja a 13,98 GiB y es la indicada para GPU de 16 GB. Los drafters anaden 824 MiB (NVFP4) o 756 MiB (VTQ_T4).
- GPU recomendadas segun la model card: RTX 5090 32 GB (variante principal + DFlash + 64K KV); RTX 5070 Ti 16 GB o RTX 5080 16 GB (variante Win16G + DFlash).
- Soporte de familias: Blackwell (`sm_120a/121a`) mediante BlackwellXceed-Dense; Ada Lovelace (`sm_89`, RTX 40, L40S, RTX 6000 Ada) mediante AdaXceed-Dense usando puente `NVFP4 -> FP8` QMMA; Blackwell B200 (`sm_100a`) y DGX Spark en BlackwellXceed; rango general `sm_61..sm_121a` en CUDAXceed.
- Cabe en GPU de consumo: si, en RTX 5070 Ti / RTX 5080 (16 GB) con la variante hibrida y en RTX 5090 (32 GB) con la variante principal.
- Opciones de despliegue: el repositorio esta pensado para `bxd` (BlackwellXceed-Dense) y forks de CUDAXceed (BlackwellXceed, AdaXceed, AdaXceed-Dense). No se declara compatibilidad con vLLM, llama.cpp, Ollama o TGI; el unico comando documentado es `bxd serve --model ... --drafter ... --ctx 32768 --port 8080`.
- Latencia y throughput: no hay cifras numericas publicadas; la model card reporta E[tau] medio de 8,79 en codigo y 13,42 en tareas estructuradas como proxy de la aceleracion por decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| BX-Gemma-4-31B-it-Uncensored-NVFP4-VTQ (este) | 30,7B (denso) | No disponible (ejemplo con 32K) | GGUF NVFP4 y VTQ; drafter DFlash | gemma | Solo E[tau] 8,79 / 13,42; sin benchmarks academicos |
| llmfan46/gemma-4-31B-it-uncensored-heretic-v1 (modelo base) | No disponible en la informacion | No disponible | No disponible | gemma (presumible por herencia) | No disponible |
| z-lab/gemma-4-31B-it-DFlash (drafter) | 5 capas, B=16 | No aplica | NVFP4 / VTQ_T4 | No disponible | Es el drafter usado por este repo |

No se dispone en la informacion proporcionada de otros modelos comparables de la misma categoria (Gemma 4 31B IT cuantizado en FP4 o variantes uncensored de tamano equivalente); por tanto, la comparativa queda limitada a la relacion con su modelo base y su drafter. No disponible para datos de rendimiento de terceros.

## Limitaciones y advertencias

- La variante "uncensored / heretic" elimina o reduce filtros de rechazo por contenido; el autor no documenta evaluaciones de seguridad, por lo que el modelo puede generar contenido sensible o inapropiado y su uso en produccion expone a riesgos reputacionales y legales.
- La licencia `gemma` impone las condiciones de uso de Gemma (Gemma Terms of Use), que incluyen restricciones de uso comercial, obligaciones de aviso y politicas de uso prohibido; conviene revisar el texto completo antes de desplegar.
- No hay benchmarks academicos publicados (MMLU, HumanEval, GSM8K); no se puede cuantificar el impacto de la cuantizacion NVFP4/VTQ ni del ajuste "heretic" sobre la calidad respecto al base.
- La cuantizacion NVFP4 (FP4 E2M1) introduce ruido numerico; las variantes hibridas con VTQ_T3P5 en LocFFN son aun mas agresivas, con el consiguiente riesgo de degradacion adicional no medida.
- Soporte de idiomas no declarado oficialmente; solo hay pruebas de coherencia en ingles y coreano, sin datos para espanol u otros idiomas.
- Longitud de contexto maxima no declarada; el ejemplo usa 32K, pero no se confirma si es el limite nativo.
- El runtime asociado (bxd / CUDAXceed) es un ecosistema especifico con forks por arquitectura de GPU; no se declara compatibilidad con llama.cpp, vLLM u Ollama, lo que limita la portabilidad.
- El modelo depende del pub publicador del repositorio y del ecosistema CUDAXceed; conviene verificar los checksums (`SHA256SUMS.txt`) antes de ejecutar en produccion.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion; al ser un modelo denso de 31B usado en modo chat, mantiene los riesgos habituales de generacion no verificada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/karwin7664/BX-Gemma-4-31B-it-Uncensored-NVFP4-VTQ
- Modelo base: https://huggingface.co/llmfan46/gemma-4-31B-it-uncensored-heretic-v1
- Drafter DFlash: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- VTQ (herramienta de cuantizacion): https://github.com/wjsghk7664/VTQ
- Simulador de setup GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (@CudaXceed): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
