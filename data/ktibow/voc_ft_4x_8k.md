# KTibow/Voc_FT_4x_8k

## Resumen

Voc_FT_4x_8k es un modelo de separación de fuentes de audio (concretamente separación de voz frente a instrumental) desarrollado por KTibow como parte del proyecto Dichroic. Se trata de una versión podada de Voc_FT, un modelo basado en arquitectura U-Net con bloques TDF (time-distributed frequency) que opera sobre espectrogramas STFT, recortada para trabajar únicamente con la banda de hasta 8,8 kHz (en lugar de los 17,6 kHz del modelo original). El objetivo declarado es su uso en reconocimiento de voz y alineación de letras, tareas que descartan por encima de 8 kHz de todos modos.

El modelo se distribuye en formatos LiteRT (`.tflite`, 19 MB) y ONNX en fp16 (10 MB), con soporte para WebGPU, ONNX Runtime, OpenVINO, DirectML y CoreML. Según el autor, es 3,7 veces más rápido que HTDemucs en WebGPU (Vega 8 iGPU) con un SDR vocal de 10,04 dB frente a 9,22 dB de HTDemucs. No se trata de un modelo de lenguaje sino de un modelo de audio-a-audio, por lo que las secciones de esta ficha adaptan las categorías habituales (parámetros, contexto, benchmarks) al dominio de separación de fuentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net sobre espectrograma STFT con bloques TDF (time-distributed frequency), derivada de MDX-Net / Voc_FT |
| Parametros totales | no disponible (tamano de pesos: 19 MB en `.tflite`, 10 MB en `.onnx` fp16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de proceso: chunks de 523.264 muestras (11,9 s a 44,1 kHz) |
| Tipos de cuantizacion | fp16 (ONNX); el `.tflite` soporta `precision: "fp16"` en LiteRT.js |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | LiteRT (`.tflite`), ONNX (`.onnx` fp16), `config.json` |
| Entrada / salida | `.tflite`: `[1, 1536, 512, 4]`; `.onnx`: `[1, 4, 1536, 512]` |
| Frecuencia de muestreo | 44,1 kHz estéreo |
| Banda espectral | hasta 8,8 kHz (1536 bins de 3841) |
| STFT | `n_fft=7680`, `hop=1024`, ventana Hann periódica, `center=True` |

## Arquitectura y entrenamiento

Voc_FT_4x_8k es una U-Net que procesa el espectrograma de la mezcla (canales apilados como `[izq real, izq imag, der real, der imag]`) y devuelve el espectrograma de la voz. La red tiene seis niveles de profundidad, cada uno con una pila de convoluciones y un bloque TDF que opera sobre toda la dimensión de frecuencia. Respecto a Voc_FT original, el modelo aplica cuatro recortes: techo espectral reducido a 8,8 kHz (mitad de bins por nivel), reducción de canales en los cuatro niveles más profundos (de 144–288 a 96–144), TDF superiores reducidos a 1/4 (96 valores internos en lugar de 384) y eliminación de capas de 40 canales por incompatibilidad con WebGPU en la GPU Adreno de los Snapdragon X1 Elite. En conjunto realiza el 32 % de la aritmética de Voc_FT.

El modelo se obtuvo mediante poda seguida de destilación: tras el recorte inicial, se entrenó durante 50.000 pasos (aproximadamente 3 horas en una AMD MI355X) para imitar las salidas de Voc_FT completo ejecutado en paralelo sobre los mismos clips. El resultado final queda 1,2 dB por debajo de Voc_FT en SDR vocal pero 0,8 dB por encima de HTDemucs. No se especifican en la información disponible el dataset de entrenamiento, su composición ni el número de tokens o clips utilizados.

## Capacidades

- Separación de voz e instrumental a partir de audio estéreo a 44,1 kHz.
- Procesamiento por chunks de 11,9 s sin solapamiento, con reconstrucción mediante ISTFT y factor de escala 1,021.
- Separación de instrumental por resta de la voz estimada respecto a la mezcla.
- Ejecución en navegador mediante LiteRT.js con WebGPU (`precision: "fp16"`).
- Ejecución en NPUs (formato LiteRT) y en ONNX Runtime, OpenVINO, DirectML o CoreML (formato ONNX fp16).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de audio-a-audio.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Reconocimiento de voz en pipelines ASR: el modelo aísla la voz antes de pasar el audio a un sistema de transcripción, y al limitar la banda a 8,8 kHz reduce coste computacional sin degradar la señal que el ASR realmente utiliza.
- Alineación de letras (forced alignment): la separación previa de voz mejora la precisión de los sistemas que sincronizan letras con audio, especialmente en mezclas con instrumental denso.
- Karaoke y aplicaciones web en tiempo real: al ejecutarse en WebGPU vía LiteRT.js con 15 s para una canción de 3,5 minutos en una Vega 8 iGPU, es viable en el navegador sin servidor.
- Preprocesado en dispositivos de borde: el `.tflite` de 19 MB permite integrar la separación en NPUs de portátiles Snapdragon X1 Elite u otros SoC con acelerador LiteRT.
- Generación de pistas instrumentales: restando la voz estimada de la mezcla se obtiene el acompañamiento, útil para prácticas musicales o remezclas.
- Limpieza de audio para podcast y grabaciones: eliminar música o ruido de fondo antes de la publicación o del análisis.
- Integración en aplicaciones de escritorio multiplataforma: el `.onnx` fp16 funciona en ONNX Runtime, OpenVINO, DirectML y CoreML, cubriendo Windows, Linux y macOS con un único artefacto.

## Benchmarks y rendimiento

| Metrica | Voc_FT_4x_8k | HTDemucs |
|---|---:|---:|
| Velocidad relativa (WebGPU, Vega 8 iGPU) | 3,7× | 1× |
| SDR vocal | 10,04 dB | 9,22 dB |
| Tiempo para canción de 3,5 min (Vega 8 iGPU, WebGPU) | 15 s | 107 s |

Datos adicionales aportados por el autor: el modelo realiza el 32 % de la aritmética de Voc_FT y corre 3,0× más rápido en la GPU de pruebas; tras la destilación queda 1,2 dB por debajo de Voc_FT en SDR vocal. No se han publicado resultados de benchmarks adicionales (como MMLU, HumanEval o GSM8K, que no aplican a este dominio) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los pesos ocupan 10 MB (ONNX fp16) o 19 MB (LiteRT), por lo que el consumo de memoria es muy reducido y dominado por los buffers de espectrograma.
- GPU recomendadas: cualquier GPU con WebGPU (el autor midió en una Vega 8 iGPU integrada); también NPUs compatibles con LiteRT y GPUs con soporte ONNX Runtime, DirectML, OpenVINO o CoreML.
- Cabe en cualquier GPU de consumo, incluidos iGPUs y portátiles; no requiere GPU dedicada.
- Opciones de despliegue: LiteRT.js con WebGPU, LiteRT para NPUs, ONNX Runtime, OpenVINO, DirectML, CoreML; el código de referencia en PyTorch está en `src/vocft_core.py` del repositorio Dichroic.
- Latencia y throughput: 15 s para una canción de 3,5 minutos en Vega 8 iGPU con WebGPU (frente a 107 s de HTDemucs); no se dispone de cifras para otras GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Banda | Velocidad relativa | SDR vocal | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| Voc_FT_4x_8k | U-Net podada | 8,8 kHz | 3,7× (vs HTDemucs) | 10,04 dB | MIT | LiteRT, ONNX |
| Voc_FT_4x | U-Net podada | no disponible | no disponible | más limpio que 4x_8k (según autor) | no disponible | Hugging Face (KTibow) |
| Voc_FT_5x | U-Net podada | no disponible | más rápido que 4x_8k (según autor) | no disponible | no disponible | Hugging Face (KTibow) |
| Voc_FT | U-Net completa | 17,6 kHz | 1,2× más lento que 4x_8k (3,0× en GPU de pruebas) | 1,2 dB por encima de 4x_8k | no disponible | Hugging Face (KTibow) |
| HTDemucs | Modelo de separación | no disponible | 1× | 9,22 dB | no disponible | referencia del autor |

## Limitaciones y advertencias

- Al limitar la banda a 8,8 kHz, la voz pierde la parte más aireada de respiraciones y sonidos «s», lo que puede afectar a tareas que sí aprovechan frecuencias altas (por ejemplo, síntesis vocal o restauración de audio).
- El modelo está diseñado específicamente para reconocimiento de voz y alineación de letras; su uso en otras tareas de separación (batería, bajo, otros instrumentos) no está respaldado por datos.
- El procesamiento es por chunks de 11,9 s sin solapamiento, lo que puede introducir discontinuidades en los bordes de cada bloque.
- No se dispone de información sobre sesgos, composición del dataset de entrenamiento ni evaluación fuera del dominio musical/vocal.
- La licencia MIT permite uso comercial, pero no se documentan condiciones adicionales ni garantías del autor.
- El modelo tiene 48 descargas y 1 «like» en Hugging Face: es un proyecto reciente y poco adoptado, sin validación independiente conocida.
- No se han publicado métricas de rendimiento en GPU dedicadas ni en NPUs; las cifras de velocidad proceden de una única configuración (Vega 8 iGPU con WebGPU).

## Enlaces

- Hugging Face: https://huggingface.co/KTibow/Voc_FT_4x_8k
- Repositorio Dichroic: https://github.com/KTibow/dichroic
- Código de referencia PyTorch: https://github.com/KTibow/dichroic/blob/main/src/vocft_core.py
- Metodología de benchmarks: https://github.com/KTibow/dichroic/tree/main/bench
- Voc_FT_4x: https://huggingface.co/KTibow/Voc_FT_4x
- Voc_FT_5x: https://huggingface.co/KTibow/Voc_FT_5x
