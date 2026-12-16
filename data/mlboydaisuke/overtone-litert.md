# mlboydaisuke/overtone-LiteRT

## Resumen

Overtone LiteRT es una conversión a formato LiteRT (TFLite) del modelo de audio Overtone, desarrollado originalmente por mrfakename y empaquetado por mlboydaisuke. Se trata de un modelo de audio-a-audio especializado en extensión de ancho de banda y restauración musical: toma audio estéreo comprimido o limitado en banda y lo restaura a 48 kHz estéreo mediante dos pasos de flow matching. No es un modelo de lenguaje, sino un modelo generativo de audio con arquitectura de flow matching que opera sobre espectrogramas STFT.

El paquete incluye dos grafos float32 (variantes base y small) junto con una tabla de ventana Hann compartida. El host en Python (NumPy y ai-edge-litert) gestiona el preprocesado y postprocesado: STFT, los dos pasos de flow matching y la STFT inversa. El modelo está pensado para ejecución en CPU, incluyendo dispositivos móviles como el Pixel 8a, aunque con latencias muy superiores al tiempo real.

Su relevancia radica en ser una implementación ligera y portable de un modelo de restauración de audio para entornos con recursos limitados (móvil, edge), aunque su uso está restringido a restauración de audio grabado, no a procesado en vivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching sobre espectrogramas STFT (no transformer) |
| Parametros totales | No disponible (tamaño de grafo: 123,7 MB base; 75,3 MB small) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de audio; chunks de 2,03 s de audio) |
| Tipos de cuantizacion | Solo float32 (int8 falló la comprobación de precisión) |
| Idiomas soportados | No aplica (modelo de audio) |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT / TFLite (.tflite) + hann.npy |

## Arquitectura y entrenamiento

Overtone emplea flow matching para restaurar audio estéreo a 48 kHz en dos pasos. Cada grafo LiteRT representa el forward pass aprendido del modelo: recibe el estado actual y el espectro de entrada (ambos `[1, 4, 1024, 255]`) junto con el tiempo (`[1]`, valores 0 o 0.5) y devuelve el endpoint predicho (`[1, 4, 1024, 255]`), todo en float32. Los pasos de audio alrededor del grafo (STFT, los dos pasos de flow y la STFT inversa) se ejecutan en el host Python mediante NumPy y ai-edge-litert.

La conversión se realizó con la herramienta hf-to-litertlm a partir de mrfakename/overtone en la revisión `779a51098736`, en float32. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo técnicas de alineación como RLHF o DPO. La innovación técnica destacable es la portabilidad a LiteRT con verificación numérica frente al modelo PyTorch original (diferencia máxima de waveform de 2,1e-05 en base y 1,8e-05 en small, con límite de 0,001).

## Capacidades

- Restauración de audio estéreo: convierte audio comprimido o limitado en banda a 48 kHz estéreo.
- Extensión de ancho de banda (bandwidth extension) para música y audio grabado.
- Generación de audio-a-audio mediante flow matching en dos pasos.
- Ejecución en CPU, incluyendo dispositivos móviles (verificado en Pixel 8a).
- Procesado por chunks de 2,03 s de audio (dos forwards por chunk).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multilingües ni de visión.

## Casos de uso

- Restauración de archivos musicales comprimidos: el modelo puede tomar grabaciones con ancho de banda reducido (por ejemplo, audio de baja calidad o comprimido) y restaurarlas a 48 kHz estéreo, adecuado para archivos históricos o descargas de baja fidelidad.
- Mejora de audio en dispositivos móviles: al ejecutarse en CPU de Pixel 8a, puede integrarse en aplicaciones Android que procesen audio grabado localmente sin depender de la nube.
- Postprocesado de grabaciones de campo: para audio capturado con micrófonos limitados en banda, el modelo reconstruye las frecuencias altas ausentes antes de su publicación o archivo.
- Pipeline de digitalización de archivos: restauración por lotes de audio analógico digitalizado a baja tasa de muestreo, aprovechando el procesado por chunks de 2,03 s.
- Prototipado de investigación en restauración de audio: al ser una conversión verificada numéricamente del modelo PyTorch original, sirve como referencia portable para comparar implementaciones en edge.
- Integración en herramientas de edición de audio offline: dado que no es tiempo real (aproximadamente 4,2 s por segundo de audio en small y 13,4 s en base en Pixel 8a), es adecuado para procesado batch en lugar de edición en vivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Las únicas métricas proporcionadas son comprobaciones numéricas de fidelidad frente al modelo PyTorch original:

| Comprobación | Base | Small | Límite |
|---|---|---|---|
| Diferencia máxima de waveform (Linux CPU, 5 clips de 8 s) | 2,1e-05 | 1,8e-05 | 0,001 |
| Diferencia máxima en Pixel 8a CPU (8 forwards) | 9,7e-05 | 4,9e-05 | 0,001 |
| Tiempo por forward en Pixel 8a CPU (4 hilos, LiteRT 2.4.1) | 13,6 s (mediana) | 4,3 s (mediana) | — |
| Tiempo por segundo de audio (2 forwards por chunk de 2,03 s) | ~13,4 s | ~4,2 s | — |

## Requisitos de hardware

- VRAM estimada: no disponible (el modelo está diseñado para CPU; los grafos ocupan 123,7 MB en base y 75,3 MB en small en disco).
- GPU recomendadas: no se recomienda GPU; en Pixel 8a el acelerador GPU produjo valores incorrectos en todos los forwards de ambos grafos.
- Cabe en consumer GPU: sí, por tamaño, pero la ejecución verificada es en CPU.
- Opciones de despliegue: LiteRT (ai-edge-litert) con host Python basado en NumPy; el pipeline completo se verificó en CPU Linux y los grafos en CPU de Pixel 8a.
- Latencia y throughput estimados: en Pixel 8a CPU (4 hilos), mediana de 4,3 s por forward (small) y 13,6 s (base); aproximadamente 4,2 s (small) y 13,4 s (base) por segundo de audio. Muy lejos del tiempo real.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de restauración de audio o extensión de ancho de banda en la información disponible.

## Limitaciones y advertencias

- No es tiempo real: la latencia en Pixel 8a es de aproximadamente 4,2 s (small) y 13,4 s (base) por segundo de audio; solo apto para audio grabado.
- El acelerador GPU de Pixel 8a produce valores incorrectos en todos los forwards; debe usarse CPU.
- No existe versión int8: la cuantización int8 falló la comprobación de precisión.
- Las comprobaciones realizadas son numéricas y no miden la calidad perceptual del audio restaurado.
- La velocidad aún está en ajuste según el autor.
- El repositorio original no tiene archivo LICENSE; el texto completo de Apache-2.0 se adjunta en este paquete.
- No se dispone de información sobre sesgos, riesgo de alucinación de contenido musical ni limitaciones de idioma (no aplica).
- El modelo base es mrfakename/overtone; cualquier limitación de ese modelo original se hereda en esta conversión.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/overtone-LiteRT
- Modelo base: https://huggingface.co/mrfakename/overtone
- Repositorio hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
- Documentación de la conversión: https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/overtone.md
