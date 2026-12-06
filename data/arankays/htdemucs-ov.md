# arankays/htdemucs-ov

## Resumen

HTDemucs en formato OpenVINO IR es una exportación del modelo de separación de fuentes musicales HTDemucs (Hybrid Transformer Demucs) de Meta Research, publicada por el usuario arankays. El modelo original forma parte de la librería demucs 4.1.0 y separa una mezcla musical estéreo en hasta seis pistas (batería, bajo, otros, voces, y opcionalmente guitarra y piano). Esta versión concreta no es un modelo de lenguaje ni un transformer generativo, sino una red de separación de audio exportada a formato OpenVINO para inferencia optimizada en hardware Intel.

La particularidad técnica de esta exportación es que OpenVINO no puede procesar los tensores STFT complejos que usa HTDemucs internamente, por lo que el IR contiene únicamente la red entre el espectrograma y el enmascaramiento. El resto del pipeline (STFT, enmascaramiento e ISTFT) debe replicarse externamente siguiendo la implementación de `htdemucs.py` de demucs. El repositorio incluye dos variantes (4 y 6 stems) en fp32 con formas estáticas, batch 1 y segmentos de 7,8 segundos (343.980 muestras a 44,1 kHz), además de una versión troceada en encoder, cross-transformer y decoder para experimentos con NPU.

Es relevante para desarrolladores que quieran desplegar separación de fuentes musicales en CPU o GPU Intel con OpenVINO, con una latencia de aproximadamente 14 segundos por canción en una iGPU Intel y un error relativo inferior a 5e-5 respecto a PyTorch. La licencia MIT del modelo original se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HTDemucs (Hybrid Transformer Demucs): rama espectral con transformer y rama temporal, exportada como OpenVINO IR |
| Parametros totales | No disponible de forma explícita; el binario de 4 stems ocupa 83.969.840 bytes y el de 6 stems 54.830.864 bytes (fp32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; procesa segmentos de 343.980 muestras (7,8 s a 44,1 kHz) por llamada |
| Tipos de cuantizacion | Solo fp32 en esta exportación |
| Idiomas soportados | No disponible (modelo de audio, no lingüístico) |
| Licencia | MIT (heredada del proyecto demucs original) |
| Formato de pesos | OpenVINO IR (.xml + .bin) |

## Arquitectura y entrenamiento

HTDemucs combina una rama espectral que opera sobre la magnitud del STFT con una rama temporal que trabaja sobre la forma de onda, fusionando ambas salidas. La rama espectral incluye un cross-transformer que modela dependencias entre canales y frecuencias. En esta exportación, el grafo OpenVINO cubre únicamente la parte entre el espectrograma y el enmascaramiento: recibe `mix` de forma `[1,2,343980]` y `mag` de forma `[1,4,2048,336]`, y produce la salida de la rama espectral `[1,S,4,2048,336]` (que luego pasa por `_mask` e `_ispec`) y la salida de la rama temporal `[1,S,2,343980]`, donde S es 4 o 6 según la variante. Las dos salidas se suman.

No se proporcionan datos sobre el entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) en la información disponible; se trata de una exportación de un modelo preentrenado, no de un entrenamiento nuevo. La innovación técnica destacable es la exportación a OpenVINO con formas estáticas y la verificación de equivalencia numérica: error relativo ≤5e-5 en CPU y GPU frente a PyTorch, y 3e-6 al encadenar los módulos troceados en CPU. Para audio más largo que 7,8 segundos debe usarse `demucs.apply.apply_model` con solapamiento 0.25. En GPU se recomienda `INFERENCE_PRECISION_HINT=f32`.

## Capacidades

- Separación de fuentes musicales en 4 stems: batería, bajo, otros y voces.
- Separación en 6 stems (variante `htdemucs_6s`): añade guitarra y piano.
- Procesamiento de audio estéreo a 44,1 kHz.
- Inferencia sobre segmentos estáticos de 7,8 segundos por llamada, con troceado y solapamiento externo para pistas completas.
- Ejecución en CPU y GPU Intel mediante OpenVINO; soporte experimental de NPU limitado (ver limitaciones).
- No incluye tool calling, agentes, capacidades multilingües ni modo de razonamiento; es un modelo puramente de audio.

## Casos de uso

