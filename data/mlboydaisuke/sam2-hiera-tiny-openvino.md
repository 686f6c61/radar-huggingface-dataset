# mlboydaisuke/SAM2-hiera-tiny-OpenVINO

## Resumen

SAM2-hiera-tiny-OpenVINO es una conversión y empaquetado del modelo de segmentación SAM 2 (Segment Anything Model 2) en su variante hiera-tiny, preparada específicamente para su ejecución sobre la NPU integrada de Intel (Intel AI Boost) que equipan los procesadores Core Ultra. El autor, mlboydaisuke, parte de su propia conversión previa a LiteRT y genera artefactos en tres formatos: ONNX (opset 17, generado con tf2onnx 1.17.0), OpenVINO IR con pesos fp32 y blobs precompilados para la NPU de Intel. La licencia es Apache 2.0.

El modelo resuelve el problema de desplegar un segmentador de propósito general sobre aceleradores de bajo consumo en lugar de GPU dedicadas, algo relevante para aplicaciones de visión en portátiles, equipos de borde y estaciones de trabajo sin GPU discreta. El repositorio separa el modelo en dos grafos independientes, sam2_encoder y sam2_decoder, cada uno con sus propios artefactos y métricas de latencia por procesador.

La relevancia actual radica en que demuestra latencias medidas sobre hardware concreto (Core Ultra 9 386H, RTX 5080 Laptop, Snapdragon X2 Elite) y expone abiertamente un fallo de precisión en el blob precompilado del decoder sobre NPU (coseno 0.1192), lo que lo convierte en una referencia útil tanto para el despliegue como para la validación de conversiones.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2 (Segment Anything Model 2) con backbone Hiera, variante tiny; exportada como dos grafos ONNX (encoder y decoder) |
| Parametros totales | no disponible (el repositorio no publica recuento; los ficheros ONNX suman unos 159 MB en fp32) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | Pesos fp32 en OpenVINO IR; ONNX en fp32; blobs NPU precompilados; copia fp16 del ONNX usada en la medición con CUDA (no incluida en el repo) |
| Idiomas soportados | no disponible (modelo de segmentación de imágenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17), OpenVINO IR (.xml + .bin) y blobs precompilados para Intel NPU (.blob) |

## Arquitectura y entrenamiento

El modelo es una exportación del SAM 2 hiera-tiny original, no un reentrenamiento. La arquitectura sigue el diseño de SAM 2: un encoder de imagen basado en el backbone Hiera, que produce las características de la imagen, y un decoder que, a partir de esas características y de las indicaciones del usuario (puntos, cajas o máscaras), genera las máscaras de segmentación. En este repositorio ambos componentes se distribuyen como grafos separados para permitir su ejecución y perfilado independientes.

La cadena de conversión documentada es: modelo original → LiteRT (.tflite) → ONNX con tf2onnx 1.17.0 y opset 17 → OpenVINO IR en fp32 → blobs compilados para NPU con OpenVINO 2026.4.1 y driver NPU de Intel 32.0.100.4841. El autor señala una corrección técnica relevante: tf2onnx 1.17.0 elimina el sesgo de seis capas FULLY_CONNECTED del decoder, por lo que los ficheros publicados se generaron con un parche de una línea (`convert/patch_tf2onnx.py` en el repositorio de GitHub). No se documentan datos de entrenamiento, número de tokens ni procesos de RLHF o DPO, al tratarse de una conversión de un modelo preexistente.

## Capacidades

- Generación de máscaras de segmentación de objetos a partir de indicaciones del usuario (puntos, cajas o máscaras), según el pipeline `mask-generation`.
- Segmentación de propósito general sobre imágenes, heredada del modelo SAM 2 original en variante tiny.
- Ejecución sobre CPU, GPU integrada Intel, NPU Intel AI Boost y GPU NVIDIA mediante ONNX Runtime con distintos execution providers.
- Ejecución sobre NPU de Qualcomm (Snapdragon X2 Elite) mediante ONNX Runtime con QNN EP, según la medición incluida para el encoder.
- Despliegue con blobs precompilados en NPU Intel para evitar la compilación en tiempo de carga.
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades multilingües; es exclusivamente un modelo de visión.

