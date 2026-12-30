# Chadwarden/armstrong64_Voidspark-26B-A4B-NVFP4-F8-basalt

## Resumen

Voidspark 26B A4B — Basalt NVFP4-F8 pack es una cuantización empaquetada en el formato propio del motor Basalt del modelo armstrong64/Voidspark-26B-A4B, un merge realizado con mergekit a partir de cinco finetunes de Gemma 4 26B A4B (Irrlicht Untied, Wicked Stuff, Kitchoon V5.1 Clean, Orion v1.1 y Fenrir-X). El pack aplica la receta estándar de gemma4: expertos enrutados en NVFP4 de 4 bits, atención, MLP compartido, LM head y drafter en FP8 E4M3, embeddings en BF16 y torre de visión en BF16. Está orientado a GPUs Blackwell (RTX 50-series, sm_120) o superiores, donde NVFP4 cuenta con soporte hardware.

El interés del pack reside en su tamaño (17,16 GiB) y en que combina una arquitectura MoE de 26B con solo 4B parámetros activos, contexto máximo de 262.144 tokens en la configuración de referencia y capacidades de visión. Incluye un drafter de Google (gemma-4-26B-A4B-it-assistant) para decodificación especulativa, aunque con la advertencia de que dicho drafter fue entrenado sobre el modelo instruct original y no sobre este merge, lo que previsiblemente reduce la tasa de aceptación. Se trata de un merge sin licencia etiquetada en el repositorio y de un pack recién publicado, sin métricas propias de rendimiento publicadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4 26B A4B, merge de 5 finetunes) |
| Parámetros totales | 26B A4B (isotipo Gemma 4 26B A4B); desglose no disponible |
| Parámetros activos | 4B (A4B) |
| Longitud de contexto | 262.144 tokens (configuración de referencia en Basalt con `--max-context 262144`) |
| Tipos de cuantización | NVFP4 (expertos enrutados, E2M1 con escala UE4M3 por cada 16 valores), FP8 E4M3 (atención, MLP compartido, LM head, drafter), BF16 (embeddings y torre de visión), F32 (router, normas y escalas) |
| Idiomas soportados | No disponibles |
| Licencia | other (sin etiqueta de licencia en el repo base; consultar términos de los modelos padre) |
| Formato de pesos | Basalt pack (17,16 GiB; sección GGUF de 4,05 GiB, sección de expertos de 11,96 GiB) |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE Gemma 4 26B A4B: 30 capas con 128 expertos enrutados por capa y anchura de experto de 704, más un MLP compartido con anchura interior de 2112. El LM head está desligado (untied), a diferencia del modelo Orion. El merge combina cinco finetunes mediante mergekit, por lo que no se dispone de datos sobre el entrenamiento original (número de tokens, composición del dataset, uso de RLHF o DPO) ni de innovaciones de entrenamiento adicionales por parte del autor del merge.

La innovación del pack está en la precisión: los expertos enrutados se cuantizan una única vez desde BF16 con escala tensorial amax/(6×448) y escala UE4M3 por cada 16 valores con mínimo error cuadrático entre 0,5 y 4 veces amax/6; el router se computa en float64 y se redondea una sola vez; atención, MLP compartido, LM head y drafter van en FP8 E4M3 con una escala FP32 por matriz. El pack incluye la torre de visión BF16 del checkpoint (sección vision/mmproj, 1,11 GiB) y un drafter FP8 para decodificación especulativa (anchor-verifica en un paso y acepta un prefijo; la verificación es sin pérdida).

## Capacidades

- Generación de texto y razonamiento en un MoE de 26B con 4B activos.
- Capacidades de visión: torre de visión BF16 y proyector incluidos en el pack.
- Contexto extenso: hasta 262.144 tokens según la configuración de referencia, con KV en fp16.
- Decodificación especulativa con drafter Gemma 4 26B A4B instruct assistant.
- Multilingüismo: no disponible en la información proporcionada.
- Tool calling, function calling, uso de agentes y nivel de razonamiento multietapa: no disponible en la información proporcionada.
- Licencias por el modelo original Gemma, presumiblemente con capacidades instruct, pero no se detallan en la información disponible.

## Casos de uso

