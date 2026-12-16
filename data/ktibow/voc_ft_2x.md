# KTibow/Voc_FT_2x

## Resumen

Voc_FT_2x es un modelo de separacion de fuentes de audio centrado en la extraccion de voces (vocal separation) a partir de una mezcla musical. Lo desarrolla KTibow como parte de la serie Dichroic, una coleccion de separadores vocales derivados de UVR-MDX-NET Voc_FT. El modelo toma el espectrograma de una mezcla estereo y devuelve el espectrograma de la pista vocal, de modo que el acompanamiento se obtiene restando la voz a la mezcla original.

Tecnicamente es una U-Net de seis niveles que opera sobre espectrogramas de audio (con un bloque TDF que mira todas las frecuencias a la vez en cada nivel). La variante 2x recorta el techo de frecuencia a 11.8 kHz (frente a los 17.6 kHz de Voc_FT), lo que reduce la carga computacional al 67 % de la del modelo base, y luego se destila de vuelta hacia Voc_FT durante 44 000 pasos para recuperar calidad. El resultado, segun el autor, es 1.92 veces mas rapido que HTDemucs y 1.8 dB mejor en SDR vocal, con un pico de memoria de 891 MB.

Es relevante porque ofrece separacion vocal en tiempo real (7.9x tiempo real en una iGPU Radeon Vega 8) con formatos ligeros (TFLite de 58 MB y ONNX fp16 de 30 MB), lo que permite ejecutarlo en navegador via WebGPU o en dispositivos con NPU, algo poco comun en modelos de separacion de fuentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net de 6 niveles con bloques TDF (MDX-Net), operando sobre espectrogramas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (procesa chunks de 523 264 muestras, 11.9 s a 44.1 kHz) |
| Tipos de cuantizacion | fp16 (ONNX y LiteRT); fp32 en entradas/salidas del ONNX |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | TFLite (`model.tflite`, 58 MB) y ONNX (`model_fp16.onnx`, 30 MB) |

## Arquitectura y entrenamiento

Voc_FT_2x es una U-Net que lee una cancion como espectrograma (tiempo en horizontal, frecuencia en vertical) y la procesa a traves de seis niveles, cada uno con la mitad de resolucion que el anterior, para luego reconstruir la voz a resolucion completa. Cada nivel combina filtros convolucionales pequenos con un bloque TDF que opera sobre todas las frecuencias simultaneamente. Los dos niveles superiores concentran aproximadamente tres cuartas partes del computo.

La innovacion principal es el recorte del techo de frecuencia: en lugar de escuchar hasta 17.6 kHz como Voc_FT, Voc_FT_2x escucha hasta 11.8 kHz, lo que reduce un tercio el espectrograma en cada nivel y deja el computo en el 67 % del original. Todo lo que queda por encima de 11.8 kHz se asigna al instrumental, con la perdida consiguiente de aire en respiraciones y sonidos "s". Tras el recorte, el modelo se entreno durante 44 000 pasos (unas 3 horas en una AMD MI355X) para imitar a Voc_FT completo ejecutado en paralelo sobre los mismos clips, recuperando la mayor parte de la calidad perdida. No se detalla la composicion exacta del dataset de entrenamiento ni si hubo etapas de RLHF o DPO (no aplica en un modelo de separacion de audio).

## Capacidades

- Separacion de voz a partir de mezclas musicales estereo a 44.1 kHz.
- Obtencion del instrumental por resta de la voz estimada a la mezcla original.
- Procesamiento por chunks de 11.9 s sin solapamiento (523 264 muestras).
- Ejecucion en navegador mediante LiteRT.js sobre WebGPU en fp16.
- Ejecucion en runtime ONNX (ONNX Runtime, OpenVINO, DirectML, CoreML).
- Compatible con NPUs a traves del formato TFLite.
- No soporta tool calling, agentes, vision ni generacion de texto: es un modelo puramente audio-a-audio.
- No dispone de modo "thinking" ni etiquetas think.

## Casos de uso

- Karaoke y eliminacion de voz en aplicaciones de consumo: el modelo separa la voz en 7.9x tiempo real en una iGPU modesta, lo que permite procesar una cancion de 4 minutos en unos 30 segundos en un portatil sin GPU dedicada.
- Edicion de audio en el navegador: al distribuirse como `model.tflite` de 58 MB y ejecutarse con LiteRT.js sobre WebGPU, se puede integrar en una web de edicion de audio sin backend, procesando localmente la pista del usuario.
- Remezclas y produccion musical: obtener una pista vocal limpia (SDR de 13.22 dB) para samplear o remezclar, y el instrumental por resta, con calidad superior a HTDemucs (11.41 dB).
- Transcripcion y analisis de letras: como paso previo a un sistema ASR, aislar la voz del acompanamiento mejora la relacion senal-ruido de la entrada y reduce errores de transcripcion en canciones.
- Aplicaciones moviles y de borde: el formato TFLite con soporte de NPU permite separacion vocal en dispositivos sin conexion, util en apps de grabacion o practica musical.
- Pipelines de produccion de contenido: procesar lotes de pistas para generar versiones instrumentales de catalogo, con un pico de memoria de 891 MB que cabe en cualquier servidor pequeno o incluso en un portatil.
- Investigacion en separacion de fuentes: servir como modelo de referencia rapido para comparar tecnicas de destilacion o recorte de espectrograma frente a HTDemucs.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (SDR vocal promedio sobre 50 extractos de MUSDB18-HQ y 50 a cappellas de ccMixter mezcladas sobre acompanamientos de MUSDB18-HQ; velocidad medida con LiteRT.js sobre WebGPU en fp16 en una Radeon Vega 8 iGPU de un Ryzen 5 3501U, sin solapamiento):

