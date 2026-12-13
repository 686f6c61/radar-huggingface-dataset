# KTibow/Voc_FT_2x

## Resumen

Voc_FT_2x es un modelo de separacion de fuentes de audio especializado en la extraccion de la pista vocal, desarrollado por KTibow como parte del proyecto Dichroic. Se trata de una variante acelerada 2x del separador vocal UVR-MDX-NET-Voc_FT, construido sobre una arquitectura TFC-TDF U-Net (una U-Net con bloques de atencion temporal-frecuencial y transformada de Fourier de corto plazo). El modelo trabaja a 44,1 kHz en estereo y aplica un corte de banda puro a 11,8 kHz, lo que reduce la carga computacional manteniendo la calidad de separacion.

La relevancia del modelo reside en su relacion calidad/velocidad: segun la model card, supera a HTDemucs (11,41 dB de uSDR publico) desde 1,3x hasta 5,0x de velocidad sin solapamiento, con un uSDR medio publico de 13,221 dB. El modelo se distribuye en formatos LiteRT (TFLite) y ONNX fp16, pensados para ejecucion en navegador via WebGPU y en aceleradores NPU, con un consumo de memoria de proceso de aproximadamente 891 MB en WebGPU, frente a los 1614 MB de HTDemucs.

El repositorio es de tamano reducido (0,1 GB) y la licencia es MIT. No se dispone de informacion sobre el numero de parametros, la longitud de contexto (no aplica a un modelo de audio) ni los idiomas soportados, ya que el modelo no procesa texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TFC-TDF U-Net (UVR-MDX-NET-Voc_FT base) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio; chunk de 11,865 s) |
| Tipos de cuantizacion | fp16 (ONNX), LiteRT fp16 para WebGPU |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | TFLite (LiteRT), ONNX fp16 |

## Arquitectura y entrenamiento

El modelo se basa en UVR-MDX-NET-Voc_FT, una red TFC-TDF U-Net que opera sobre representaciones tiempo-frecuencia. La configuracion de audio es: frecuencia de muestreo de 44.100 Hz en estereo, STFT con `n_fft = 7680`, `hop = 1024`, ventana Hann periodica y `center = True`. El tensor de entrada y salida es `[1, 4, 2048, 512]` (estereo x parte real/imaginaria), con un corte de banda a 11,8 kHz y chunks de 11,865 s. La disposicion de capas es un corte de banda puro: L0 48/48/48/48, L1 96/96, L2-L5 144/192/240/288, y L0 TDF con h0=384, con capas de ancho 40 eliminadas para favorecer la ejecucion en WebGPU de Adreno y en NPU.

El entrenamiento consistio en una autodestilacion hacia el modelo online Voc_FT durante 44.000 pasos, partiendo del modelo base. Se recomienda desactivar el solapamiento (`overlap = 1.0`) y aplicar una compensacion de salida de 1,021. No se dispone de informacion sobre el volumen total de datos de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Separacion de la pista vocal a partir de una mezcla musical estereo a 44,1 kHz.
- Salida de la pista vocal separada con corte de banda a 11,8 kHz.
- Ejecucion en navegador mediante LiteRT.js y WebGPU con precision fp16.
- Ejecucion en ONNX Runtime, OpenVINO, DirectML y CoreML a traves del archivo ONNX fp16.
- Compatibilidad con aceleradores NPU gracias al layout TDF `ntc`.
- Procesamiento por chunks de 11,865 s con solapamiento configurable (recomendado desactivado).
- No soporta tool calling, function calling, agentes ni razonamiento multi-turno (no es un modelo de lenguaje).
- No dispone de capacidades multilingues, de vision ni de audio de entrada distinto a la mezcla musical.

## Casos de uso