- Atención al cliente multi-turno: el contexto de hasta 262.144 tokens permite mantener conversaciones o historiales muy largos con el usuario sin truncar y reinyectar contexto; el MoE con 4B activos mantiene un coste de inferencia menor que un modelo denso de tamaño equivalente.
- Procesamiento de documentos largos con visión: la torre de visión incluida en el pack permite extraer información de capturas, escaneos o diapositivas y combinarla con el resto del contexto extenso para tareas de resumen y extracción.
- Generación de código asistida: puede integrarse en un servicio de autocompletado o revisión de cambios donde el contexto amplio permite incluir varios archivos; no hay información de benchmarks de código en el material disponible.
- Despliegue local en estaciones de trabajo con GPU RTX 50-series: el pack NVFP4 es el formato nativo de Blackwell y el más pequeño para esta arquitectura (17,16 GiB), lo que permite ejecutarlo en 16 GB de VRAM con parte de los expertos en RAM o en 24 GB con mayor margen.
- Servicio de inferencia con decodificación especulativa: el drafter incluido está pensado para acelerar la generación; el uso es adecuado cuando la velocidad de generación importa más que la aceptación perfecta, dado el aviso sobre la discrepancia entre drafter y merge.
- Prototipado de ajustes y comparativas de cuantización: al disponer de la receta estándar gemma4 con sibling MXFP8 de mayor fidelidad, sirve para medir la relación tamaño-fidelidad antes de desplegar el modelo en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Como referencia indirecta, el autor cita la misma receta aplicada al pack Orion (geoffsym): 96,25 % de acuerdo top-1 y KLD 0,0293 frente a BF16, y MMLU de 65,83 frente a 66,18 con Q6_K. Son datos de un pack hermano, no de este modelo, y el autor pide medir y rellenar números propios.

## Requisitos de hardware

- VRAM: el pack completo ocupa 17,16 GiB. Con reserva de 1 GiB (`--vram-reserve-mib 1024`) haría falta aproximadamente 18 GiB en GPU; en GPUs de 16 GB parte de los expertos quedará en RAM y el motor irá sirviéndolos según demanda.
- GPU recomendadas: RTX 50-series (sm_120) o nuevas, por el soporte hardware de NVFP4; no se documenta soporte en series anteriores.
- En consumer GPU: cabe completo en 24 GB (p. ej. RTX 5090); en 16 GB funciona con expertos parcialmente en RAM (menor rendimiento).
- Despliegue: motor Basalt v0.12.0, comando `basalt.exe serve ... --kv fp16 --max-context 262144 --vision dynamic`.
- Latencia y throughput: no disponibles; la tasa de aceptación del drafter será menor que en un finetune simple por la discrepancia entre drafter y merge, y la página de estadísticas de Basalt muestra las capas de expertos y la aceptación en vivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia |
|---|---|---|---|---|
| Voidspark 26B A4B NVFP4-F8 (este) | 26B / 4B activos | 262.144 tokens | Basalt NVFP4-F8, 17,16 GiB | other (ver padres) |
| Orion 26B A4B (pack hermano, misma receta) | 26B / 4B activos | no disponible | NVFP4-F8, misma receta | no disponible |
| Gemma-4-Basalt 26B (jesdga, pack oficial) | 26B / 4B activos | no disponible | NVFP4-F8 | Apache/gemma-2.0? no disponible en la información |
| Repack MXFP8-F8 (misma familia) | 26B / 4B activos | no disponible | MXFP8-F8, ~27,8 GiB | no disponible |

No se dispone de datos de rendimiento comparativo publicados para este pack en la información proporcionada.

## Limitaciones y advertencias

- Repositorio reciente (creado el 2026-12-30, 0 descargas): sin validación comunitaria ni benchmarks propios.
- Licencia "other": no hay licencia declarada en el repo del modelo base; hay que revisar los términos de los cinco modelos padre.
- El drafter fue entrenado sobre el modelo instruct de Google, no sobre el merge: la aceptación especulativa será menor y la velocidad inferior a la del finetune original.
- No hay listado de idiomas soportados; no se puede asumir cobertura multilingüe sin comprobar los modelos padre.
- NVFP4 requiere soporte hardware (RTX 50-series o posteriores); en GPUs anteriores u otras marcas el formato no es nativo y el motor podría no soportarlo.
- En tarjetas de 16 GB los expertos en RAM aumentan la latencia y pueden degradar el rendimiento percibido.
- Como merge de finetunes, existen sesgos y riesgo de alucinación heredados de los modelos originales; no se documentan evaluaciones de seguridad ni de sesgo.
- La cuantización 4-bit de los expertos implica pérdida de fidelidad (96,25 % de acuerdo top-1 en el pack hermano); si la fidelidad es crítica, el repack MXFP8 (-F8) es la alternativa documentada.

## Enlaces

- Hugging Face: https://huggingface.co/Chadwarden/armstrong64_Voidspark-26B-A4B-NVFP4-F8-basalt
- Modelo base: https://huggingface.co/armstrong64/Voidspark-26B-A4B
- Drafter: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Motor y conversor Basalt: https://github.com/jesdga95/basalt
- Padres del merge: https://huggingface.co/Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B, https://huggingface.co/ReadyArt/Wicked-Stuff-26B-A4B-Final, https://huggingface.co/SubMaroon/Kitchoon-V5.1-Clean-26B-A4B-EXP, https://huggingface.co/TheDrummer/Orion-26B-A4B-v1.1, https://huggingface.co/Vortex5/Fenrir-X-26B-A4B
- Pack hermano de referencia: https://huggingface.co/jesdga/Gemma-4-Basalt
