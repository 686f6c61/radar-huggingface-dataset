# amitportal/nisar-tessera-v1.0

## Resumen

NISAR-TESSERA v1.0.0 es un framework de modelos fundacionales para teledetección geoespacial desarrollado por Amit Kumar (amitportal) que integra las observaciones radar de doble frecuencia del satélite NASA-ISRO NISAR (2026) en el espacio de modelos fundacionales pixel-wise TESSERA a 10 m, basado en Sentinel-1/2. El modelo combina la banda L de NASA L-SAR (1,2390/1,2935 GHz, 24,20/23,18 cm, repetición global de 12 días) y la banda S de ISRO S-SAR (3,200 GHz, 9,37 cm, cobertura regional India/Himalayas/criosfera) con la banda C de Sentinel-1 (5,405 GHz, 5,55 cm) y datos multiespectrales.

Se distribuyen dos checkpoints complementarios: Pathway A (`TesseraNisarSSL`, 15,3 MiB), un Transformer pixel-wise multi-frecuencia entrenado únicamente con Matryoshka Barlow Twins (16/32/64/128-D) sin etiquetas de humedad del suelo ni cobertura terrestre; y Pathway B (`NisarTesseraSystem`, 3,45 MiB), un adaptador de atención cruzada y residuo de hiperesfera con compuerta (NT-128) que opera sobre teselas `geotessera` globales a 10 m precalculadas.

Su relevancia radica en que demuestra mejoras sustanciales en estimación de humedad del suelo y superresolución respecto a TESSERA v1, con un modo global solo banda L (`R² = 0,6254`) y un modo trifrecuencia completo (`R² = 0,6292`), además de ofrecer artefactos en safetensors, ONNX (FP32 y QInt8) y OpenVINO FP16 para despliegue heterogéneo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer pixel-wise multi-frecuencia con Matryoshka Barlow Twins (Pathway A) y adaptador de cross-attention con residuo de hiperesfera con compuerta NT-128 (Pathway B) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (operación pixel-wise sobre teselas de 10 m) |
| Tipos de cuantizacion | FP32, FP16 (AMP), QInt8 dinámico (ONNX), int8 QAT con Straight-Through Estimator, FP16 IR (OpenVINO) |
| Idiomas soportados | no disponible (modelo geoespacial, no lingüístico) |
| Licencia | AGPL-3.0-or-later |
| Formato de pesos | safetensors, ONNX (FP32 y QInt8), OpenVINO IR (FP16) |

## Arquitectura y entrenamiento

El Pathway A (`TesseraNisarSSL`) es un Transformer pixel-wise multi-frecuencia alineado con `ucam-eo/tessera`, entrenado exclusivamente mediante Matryoshka Barlow Twins con dimensiones anidadas de 16/32/64/128-D y sin etiquetas de humedad del suelo ni cobertura terrestre. Incorpora drop-out estocástico temporal (25 %), de banda S (40 %) y óptico (20 %), además de Quantization-Aware Training con Straight-Through Estimator en int8 (`qat_ste_int8`).

El Pathway B (`NisarTesseraSystem`) es un adaptador de atención cruzada y residuo de hiperesfera con compuerta (NT-128) que opera directamente sobre teselas `geotessera` globales a 10 m en int8. Ingiere longitudes de onda físicas continuas (5,55 / 9,37 / 24,20 / 23,18 cm), ángulo de incidencia local de Copernicus GLO-30 ($\sec\theta_i$), SNR `NESZ`, contraste de espectro dividido y productos `NISAR_L2_PR_GCOV` a 10 m (`HHHH`, `HVHV`, `RVI_L`). Se entrena con drop-out estocástico de banda S del 25 %, Matryoshka Barlow Twins + Matryoshka InfoNCE, superresolución Wald invariante a escala (1 km -> 200 m), calibración de incertidumbre con NLL gaussiana heteroscedástica y conservación de masa física por varianza inversa exacta en 400 píxeles (200 m -> 10 m).

## Capacidades

