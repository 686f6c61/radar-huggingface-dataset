# made23/Blip

## Resumen

Blip es un paquete de anonimizacion de capturas de pantalla y directos en tiempo real desarrollado por made23, distribuido bajo licencia Apache-2.0 y disenado para inferencia local sin dependencias de nube. Aunque la identificacion del repositorio lo etiqueta como "image-segmentation" y el nombre coincide con el modelo BLIP de vision-lenguaje, el contenido publicado corresponde en realidad a un pipeline de deteccion de informacion personal identificable (PII) compuesto por 5 modelos ONNX en FP16, vocabularios, diccionarios y un manifiesto de verificacion, con un total de 49.138.082 bytes (49,14 MB) y 24,15 millones de parametros ONNX.

El bundle resuelve el problema de redactar datos sensibles (banco, direcciones, nombres) antes de guardar o transmitir un fotograma, devolviendo cajas delimitadoras en pixeles con origen en la esquina superior izquierda que la aplicacion anfitriona enmascara. Su relevancia radica en que ejecuta el pipeline completo en hardware de consumo: el autor reporta latencias de 0,97 ms p50 en estado estatico y 5,05 ms p50 con cambios de escena activos en una RTX 4060 Laptop con DirectML a 1080p, con 0 falsos positivos sobre 100 sesiones limpias (Clean 100%).

