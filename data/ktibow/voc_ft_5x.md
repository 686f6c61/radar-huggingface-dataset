# KTibow/Voc_FT_5x

## Resumen

Voc_FT_5x es un modelo de separación de voz (vocal separation) desarrollado por KTibow como parte de la serie Dichroic, una colección de separadores vocales derivados de UVR-MDX-NET Voc_FT. El modelo resuelve el problema de aislar la pista vocal de una mezcla musical estéreo, devolviendo el espectrograma de la voz para reconstruir el audio separado. Su relevancia radica en que ofrece un equilibrio velocidad/calidad superior a HTDemucs: es 4,99 veces más rápido (20× tiempo real frente a 4×) y obtiene un SDR vocal de 11,61 dB frente a 11,41 dB, con un pico de memoria de 653 MB frente a 1614 MB.

Se trata de una versión destilada y recortada del modelo completo Voc_FT: un U-Net que opera sobre espectrogramas de audio con un techo de frecuencia reducido a 8,8 kHz (frente a 17,6 kHz del original) y menos canales en los niveles profundos. El modelo se distribuye en formatos LiteRT (TFLite) y ONNX en fp16, con soporte para WebGPU, NPUs y runtime de ONNX. El repositorio ocupa 0,0 GB según los metadatos de Hugging Face, con archivos individuales de 17 MB y 9 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net sobre espectrograma (MDX-Net, derivado de UVR-MDX-NET Voc_FT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio; procesa chunks de 523.264 muestras, ~11,9 s a 44,1 kHz) |
| Tipos de cuantizacion | fp16 (pesos en fp16 con entradas/salidas fp32 en ONNX); TFLite con precision fp16 para WebGPU |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | TFLite (`model.tflite`, 17 MB) y ONNX (`model_fp16.onnx`, 9 MB) |

## Arquitectura y entrenamiento

Voc_FT_5x es un U-Net que procesa espectrogramas de audio. La entrada es un espectrograma de la mezcla estéreo con forma `[1, 1536, 512, 4]` en TFLite (o `[1, 4, 1536, 512]` en ONNX), donde las cuatro componentes corresponden a parte real e imaginaria de los canales izquierdo y derecho. El modelo pasa la representación por seis niveles de resolución decreciente (cada nivel ve la mitad de detalle que el anterior) y luego la reconstruye hasta el detalle completo. Cada nivel combina filtros convolucionales con bloques TDF (time-distributed frequency) que operan sobre todas las frecuencias simultáneamente.

El recorte respecto a Voc_FT incluye: techo de frecuencia reducido a 8,8 kHz (1536 bins en lugar de 3841), canales reducidos en los cuatro niveles más profundos (de 144–288 a 96–144), nivel superior reducido de 48 a 16 canales en bajada y 32 en subida, eliminación de los dos bloques TDF del nivel superior y ajuste de capas de 40 canales para evitar un fallo de WebGPU en GPUs Adreno de Snapdragon X1 Elite. En conjunto, el modelo realiza el 26 % de la aritmética de Voc_FT y corre 3,8 veces más rápido en la GPU de prueba.

El entrenamiento consistió en 50.000 pasos (aproximadamente 3 horas en una AMD MI355X) para imitar al Voc_FT completo ejecutado sobre los mismos clips. El resultado final queda 1,9 dB por debajo de Voc_FT en SDR vocal y 0,2 dB por encima de HTDemucs. No se detalla la composición del dataset de entrenamiento ni si hubo técnicas de RLHF/DPO (no aplicables a este tipo de modelo).

## Capacidades

- Separación de voz (vocal separation) a partir de una mezcla musical estéreo: mapea el espectrograma de la mezcla al espectrograma de la voz.
- Separación de instrumental por sustracción: el instrumental se obtiene restando la voz de la mezcla.
- Procesamiento de audio a 44,1 kHz estéreo en chunks de 523.264 muestras (~11,9 s) sin solapamiento.
- STFT con `n_fft = 7680`, `hop = 1024`, ventana Hann periódica, `center = True`, conservando los 1536 bins más bajos (hasta 8,8 kHz).
- Ejecución en WebGPU mediante LiteRT.js con precisión fp16, y en ONNX Runtime, OpenVINO, DirectML o CoreML.
- Soporte para NPUs a través del formato TFLite.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de audio-to-audio especializado).

## Casos de uso

- Karaoke y eliminación de voz en pistas musicales: el modelo aísla la voz en ~11,9 s por chunk a 20× tiempo real, lo que permite procesar una canción de 4 minutos en unos 12 segundos en la GPU de referencia, generando la pista instrumental por sustracción.
- Preprocesado para reconocimiento de voz y alineación de letras: al conservar solo hasta 8,8 kHz, el modelo produce una voz limpia suficiente para ASR y alineación de letras, que descartan todo lo que está por encima de 8 kHz de todos modos.
- Aplicaciones web en el navegador: el formato TFLite con LiteRT.js y WebGPU permite ejecutar la separación vocal en el cliente sin servidor, con un pico de memoria de 653 MB.
- Procesamiento en dispositivos con NPU: el archivo `model.tflite` está pensado para NPUs, lo que habilita separación vocal en portátiles con Snapdragon X1 Elite y similares.
- Integración en pipelines de producción con ONNX Runtime, OpenVINO, DirectML o CoreML: el archivo `model_fp16.onnx` (9 MB) se despliega en entornos con esos runtimes para separación vocal por lotes.
- Creación de datasets de voz limpia: a partir de grabaciones musicales o mezclas, el modelo extrae la pista vocal para construir corpus de entrenamiento o evaluación.
- Remezcla y producción musical: separar la voz permite aplicar efectos, reecualizar o sustituir la instrumental sin necesidad de las pistas originales.

