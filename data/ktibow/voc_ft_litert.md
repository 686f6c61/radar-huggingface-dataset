# KTibow/Voc_FT_litert

## Resumen

Voc_FT_litert es una conversión de formato del modelo UVR-MDX-NET-Voc_FT, un separador de voces basado en U-Net que mapea el espectrograma de una mezcla musical al espectrograma de la pista vocal. Lo publica KTibow como parte de la serie Dichroic, un conjunto de separadores vocales derivados de UVR-MDX-NET Voc_FT. El modelo no modifica los pesos originales: solo cambia el formato de empaquetado a LiteRT (TFLite) y a ONNX en fp16.

La relevancia práctica está en el rendimiento en navegador y en hardware modesto: según el autor, alcanza 5,3× tiempo real en LiteRT.js sobre WebGPU en fp16 usando la iGPU Radeon Vega 8 de un Ryzen 5 3501U, lo que supone 1,32× la velocidad de HTDemucs, con un SDR vocal de 13,54 dB frente a 11,41 dB de HTDemucs y un pico de memoria de 990 MB frente a 1614 MB.

El repositorio ocupa 0,1 GB e incluye dos artefactos: `model.tflite` (67 MB) para LiteRT.js y NPUs, y `model_fp16.onnx` (34 MB) para ONNX Runtime, OpenVINO, DirectML o CoreML.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net (MDX-Net) con bloques TDF; opera sobre espectrogramas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (audio en trozos de 523.264 muestras, 11,9 s a 44,1 kHz) |
| Tipos de cuantizacion | fp16 (ONNX); LiteRT con `precision: "fp16"` en WebGPU |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | MIT |
| Formato de pesos | TFLite (LiteRT) y ONNX fp16 |

## Arquitectura y entrenamiento

Voc_FT es una U-Net que procesa la mezcla como espectrograma: pasa la entrada por seis niveles, cada uno con la mitad de resolución que el anterior, y luego reconstruye hacia arriba para generar el espectrograma vocal a resolución completa. Cada nivel combina una pila de filtros convolucionales pequeños con un bloque TDF que mira todas las frecuencias a la vez. Los dos niveles superiores concentran aproximadamente tres cuartas partes del cómputo, porque cada nivel inferior tiene un cuarto de la resolución del anterior.

El pipeline de inferencia documentado es: audio estéreo a 44,1 kHz en trozos de 523.264 muestras sin solapamiento; STFT por canal con `n_fft = 7680`, `hop = 1024`, ventana Hann periódica y `center = True`, conservando los 3072 bins más bajos (hasta 17,6 kHz); apilado como `[left real, left imag, right real, right imag]`; inferencia; desapilado, relleno con ceros hasta 3841 bins, ISTFT y multiplicación por 1,021. El instrumental se obtiene restando la voz a la mezcla.

No hay información sobre el dataset de entrenamiento, el número de tokens o pasos, ni sobre si se aplicó algún tipo de ajuste fino posterior. La model card indica explícitamente que esta versión es Voc_FT con sus propios pesos y que solo el formato de archivo es nuevo.

## Capacidades

- Separación de fuente vocal a partir de una mezcla musical estéreo (audio-to-audio).
- Generación del instrumental por resta de la voz estimada a la mezcla.
- Entrada y salida en espectrograma: `[1, 3072, 512, 4]` en TFLite y `[1, 4, 3072, 512]` en ONNX.
- Ejecución en navegador mediante LiteRT.js sobre WebGPU en fp16.
- Ejecución en NPUs (formato LiteRT) y en runtimes ONNX (ONNX Runtime, OpenVINO, DirectML, CoreML).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de audio.

## Casos de uso

- Karaoke en navegador: el modelo se ejecuta en LiteRT.js sobre WebGPU y permite separar la voz de una canción en el cliente sin subir el audio a un servidor, algo viable gracias a los 990 MB de pico de memoria y a los 67 MB del artefacto TFLite.
- Edición de audio en aplicaciones web: integrar el modelo en un editor que necesite aislar la pista vocal o el instrumental para remezclas, con procesado por trozos de 11,9 s sin solapamiento.
- Procesado por lotes en servidor con ONNX Runtime: el archivo `model_fp16.onnx` de 34 MB encaja en pipelines de separación masiva con ONNX Runtime u OpenVINO, y permite usar DirectML o CoreML para aceleración en Windows y macOS.
- Aplicaciones móviles y de escritorio con NPU: el artefacto LiteRT está pensado para NPUs, lo que facilita desplegar separación vocal en dispositivos con acelerador de IA dedicado.
- Herramientas de producción musical: extraer a cappellas de grabaciones para sampleo o remezcla, con un SDR vocal de 13,54 dB medido sobre MUSDB18-HQ y ccMixter.
- Investigación en separación de fuentes: servir como línea base reproducible y ligera (34-67 MB) frente a modelos más pesados como HTDemucs, con el código de referencia en `src/vocft_core.py`.
- Reducción de ruido vocal en pódcast y locuciones: usar la voz separada como entrada limpia para transcripción o mejora posterior.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Metrica | Voc_FT_litert | HTDemucs |
|---|---:|---:|
| Velocidad | 5,3× tiempo real (1,32× HTDemucs) | 4,0× tiempo real |
| SDR vocal | 13,54 dB | 11,41 dB |
| Pico de memoria | 990 MB | 1614 MB |

