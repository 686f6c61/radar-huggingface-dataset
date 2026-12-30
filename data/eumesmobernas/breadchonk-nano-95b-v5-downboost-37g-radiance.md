# eumesmobernas/Breadchonk-Nano-95B-v5-DownBoost-37G-Radiance

## Resumen

Breadchonk-Nano-95B-v5-DownBoost-37G-Radiance es una cuantizacion en formato nativo Radiance (`.rad`) del modelo `chleba/breadchonk-nano-95b` v5.0, un fine-tune sobre `mistralai/NemoChonk-Nano-95B-A7B-Preview` basado en una arquitectura MoE. Segun los identificadores del repositorio, se trata de un transformer MoE de aproximadamente 95.000 millones de parametros totales y 7.000 millones activos (denominacion A7B), con soporte de MTP (multi-token prediction) y de vision via un encoder Pixtral de 30 capas.

La ficha corresponde a un build distribucional de 37,04 GiB (contenedor de 37,13 GiB) disenado de forma explicita para maquinas con 16 GB de VRAM y 32 GB de DDR5, es decir, consumidores como la AMD Radeon RX 9070 XT (RDNA4) sobre ROCm. El autor reduce el peso frente a cuantizaciones de 49,8 GB para que el modelo completo quepa en memoria de sistema sin swap, manteniendo una ventana nativa de 512K con cache KV `i6r` y desplazando el encoder de vision a disco.

Su relevancia reside en que demuestra un flujo de cuantizacion asimetrica y por capas (bajada selectiva a INT8 de pesos densos de atencion y expertos compartidos, mas cuantizacion `u3`/`u4` y `IQ2R-XL` de los expertos enrutados) aplicado a un MoE grande, con validacion local frente al profesor nativo en perplejidad y en pruebas de codigo e infraestructura. Es un modelo de fine-tuning comunitario y experimental, con 0 descargas y 0 likes en el momento de la consulta, por lo que debe tratarse con cautela en entornos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer disperso con expertos enrutados, expertos compartidos y 32 capas GDP); incluye MTP-3 y encoder de vision Pixtral de 30 capas |
| Parametros totales | 95B (segun la denominacion del modelo base)NemoChonk-Nano-95B-A7B; no se detalla el conteo exacto en la card |
| Parametros activos | 7B (denominacion A7B del base `NemoChonk-Nano-95B-A7B-Preview`) |
| Longitud de contexto | 512K nativo en este build (cache KV `i6r` SDSA) |
| Tipos de cuantizacion | Build Radiance `.rad` con mezcla: INT8 (w8a8_fwht128) en 72 pesos densos logicos, `u3`/`u4` calibrados (EXPCALIB) en `ffn_down_exps`, `IQ2R-XL` en `ffn_gate_up_exps`, `u2` MTP-3; cache KV `i6r` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | mistral-5-ecosystem-open-weight-license (`other`) |
| Formato de pesos | Radiance `.rad` (contenedor `37.13 GiB`), acompanado de fichero `.recipe`, YAML de servidor y plantilla Jinja2 |

## Arquitectura y entrenamiento

El modelo deriva de `mistralai/NemoChonk-Nano-95B-A7B-Preview`, con fine-tuning `chleba/breadchonk-nano-95b` v5.0 basado en una tecnica de mezcla ortogonal de pesos de rango 64 con 8 focos ("MoJEPA v5 8-Focus-Master Lossless Rank-64 Orthogonal Weight Soup", commit `bbe7bc50d6`). Segun la card, passea 512 expertos MoE enrutados por capa por 28 iteraciones de capa de MoE, 32 capas GDP y un drafter MTP-3 acoplado. Entre la version 4.0 y la 5.0 del fine-tune solo cambiaron 88 tensores BF16 en el shard 1 (32 proyecciones de atencion DSA globales y 56 matrices de expertos compartidos); el resto se conserva bit a bit.