## Benchmarks y rendimiento

| Metrica | Voc_FT_5x | HTDemucs |
|---|---:|---:|
| Velocidad | 20,0× tiempo real (4,99× HTDemucs) | 4,0× tiempo real |
| Vocal SDR | 11,61 dB | 11,41 dB |
| Pico de memoria | 653 MB | 1614 MB |

La velocidad se midió con LiteRT.js sobre WebGPU en fp16, en la iGPU Radeon Vega 8 de un Ryzen 5 3501U, sin solapamiento. El Vocal SDR es el promedio sobre 50 extractos de MUSDB18-HQ y 50 a cappellas de ccMixter mezcladas sobre acompañamientos de MUSDB18-HQ. El modelo también se compara con Voc_FT completo: queda 1,9 dB por debajo en SDR vocal, pero realiza el 26 % de su aritmética y corre 3,8 veces más rápido en la GPU de prueba.

## Requisitos de hardware

- VRAM/pico de memoria estimado: 653 MB en el benchmark de referencia (LiteRT.js, WebGPU, fp16, Radeon Vega 8).
- GPU recomendadas: el modelo está diseñado para ejecutarse en iGPUs y NPUs; se probó en la Radeon Vega 8 de un Ryzen 5 3501U. El formato ONNX es compatible con ONNX Runtime, OpenVINO, DirectML y CoreML. No hay datos de rendimiento en A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, con un pico de memoria de 653 MB es apto para iGPUs y GPUs de gama baja; se menciona compatibilidad con la GPU Adreno de Snapdragon X1 Elite (con la restricción de evitar capas de 40 canales).
- Opciones de despliegue: LiteRT.js sobre WebGPU (fp16) para navegador, TFLite para NPUs, ONNX Runtime, OpenVINO, DirectML y CoreML para `model_fp16.onnx`. El código de referencia en PyTorch está en `src/vocft_core.py` del repositorio dichroic.
- Latencia y throughput: 20,0× tiempo real en la configuración de prueba (4,99× HTDemucs), procesando chunks de ~11,9 s sin solapamiento.

## Comparativa con modelos similares

| Modelo | Velocidad | Vocal SDR | Pico de memoria | Licencia | Formato |
|---|---:|---:|---:|---|---|
| Voc_FT_5x | 20,0× tiempo real | 11,61 dB | 653 MB | MIT | TFLite, ONNX |
| HTDemucs | 4,0× tiempo real | 11,41 dB | 1614 MB | no disponible en la informacion | no disponible en la informacion |
| Voc_FT_4x_8k | no disponible | mas limpio que Voc_FT_5x (segun la model card) | no disponible | MIT (serie Dichroic) | no disponible |
| Voc_FT (completo) | 3,8× mas lento que Voc_FT_5x en la GPU de prueba | 1,9 dB por encima de Voc_FT_5x | no disponible | MIT (serie Dichroic) | no disponible |

## Limitaciones y advertencias

- Techo de frecuencia de 8,8 kHz: todo lo que está por encima se asigna al instrumental, por lo que la voz pierde la parte más aireada de respiraciones y sonidos "s". No es adecuado si se necesita preservar contenido vocal por encima de 8,8 kHz.
- Calidad inferior al modelo completo: queda 1,9 dB por debajo de Voc_FT en SDR vocal; para aplicaciones que priorizan máxima calidad sobre velocidad, Voc_FT_4x_8k o Voc_FT completo son mejores opciones.
- Procesamiento por chunks sin solapamiento: los chunks de ~11,9 s no se solapan, lo que puede introducir artefactos en las fronteras entre chunks.
- Restricción de hardware conocida: las capas de exactamente 40 canales rompían WebGPU en la GPU Adreno de Snapdragon X1 Elite; el modelo se ajustó para evitarlo, pero conviene verificar en otros dispositivos.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido habitual (es un modelo de audio-to-audio), pero puede introducir artefactos espectrales en la voz separada.
- Licencia MIT: permite uso comercial sin restricciones significativas, siempre que se incluya el aviso de copyright y la licencia.
- Caveat para producción: el modelo requiere implementar correctamente el pipeline de STFT/inverse STFT (n_fft = 7680, hop = 1024, ventana Hann periódica, center = True, zero-padding a 3841 bins y multiplicación por 1,021) para obtener resultados correctos; el código de referencia está en `src/vocft_core.py`.

## Enlaces

- Hugging Face: https://huggingface.co/KTibow/Voc_FT_5x
- Repositorio Dichroic: https://github.com/KTibow/dichroic
- Código de referencia PyTorch: https://github.com/KTibow/dichroic/blob/main/src/vocft_core.py
- Modelo relacionado Voc_FT_4x_8k: https://huggingface.co/KTibow/Voc_FT_4x_8k
- Imagen de frontera: https://huggingface.co/KTibow/Voc_FT_5x/resolve/main/frontier.png
- Imagen de anatomía del recorte: https://huggingface.co/KTibow/Voc_FT_5x/resolve/main/anatomy.png