Condiciones de medida: velocidad con LiteRT.js sobre WebGPU en fp16, en la iGPU Radeon Vega 8 de un Ryzen 5 3501U, sin solapamiento. El SDR vocal es la media sobre 50 fragmentos de MUSDB18-HQ y 50 a cappellas de ccMixter mezcladas sobre acompañamientos de MUSDB18-HQ. No se han publicado resultados de benchmarks adicionales (por ejemplo, SDR de instrumental, SIR o SAR) en la información disponible.

## Requisitos de hardware

- VRAM/pico de memoria: 990 MB en el escenario medido (LiteRT.js, WebGPU, fp16, sin solapamiento).
- Tamaño de artefactos: 67 MB (`model.tflite`) y 34 MB (`model_fp16.onnx`).
- GPU recomendadas: no hay lista oficial; el autor midió sobre una iGPU Radeon Vega 8 de un Ryzen 5 3501U. Por el tamaño del modelo, cabe en GPUs de consumo con varios GB de VRAM.
- Cabe en GPU de consumo: sí, según la medición del autor en una iGPU integrada.
- Opciones de despliegue: LiteRT.js sobre WebGPU (navegador), LiteRT en NPUs, ONNX Runtime, OpenVINO, DirectML y CoreML.
- Latencia y throughput: 5,3× tiempo real en el hardware y configuración citados; no hay datos de latencia absoluta ni de throughput en otras GPUs.

## Comparativa con modelos similares

| Modelo | Tipo | Velocidad | SDR vocal | Memoria pico | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Voc_FT_litert | U-Net (MDX-Net), LiteRT/ONNX | 5,3× RT | 13,54 dB | 990 MB | MIT | Hugging Face (KTibow) |
| HTDemucs | Modelo de separación (referencia del autor) | 4,0× RT | 11,41 dB | 1614 MB | no disponible en la información | no disponible en la información |
| Voc_FT_2x | Variante Dichroic más rápida | más rápida que Voc_FT_litert (sin cifra) | no disponible | no disponible | no disponible en la información | Hugging Face (KTibow) |

Las cifras de HTDemucs y Voc_FT_litert provienen de la misma medición del autor, por lo que son comparables entre sí. No hay datos de otros separadores (por ejemplo, Spleeter o Demucs v3) en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo separa voz frente al resto; no descompone en batería, bajo u otros instrumentos.
- El procesado se hace por trozos de 11,9 s sin solapamiento, lo que puede introducir discontinuidades en las fronteras entre trozos.
- La entrada debe ser audio estéreo a 44,1 kHz; no se documenta comportamiento con otras frecuencias de muestreo o canales.
- No hay información sobre sesgos, robustez frente a géneros musicales concretos ni calidad en grabaciones con reverberación o coros.
- El SDR vocal publicado (13,54 dB) procede de una evaluación del autor sobre 50+50 fragmentos; no hay una evaluación independiente.
- Licencia MIT: permite uso comercial, pero conviene verificar la procedencia de los pesos originales de UVR-MDX-NET Voc_FT, cuya licencia no se detalla en la información disponible.
- La velocidad de 5,3× tiempo real se midió en una iGPU concreta y con WebGPU en fp16; el rendimiento en otros entornos (CPU, NPUs, GPUs distintas) no está documentado.
- El repositorio tiene 37 descargas y 1 like, por lo que la validación comunitaria es muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/KTibow/Voc_FT_litert
- Variante más rápida: https://huggingface.co/KTibow/Voc_FT_2x
- Repositorio Dichroic: https://github.com/KTibow/dichroic
- Código de referencia en PyTorch: https://github.com/KTibow/dichroic/blob/main/src/vocft_core.py
- Imagen comparativa: https://huggingface.co/KTibow/Voc_FT_litert/resolve/main/frontier.png
- Anatomía de los modelos Dichroic: https://huggingface.co/KTibow/Voc_FT_litert/resolve/main/anatomy.png