| Metrica | Voc_FT_2x | HTDemucs |
|---|---:|---:|
| Velocidad | 7.9x tiempo real (1.92x HTDemucs) | 4.0x tiempo real |
| SDR vocal | 13.22 dB | 11.41 dB |
| Pico de memoria | 891 MB | 1614 MB |

El autor indica ademas que Voc_FT_2x queda 0.3 dB por debajo de Voc_FT completo tras la destilacion, y que dentro de la serie Dichroic, Voc_FT_litert es mas limpio y Voc_FT_3x es mas rapido. No hay datos publicados de MMLU, HumanEval, GSM8K ni similares por tratarse de un modelo de audio.

## Requisitos de hardware

- VRAM/memoria: pico de 891 MB medido en la configuracion de referencia (LiteRT.js WebGPU fp16). El ONNX fp16 de 30 MB requiere bastante menos que el TFLite de 58 MB, aunque no se publica el pico exacto para ONNX.
- GPU recomendadas: el autor lo ejecuta en una Radeon Vega 8 iGPU (Ryzen 5 3501U), lo que indica que no necesita GPU dedicada. Cualquier GPU con soporte WebGPU, DirectML o CoreML es suficiente; en servidor, cualquier GPU consumer o integrada sirve.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer o iGPU reciente, y tambien en CPU via ONNX Runtime aunque con menor throughput.
- Opciones de despliegue: LiteRT.js (WebGPU, fp16), LiteRT para NPUs, ONNX Runtime, OpenVINO, DirectML, CoreML. El codigo de preprocesado y postprocesado en PyTorch esta en `src/vocft_core.py` del repositorio dichroic.
- Latencia y throughput: 7.9x tiempo real en la iGPU de referencia, es decir, unos 7.6 s para procesar 60 s de audio; 1.92x la velocidad de HTDemucs en el mismo hardware.

## Comparativa con modelos similares

| Modelo | Tipo | Velocidad (mismo hardware) | SDR vocal | Pico de memoria | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Voc_FT_2x | U-Net MDX-Net, techo 11.8 kHz | 7.9x tiempo real | 13.22 dB | 891 MB | MIT | Hugging Face (TFLite + ONNX) |
| HTDemucs | Demucs hibrido (transformer + conv) | 4.0x tiempo real | 11.41 dB | 1614 MB | no disponible en la informacion | Referencia del sector |
| Voc_FT_litert | Variante Dichroic | no disponible | mas limpio que Voc_FT_2x (segun autor) | no disponible | MIT | Hugging Face |
| Voc_FT_3x | Variante Dichroic | mas rapido que Voc_FT_2x (segun autor) | no disponible | no disponible | MIT | Hugging Face |

## Limitaciones y advertencias

- El recorte a 11.8 kHz descarta toda la informacion por encima de esa frecuencia en la voz: se pierde el aire de respiraciones y sonidos "s", que se asignan al instrumental.
- La calidad es 0.3 dB inferior a Voc_FT completo segun el propio autor.
- No se especifica la composicion del dataset de entrenamiento, por lo que no se puede evaluar el sesgo hacia generos musicales concretos (pop, rock, electronica) ni el comportamiento en voces no occidentales o coros densos.
- Riesgo de artefactos en pasajes con instrumentos que ocupan el rango vocal (sintetizadores, guitarras distorsionadas) o en grabaciones con reverberacion intensa.
- El procesado es por chunks de 11.9 s sin solapamiento: pueden aparecer discontinuidades en las fronteras de chunk si el audio no se alinea adecuadamente.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo deriva de UVR-MDX-NET Voc_FT; conviene verificar las condiciones de la obra original antes de redistribuir pesos derivados en productos comerciales.
- El modelo solo procesa audio estereo a 44.1 kHz; audio mono, otras frecuencias de muestreo o canales adicionales requieren conversion previa.
- No es un modelo de proposito general: no genera texto, no hace tool calling ni razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KTibow/Voc_FT_2x
- Repositorio Dichroic (codigo de preprocesado en PyTorch): https://github.com/KTibow/dichroic
- Codigo de referencia `vocft_core.py`: https://github.com/KTibow/dichroic/blob/main/src/vocft_core.py
- Variante mas limpia: https://huggingface.co/KTibow/Voc_FT_litert
- Variante mas rapida: https://huggingface.co/KTibow/Voc_FT_3x
