# local-inference-lab/Kimi-K3.1-Pro-EXL3-2bit

## Resumen

Kimi-K3.1-Pro-EXL3-2bit es un paquete de inferencia cuantizado en 2 bits (formato EXL3 con tablas trellis) de Kimi-K3.1-Pro, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con capacidad de vision, desarrollado originalmente por Moonshot AI y redistribuido por local-inference-lab. El repositorio no contiene pesos en el sentido habitual de un checkpoint de Hugging Face, sino un paquete firmado del runtime propietario Flare, listo para servir directamente con el comando `flare run` sin Python, PyTorch ni compilacion.

La relevancia de esta publicacion radica en que demuestra una via concreta de servir un modelo de gran escala (el repo ocupa 775 GB y el paquete `gb202` 721,82 GiB) sobre ocho GPU RTX PRO 6000 Blackwell de 96 GB (SM120) con cuantizacion de expertos enrutados a 2 bits, decodificacion especulativa DSpark (`k=7`) y un contexto maximo declarado de 1.048.576 tokens con 1.018.880 tokens de KV fisico compartido. Incluye tambien el codificador de vision MoonViT completo con 65.536 parches (hasta 12,8 MP) y benchmarks nativos medidos sobre ese hardware.

Es, por tanto, una ficha orientada a equipos de inferencia que necesitan evaluar si este paquete es desplegable en su infraestructura, no a usuarios finales que quieran cargar el modelo en un portatil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion DSA (DeepSeek Sparse Attention) en 24 capas, capa 0 MLP densa, 92 expertos compartidos y 92 expertos enrutados; codificador de vision MoonViT; cabeza de decodificacion especulativa DSpark (MTP) |
| Parametros totales | No disponible (el recuento del repositorio no esta verificado y la model card no lo declara) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (1M) maximo; 1.018.880 tokens de KV fisico compartido (995 paginas x 1.024, 25 snapshots) |
| Tipos de cuantizacion | EXL3 2-bit con trellis para expertos enrutados (W2A16 en decodificacion SM120 `trellis_t256`); MXFP8 en linea para entrada KDA y `o_proj`, MoonViT TP8 y cuerpo del borrador DSpark; NVFP4 en la cabeza del borrador; FP8 en `markov_w1`; BF16 puro en DSA, indexadores, 92 expertos compartidos, 92 proyecciones latentes enrutadas, routers, MLP de capa 0, `embed_tokens` y `lm_head` |
| Idiomas soportados | No disponible |
| Licencia | `other` con nombre `kimi-k3.1-pro` (enlace a LICENSE en el repo) |
| Formato de pesos | Safetensors dentro del paquete propietario Flare (`library_name: flare`); revision `gb202`, 721,82 GiB |

## Arquitectura y entrenamiento

El modelo base es Kimi-K3.1-Pro, un MoE de gran escala con atencion dispersa DSA en 24 capas, indexadores asociados, 92 expertos compartidos y 92 expertos enrutados, mas una capa 0 con MLP densa. Sobre esa base, Inferact anade DSpark, una cabeza de decodificacion especulativa de tipo multi-token prediction que en este paquete se sirve con `k=7` y `--mtp-only`, con cuerpo en MXFP8 y cabeza en NVFP4. El codificador de vision es MoonViT, con un catalogo de parches de 256 / 1.024 / 4.096 / 16.384 / 65.536, lo que permite entradas nativas de hasta 12,8 MP (3.584x3.584, equivalente a 16.384 tokens de imagen) y capturas 4K (3.840x2.160).

La innovacion principal de esta revision (`gb202-tp8-dcp8-c4-dspark-kda-all-v65536-20261125`) es el alcance `--online-mxfp8-scope kda-all`, que preserva BF16 puro en DSA, indexadores, expertos compartidos, proyecciones latentes enrutadas, routers, capa 0, embeddings y `lm_head`, cuantizando solo la entrada KDA y su `o_proj`, el MoonViT en TP8 y el cuerpo del borrador. Ademas, los expertos enrutados usan despacho trellis `t256` W2A16 en decodificacion con roofline MXFP8 en prefill (96,2-96,9 % de `dlut_smem`) y rotaciones gate+up empaquetadas bit-exactas. En comunicaciones TP8 sobre PCIe se introduce `GatherRouterTopKTP8` (3,28x), `TP8RoMix7168` / `TP8RoResNorm7168` (-184 lanzamientos por ronda) y un `ConcurrentChunkedAllReduce` de 256 filas con solapamiento 1024+1024. No se publican datos sobre el dataset de entrenamiento, numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva con contexto de hasta 1.048.576 tokens.
- Razonamiento multi-paso y decodificacion especulativa mediante DSpark (`k=7`), que acelera la generacion sin cambiar la distribucion objetivo.
- Comprension de imagenes con MoonViT a resolucion nativa: capturas 4K (3.840x2.160), fotos 12 MP (4.032x3.024) y entradas de 12,8 MP (3.584x3.584), hasta 4 imagenes concurrentes.
- Capacidad de codigo: hay benchmarks propios con cargas de Rust y de programacion (C1 decode).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no documentado explicitamente; el contexto de 1M y la decodificacion especulativa son compatibles con cargas agenticas, pero no hay confirmacion en la model card.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.
- Vision y audio: vision si; audio no disponible.