- Separación de pistas para producción musical: extraer voces, batería, bajo y otros de una mezcla para remezclas, karaoke o edición multipista, aprovechando la fidelidad numérica frente a PyTorch (≤5e-5).
- Creación de karaoke automático: aislar la pista de voces y eliminarla de la mezcla original usando la variante de 4 stems.
- Limpieza de samples para bibliotecas de sonido: separar guitarra y piano con la variante de 6 stems para reutilizar instrumentos concretos en nuevas composiciones.
- Despliegue en estaciones de trabajo Intel sin GPU dedicada: la inferencia en CPU con OpenVINO permite procesar canciones en equipos con iGPU o CPU Intel, con ~14 s por canción en iGPU.
- Preprocesado en pipelines de análisis musical: separar fuentes antes de tareas de transcripción, detección de tempo o análisis armónico.
- Investigación en separación de fuentes: usar los módulos troceados (`split/`) para experimentar con aceleración en NPU o estudiar el comportamiento del cross-transformer.
- Integración en aplicaciones de escritorio: al ser OpenVINO IR con formas estáticas, encaja en apps nativas Intel sin dependencias de PyTorch en tiempo de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (SDR, MMLU, HumanEval, etc.) en la información disponible. Los únicos datos de rendimiento aportados son de latencia y fidelidad numérica:

| Metrica | Valor |
|---|---|
| Error relativo vs PyTorch (CPU/GPU) | ≤5e-5 |
| Error relativo vs PyTorch (módulos troceados en CPU) | 3e-6 |
| Tiempo por canción en iGPU Intel | ~14 s |
| Tiempo por segmento en GPU (todo GPU) | 0,99 s |
| Tiempo por segmento (encoder/decoder en NPU + transformer en GPU) | 1,22 s |
| Compilación encoder en NPU | ~20 s |
| Compilación decoder en NPU | ~20 s |
| Compilación cross-transformer en NPU | no completada en 25 min |
| Compilación grafo completo en NPU | no completada en 45+ min |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el binario de 4 stems ocupa ~84 MB en fp32 y el de 6 stems ~55 MB, por lo que la huella de pesos es reducida.
- GPU recomendadas: GPU Intel integradas o dedicadas compatibles con OpenVINO; el autor reporta ~14 s por canción en una iGPU Intel.
- CPU: soportado con OpenVINO; fidelidad verificada frente a PyTorch.
- NPU: soporte parcial. El grafo completo no compila en 45+ minutos; encoder y decoder compilan en ~20 s cada uno, pero el cross-transformer agota el tiempo (25 min) por los ~115 MB de scores de atención fp16 por capa y 22 operaciones con formas dinámicas derivadas del positional embedding.
- Despliegue: OpenVINO Runtime; requiere replicar externamente STFT, `_mask`, `_ispec` y el troceado con `demucs.apply.apply_model` (solapamiento 0.25). En GPU usar `INFERENCE_PRECISION_HINT=f32`.
- Latencia y throughput: ~14 s por canción en iGPU Intel; 0,99 s por segmento en GPU; 1,22 s por segmento con encoder/decoder en NPU y transformer en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / segmento | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| HTDemucs OpenVINO (este) | ~84 MB (4 stems, fp32) | 7,8 s por llamada | MIT | OpenVINO IR | Exportación optimizada para Intel, error ≤5e-5 vs PyTorch |
| HTDemucs original (demucs 4.1.0) | No disponible en la informacion | 7,8 s por llamada | MIT | PyTorch | Referencia de fidelidad; requiere PyTorch |
| Otras variantes de Demucs | No disponible en la informacion | No disponible | MIT | PyTorch | No se aportan datos comparativos en la informacion |

No se dispone de datos de benchmarks comparativos (SDR u otras métricas de separación) en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- El IR solo cubre la red entre espectrograma y enmascaramiento; el pipeline completo (STFT, `_mask`, `_ispec`, suma de ramas y troceado con solapamiento) debe implementarse externamente siguiendo `htdemucs.py`.
- Formas estáticas y batch 1: no admite audio de duración variable sin troceado externo.
- Solo fp32 en esta exportación; no se ofrecen versiones cuantizadas.
- Soporte de NPU incompleto: el cross-transformer no compila en tiempo razonable y el grafo completo tampoco; el autor recomienda GPU o CPU.
- En GPU es necesario configurar `INFERENCE_PRECISION_HINT=f32` para mantener la fidelidad.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni capacidades multilingües.
- Riesgo de artefactos en la separación en pasajes con instrumentos solapados o mezclas muy densas; no se aportan métricas SDR para cuantificarlo.
- Licencia MIT heredada del proyecto original; verificar el archivo `LICENSE` upstream para condiciones exactas de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/arankays/htdemucs-ov
- Proyecto demucs (Meta Research): https://github.com/facebookresearch/demucs
- Implementación de referencia `htdemucs.py` (dentro del repositorio demucs anterior)
- OpenVINO: https://github.com/openvinotoolkit/openvino
