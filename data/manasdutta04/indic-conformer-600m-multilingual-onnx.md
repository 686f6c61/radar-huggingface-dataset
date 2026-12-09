# manasdutta04/indic-conformer-600m-multilingual-onnx

## Resumen

IndicConformer 600M multilingual es un modelo de reconocimiento automático del habla (ASR) basado en arquitectura Conformer con decodificación CTC, desarrollado originalmente por AI4Bharat y redistribuido por manasdutta04 en formato ONNX cuantizado a 8 bits. Cubre las 22 lenguas programadas de la India y está pensado para inferencia en dispositivo (on-device) dentro del proyecto Dubhashi. El repositorio no contiene un modelo nuevo: es una conversión y compresión del checkpoint original `ai4bharat/indic-conformer-600m-multilingual`.

La modificación principal es la cuantización dinámica de los pesos del encoder a 8 bits sin signo, que reduce el tamaño de 2,4 GB a 650 MB, manteniendo según el autor la calidad de reconocimiento en pruebas con hindi, bengalí, tamil, telugu y canatés. Se elimina la parte RNN-T y se conserva únicamente la decodificación CTC, lo que simplifica el grafo de inferencia y reduce dependencias.

Su relevancia práctica radica en que permite desplegar ASR multilingüe para el subcontinente indio sin PyTorch ni GPU dedicada, con un artefacto ONNX autocontenido de menos de 1 GB que incluye los filtros mel y los mapas de vocabulario por idioma. Es un caso típico de optimización de un modelo de investigación para producción en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder) con decodificacion CTC |
| Parametros totales | 600M (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio; cada frame del encoder equivale a 80 ms) |
| Tipos de cuantizacion | int8 dinamica sin signo (encoder); decodificador CTC sin cuantizar |
| Idiomas soportados | 22 lenguas programadas de la India: as, bn, brx, doi, gu, hi, kn, ks, kok, mai, ml, mni, mr, ne, or, pa, sa, sat, sd, ta, te, ur |
| Licencia | MIT |
| Formato de pesos | ONNX (`ctc_decoder.onnx`, encoder cuantizado), `languages.json`, `mel_filters.f32` |
| Tamano del repositorio | 0,7 GB |
| Frecuencia de muestreo | 16 kHz mono |
| Extraccion de features | pre-enfasis 0.97; STFT de 512 puntos, hop 160, ventana Hann simetrica de 400 centrada, padding reflectivo de 256; 80 bandas mel; `ln(x + 2^-24)`; normalizacion por clip (media 0, desviacion 1, `std + 1e-5`) |
| Entrada | `audio_signal` `[1, 80, frames]`, `length` `[1]` int64 |

## Arquitectura y entrenamiento

El modelo base es un Conformer de 600M parametros de AI4Bharat, una arquitectura que combina bloques de atencion multi-cabeza con convoluciones depthwise para capturar dependencias locales y globales en la secuencia de audio. El modelo original incluye cabeceras CTC y RNN-T; esta distribucion conserva solo la CTC, que emite logits por frame y se decodifica con un vocabulario de 256 piezas por idioma mas el token blank.

No se dispone de informacion sobre el numero de horas de entrenamiento, la composicion del corpus ni si hubo etapas de ajuste fino con RLHF o DPO; la model card redistribuida no los detalla. La innovacion tecnica de esta version es la cuantizacion dinamica int8 del encoder y la externalizacion de los filtros mel a un fichero `mel_filters.f32` (matriz 257 x 80 en float32 little-endian), que permite calcular las features sin PyTorch. El fichero `languages.json` contiene, por idioma, las posiciones de sus 256 piezas y del blank en la salida del decodificador, derivadas de `language_masks.json` y `vocab.json` del modelo original.

## Capacidades

- Reconocimiento de voz a texto en 22 lenguas programadas de la India, con un unico modelo multilingue.
- Decodificacion CTC por frame, con resolucion temporal de 80 ms por frame del encoder.
- Inferencia sin PyTorch: el grafo ONNX y los filtros mel externos permiten ejecutar todo el pipeline con ONNX Runtime.
- Ejecucion en dispositivo (CPU incluida) gracias al encoder int8 de 650 MB.
- Seleccion de idioma en tiempo de decodificacion mediante los mapas de `languages.json`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente acustico.
- No dispone de modo thinking, vision ni audio de salida.
- Capacidad multilingue limitada a las lenguas listadas; no cubre idiomas fuera de ese conjunto.

## Casos de uso