## Casos de uso

- Analisis de capturas 4K y documentos escaneados: el codificador MoonViT admite 65.536 parches (12,8 MP) de forma nativa, por lo que se pueden pasar capturas 3.840x2.160 o fotos 4.032x3.024 sin reescalado y obtener descripciones o extraccion de datos con hasta 16.384 tokens de imagen por entrada.
- Procesamiento de repositorios completos y revision de codigo a gran escala: con 1.048.576 tokens de contexto y 1.018.880 tokens de KV fisico compartido se pueden cargar arboles de proyecto enteros y mantener conversaciones multi-turno sobre ellos sin truncar, algo inviable en modelos de 128K.
- Servicio de chat concurrente en produccion: los 240,85 tok/s agregados con 4 peticiones concurrentes (60,21 tok/s por peticion) permiten atender un servicio interactivo con latencia aceptable sobre el hardware objetivo, usando `--max-concurrency 4` y cache de prefijos en RAM de 64 GB.
- Generacion de codigo Rust y C1 en pipelines de CI: los benchmarks de 3 semillas en Rust (113,06 tok/s de media) y de 9 peticiones concurrentes de codigo (111,04 tok/s agregados, pico 126,62) indican que el paquete es adecuado para tareas de generacion de codigo de un solo turno con prompts largos.
- Prefill de documentos largos en modo batch: 2.276,7 tok/s de prefill sin cache para 32K (12,98 s de TTFT sobre 29.560 tokens) permite ingerir articulos, informes o expedientes de decenas de miles de tokens en un unico paso antes de responder.
- Analisis forense o de logs con memoria de prefijo: la cache de prefijos en RAM (64 GB) y la cache de disco desactivada permiten reutilizar prefijos compartidos entre peticiones, util en escenarios donde muchos usuarios consultan el mismo documento base.
- Evaluacion de cuantizacion 2-bit para investigacion: el paquete sirve como referencia reproducible de EXL3 2-bit con trellis sobre SM120, con benchmarks publicados y firma criptografica del editor, para comparar perdida de calidad frente a BF16 o MXFP8.

## Benchmarks y rendimiento

Resultados nativos medidos con `flare run` sobre 8x RTX PRO 6000 Blackwell (96 GB, SM120), PCIe Relaxed Ordering activado, 16.365 MHz, 99,88 % de utilizacion media de GPU y 456,5 W medios / 509,9 W maximos. Muestreo con `temperature=1.0` y `top_p=0.95`.