El build Radiance recuantiza los 72 pesos densos logicos (`attn_qkv`, `attn_output`, `ffn_up_shexp`, `ffn_down_shexp`, `fwht128`) a INT8 con error de Frobenius relativo `6.34e-03` frente al BF16 de origen, y reutiliza los 30.673 pesos restantes (36,17 GiB) del build 4.0. La cuantizacion de los expertos enrutados combina calibracion `EXPCALIB` en `ffn_down_exps` (`u3`/`u4`), `IQ2R-XL` en las proyecciones `gate_up` y un presupuesto doble `u2` para el drafter MTP-3, lo que permite decodificacion especulativa en maquina cliente. El encoder de vision Pixtral se posiciona en disco (`vision-tower-placement: disk`, `mm-max-patches: 4096`), de forma que no consume VRAM ni RAM en reposo. La plantilla Jinja2 `mistrallarge5.jinja` incluye soporte de `reasoning_effort`, `enable_thinking`, etiquetas think, tool calls y marcadores de imagen.

## Capacidades

- Generacion de texto en ingles con razonamiento multi-paso y modo de pensamiento configurable (`reasoning_effort` en `low`, `medium`, `high`, `xhigh`).
- Generacion de codigo y trazas de infraestructura: el autor reporta pruebas en dominios de codigo multi-lenguaje, JSON/diff de tool calls agenticos, sistemas HIP/C++ y Python de infraestructura.
- Soporte de tool calling y function calling mediante marcadores `[TOOL_CALLS]` de la plantilla Jinja.
- Flujos agenticos de varios pasos con razonamiento ampliado (thinking sin presupuesto de tokens fijado en la configuracion recomendada).
- Capacidad multimodal de entrada de imagen a traves del encoder Pixtral (con carga en disco y decodificacion FFmpeg, requiere build con `-DRAD_WITH_FFMPEG=ON`).
- Contexto largo nativo de 512K con recall exacto evaluado hasta 350K-500K en "Fieldpost".
- Decodificacion especulativa mediante MTP-3 (multi-token prediction).
- Capacidades multilingues limitadas a ingles segun los metadatos del modelo.

## Casos de uso

- Atencion tecnica de codigo y sistemas con contexto muy largo: el modelo permite cargar repositorios completos o logs extensos (hasta 350K con recall exacto verificado) y responder preguntas de refactorizacion o diagnostico sin truncar.
- Asistencia agentica con tool calling: los marcadores de tool calling en la plantilla y el modo thinking alto permiten construir agentes que ejecuten comandos, editen ficheros o consulten APIs en varios pasos, como se evaluo en las pruebas `infra-code-v1`.
- Generacion de codigo de infraestructura y scripts de sistema: el autor reporta 100/100 en `infra-code-v1` con `reasoning_effort: high` y 32K de salida, adecuado para pipelines que generan Dockerfiles, manifiestos o scripts de despliegue.
- Despliegue local en estaciones de trabajo con GPU AMD de gama media: el build cabe en 16 GB de VRAM y 32 GB de RAM con swap delta 0 MiB, por lo que sirve para prototipado con ROCm sobre RDNA4 sin servidores dedicados.
- Analisis de imagenes tecnicas con carga en disco: mediante el encoder Pixtral en disco se pueden procesar capturas de pantalla o diagramas en equipos con presupuesto de VRAM limitado, activando solo la parte de vision cuando se necesita.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye receta de 39 reglas, YAML de servidor y sumas SHA256, lo que lo hace util como caso de estudio reproducible de cuantizacion asimetrica de MoE grandes frente a referencias como `IQ2R-XL` o `IQ3R-S`.
- Investigacion sobre decodificacion especulativa con MTP: al incorporar un drafter MTP-3 acoplado, sirve para medir ganancias de throughput (el autor reporta hasta ~120-127 t/s en modo decodificacion en su hardware objetivo).

## Benchmarks y rendimiento

Los datos publicados corresponden a validacion local de cuantizacion (perplejidad out-of-distribution y pruebas internas), no a benchmarks estandar como MMLU u HumanEval.