- Extracción de características geoespaciales pixel-wise a 10 m sobre datos SAR multibanda (L, S y C) y multiespectrales.
- Estimación de humedad del suelo sin etiquetas (Pathway A) y con calibración de incertidumbre heteroscedástica (Pathway B).
- Superresolución invariante a escala: Wald SR de 1 km a 200 m y conservación de masa de 200 m a 10 m.
- Clasificación de gremios de cobertura terrestre (4-guild CV accuracy).
- Operación en modo global solo banda L y modo trifrecuencia completo (L + S + C).
- Ingesta de variables físicas: longitud de onda, ángulo de incidencia local, SNR NESZ, contraste de espectro dividido y productos polarimétricos (`HHHH`, `HVHV`, `RVI_L`).
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Monitorización agrícola de humedad del suelo: el modelo estima humedad superficial a 10 m con `R² = 0,6292` en validación espacial ciega, adecuado para seguimiento de cultivos y estrés hídrico con repetición de 12 días (banda L global) y cobertura regional de banda S.
- Observación de la criosfera y regiones de montaña: la banda S de ISRO cubre India, Himalayas y criosfera, permitiendo caracterizar nieve y hielo con sensibilidad a longitudes de onda de 9,37 cm.
- Superresolución de productos SAR de baja resolución: el módulo Wald SR (1 km -> 200 m, `R² = 0,8083`) y la conservación de masa (200 m -> 10 m, `R² = 0,9809`) permiten aumentar la resolución de productos gruesos manteniendo la masa física.
- Clasificación de cobertura terrestre sin etiquetas: el Pathway A alcanza 50,0 % de precisión 4-guild (Macro-F1 0,4241) sin supervisión, útil en regiones sin cartografía de referencia.
- Despliegue en dispositivos de borde para teledetección: los artefactos ONNX QInt8 (1,00 MiB, 11 547 px/s en CPU) y OpenVINO FP16 (1,95 MiB) permiten inferencia en CPU Intel y Arc GPU.
- Procesamiento a escala continental en GPU: con 258 322 px/s en FP16 sobre RTX 500 Ada, 22,71 M de píxeles se procesan en 87,9 s, viable para pipelines de teselas globales a 10 m.
- Integración en flujos de trabajo SAR multi-misión: el modelo unifica Sentinel-1 (C), NISAR (L) e ISRO (S) en un espacio común de características, facilitando análisis sin reentrenamiento por sensor.

## Benchmarks y rendimiento

Validación espacial cruzada fuera de muestra sobre 320 000 píxeles orientales a 10 m sin solapamiento:

| Configuración | R² humedad ciego [IC 95 %] | RMSE ciego (m³/m³) | Retención R² ciega | Wald SR (1 km -> 200 m) R² | Conservación 200 m -> 10 m R² | 4-Guild CV Acc / Macro-F1 |
|---|---|---|---|---|---|---|
| M2: ISRO S-SAR (9,37 cm) solo | -0,3795 [-0,472, -0,303] | 0,06344 | -0,0315 | — | — | — |
| M1: TESSERA v1 estándar (S2 + C 5,55 cm) | 0,2801 [0,251, 0,314] | 0,04583 | 0,3409 | 0,7525 | — | 25,00 % / 0,1690 |
| M4b: Pure-SAR ciego a nubes `e_nisar` (sin óptico) | 0,5341 [0,505, 0,563] | 0,03687 | 0,6497 | — | — | 44,44 % / 0,3788 |
| O1: Pathway A Barlow Twins puro (sin etiquetas) | 0,2912 (Ep 2: 0,3653) | — | — | — | — | 50,00 % / 0,4241 (Ep 2: 0,5534) |
| M5: Modo global (TESSERA + NISAR L, S descartada) | 0,6254 [0,589, 0,657] | 0,03306 | 0,7804 | 0,8074 | 0,9840 (RMSE 0,00661) | 36,11 % / 0,2740 |
| M6: Trifrecuencia completa (TESSERA + L + S, v1.0.0) | 0,6292 [0,591, 0,664] | 0,03289 | 0,7778 | 0,8083 | 0,9809 (RMSE 0,00723) | 44,44 % / 0,3596 |

