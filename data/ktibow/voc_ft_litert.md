# KTibow/Voc_FT_litert

## Resumen

Voc_FT_litert es una conversión de formatos del modelo UVR-MDX-NET-Voc_FT, una red U-Net de separación de fuentes de audio especializada en aislar la voz de una mezcla musical. Lo publica KTibow dentro del proyecto Dichroic, y su aportación no es un nuevo entrenamiento sino el empaquetado del modelo original (pesos sin cambios) en LiteRT y ONNX fp16 para su ejecución en navegador con WebGPU y en aceleradores como NPUs.

El modelo recibe un espectrograma de la mezcla estéreo y devuelve el espectrograma de la voz, con un pipeline STFT bien definido (44,1 kHz, `n_fft = 7680`, `hop = 1024`, 3072 bins). Según la model card, alcanza un SDR vocal de 11,22 dB frente a los 9,22 dB de HTDemucs, y procesa una canción de 3,5 minutos en 42 segundos frente a 107 segundos en una iGPU Vega 8 con WebGPU, es decir, 1,2× más rápido y 2,0 dB más limpio.

Es relevante porque demuestra que un separador vocal de calidad puede desplegarse íntegramente en el cliente (navegador o dispositivo) con un artefacto de 67 MB en LiteRT o 34 MB en ONNX fp16, sin depender de servidores GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con bloques TDF (MDX-Net), 6 niveles de profundidad |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (audio-to-audio; ventana de 523.264 muestras, ~11,9 s) |
| Tipos de cuantizacion | fp16 (ONNX); LiteRT con `precision: "fp16"` en LiteRT.js |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | LiteRT (`model.tflite`, 67 MB) y ONNX fp16 (`model_fp16.onnx`, 34 MB) |

## Arquitectura y entrenamiento

Voc_FT es una U-Net que opera sobre espectrogramas: seis niveles de codificación y decodificación, donde cada nivel reduce la resolución a la mitad respecto al anterior. Cada nivel combina una pila de filtros convolucionales pequeños (canales) con un bloque TDF que atiende simultáneamente a todas las frecuencias, en contraste con la ventana local de una convolución. Los dos niveles superiores concentran aproximadamente tres cuartas partes del cómputo, lo que explica que las variantes más rápidas del proyecto Dichroic recorten precisamente ahí.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens o pasos, ni sobre si hubo ajuste por refuerzo o preferencias; el modelo es un separador de audio y no un modelo de lenguaje. La conversión publicada no modifica los pesos originales de UVR-MDX-NET-Voc_FT: solo cambia el formato de serialización. La entrada y la salida tienen forma `[1, 3072, 512, 4]` en LiteRT (canales primero en ONNX: `[1, 4, 3072, 512]`), correspondiente a las cuatro componentes real/imaginaria de los canales izquierdo y derecho.

## Capacidades

- Separación de voz (vocal) a partir de una mezcla musical estéreo en formato espectrograma.
- Obtención del instrumental por resta de la voz separada respecto a la mezcla original.
- Procesamiento por fragmentos de 523.264 muestras (~11,9 s) sin solapamiento, a 44,1 kHz.
- Extracción mediante STFT con `n_fft = 7680`, `hop = 1024`, ventana Hann periódica y `center = True`, conservando los 3072 bins inferiores (hasta 17,6 kHz).
- Ejecución en navegador con LiteRT.js sobre WebGPU y en NPUs mediante LiteRT.
- Ejecución con ONNX Runtime, OpenVINO, DirectML o CoreML mediante el artefacto ONNX fp16.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de audio-to-audio.

## Casos de uso

- Karaoke en el navegador: el modelo separa la voz de una canción subida por el usuario en el propio cliente con WebGPU, sin enviar el audio a un servidor; los 67 MB de LiteRT y los fragmentos de 11,9 s permiten un flujo interactivo en equipos con iGPU.
- Edición de audio en aplicaciones web: integrar el pipeline STFT descrito en la model card para ofrecer una función de "eliminar voz" o "aislar voz" en un editor online, usando ONNX Runtime Web o LiteRT.js.
- Procesamiento en dispositivos móviles y edge: el artefacto LiteRT con precisión fp16 está pensado para NPUs, lo que permite separar voz en un smartphone sin conexión.
- Limpieza de grabaciones para transcripción: aislar la voz antes de pasar el audio a un sistema ASR mejora la relación señal-ruido en grabaciones con música de fondo; el instrumental se obtiene restando la voz de la mezcla.
- Creación de pistas de acompañamiento: generar versiones instrumentales de temas para ensayos, vídeos o streaming a partir de la resta vocal, con la ventaja de que todo el proceso cabe en 34 MB de pesos ONNX.
- Investigación y evaluación de separadores: el repositorio incluye el script de referencia `src/vocft_core.py` en PyTorch y un banco de pruebas en `github.com/KTibow/dichroic/tree/main/bench`, útil para comparar variantes (por ejemplo, Voc_FT_2x) en condiciones reproducibles.
- Integración en pipelines de audio offline: usar OpenVINO o CoreML para procesar lotes de canciones en CPU/GPU local con el modelo ONNX fp16, sin necesidad de GPU dedicada.