- Transcripcion de reuniones y notas de voz en hindi, bengali o tamil: el modelo puede procesar audio de 16 kHz mono en local y generar la transcripcion sin enviar datos a la nube, lo que encaja en escenarios con requisitos de privacidad.
- Subtitulado de video en plataformas regionales: con frames de 80 ms y decodificacion CTC, se pueden generar subtitulos sincronizados para contenido en cualquiera de las 22 lenguas soportadas.
- Asistentes de voz en aplicaciones moviles: el artefacto ONNX de 650 MB y la ausencia de dependencia de PyTorch permiten integrar ASR en apps Android o iOS mediante ONNX Runtime Mobile.
- Dictado en herramientas ofimaticas para usuarios de lenguas minoritarias como brx, kok o mni, donde los servicios comerciales suelen tener cobertura escasa.
- Indexacion y busqueda de archivos de audio en archivos de medios o administraciones publicas: la transcripcion local permite construir indices de texto sobre grabaciones multilingues.
- Sistemas de atencion ciudadana con deteccion de idioma por mapa de vocabulario: el pipeline puede probar varios mapas de `languages.json` y elegir el de mayor verosimilitud para enrutar la transcripcion.
- Investigacion en ASR de bajos recursos: sirve como linea base cuantizada para comparar tecnicas de compresion sin reentrenar el modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el reconocimiento de frases de prueba en hindi, bengali, tamil, telugu y canates no cambio tras la cuantizacion, sin cifras de WER ni comparaciones numericas.

## Requisitos de hardware

- VRAM/RAM estimada: el encoder int8 ocupa aproximadamente 650 MB; con el decodificador y los buffers de activacion, el pico de memoria se situa en torno a 1-1,5 GB en CPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. En GPU, cualquier tarjeta con al menos 2 GB de memoria es suficiente (GTX 1650, RTX 3050 en adelante).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, aunque el beneficio frente a CPU es limitado por el tamano del modelo.
- Opciones de despliegue: ONNX Runtime (CPU o CUDA), onnxruntime-mobile para Android/iOS; no se distribuyen pesos en formato GGUF ni safetensors, por lo que llama.cpp y Ollama no son aplicables.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (IndicConformer 600M int8 ONNX) | 600M | audio 16 kHz, frames de 80 ms | 22 lenguas de la India | MIT | ONNX int8 |
| ai4bharat/indic-conformer-600m-multilingual | 600M | audio 16 kHz | 22 lenguas de la India | MIT | pesos originales (CTC + RNN-T) |
| Whisper large-v3 (OpenAI) | 1550M | audio 16 kHz, ventanas de 30 s | ~99 idiomas | MIT | safetensors, GGUF, etc. |
| Whisper small (OpenAI) | 244M | audio 16 kHz, ventanas de 30 s | ~99 idiomas | MIT | safetensors, GGUF, etc. |

Frente al modelo base, esta version reduce el tamano a aproximadamente un cuarto y elimina la rama RNN-T, a costa de perder la decodificacion conjunta. Frente a Whisper, cubre menos idiomas pero esta especializado en las lenguas programadas de la India y ofrece un artefacto mas ligero para despliegue en dispositivo. No se dispone de comparaciones de WER entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo decodificacion CTC: se ha eliminado la rama RNN-T del modelo original, lo que puede reducir la precision frente al checkpoint completo en audio ruidoso o con habla espontanea.
- Cobertura limitada a 22 lenguas de la India; no reconoce idiomas fuera de ese conjunto ni variedades no representadas.
- No hay datos publicados de WER ni de rendimiento por idioma en esta distribucion; las afirmaciones de calidad del autor se basan en pruebas cualitativas en cinco idiomas.
- Riesgo de alucinacion y de sustituciones foneticas en nombres propios, terminologia tecnica y code-switching con ingles, habitual en el habla real del subcontinente.
- Sesgos potenciales heredados del corpus de entrenamiento del modelo base (no documentados en esta model card): posible peor rendimiento en variedades dialectales, hablantes con acento no estandar o audio con ruido de fondo.
- La cuantizacion dinamica int8 puede degradar la precision en condiciones acusticas distintas de las probadas; se recomienda validar con un conjunto propio antes de produccion.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base de AI4Bharat y de los datos de entrenamiento originales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por terceros.
- Requiere implementar manualmente el preprocesado (pre-enfasis, STFT, filtros mel, normalizacion) segun la especificacion de la model card; errores en estos pasos degradan gravemente la transcripcion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/manasdutta04/indic-conformer-600m-multilingual-onnx
- Modelo base: https://huggingface.co/ai4bharat/indic-conformer-600m-multilingual
- Proyecto Dubhashi: https://github.com/manasdutta04/dubhashi
