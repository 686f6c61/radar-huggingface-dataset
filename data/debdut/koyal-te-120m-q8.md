# debdut/koyal-te-120m-q8

## Resumen

koyal-te-120m-q8 es una version cuantizada a 8 bits del modelo de reconocimiento automatico del habla (ASR) adalat-ai/koyal-te-120m-1.0, orientado especificamente al idioma telugu y su escritura nativa. El modelo emplea una arquitectura hibrida Conformer con cabeceras TDT (Token-and-Duration Transducer) y CTC, disenada para transcripcion offline de audio mono a 16 kHz. Con 17 capas y una dimension de modelo de 512, el checkpoint ocupa apenas 146,4 MB en disco y se carga en 0,10 segundos, lo que lo hace apto para despliegues en dispositivos con recursos limitados.

La relevancia de esta ficha radica en que cubre un idioma de bajos recursos como el telugu, con soporte para ortografia rica (puntuacion y numerales) y una tasa de error muy baja para su tamano: 12,17 % de WER y 2,96 % de CER. Su velocidad de inferencia reportada, RTFx de 112,3x, lo situa como una opcion practica para procesar grandes volumenes de audio en entornos de produccion o en dispositivos perifericos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer Hybrid TDT-CTC (17 capas, d_model=512, 80 mels, striding x4, duraciones 0-4) |
| Parametros totales | 48.008.638 (segun metadatos del Hub; el nombre comercial indica 120m) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | 8 bits (q8); cuantizacion adicional no disponible |
| Idiomas soportados | Telugu (escritura telugu) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Conformer hibrida con doble cabecera de decodificacion: TDT (Token-and-Duration Transducer) y CTC. El Conformer combina modulos de atencion y convoluciones para capturar dependencias locales y globales en la secuencia de audio. La entrada se procesa como espectrogramas de 80 canales mel con un factor de striding x4, y la cabecera TDT predice tanto el token como su duracion (en el rango 0-4), lo que permite decodificacion greedy sin necesidad de alineamientos externos. El checkpoint deriva de adalat-ai/koyal-te-120m-1.0 mediante conversion y cuantizacion a 8 bits.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones adicionales como decodificacion especulativa o atencion lineal. La model card solo indica que se preservan las caracteristicas del modelo original: audio offline de 16 kHz mono, decodificacion greedy TDT y ortografia rica.

## Capacidades

- Reconocimiento automatico del habla (ASR) offline para telugu, con transcripcion a escritura telugu.
- Soporte de ortografia rica: puntuacion y numerales en la salida.
- Decodificacion greedy TDT con prediccion de duraciones (0-4) para alineamiento implicito.
- Procesamiento de audio mono a 16 kHz.
- No se indica soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales (vision, audio adicional o thinking mode).
- Capacidad multilingue limitada al telugu; no se declaran otros idiomas.

## Casos de uso

- Transcripcion de llamadas de atencion al cliente en telugu: el modelo puede procesar grabaciones mono a 16 kHz de forma offline y generar transcripciones con puntuacion y numerales, adecuado para auditar conversaciones o generar actas automaticas.
- Subtitulado de contenido audiovisual en telugu: con un RTFx de 112,3x, puede transcribir grandes volumenes de video en poco tiempo, lo que facilita la generacion de subtitulos para plataformas educativas o de streaming regional.
- Sistemas de dictado en dispositivos de bajos recursos: su huella de 146,4 MB y carga en 0,10 segundos permiten integrarlo en aplicaciones de escritorio o moviles sin GPU dedicada, ofreciendo dictado offline en telugu.
- Archivado y busqueda de audio historico: la baja tasa de error (WER 12,17 %, CER 2,96 %) lo hace util para digitalizar y hacer buscable contenido de archivos radiofonicos o grabaciones institucionales en telugu.
- Asistentes de voz para servicios publicos: puede alimentar pipelines de reconocimiento en kioscos o lineas de atencion donde el telugu es el idioma principal, con inferencia local que evita dependencias de la nube.
- Generacion de datos etiquetados para entrenamiento: al transcribir audio sin etiquetar con buena precision, puede usarse para crear corpus de texto en telugu que alimenten otros modelos de lenguaje o sistemas de traduccion.
- Accesibilidad para personas con discapacidad auditiva: transcripcion en tiempo casi real (dado el RTFx) de conversaciones o clases en telugu para generar subtitulos en vivo en entornos con recursos limitados.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WER (Word Error Rate) | 12,17 % |
| CER (Character Error Rate) | 2,96 % |
| RTFx | 112,3x |
| Tamano en disco | 146,4 MB |
| Tiempo de carga | 0,10 s |
| Memoria pico | 499,2 MB |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 499,2 MB de memoria pico segun la model card, lo que incluye pesos cuantizados a 8 bits y buffers de inferencia.
- GPU recomendadas: no se especifican modelos concretos; por su bajo consumo, cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) es sobrada, e incluso puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna, y tambien en CPU con memoria RAM suficiente (menos de 1 GB).
- Opciones de despliegue: la model card muestra un flujo con `hf download` y un binario `KoyalBench` (Swift/IndicFlexBench). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje y no a ASR Conformer.
- Latencia y throughput estimados: RTFx de 112,3x, es decir, procesa audio aproximadamente 112 veces mas rapido que en tiempo real; el tiempo de carga es de 0,10 s.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. No obstante, por categoria (ASR para idiomas indios de bajos recursos), cabria comparar con modelos como Whisper (multilingue, licencia MIT) o IndicWav2Vec, pero no se han aportado metricas de esos modelos en esta ficha, por lo que no se incluye tabla comparativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al estar entrenado solo en telugu, su comportamiento fuera de ese idioma es impredecible.
- Riesgo de alucinacion: en ASR, el riesgo se manifiesta como transcripciones erroneas o inserciones; el WER de 12,17 % indica que aproximadamente una de cada ocho palabras puede ser incorrecta en condiciones de evaluacion.
- Limitaciones de contexto o idioma: solo soporta telugu y escritura telugu; no se declaran otros idiomas. El audio debe ser mono a 16 kHz.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar si permite uso comercial; es imprescindible verificar la licencia del modelo original adalat-ai/koyal-te-120m-1.0 antes de desplegarlo en produccion.
- Caveats para produccion: el modelo se distribuye con un flujo de evaluacion especifico (KoyalBench) y no se documentan integraciones con frameworks de inferencia estandar; la cuantizacion a 8 bits puede introducir una ligera degradacion respecto al modelo original, aunque no se reportan metricas comparativas.
- El nombre comercial "120m" no coincide con los 48.008.638 parametros reportados en los metadatos del Hub; conviene verificar el conteo real antes de estimar recursos.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/koyal-te-120m-q8
- Modelo original: https://huggingface.co/adalat-ai/koyal-te-120m-1.0