El paquete incluye un kit de integracion (`Blip-Integration-Kit.zip`) con un proceso auxiliar (`BlipPipe.exe`), cliente Python (`blip_easy.py`), DLL de C# (`Made23.Blip.dll`) y guia (`INTEGRATE.md`), pensado para OBS, ffmpeg, Feather, Benson y snaprec.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline ONNX multi-modelo (5 modelos FP16: detector OmniDet, segmentacion semantica, y otros no detallados en la informacion disponible) |
| Parametros totales | 24,15 M parametros ONNX (49,14 MB en 12 archivos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (pesos ONNX); se menciona un preview nativo FP8 en un runtime de siguiente generacion no incluido |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (onnxruntime); DirectML en Windows, CoreML en macOS |

Detalle de los modelos visibles en el manifiesto:

| Archivo | Parametros | Bytes | Inputs | Outputs |
|---|---:|---:|---|---|
| `blip/blip_omnidet_v1_fp16.onnx` | 7,17 M | 14.388.058 | `image [1,3,h,w]` f32 | `db_prob [1,1,h',w']` + `p2/p3/p4` cls/reg f32 |
| `blip/blip_sem_v10_w1_fp16.onnx` | 8,71 M | 17.482.972 | `input_ids [B,64]` i64, `attention_mask [B,64]` f32, `val_mask [B,64]` f32 | No detallado |

## Arquitectura y entrenamiento

La informacion disponible describe un conjunto de 5 modelos ONNX en FP16 cuyo componente principal de vision es `blip_omnidet_v1_fp16.onnx`, un detector tipo OmniDet con salida de mapa de probabilidad `db_prob` y cabezas `cls`/`reg` en tres niveles de piramide (`p2`, `p3`, `p4`), a resolucion de entrada `608x1088` en el modo por defecto. Existe un detector alternativo opcional, `UniDetV4-Lite`, activable con `BLIP_DESKTOP_DET=unidet` a `736x1280`. El segundo modelo documentado, `blip_sem_v10_w1_fp16.onnx`, recibe `input_ids`, `attention_mask` y `val_mask` con longitud fija de 64 tokens, lo que sugiere un componente textual para el reconocimiento de entidades sobre el texto extraido por OCR.

No se han publicado en la informacion disponible los datos de entrenamiento: numero de tokens, composicion del dataset, ni si se emplearon RLHF o DPO. El autor menciona dos variantes de inferencia en produccion, "Extra Safe" (con ventana temporal `u[0,+250ms]` y warp afin con histeresis `[-12,+15]`) e "Instant" (`k=1` / `AffHold[-15,0] ov55`), que sugieren temporizacion y estabilizacion por fotogramas para evitar parpadeo de las cajas. Existe tambien un runtime experimental FP8 con modo `ExitA` de salida rapida.

## Capacidades

- Deteccion de regiones y devolucion de cajas `x, y, width, height` en pixeles con origen superior izquierdo, para que la aplicacion anfitriona enmascare antes de guardar o enviar el fotograma.
- Segmentacion semantica auxiliar (`image-segmentation` como pipeline tag) mediante el modelo `blip_sem_v10_w1_fp16.onnx`.
- Inferencia completamente local sin API remota: DirectML en Windows, CoreML en macOS, compatibilidad declarada con ONNXRuntime.
- Integracion por proceso auxiliar (`BlipPipe.exe`) para Python, Node, scripts de OBS y pipelines de ffmpeg, y por libreria nativa (`Made23.Blip.dll`) para C#.
- Protocolo de fotogramas crudo documentado en `INTEGRATE.md`.
- Verificacion de integridad del bundle mediante `blip_hf_manifest_check.py` con hashes sha256.
- Modos de inferencia seleccionables ("Extra Safe" e "Instant") con distintos compromisos de cobertura frente a latencia.
- Detector de escritorio alternativo (`UniDetV4-Lite`) opt-in.
- No se menciona soporte de tool calling, agentes, vision multimodal generativa, audio ni idiomas.

## Casos de uso

- Grabacion de pantalla con redaccion automatica de PII: el pipeline procesa cada fotograma y devuelve cajas que la herramienta de grabacion enmascara antes de escribir el archivo, con latencias de 0,97 ms p50 en estado estatico sobre RTX 4060 Laptop.
- Streaming en directo (OBS): integracion mediante `BlipPipe.exe` o scripts de OBS para censurar datos bancarios y direcciones mientras se emite, con modo "Instant" para priorizar el mantenimiento de fotogramas.
- Exportacion de video con ffmpeg: el protocolo de fotogramas crudo permite insertar la redaccion como paso intermedio en el pipeline de transcodificacion.
- Aplicaciones de escritorio en C#: la DLL `Made23.Blip.dll` se enlaza en proceso sin necesidad de runtime adicional, util para herramientas internas que exportan capturas a terceros.
- Cumplimiento de privacidad en equipos sin GPU NVIDIA: al usar DirectML con un bundle de 49,14 MB y sin CUDA toolkit, puede desplegarse en portatiles con GPU integrada o Apple Silicon via CoreML.
- Evaluacion de pipelines de redaccion: el conjunto de prompts StreamBench 1.1 (clips Classic, Street y Clean) permite comparar la configuracion propia frente a Heka Guard, GLiNER2+OCR o Presidio+OCR.
- Auditoria de regresion en CI: `blip_hf_manifest_check.py` y los hashes sha256 documentados permiten verificar que el bundle desplegado es identico al publicado.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre StreamBench 1.1 (clips publicos de desarrollo: 16 Classic, 10 Street, 100 Clean) ejecutados en vivo con DirectML sobre RTX 4060 Laptop, frente a las filas CSV publicadas en `docs/results/` (splits ocultos de 21 Classic, 30 Street y 100 sesiones Clean):

| Sistema | Classic | Street | Clean (100% - FP%) |
|---|---:|---:|---:|
| Blip (Extra Safe) | 94,34 (23/663 lk) | 90,03 (11/214 lk) | 100,00% (0/100) |
| Blip (Instant) | 90,89 (44/663 lk); k=0: 90,64 | 85,33 (25/214 lk); k=1: 79,49 | 100,00% (0/100) |
| Heka Guard Light | 74,48 | 82,69 | 99,46% |
| Heka Guard | 74,31 | 82,36 | - |
| GLiNER2 + OCR | 38,15 | 20,58 | - |
| NVIDIA GLiNER-PII + OCR | 36,77 | 28,88 | - |
| OpenAI Privacy Filter + OCR | 34,87 | 12,22 | - |
| OCR + rules | 29,69 | 0,00 | - |
| Video Redactor | 17,98 | 0,00 | - |
| Microsoft Presidio + OCR | 16,65 | 12,27 | - |
| OBS YTSucks + OCR | 15,07 | 0,00 | - |

Advertencia del propio autor: los clips publicos de desarrollo no son los mismos que los splits ocultos usados para las filas comparadoras, por lo que la comparacion no es estrictamente equivalente. Ademas, la evaluacion completa de Classic-16 no se volvio a ejecutar contra la DLL reconstruida tras anadir los guardas de falsos positivos en Clean; el unico smoke-test posterior fue sobre un fotograma 1080p limpio con 0 cajas.

Latencia medida (medianas de 3 ejecuciones, host silencioso, 1080p):

| Configuracion | p50 | p95 |
|---|---:|---:|
| DLL DirectML, OmniDet por defecto, estatico | 0,97 ms | 1,40 ms |
| DLL DirectML, OmniDet por defecto, cambios de escena activos | 5,05 ms | 6,89 ms (peor: 5,31 / 9,40 ms) |
| DLL DirectML, UniDetV4-Lite, estatico | 1,14 ms | 1,65 ms |
| DLL DirectML, UniDetV4-Lite, cambios activos | 29,57 ms | 38,00 ms (peor: 30,39 / 39,09 ms) |
| Preview nativo FP8 (Omega-base) | 0,7383 ms | 0,7557 ms (max 0,7629 ms) |
| Preview nativo FP8 (ExitA) | 0,1055 ms | 0,1300 ms |

## Requisitos de hardware

- Bundle de solo 49,14 MB y 24,15 M parametros ONNX: la huella de memoria de pesos es inferior a 100 MB en FP16, por lo que cabe en practicamente cualquier GPU de consumo y en GPUs integradas.
- Aceleracion esperada: DirectML en Windows (probado en RTX 4060 Laptop) y CoreML en macOS segun las etiquetas del repositorio; no requiere CUDA toolkit.
- GPUs recomendadas: no se documentan listas oficiales; la referencia de rendimiento es una RTX 4060 Laptop, por lo que GPUs equivalentes o superiores (RTX 3050 en adelante, Apple Silicon con CoreML) deberian ejecutar sin problemas. No disponible informacion especifica para A100, H100 o RTX 4090.
- Despliegue: ONNXRuntime como libreria principal; proceso auxiliar `BlipPipe.exe` para cualquier lenguaje; DLL de C# en proceso; integracion con pipelines de OBS y ffmpeg.
- Throughput: no se reporta fps explicitos; con 5,05 ms p50 por fotograma en cambios de escena activos, el limite teorico supera 60 fps a 1080p en el hardware de referencia.
- Latencia adicional: el modo `UniDetV4-Lite` multiplica por 6 el coste en cambios de escena (29,57 ms p50 frente a 5,05 ms) y debe evaluarse antes de activarlo en tiempo real.

## Comparativa con modelos similares

| Modelo | Enfoque | Classic | Street | Clean | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Blip | Detector ONNX local + semantico | 94,34 / 90,89 | 90,03 / 85,33 | 100,00% | Apache-2.0 | Hugging Face (`made23/Blip`) |
| Heka Guard Light | Guard de redaccion | 74,48 | 82,69 | 99,46% | No disponible | Referenciado en StreamBench 1.1 |
| GLiNER2 + OCR | Extraccion de entidades + OCR | 38,15 | 20,58 | - | No disponible | Referenciado en StreamBench 1.1 |
| Microsoft Presidio + OCR | Reglas y patrones + OCR | 16,65 | 12,27 | - | No disponible | Toolkit abierto de Microsoft |

Nota: las cifras de Blip corresponden al split publico de desarrollo y las de los comparadores a splits ocultos, por lo que la ventaja cuantitativa debe interpretarse con cautela segun la propia confesion del autor.

## Limitaciones y advertencias

- Discrepancia de nomenclatura: el modelo se llama "Blip" y se etiqueta como `image-segmentation`, pero no es el BLIP de vision-lenguaje ni tiene nada que ver con el; puede generar confusion en entornos academicos.
- Comparacion de benchmarks no equivalente: los clips de desarrollo usados para medir Blip no coinciden con los splits ocultos de los comparadores, por lo que las cifras de la tabla no son directamente comparables.
- La evaluacion Classic-16 no se repitio tras la modificacion de los guardas de falsos positivos en Clean; solo se realizo un smoke-test sobre un fotograma limpio.
- Riesgo de falsos negativos: los propios resultados muestran cajas sin detectar (23/663 en Classic con Extra Safe y 44/663 en Instant), es decir, datos sensibles que pueden escapar de la redaccion.
- Falsos positivos: los cribados de Heka Guard Light reportan un 0,54% de perdida de palabras (18.265 de 3.403.550), aunque para Blip se reporta 0/100 en sesiones Clean.
- No se documentan sesgos conocidos, composicion del dataset ni cobertura por idiomas; los idiomas aparecen como "no disponibles".
- La cobertura depende del OCR y del modelo textual de 64 tokens (`blip_sem_v10_w1_fp16.onnx`), por lo que textos muy largos o con caracteres poco habituales pueden quedar fuera de la ventana de 64 tokens.
- El modo FP8 es un preview de un runtime de siguiente generacion no incluido en el bundle de 49,14 MB y no debe asumirse disponible en produccion.
- No se detallan las condiciones de uso comercial mas alla de la licencia Apache-2.0; existe `THIRD_PARTY_NOTICES.txt` en el bundle que debe revisarse.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin historial de mantenimiento ni comunidad verificable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/made23/Blip
- Paquete Windows: `Blip-Windows-x64.zip` (enlazado desde la model card de https://huggingface.co/made23/Blip)
- Kit de integracion: `Blip-Integration-Kit.zip` (enlazado desde la model card)
- Guia de integracion: `INTEGRATE.md` (enlazado desde la model card)
- Cliente Python: `blip_easy.py` (enlazado desde la model card)
- Libreria C#: `Made23.Blip.dll` (enlazado desde la model card)
- Script de verificacion: `blip_hf_manifest_check.py` (enlazado desde la model card)
- Benchmark visual: `blip_vs_blink_benchmark.jpg` (enlazado desde la model card; comparativa Blip frente a Blink)
- Resultados de StreamBench 1.1: `docs/results/classic.csv`, `street.csv`, `clean.json`, `streambench-1.1.csv` (referenciados en la model card)