- Karaoke y eliminacion de voz: el modelo extrae la pista vocal de una cancion para generar versiones instrumentales o pistas de acompanamiento, con calidad de separacion de 13,221 dB de uSDR medio publico.
- Produccion musical y remezclas: permite aislar la voz para aplicar procesado, afinacion o remezcla sobre la pista vocal sin interferencias del acompanamiento.
- Edicion de audio en el navegador: gracias al archivo TFLite y LiteRT.js con WebGPU, se puede integrar en una aplicacion web que procese audio localmente sin enviar datos a un servidor.
- Procesamiento por lotes en servidor: el archivo ONNX fp16 se puede ejecutar en ONNX Runtime u OpenVINO para separar voces de grandes catalogos musicales con un coste de memoria contenido (~891 MB en WebGPU).
- Investigacion en separacion de fuentes: sirve como punto de referencia rapido de la familia Voc_FT para comparar calidad y velocidad frente a HTDemucs y otros separadores.
- Aplicaciones en dispositivos con NPU: el layout TDF y el formato LiteRT permiten desplegar la separacion vocal en moviles o equipos de borde con aceleracion por hardware.
- Limpieza de grabaciones de voz: separacion de la voz de un fondo musical en podcasts o directos para mejorar la inteligibilidad antes de transcripcion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| uSDR vocal `musdb30` (50 clips) | 11,080 dB |
| uSDR vocal `cc30` (50 clips) | 15,363 dB |
| uSDR vocal `splice30` | 11,806 dB |
| Media publica (`musdb30 + cc30`, 100 clips) | 13,221 dB (HTDemucs: 11,41 dB) |
| Media de 3 conjuntos (`Q3`, 150 clips) | 12,750 dB |
| Velocidad LiteRT.js WebGPU fp16 (minibot Vega 8) | 1,92x HTDemucs (7,91x RT, 1500 ms/chunk, 46,15 dB SNR fp16) |
| Memoria de proceso pico en WebGPU | ~891 MB (HTDemucs: ~1614 MB) |

Los datos proceden de la model card del autor. No se han publicado resultados adicionales de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; la memoria de proceso pico medida en WebGPU es de ~891 MB, frente a ~1614 MB de HTDemucs.
- GPU recomendadas: no se especifican modelos concretos; se ha medido en una GPU integrada AMD Vega 8 (minibot), lo que sugiere que el modelo cabe en hardware de gama baja.
- Cabe en GPU de consumo: si, segun la medicion en Vega 8; el consumo de memoria (~891 MB) es compatible con GPUs integradas y de gama de entrada.
- Opciones de despliegue: LiteRT.js con WebGPU (`precision: "fp16"`), ONNX Runtime, OpenVINO, DirectML, CoreML y ejecucion en NPU.
- Latencia y throughput: 1500 ms por chunk en Vega 8 con WebGPU fp16; 7,91x en tiempo real y 1,92x la velocidad de HTDemucs en ese mismo hardware. No se dispone de datos para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (uSDR publico) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Voc_FT_2x | no disponible | no aplica (chunk 11,865 s) | 13,221 dB | MIT | Hugging Face (TFLite, ONNX) |
| HTDemucs | no disponible | no aplica | 11,41 dB | no disponible en la informacion | Referencia en la model card |
| UVR-MDX-NET-Voc_FT | no disponible | no aplica | no disponible | no disponible en la informacion | Modelo base citado |

La comparativa se limita a los datos aportados en la model card. No se dispone de informacion sobre parametros, contexto ni licencia de HTDemucs ni de UVR-MDX-NET-Voc_FT en la informacion proporcionada.

## Limitaciones y advertencias

- El corte de banda a 11,8 kHz elimina las frecuencias altas de la pista vocal, lo que puede afectar a la naturalidad de voces con contenido espectral por encima de ese limite.
- La calidad medida se ha obtenido con `overlap = 1.0` (sin solapamiento); usar solapamiento puede alterar los resultados y el rendimiento.
- No se dispone de informacion sobre sesgos, alucinaciones ni limitaciones de idioma, ya que el modelo no procesa texto.
- La licencia MIT permite uso comercial, pero se recomienda verificar las condiciones del modelo base UVR-MDX-NET-Voc_FT y de los datos de entrenamiento originales.
- El modelo solo separa la pista vocal; no separa bateria, bajo u otros instrumentos.
- El rendimiento medido corresponde a una GPU integrada concreta (Vega 8); no hay datos de latencia en otras GPUs.
- El repositorio no tiene descargas ni likes registrados en el momento de la consulta, por lo que la validacion por parte de la comunidad es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/KTibow/Voc_FT_2x
- Repositorio del proyecto Dichroic: https://github.com/KTibow/dichroic