| Metrica | Stock `IQ2R-XL` (`34.71 GiB`) | v3.0 37G (`37.04 GiB`) | v4.0 37G (`37.04 GiB`) | v5.0 37G (`37.04 GiB`) |
|---|---:|---:|---:|---:|
| Swap delta (512K `i6r` + vision en disco) | 0 MiB | 0 MiB | 0 MiB | +0.0 MiB (carga 15,2 s; 4,5-5,0 GiB RAM libres) |
| Perplejidad OOD (7 dominios, 27.775 posiciones) | 2,7359 | 2,7076 | 2,6667 | 2,6562 |
| Perplejidad con cache KV `i6r` 512K | no disponible | no disponible | 2,6673 | 2,6567 |
| `infra-code-v1` (`high`, T=1.0, 32K) | no disponible | no disponible | no disponible | 100/100 (50/50 codigo, 50/50 infra, 10/10 perfectos); 100,5 t/s decodificacion, 119,9 pico |
| `infra-code-v1` (`low`, T=1.0, 16K) | 100/100 (168,1 s) | 100/100 (163,7 s) | 95/100 (115,2 s; 93,5 t/s) | 90/100 (130,4 s; 99,0 t/s, 127,1 pico) |
| Recall contexto largo 350K | no disponible | 3/3 | 3/3 (53,6 t/s) | 3/3 (4.038 t/s prefilling, 55,9 t/s decodificacion) |
| Recall contexto largo 500K | no disponible | 3/3 | 2/3 (60,6 t/s) | 2/3 (3.606 t/s prefilling, 57,3 t/s decodificacion) |

Referencia de techo citada por el autor: `danielcherubini` `IQ3R-S` con 49,8 GB alcanza 2,6476 de perplejidad pero no cabe en 32 GB de RAM. El hardware de referencia para todos estas mediciones es una Radeon RX 9070 XT de 16 GB con Ryzen 5 7600X y 32 GB DDR5-6000, ejecutando Radiance `v2.13.0+`. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el build de 37,04 GiB esta disenado para 16 GB de VRAM con streaming de expertos desde RAM del sistema; la configuracion recomendada fija `host-pool-mib: 21504` y `host-headroom-mib: 1024`.
- RAM del sistema: 32 GB de DDR5 (el autor reporta 4,5-5,0 GiB libres tras cargar el modelo y 0 MiB de swap delta).
- GPU recomendada segun el autor: AMD Radeon RX 9070 XT (RDNA4) con stack ROCm; con demasiada probabilidad tambien funciona en otras GPU ROCm de 16 GB o mas, aunque no se documenta.
- Encaje en GPU de consumidor: si, en tarjetas con >=16 GB de VRAM siempre que se disponga de 32 GB de RAM para el pool de expertos; no es viable en GPU con 8-12 GB sin recortar fuertemente contexto o calidad.
- Opciones de despliegue: servidor Radiance `v2.13.0+` con YAML incluido; la arquitectura de carga (`expert_tiered`, `copyless-residents`, `embedding-placement: ram`) es especifica de Radiance. No hay indicios de soporte GGUF, vLLM o llama.cpp en la informacion disponible.
- Almacenamiento: fichero `.rad` de 37,13 GiB en NVMe (tambien requisito para la torre de vision en disco).
- Latencia y throughput: el autor reporta 15,2 s de carga, 4.038 t/s de prefilling y 55,9 t/s de decodificacion a 350K de contexto, y 99-100,5 t/s de decodificacion (picos de 127,1 t/s) en generacion de codigo a 16K-32K.
- Compilacion: requiere Radiance con `-DRAD_WITH_FFMPEG=ON` para decodificar las imagenes del encoder Pixtral.
- Ajuste adicional: `RADIANCE_CPU_TAIL=0` en CPU de 6 nucleos, `kv-cache-dtype: i6r`, `state-cache-dtype: f32`.

## Comparativa con modelos similares

