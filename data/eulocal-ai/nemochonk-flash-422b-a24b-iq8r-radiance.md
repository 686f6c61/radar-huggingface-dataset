# EuLocal-Ai/NemoChonk-Flash-422B-A24B-IQ8R-Radiance

## Resumen

NemoChonk-Flash-422B-A24B-IQ8R-Radiance es una conversión cuantizada en formato nativo Radiance del modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview, un transformer de mezcla de expertos (MoE) de 422.000 millones de parámetros totales con 24.000 millones activos por token. La publica el usuario EuLocal-Ai y está pensada para ejecutarse en 4 GPU AMD Radeon AI PRO R9700 de 32 GiB (arquitectura gfx1201) bajo ROCm 10.1, con configuraciones de 512.000 tokens de contexto y soporte de visión.

El artefacto principal es un contenedor de pesos de unos 230 GiB (`nemochonk-flash-422b-a24b-preview-iq8r.rad`) con tronco cuantizado IQ8R (W8A8, formato `fwht128`) y expertos enrutados Mistral MXFP4 copiados bit a bit. El repositorio incluye además parches del motor Radiance (PR hazyumps/radiance#2), binarios gfx1201 probados, configuraciones de despliegue TP4, documentación del formato de caché KV (I4R/I6R) y resultados de benchmarks del host de referencia.

Su relevancia radica en que demuestra una ruta de cuantización y servicio para un MoE de escala 422B sobre hardware AMD consumer/prosumer, con caché KV rotada de 4 y 6 bits que permite ventanas de 512K tokens, decodificación especulativa MTP y un endpoint compatible con OpenAI. Es un modelo derivado, no original: la licencia y los términos de uso dependen íntegramente del modelo base.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base mistralai/NemoChonk-Flash-422B-A24B-Preview); tronco cuantizado IQ8R W8A8 (`fwht128`), expertos enrutados MXFP4 |
| Parametros totales | 422B (según el nombre del modelo) |
| Parametros activos | 24B (según el nombre del modelo) |
| Longitud de contexto | 512.000 tokens en la configuración de producción; el baseline de benchmark usaba 1M |
| Tipos de cuantizacion | IQ8R (tronco W8A8); caché KV I6R (6 bits, 388 bytes por cabeza/token de 256) e I4R (4 bits, 260 bytes); expertos MXFP4; BF16 en cabeza, router, visión y normas |
| Idiomas soportados | 46: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | `other` / `see-base-model` (la del modelo base) |
| Formato de pesos | `.rad` (contenedor nativo Radiance); repo de 247,0 GB; checkpoint ~230 GiB |

## Arquitectura y entrenamiento

El modelo base es un MoE Mistral de 422B parámetros totales y 24B activos, con capas densas/compartidas, mecanismos SDSA y GDP (`gdp_out`), `ffn_latent_out` de 1536 columnas y expertos enrutados almacenados en MXFP4. No se ha proporcionado información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF, DPO u otras fases de alineamiento.

La conversión IQ8R cuantiza las lineales densas, compartidas, SDSA y GDP del tronco con esquema W8A8 y formato `fwht128`. `gdp_out` permanece en BF16 porque su shard TP4 de 640 columnas no forma un grupo de escala completo de 256 columnas; `ffn_latent_out` también queda en BF16 porque consume el latente completo de 1536 (marca `RAD_SHARD_NONE`). Los expertos enrutados se conservan en los bytes MXFP4 nativos de Mistral sin recuantizar.

La innovación destacable está en la caché KV: formatos I6R e I4R con rotación Walsh-Hadamard firmada (`R = H D / sqrt(HD)`, tabla de signos fija) y cuantización midrise por cabeza, con Q rotado una vez por split/cabeza activa. Se añaden parches de motor específicos para Flash, decodificación especulativa MTP (profundidad de borrador configurable, 2 en producción) y TP4 exacto repartido en dos sockets de CPU (2 GPU por socket).

## Capacidades

- Generación de texto en 46 idiomas, con soporte explícito de español.
- Razonamiento con niveles configurables (`low`, `high`, `max`) expuestos en el endpoint.
- Visión habilitada en la configuración de producción (los pesos de visión permanecen en BF16).
- Soporte de herramientas (tools) y llamadas a herramientas en paralelo vía endpoint compatible con OpenAI.
- Modo agente y razonamiento multi-paso, con caché de prefijo de 1 GiB y 8 checkpoints.
- Decodificación especulativa MTP con profundidad de borrador 2.
- Contexto largo de hasta 512.000 tokens de entrada.
- Caché KV de precisión reducida (I6R/I4R) con rotación para reducir huella de memoria.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 512.000 tokens de contexto, lo que permite mantener historial largo y documentación de soporte sin truncar; la caché de prefijo de 1 GiB acelera turnos repetidos.
- Análisis de documentos extensos: con ventana de 512K y visión, puede procesar informes, expedientes o manuales completos junto con páginas escaneadas en una sola pasada.
- Generación de código en producción: el endpoint compatible con OpenAI expone tools y tool calling en paralelo, lo que permite integrarlo en pipelines de CI/CD y agentes de corrección de código.
- Despliegue on-premise con hardware AMD: el repositorio incluye configuraciones TP4 para 4× R9700 y binarios gfx1201 probados, lo que facilita entornos sin GPU NVIDIA.
- Asistentes de razonamiento por niveles: los niveles `low`, `high` y `max` permiten ajustar coste y profundidad según la tarea, por ejemplo `low` para clasificación y `max` para análisis complejo.
- Traducción y localización multilingüe: cubre 46 idiomas, incluidos es, fr, de, pt, it, ja, ko, ru, zh y árabe, útil para plataformas europeas con múltiples mercados.
- Procesamiento de imágenes con instrucciones: la visión habilitada permite describir, extraer y razonar sobre capturas o documentos visuales combinados con texto largo.
- Investigación sobre cuantización de MoE: el repositorio aporta parches, documentación de formato KV y benchmarks, útil para estudiar cuantización de caché KV rotada.

