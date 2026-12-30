# hoanglinhn0/VietTiny-TTS_Moi

## Resumen

VietTiny-TTS_Moi es un modelo de síntesis de voz (text-to-speech) ultraligero, con 5,8 millones de parámetros, que sintetiza voz en vietnamita e inglés y está pensado para ejecutarse en CPU y sin conexión a internet. Lo publica el usuario de Hugging Face hoanglinhn0 y deriva de un ajuste fino (finetune) sobre KingNish/Chotu-TTS-v0.3, un modelo base de la misma familia de TTS compacto.

El repositorio incluye pesos exportados en ONNX (versiones int8, fp32 y un modelo auxiliar de ritmo), un paquete para sherpa-onnx y pesos en PyTorch para entrenamiento posterior, con un tamaño de repositorio de 0,1 GB. La model card describe 24 voces con acento del norte, centro y sur de Vietnam, y capacidad de leer frases mixtas vietnamita-inglés.

Su relevancia actual está en el nicho de TTS desplegable en el borde (edge): un modelo de menos de 6 MB en int8 que reproduce voz a decenas de veces la velocidad en tiempo real sobre CPU, lo que lo hace viable para dispositivos sin GPU, navegadores web y pipelines de baja latencia donde otros modelos TTS grandes no caben.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS derivado por finetune de KingNish/Chotu-TTS-v0.3) |
| Parametros totales | 5,8 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (viettiny_int8.onnx, 4,97 MB), fp32 (viettiny_fp32.onnx, 19,2 MB) |
| Idiomas soportados | vietnamita (vi), ingles (en), incluidas frases mixtas vietnamita-ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8 y fp32), paquete sherpa-onnx, PyTorch (viettiny.pt, 23,5 MB) |

Datos adicionales de la model card: salida de audio float32 mono a 24 kHz; modelo auxiliar de ritmo viettiny_rhythm.onnx (1,16 MB); fichero de vocabulario vocab.json y carpeta voices/ con las voces.

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura interna del modelo. Por los tags y por el modelo base declarado (KingNish/Chotu-TTS-v0.3), se trata de un sistema de sintesis de voz compacto ajustado en dos etapas: primero un modelo base de TTS y despues un finetune (base_model_relation: finetune) orientado al vietnamita y al ingles. Los ficheros exportados incluyen un modulo independiente de prediccion de ritmo (viettiny_rhythm.onnx), lo que sugiere una arquitectura en la que el ritmo o la prosodia se generan en una etapa separada antes o durante la sintesis.

No hay informacion disponible sobre volumen de datos de entrenamiento, composicion del corpus, horas de audio empleadas, ni sobre el uso de tecnicas como RLHF o DPO. Tampoco se detalla si la sintesis es de extremo a extremo o factorizada (acustico mas vocoder). La model card destaca como innovacion practica la exportacion a ONNX con cuantizacion int8 y un flujo de streaming que emite audio a medida que sintetiza.

## Capacidades

- Sintesis de voz (text-to-speech) en vietnamita e ingles, con soporte para oraciones que mezclan ambos idiomas.
- Streaming de audio: el modelo puede emitir tramos de voz conforme los genera, no solo el audio completo.
- 24 voces con codigo de identificador (por ejemplo truc_ly, hai_dang, ngoc_huyen, thien_minh), con voces masculinas y femeninas y acentos del norte, centro y sur de Vietnam.
- Ejecucion sin GPU y sin conexion a internet, en Python y tambien en navegador (WebAssembly y WebGPU).
- Exportacion ONNX cuantizada en int8 y fp32.
- Integracion con sherpa-onnx y demo en Spaces de Hugging Face.
- No se documentan capacidades de clonacion de voz, control de emocion, tool calling ni razonamiento; son capacidades fuera del ambito de un modelo TTS.

## Casos de uso

- Lectura de textos largos en dispositivos sin GPU: el modelo despliega en CPU y procesa hasta 14 segundos de audio en 161 ms con 4 hilos en Python (unas 87 veces tiempo real), por lo que se puede narrar libros o articulos en ordenadores de gama media.
- Asistencia de voz en el navegador: la exportacion WebAssembly permite sintetizar voz en una pagina web sin servidor ni red; util para webapps accesibles y herramientas offline.
- Sistemas de navegacion y anuncios en vehiculos o kioscos: el modelo pesa 6,1 MB y no requiere GPU, encaja en sistemas embebidos con CPU limitada.
- Atencion al cliente en vietnamita: las 24 voces con distintos acentos permiten asignar voces regionales a guiones, y el streaming reduce la latencia percibida en respuestas habladas.
- Integracion en sherpa-onnx: el paquete sherpa-onnx/ esta empaquetado para ese runtime, lo que facilita incrustar la sintesis en aplicaciones C++, Java o Android.
- Generacion de audiolibros y contenido educativo bilingue: las voces leen frases en vietnamita e ingles, adecuadas para cursos de idiomas o material de repaso.
- Pruebas de accesibilidad en aplicaciones de mensajeria: lectura en voz alta de notificaciones con baja carga de CPU, dado que la primer fase de audio llega en torno a 10-27 ms segun plataforma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de voz (MOS, UTMOS, WER) en la informacion disponible. La model card si publica mediciones de velocidad de sintesis sobre un Intel Core i5-14400F y una RTX 4060 Ti:

| Modo de ejecucion | Primera fase de audio | Lectura de 14 s | Factor vs tiempo real |
|---|---:|---:|---:|
| Python, 4 hilos | 10 ms | 161 ms | 87x |
| C++, 4 hilos | 11 ms | 163 ms | 86x |
| Rust, 4 hilos | 11 ms | 164 ms | 85x |
| Node.js, 2 hilos | 10 ms | 206 ms | 68x |
| sherpa-onnx, 4 hilos | 54 ms | 127 ms | 106x |
| WebAssembly, 1 hilo | 27 ms | 752 ms | 19x |
| WebAssembly, 4 hilos | 14 ms | 310 ms | 45x |
| WebGPU | 152 ms | 528 ms | 27x |
| CUDA | 11 ms | 106 ms | 133x |

La primera fase de audio se mide con un fragmento de 6 segundos; las pruebas web se hicieron en Chrome.

## Requisitos de hardware

- VRAM estimada: no aplica para uso en CPU; en GPU, el modelo int8 de 4,97 MB es practicamente despreciable en memoria (menos de 100 MB de VRAM incluso con el entorno de ejecucion).
- GPU recomendadas: no requiere GPU; el autor cita pruebas con CUDA sobre una RTX 4060 Ti (133x tiempo real).
- Cabe en cualquier GPU de consumo e incluso en CPU sin GPU dedicada; en WebAssembly funciona en un navegador web.
- Opciones de despliegue: Python (script say.py del repositorio), C++, Rust, Node.js, sherpa-onnx, WebAssembly y WebGPU, ademas de ONNX Runtime.
- Latencia y throughput: primera fase de audio entre 10 y 27 ms en CPU (segun plataforma) y hasta 54 ms con sherpa-onnx; factor de tiempo real de 19x (WebAssembly, 1 hilo) a 133x (CUDA).
- Memoria en disco: versiones de 1,16 MB (ritmo), 4,97 MB (int8), 6,22 MB (sherpa-onnx) y 19,2 MB (fp32); pesos PyTorch de 23,5 MB.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto / duracion | Rendimiento (velocidad) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| VietTiny-TTS_Moi | 5,8 M | vi, en | no disponible | hasta 133x tiempo real (CUDA), 87x en CPU | Apache 2.0 | Hugging Face, GitHub, Space de demo |
| KingNish/Chotu-TTS-v0.3 (modelo base) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros TTS ligeros para vietnamita | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo se ha identificado como modelo directamente emparentado el base KingNish/Chotu-TTS-v0.3, del que VietTiny-TTS_Moi es un finetune; no se dispone en la informacion proporcionada de datos de otros modelos TTS comparables en parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El modelo no tiene descargas ni likes registrados en Hugging Face y el repositorio se creo el 2026-12-30, por lo que no existe validacion externa de calidad, estabilidad ni licencia de terceros.
- No se han publicado evaluaciones objetivas de calidad de voz (MOS, UTMOS, naturalidad, inteligibilidad) ni comparaciones con otros sistemas TTS.
- No hay informacion sobre sesgos de voz (por ejemplo, representacion de acentos o generos) ni sobre su comportamiento con entradas fuera de dominio.
- No se detallan limites de longitud de texto por sintesis, ni comportamiento ante frases muy largas o caracteres especiales.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base KingNish/Chotu-TTS-v0.3 antes de distribuirlo en producto.
- El modelo puede generar audio con pronunciacion incorrecta en palabras extranjeras o nombres propios; no se documenta mecanismo de correccion fonetica.
- No se documenta soporte de clonacion de voz ni de control de estilo o emocion; el control se limita a la seleccion entre las 24 voces disponibles.
- En produccion, la primera fase de audio en WebGPU (152 ms) es notablemente mayor que en CPU (10-27 ms), por lo que la eleccion de backend afecta a la latencia percibida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hoanglinhn0/VietTiny-TTS_Moi
- Space de demo en navegador: https://huggingface.co/spaces/anhnq1130/VietTiny-TTS
- Repositorio GitHub: https://github.com/quzanh1130/VietTiny-TTS
- Documentacion de integracion: https://github.com/quzanh1130/VietTiny-TTS/blob/main/docs/INTEGRATION.md
- Pagina de muestras de las 24 voces: https://quzanh1130.github.io/VietTiny-TTS/
- Modelo base: https://huggingface.co/KingNish/Chotu-TTS-v0.3
- Muestra de video: https://huggingface.co/anhnq1130/VietTiny-TTS/resolve/main/samples/viettiny_v0.6.mp4