Rendimiento medido con `batch_size = 4 096`:

| Runtime y hardware | Throughput | Latencia por lote | Coseno |
|---|---|---|---|
| PyTorch CUDA FP16 (RTX 500 Ada Laptop) | 258 322,6 px/s | 15,41 ms | 0,999999 |
| PyTorch CUDA FP32 | 184 385,9 px/s | 22,12 ms | 0,999999 |
| ONNX Runtime CUDA FP32 | 164 804,3 px/s | 24,69 ms | 0,999999 |
| PyTorch CPU FP32 (Core Ultra 5 125H, 18 hilos) | 20 591,2 px/s | no disponible | 0,999999 |
| OpenVINO CPU FP16 IR (Core Ultra 5 125H, 18 hilos) | 16 638,3 px/s | no disponible | 0,999999 |
| ONNX Runtime QInt8 dinámico (1,00 MiB) | 11 547,1 px/s | no disponible | 0,999783 (MAE 0,0014 m³/m³) |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los pesos son pequeños (3,45 MiB Pathway B, 15,3 MiB Pathway A), por lo que la huella de memoria dominante será la de las teselas de entrada y el batch.
- GPU recomendadas: RTX 500 Ada Laptop GPU verificada con 258 322 px/s en FP16; cualquier GPU CUDA con soporte FP16 debería ser suficiente.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño reducido de los checkpoints.
- Opciones de despliegue: PyTorch (CUDA y CPU), ONNX Runtime (CUDAExecutionProvider y CPU con AVX2/AVX-VNNI), OpenVINO (CPU, Arc GPU y NPU con forma estática).
- Latencia y throughput: ver tabla de benchmarks; 87,9 s para 22,71 M de píxeles en FP16 CUDA.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / escala | Rendimiento humedad R² | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NISAR-TESSERA v1.0.0 (M6) | no disponible | pixel-wise 10 m | 0,6292 | AGPL-3.0-or-later | Hugging Face (0 descargas) |
| TESSERA v1 (M1) | no disponible | pixel-wise 10 m | 0,2801 | no disponible | referenciado en arXiv:2506.20380 |
| TESSERA v2 | no disponible | pixel-wise 10 m | no disponible | no disponible | referenciado en arXiv:2607.03949 |
| Pure-SAR `e_nisar` (M4b) | no disponible | pixel-wise 10 m | 0,5341 | no disponible | configuración interna del framework |

## Limitaciones y advertencias

- El modo solo banda S (M2) produce R² negativo (-0,3795), por lo que no debe usarse en solitario para estimación de humedad.
- La banda S de ISRO tiene cobertura regional (India, Himalayas, criosfera), no global; fuera de esas zonas el modelo opera en modo solo banda L.
- El Pathway A sin etiquetas obtiene R² de humedad bajo (0,2912, 0,3653 en época 2) pese a su buena precisión de clasificación; no es adecuado para estimación cuantitativa de humedad.
- Riesgo de alucinación no aplicable en sentido lingüístico, pero sí de extrapolación fuera de la distribución de entrenamiento (regiones o condiciones radar no vistas).
- La licencia AGPL-3.0-or-later impone obligaciones de copyleft en red: el uso comercial en servicios requiere liberar el código modificado.
- El repositorio muestra 0 descargas y 0 likes, con tamaño de repo 0,0 GB en el momento de la consulta; la madurez y el soporte de la comunidad son limitados.
- Los datos de benchmarks provienen del propio autor y no de una evaluación independiente.
- No se han publicado resultados de parámetros totales ni de longitud de contexto en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/amitportal/nisar-tessera-v1.0
- Preprint TESSERA v1: https://arxiv.org/abs/2506.20380
- Preprint TESSERA v2: https://arxiv.org/abs/2607.03949
- Repositorio GitHub (v1.0.0): no disponible en la información proporcionada
- Documento de integración RFC: `docs/UPSTREAM_TESSERA_INTEGRATION_RFC.md` (referenciado en la model card)
- Preprint completo: `paper/nisar_tessera_v1_preprint.pdf` (referenciado en la model card)