## Casos de uso

- Segmentación interactiva en portátiles sin GPU discreta: el encoder y el decoder pueden ejecutarse sobre la NPU Intel AI Boost, de modo que la segmentación asistida por el usuario no compite por la CPU ni por la GPU integrada.
- Edición de imágenes y vídeo en aplicaciones de escritorio: integración del decoder (7,97 ms en NPU según el blob, con la salvedad del fallo de precisión documentado) para recortes y máscaras rápidas en herramientas de retoque.
- Anotación asistida de datasets: uso del encoder para generar características de imagen una vez y del decoder para producir máscaras a partir de múltiples indicaciones, reduciendo el coste de etiquetado manual en pipelines de visión por computador.
- Procesamiento en el borde con Snapdragon: el encoder medido en la NPU del Snapdragon X2 Elite (191,09 ms) permite plantear segmentación en equipos ARM con Windows sin GPU dedicada.
- Prototipado y validación de conversiones: el repositorio sirve como referencia para verificar la fidelidad de una conversión ONNX/OpenVINO frente al `.tflite` original mediante comparación de coseno y comprobación de NaN/Inf.
- Automatización de flujos de visión en estaciones de trabajo Intel: uso del iGPU (encoder en 156,36 ms, decoder en 11,29 ms) para tareas de segmentación en segundo plano mientras la CPU atiende otras cargas.
- Evaluación comparativa de aceleradores: las tablas por procesador y runtime permiten decidir entre NPU, iGPU, CPU y GPU NVIDIA para un mismo grafo de segmentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (mIoU, MMLU, HumanEval u otros) en la información disponible. Sí se publican latencias medidas con una metodología explícita (una ejecución por proceso, 5 calentamientos y mediana de 30 ejecuciones; entrada y salida numpy).

Decoder (sam2_decoder):

| Procesador | Runtime | Fichero | ms | Carga (s) | Verificación |
|---|---|---|---|---|---|
| Intel AI Boost NPU | OpenVINO 2026.4.1 | blob (`import_model`) | 7,97 | 0,02 | FALLO: cos 0,1192 |
| Intel AI Boost NPU | ONNX Runtime 1.31.1 + OpenVINO EP 1.8.1 | .onnx | 9,82 | 4,15 | PASA (cos ≥ 0,9998) |
| Intel Graphics (iGPU) | ONNX Runtime 1.31.1 + OpenVINO EP 1.8.1 | .onnx | 11,29 | 1,19 | PASA (cos ≥ 0,9999) |
| RTX 5080 Laptop (95 W) | ONNX Runtime 1.31.1, CUDA EP | copia fp16 | 4,58 | 1,23 | PASA (cos ≥ 0,9999) |
| RTX 5080 Laptop (95 W) | ONNX Runtime 1.31.1, CUDA EP | .onnx | 4,97 | 1,33 | PASA (cos ≥ 0,9999) |
| Core Ultra 9 386H CPU | ONNX Runtime 1.31.1, CPU EP | .onnx | 26,88 | 0,27 | referencia |

Encoder (sam2_encoder):

| Procesador | Runtime | Fichero | ms | Carga (s) | Verificación |
|---|---|---|---|---|---|
| Intel AI Boost NPU | OpenVINO 2026.4.1 | blob (`import_model`) | 1972,66 | 0,14 | PASA (cos ≥ 0,9999) |
| Intel AI Boost NPU | ONNX Runtime 1.31.1 + OpenVINO EP 1.8.1 | .onnx | 106,59 | 225,12 | PASA (cos ≥ 0,9999) |
| Intel Graphics (iGPU) | ONNX Runtime 1.31.1 + OpenVINO EP 1.8.1 | .onnx | 156,36 | 1,55 | PASA (cos ≥ 0,9999) |
| RTX 5080 Laptop (95 W) | ONNX Runtime 1.31.1, CUDA EP | copia fp16 | 28,01 | 1,27 | PASA (cos ≥ 0,9999) |
| RTX 5080 Laptop (95 W) | ONNX Runtime 1.31.1, CUDA EP | .onnx | 46,41 | 1,26 | PASA (cos ≥ 0,9999) |
| Core Ultra 9 386H CPU | ONNX Runtime 1.31.1, CPU EP | .onnx | 2200,98 | 0,33 | referencia |
| Snapdragon X2 Elite NPU | Qualcomm AI Hub, ONNX Runtime QNN EP | .onnx | 191,09 (1 capa en CPU) | 139,87 | no comparado |