## Benchmarks y rendimiento

Datos medidos en el host de prueba (4× R9700, 512K, `max-num-seqs: 1`, visión activada, TP4 exacto, decodificación codiciosa con `ignore_eos: true`, 128 tokens × 3 ensayos, prefill de 3030 tokens):

| Configuración | Prefill tok/s (3 ensayos) | Decode tok/s (3 ensayos) | Aceptación MTP |
|---|---:|---:|---:|
| IQ8R 1M FP8 disk-tier baseline | 154,1 / 203,6 / 221,2 | 5,4 / 6,5 / 7,5 | 73,1% |
| I6R 512K profundidad 3 | 205,4 / 360,3 / 388,5 | 6,5 / 11,0 / 9,9 | 53,5% |
| I6R 512K profundidad 2 (seleccionada) | 250,2 / 369,5 / 394,5 | 7,8 / 11,7 / 14,7 | 61,4% |
| I4R 512K profundidad 3 | 278,5 / 349,5 / 373,6 | 7,2 / 11,4 / 13,2 | 54,6% |

La configuración de producción es I6R con profundidad 2, que supera a profundidad 3 en mediana y throughput final de decodificación con mayor aceptación de borrador. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K y similares) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el reparto es TP4 sobre 4 GPU de 32 GiB (128 GiB totales) con 192 MiB de headroom por GPU en la configuración de producción; no se indica una cifra única de VRAM por cuantización.
- GPU recomendadas: 4× AMD Radeon AI PRO R9700 32 GiB (`gfx1201`), con P2P sobre PCIe Gen3 x16; no se documentan configuraciones para NVIDIA.
- Memoria de sistema: 183 GiB de RAM utilizable sin swap en el host de prueba. I6R usa un pool de expertos en host de 154 GiB (deja ~3 GiB libres y emite aviso `memory-low`); I4R usa 151 GiB y deja ~8 GiB.
- Cabida en GPU consumer: no aplica a una sola GPU; el modelo requiere un nodo de 4 GPU de 32 GiB con RAM de sistema abundante.
- Opciones de despliegue: motor Radiance con parches del PR hazyumps/radiance#2, imagen de runtime ROCm 10.1, endpoint compatible con OpenAI en `:8000`, integrable con LiteLLM/admin-server bajo el nombre `nemochonk-flash-422b-a24b-512k-tier4`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: según la tabla anterior, prefill entre 250 y 394 tok/s y decodificación entre 7,8 y 14,7 tok/s con un único stream.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento observado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-IQ8R-Radiance | 422B totales / 24B activos | 512K | 250–394 tok/s prefill; 7,8–14,7 tok/s decode (4× R9700, 1 stream) | other / see-base-model | Hugging Face (EuLocal-Ai) |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B totales / 24B activos | no disponible | no disponible | other | Hugging Face (modelo base) |
| Baseline IQ8R 1M FP8 disk-tier del mismo host | 422B totales / 24B activos | 1M | 154–221 tok/s prefill; 5,4–7,5 tok/s decode | no disponible | Configuración interna del repo |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión derivada; la licencia es `other`/`see-base-model` y debe consultarse la página del modelo base antes de usar o redistribuir.
- No hay benchmarks de calidad publicados (MMLU, HumanEval, GSM8K, etc.) en la información disponible; solo hay métricas de throughput y aceptación de borrador.
- Los benchmarks usan `max-num-seqs: 1`; no se han publicado resultados con concurrencia, por lo que el throughput multiusuario es desconocido.
- La configuración I6R en el host de prueba deja ~3 GiB de RAM libre y dispara el aviso `memory-low`; se recomienda I4R si falta margen.
- Requiere hardware AMD gfx1201, ROCm 10.1 y un árbol Radiance parcheado (PR externo), no una versión estándar de Radiance.
- El modelo no se ha probado en otros entornos: el repositorio solo documenta el host de 4× R9700 con 183 GiB de RAM.
- Riesgo de alucinación y sesgos no evaluados en la información disponible; cabe asumir los del modelo base.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y el pipeline no está especificado.
- IDIOMA: la ficha se ha redactado con la info del repo; no hay datos de evaluación específicos en español pese a estar listado entre los 46 idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EuLocal-Ai/NemoChonk-Flash-422B-A24B-IQ8R-Radiance
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Pull request de Radiance: https://codeberg.org/hazyumps/radiance/pulls/2
- Rama del PR: `mwyborski/radiance-mistrallarge5:mistrallarge5-i4r-i6r`
- Commits: base `bbf93b222d9ca589f8c5242030ef29cf65c3dfa1`; features `4319924f`, `d4591372`, `d9674ad1`, `c4278ded`