| Modelo | Tamano en disco | Contexto | Licencia | Rendimiento de referencia | Disponibilidad |
|---|---|---|---|---|---|
| Breadchonk v5.0 37G Radiance (este build) | 37,04 GiB (contenedor 37,13 GiB) | 512K nativo (`i6r`) | mistral-5-ecosystem-open-weight-license | 2,6562 PPL OOD; `infra-code-v1` high 100/100 | HF, 0 descargas / 0 likes en la fecha |
| Stock `IQ2R-XL` (`danielcherubini`) | 34,71 GiB | no disponible | no disponible | 2,7359 PPL OOD | Referencia citada por el autor, no enlazada |
| `IQ3R-S` (`danielcherubini`) | 49,8 GB | no disponible | no disponible | 2,6476 PPL OOD (no cabe en 32 GB RAM) | Referencia citada por el autor, no enlazada |
| Base `mistralai/NemoChonk-Nano-95B-A7B-Preview` | no disponible | no disponible | no disponible | Profesor de referencia para la cuantizacion | HF (`mistralai/...`) |
| Fine-tune `chleba/breadchonk-nano-95b` v5.0 | no disponible | no disponible | no disponible | Fuente de los pesos BF16 v5 | HF (`chleba/...`) |

Los metadatos de las versiones `IQ2R-XL` e `IQ3R-S` proceden de las cifras que el autor cita en su propia model card; no se han podido verificar de forma independiente a partir de la informacion disponible.

## Limitaciones y advertencias

- Modelo comunitario con 0 descargas y 0 likes en la fecha de la ficha; no esta validado por un proveedor ni por el consorcio Mistral, y no se publican evaluaciones estandar (MMLU, HumanEval, GSM8K).
- La arquitectura de ejecucion depende de Radiance, un runtime concreto y de su version (`v2.13.0+`), con requisitos de compilacion (`-DRAD_WITH_FFMPEG=ON`) y de configuracion especifica; la portabilidad a otros runtimes no esta documentada.
- El idioma se limita al ingles (`language: en`); no hay garantia de calidad en castellano ni en otros idiomas.
- La licencia `mistral-5-ecosystem-open-weight-license` impone condiciones de uso; debe revisarse el `LICENSE.md` antes de cualquier uso comercial, ya que la licencia no es un estandar abierto como Apache-2.0 o MIT.
- Riesgo de alucinacion propio de los modelos de 7B activos en razonamiento largo y en tool calling; el autor no publica tasas de alucinacion ni de errores en tool calls.
- La cuantizacion a `IQ2R-XL`/`u3`/`u4` introduce perdida de calidad medible: la perplejidad OOD del build v5.0 (2,6562) sigue siendo un 1,33 % superior a la del profesor nativo, con 23-27 "flips" en posiciones de alta confianza concentrados en el dominio de codigo multi-lenguaje.
- La alternativa de mayor calidad citada (IQ3R-S, 49,8 GB) no cabe en maquinas de 32 GB de RAM; en ese formato haria falta mas memoria.
- El rendimiento de contexto largo degrada con la longitud: 3/3 en recall a 350K, pero 2/3 a 500K segun las pruebas del autor.
- No se documentan sesgos conocidos ni evaluaciones de seguridad; el autor no reporta red teaming.
- La etiqueta de licencia `other` y la referencia `mistral-5-ecosystem-open-weight-license` en los metadatos podrian no corresponder a una licencia publicada y verificable, por lo que conviene contrastar con la fuente original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/eumesmobernas/Breadchonk-Nano-95B-v5-DownBoost-37G-Radiance
- Fine-tune base: https://huggingface.co/chleba/breadchonk-nano-95b
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Referencias citadas en la card: `danielcherubini` IQ2R-XL e IQ3R-S (sin enlace proporcionado)
- Ficheros incluidos en el repositorio: `breadchonk-v5-37g-downboost-mtp.rad`, `breadchonk-v5-37g-downboost-mtp.recipe`, `breadchonk-v5-37g-radiance-512k-i6r.yaml`, `mistrallarge5.jinja`, `LICENSE.md`, `SHA256SUMS`
- El repositorio no incluye enlaces a paper, blog ni demo en la informacion disponible.