| Carga | Resultado | Notas |
|---|---:|---|
| Decodificacion concurrente 4 peticiones (agregado) | 240,85 tok/s | 60,21 tok/s por peticion; +52,0 % frente a `gb202` legado (158,45 tok/s) |
| Decodificacion Rust C1, 3 semillas (media) | 113,06 tok/s | Semillas 359/431/533: 110,32 / 111,86 / 116,99 tok/s |
| Decodificacion codigo C1, 9 peticiones (agregado) | 111,04 tok/s | Pico 126,62 tok/s |
| Prefill 32K sin cache (media) | 2.276,7 tok/s | 12,98 s de TTFT sobre 29.560 tokens; +16,7 % frente a 1.951,16 tok/s del legado |
| Capacidad de KV fisico | 1.018.880 tokens | 995 paginas x 1.024 tokens, 25 snapshots |
| VRAM retenida | 93.500,54 MiB/GPU | Con contexto de 1M y vision de 65.536 parches |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 96 GB por GPU en ocho GPU (93.500,54 MiB retenidos por GPU en el paquete `gb202`). El repo completo ocupa 775 GB y el paquete `gb202` 721,82 GiB, por lo que se necesita ~750 GiB de disco para la cache del paquete.
- GPU recomendadas: ocho NVIDIA RTX PRO 6000 Blackwell Workstation (96 GB, SM120) con P2P habilitado. No hay soporte documentado para A100, H100 ni RTX 4090 en esta revision; el codigo trellis `t256` y las colectivas PCIe estan optimizados para SM120.
- Consumer GPU: no cabe en ninguna consumer GPU actual; el requisito de 8x96 GB descarta RTX 4090 (24 GB), RTX 5090 (32 GB) y similares.
- Software: Linux x86-64, CUDA 13.2, driver NVIDIA 615.71.10, `ulimit -Sn 65536`, y PCIe Relaxed Ordering activado (`NVreg_EnablePCIERelaxedOrderingMode=1` en `/etc/modprobe.d/nvidia-relaxed-ordering.conf`) para obtener el throughput completo de colectivas Gen5.
- Despliegue: exclusivamente mediante el runtime nativo Flare (`flare run local-inference-lab/Kimi-K3.1-Pro-EXL3-2bit --revision gb202 ...`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 12,98 s de TTFT para 29.560 tokens en prefill 32K sin cache; 60,21 tok/s por peticion con 4 concurrentes; 113,06 tok/s en decodificacion Rust de un solo flujo; 111,04 tok/s agregados con 9 peticiones de codigo.

## Comparativa con modelos similares

No hay datos suficientes en la informacion proporcionada para comparar con modelos de la misma categoria (MoE de gran escala cuantizados a 2 bits). La unica comparacion disponible es interna, entre la revision legada `gb202` (`20261108`) y la actual `gb202-tp8-dcp8-c4-dspark-kda-all-v65536-20261125`:

| Aspecto | Legado `20261108` | Actual `20261125` |
|---|---|---|
| Alcance MXFP8 en linea | `all` (DSA, expertos compartidos, latentes enrutadas, KDA cuantizados) | `kda-all` (BF16 puro en DSA, indexadores, 92 compartidos, 92 latentes, routers, capa 0, embed y `lm_head`) |
| Borrador especulativo | DFlash2 (`k=7`, cabeza MXFP8) | DSpark (`k=7`, `--mtp-only`, cuerpo MXFP8, cabeza NVFP4) |
| Codificador de vision | BF16 replicado (853,3 MiB/GPU) | TP8 shardeado + MXFP8 (71,1 MiB/GPU), 65.536 parches / 12,8 MP |
| Contexto maximo | 262.144 | 1.048.576 (1M) |
| Decodificacion C4 agregada | 158,45 tok/s (39,61/req) | 240,85 tok/s (60,21/req), +52,0 % |
| Prefill 32K sin cache | 1.951,16 tok/s | 2.276,7 tok/s, +16,7 % |

## Limitaciones y advertencias

- El paquete esta atado a hardware muy especifico (8x RTX PRO 6000 Blackwell SM120 con P2P) y a un runtime propietario (Flare). No es portable a otras GPU ni a stacks estandar como vLLM o llama.cpp.
- La licencia es `other` con nombre `kimi-k3.1-pro`; las condiciones de uso comercial dependen del fichero LICENSE del repositorio y no se detallan en la model card. Hay que revisarlo antes de cualquier despliegue en produccion.
- La cuantizacion a 2 bits de los expertos enrutados (EXL3 con trellis) introduce perdida de calidad frente al modelo base; no se publican evaluaciones de calidad (MMLU, HumanEval, GSM8K) que permitan cuantificar esa perdida.
- El recuento de parametros del repositorio no esta verificado y la model card no declara parametros totales ni activos, por lo que no se puede inferir el tamano real del modelo base a partir de los 775 GB del repo.
- El contexto de 1M tokens requiere 93.500,54 MiB/GPU retenidos; reducir el numero de GPU o la VRAM disponible obliga a recortar contexto o KV fisico.
- El rendimiento publicado depende de activar PCIe Relaxed Ordering; sin esa opcion el throughput de colectivas TP8 cae.
- No hay informacion sobre sesgos, idiomas soportados, seguridad frente a jailbreaks ni comportamiento frente a alucinaciones.
- Las etiquetas de razonamiento tipo think no se documentan en la model card; no se debe asumir su soporte.
- El repositorio usa `custom_code` y una libreria propia (`flare`), lo que implica ejecucion de codigo del editor y verificacion de la firma (`publisher.json`, huella `937c0143...a8c1`) antes de servir.

## Enlaces

- Hugging Face: https://huggingface.co/local-inference-lab/Kimi-K3.1-Pro-EXL3-2bit
- Revision de produccion `gb202`: https://huggingface.co/local-inference-lab/Kimi-K3.1-Pro-EXL3-2bit/tree/gb202-tp8-dcp8-c4-dspark-kda-all-v65536-20261125
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Modelo base DSpark: https://huggingface.co/Inferact/Kimi-K3.1-Pro-DSpark
- Clave del editor: https://huggingface.co/local-inference-lab/Kimi-K3.1-Pro-EXL3-2bit/resolve/gb202/publisher.json