## Requisitos de hardware

- VRAM estimada: no disponible como cifra de VRAM; el repositorio ocupa 0,5 GB y los ficheros ONNX suman unos 159 MB en fp32, por lo que la huella de memoria es modesta.
- GPU recomendadas: RTX 5080 Laptop (medida con límite de 95 W) es la referencia NVIDIA del autor; no se documentan otras GPU.
- Cabe en GPU de consumo: sí, según el tamaño de los grafos y la medición en una GPU portátil; no se especifican requisitos mínimos de VRAM.
- Aceleradores integrados: Intel AI Boost NPU (Core Ultra 9 386H), Intel Graphics iGPU y Snapdragon X2 Elite NPU (solo encoder).
- Opciones de despliegue: OpenVINO 2026.4.1 (IR y blobs NPU), ONNX Runtime 1.31.1 con OpenVINO EP 1.8.1, CUDA EP y QNN EP, y LiteRT para el `.tflite` de origen.
- Latencia y throughput: ver tablas de benchmarks. Destaca el decoder en NPU con blob (7,97 ms) y el encoder en NPU con ONNX Runtime (106,59 ms, con 225,12 s de compilación en carga); con blob, el encoder tarda 1972,66 ms.
- Nota de compatibilidad: los blobs NPU se compilaron con OpenVINO 2026.4.1 y driver NPU 32.0.100.4841; si `import_model` los rechaza en otra versión o driver, hay que compilar el IR en la máquina destino.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAM2-hiera-tiny-OpenVINO (este) | no disponible | no aplica (visión) | Latencias medidas por procesador; sin métricas de calidad publicadas | Apache 2.0 | Hugging Face |
| mlboydaisuke/SAM2-hiera-tiny-LiteRT | no disponible | no aplica | Referencia de conversión; sin métricas publicadas en la información disponible | no disponible | Hugging Face |
| SAM 2 original (hiera-tiny) | no disponible | no aplica | no disponible | Apache 2.0 (según el proyecto original) | Repositorio oficial de Meta |

No se dispone de datos de benchmarks de calidad que permitan una comparación cuantitativa con alternativas; la comparación disponible se limita a formatos de despliegue y latencias medidas.

## Limitaciones y advertencias

- El blob precompilado del decoder en NPU falla la verificación de salida (coseno 0,1192 frente a la referencia CPU), por lo que no debe usarse en producción sin validar; la alternativa es cargar el ONNX con ONNX Runtime y OpenVINO EP.
- El blob del encoder en NPU es preciso pero lento (1972,66 ms) frente a la ruta ONNX con OpenVINO EP (106,59 ms), que exige 225,12 s de compilación al cargar la sesión.
- Los blobs están ligados a OpenVINO 2026.4.1 y al driver NPU 32.0.100.4841; otras versiones pueden rechazar `import_model`.
- La conversión con tf2onnx 1.17.0 sin el parche documentado elimina el sesgo de seis capas FULLY_CONNECTED del decoder y produce salidas incorrectas.
- No se documentan sesgos, tasas de alucinación ni evaluación de calidad de segmentación; no hay métricas de mIoU ni comparación con el modelo original.
- No se especifican requisitos mínimos de VRAM ni compatibilidad con otras GPU distintas de la medida.
- El modelo base es una variante tiny, con menor capacidad que las variantes mayores de SAM 2; no se cuantifica la pérdida de calidad.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo SAM 2 original y de los pesos de los que deriva esta conversión.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/SAM2-hiera-tiny-OpenVINO
- Modelo base LiteRT: https://huggingface.co/mlboydaisuke/SAM2-hiera-tiny-LiteRT
- Repositorio con scripts y metodología: https://github.com/john-rocky/windows-zoo