## Benchmarks y rendimiento

Datos publicados en la model card (medidos en una iGPU Vega 8 con WebGPU):

| Metrica | Voc_FT_litert | HTDemucs |
|---|---:|---:|
| Velocidad relativa | 1,2× | 1× |
| SDR vocal | 11,22 dB | 9,22 dB |
| Canción de 3,5 minutos | 42 s | 107 s |

No se han publicado resultados de benchmarks adicionales (por ejemplo, SDR instrumental, SIR, SAR o evaluaciones sobre MUSDB18) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los artefactos pesan 67 MB (LiteRT) y 34 MB (ONNX fp16), por lo que el consumo de memoria es del orden de decenas o pocos cientos de MB según el backend y el búfer de espectrograma.
- GPU recomendadas: el modelo está orientado a ejecución en cliente; la medición publicada usa una iGPU AMD Vega 8 con WebGPU. No hay datos para A100, H100 o RTX 4090.
- Cabe en GPU de consumo y en iGPU: sí, según la propia model card, que lo ejecuta en una Vega 8 integrada.
- Opciones de despliegue: LiteRT.js sobre WebGPU (con `precision: "fp16"`), LiteRT para NPUs, ONNX Runtime, OpenVINO, DirectML y CoreML.
- Latencia y throughput: 42 segundos para una canción de 3,5 minutos en Vega 8 con WebGPU (aproximadamente 5× tiempo real). No hay datos de latencia por fragmento ni de throughput en otras plataformas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / ventana | Rendimiento vocal | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Voc_FT_litert | U-Net MDX-Net (LiteRT/ONNX) | no disponible | fragmentos de ~11,9 s | SDR 11,22 dB; 1,2× HTDemucs | MIT | Hugging Face (KTibow) |
| HTDemucs | Modelo híbrido waveform/espectrograma | no disponible | no disponible | SDR 9,22 dB (según la model card) | no disponible en la información | no disponible en la información |
| Voc_FT_2x | Variante más rápida de Voc_FT (Dichroic) | no disponible | no disponible | no disponible | no disponible en la información | Hugging Face (KTibow) |

La comparación se limita a los datos que aparecen en la model card; no se dispone de cifras de parámetros ni de licencias de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de separación de audio, no un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- El procesamiento se hace por fragmentos de 523.264 muestras sin solapamiento; la model card advierte explícitamente de no solapar, lo que puede producir discontinuidades en las fronteras entre fragmentos.
- Solo se conservan los 3072 bins inferiores (hasta 17,6 kHz); el contenido por encima de esa frecuencia se descarta y se rellena con ceros antes de la STFT inversa.
- La salida debe multiplicarse por 1,021 tras la STFT inversa según el pipeline documentado; omitir ese factor degrada la reconstrucción.
- El modelo está entrenado para separar voz de música; su comportamiento en otros tipos de fuente (batería, bajo, instrumentos) no está documentado.
- No hay información sobre sesgos, idiomas ni evaluación en datasets independientes; los únicos números publicados son los de la model card y provienen de una única plataforma (Vega 8 con WebGPU).
- Licencia MIT: permite uso comercial y modificación, pero conviene conservar el aviso de copyright y verificar la licencia del modelo original UVR-MDX-NET-Voc_FT, que no se detalla en la información disponible.
- El repositorio tiene un tamaño de 0,1 GB y muy pocas descargas (53) y likes (1); es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/KTibow/Voc_FT_litert
- Variante más rápida: https://huggingface.co/KTibow/Voc_FT_2x
- Proyecto Dichroic: https://github.com/KTibow/dichroic
- Implementación de referencia en PyTorch: https://github.com/KTibow/dichroic/blob/main/src/vocft_core.py
- Banco de pruebas: https://github.com/KTibow/dichroic/tree/main/bench
- Imagen comparativa: https://huggingface.co/KTibow/Voc_FT_litert/resolve/main/frontier.png
- Diagrama de arquitectura: https://huggingface.co/KTibow/Voc_FT_litert/resolve/main/anatomy.png
