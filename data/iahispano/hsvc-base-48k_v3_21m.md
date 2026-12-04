# IAHispano/HSVC-Base-48k_v3_21M

## Resumen

HSVC-Base-48k v3 (identificador `IAHispano/HSVC-Base-48k_v3_21M`) es un modelo compacto de conversión de voz y de voz cantada (voice conversion y singing voice conversion) desarrollado por IAHispano. Convierte audio de una voz fuente en audio de una voz objetivo preservando el contenido lingüístico y la melodía, y opera de forma universal a 48 kHz con adaptación de frecuencia de muestreo entre 16 y 48 kHz. Está pensado como modelo base preentrenado para las herramientas Applio y HSVC del mismo autor.

El modelo es deliberadamente pequeño: 21,33 millones de parámetros en el generador (18,46 M en el núcleo más un banco de timbre de 661 posiciones), lo que permite inferencia en tiempo real y despliegue en GPU de consumo. Se entrenó sobre 755,97 horas de audio en 15 idiomas con 597 hablantes y cantantes, y su licencia MIT facilita el uso comercial y la experimentación.

Su relevancia reside en la combinación de huella mínima, latencia de streaming baja (9,8–9,9 ms p50 por bloque de 80 ms) y una limpieza espectral medida muy superior a la de su versión anterior, lo que lo hace útil como base para fine-tuning por hablante en pipelines de conversión de voz en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HSVC-Base (generador de conversion de voz armonico-espectral, `use_spec_res=False`); discriminador `DualDomainDiscriminator` solo en entrenamiento |
| Parametros totales | 21,33 M en el generador (18,46 M nucleo + banco de timbre de 661 posiciones); 10,99 M en el discriminador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo audio-audio, procesa por bloques; streaming en bloques de 80 ms) |
| Tipos de cuantizacion | FP32 (generador y discriminador) y FP16 (generador) |
| Idiomas soportados | 15 idiomas en el corpus de entrenamiento (lista no detallada en la informacion disponible) |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch): `HSVC-Base-48k_v3_21M.pth` (FP32, 81,5 MB), `HSVC-Base-48k_v3_21M_fp16.pth` (FP16, 40,8 MB), `HSVC-Base-48k_v3_21M_d.pth` (discriminador FP32, 42,0 MB) |

## Arquitectura y entrenamiento

El generador es un modelo HSVC-Base de conversión de voz armonico-espectral que no utiliza `spec_res` desde el primer paso de entrenamiento. Incorpora un banco de timbre de 661 posiciones que actua como condicionamiento de identidad del hablante, y realiza adaptacion universal de frecuencia de muestreo en un unico checkpoint para el rango de 16 a 48 kHz. La extraccion de contenido linguistico se apoya en ContentVec con un anclaje fonetico reforzado, y la extraccion de tono combina RMVPE y SwiftF0 en un esquema hibrido calibrado. El entrenamiento usa un discriminador `DualDomainDiscriminator` con supervision de banda completa sobre intercambios entre hablantes (`y_swap`) y guardas de inclinacion espectral en 4–8 kHz y 8–20 kHz.

El corpus de preentrenamiento es `blaise-tk/hsvc-48k-flac-756h`, con 755,97 horas totales: 729,80 h de entrenamiento con 597 hablantes y cantantes en 15 idiomas, mas 21,81 h de hablantes no vistos estrictamente disjuntos como holdout. El preprocesado aplica un filtro paso alto de fase cero a 45 Hz, calibracion de RMS activo y extraccion de tono hibrida. El entrenamiento consta de una etapa 1 de 250k pasos y una etapa 2 de 250k a 350k, con supresion del suelo de silencio en intercambios (factor 25,0) y preservacion de F0 por fotograma para eliminar el doblaje de octava entre registros y los picos glotales en alta frecuencia. El pulido v3.1 anade 5.000 pasos con anclaje ContentVec mas fuerte (peso 14,0, hinge 0,89), restauracion de clips suaves y susurrados, aumento de ganancia asimetrico de [-12, +4] dB y robustez frente a desenfoque temporal de ContentVec.

## Capacidades

- Conversion de voz (voice conversion) entre hablantes, preservando contenido linguistico y prosodia.
- Conversion de voz cantada (singing voice conversion), con preservacion de la melodia y del F0 por fotograma.
- Conversion universal multi-hablante y multilingue: un unico checkpoint cubre 15 idiomas y 661 posiciones de timbre.
- Adaptacion de frecuencia de muestreo en un solo checkpoint para audio de entrada de 16 a 48 kHz.
- Inferencia en streaming con bloques de 80 ms, apta para conversion en tiempo real.
- Robustez frente a microfonos de banda limitada y grabaciones ruidosas o susurradas.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente audio-a-audio.

## Casos de uso

- Fine-tuning por hablante para clonacion de voz controlada: el modelo base se reentrena 30 epocas sobre un hablante objetivo (se reporta `VCTK p225`) y sirve como punto de partida con convergencia rapida gracias a sus 21,33 M de parametros.
- Conversion de voz en tiempo real en aplicaciones de comunicacion: con 9,8–9,9 ms p50 por bloque de 80 ms y 1.000 MB de VRAM en streaming, cabe en una GPU de consumo y permite latencia interactiva.
- Produccion musical y doblaje de voz cantada: la preservacion de F0 por fotograma y la limpieza espectral (0,41 dB de peine a 200 Hz) lo hacen adecuado para sustituir la voz de una maqueta por la de un cantante objetivo sin perder la melodia.
- Localizacion de contenido audiovisual: al cubrir 15 idiomas y adaptarse a 16–48 kHz, puede normalizar y convertir voces de material diverso antes de doblaje o postproduccion.
- Preprocesado de datasets de voz: conversion de hablantes para aumentar la diversidad de un corpus de entrenamiento manteniendo el contenido fonetico (CV fonetico de 0,9323 en fine-tuning).
- Prototipado e investigacion en conversion de voz: licencia MIT y pesos pequenos (40,8 MB en FP16) permiten iterar en portatiles o en una sola GPU sin infraestructura dedicada.
- Restauracion de grabaciones con microfono limitado: la mejora medida en `mic_bandlimit` (+1,2 frente a v2) lo hace util para homogeneizar audio de campo.

## Benchmarks y rendimiento

Resultados publicados en la model card (810 conversiones por modelo x 9 corpus no vistos x 5 condiciones):

| Metrica | HSVC-Base-48k v3 | v2 | Diferencia |
|---|---|---|---|
| Pitch F1@50c (offline) | 0,797 (13,8 cents) | 0,780 (15,5 cents) | +0,017 / -1,7 cents |
| Pitch F1@50c (streaming) | 0,803 (13,7 cents) | no disponible | no disponible |
| Cambio de identidad de hablante (WavLM-SV) | +0,076 (objetivo 0,817) | +0,066 (objetivo 0,811) | +15% mas fuerte |
| Peine espectral a 200 Hz | 0,41 dB | 1,41 dB | 3,4x mas limpio |
| Suelo de silencio digital | -240,0 dBFS | no disponible | no disponible |
| Corpus no visto UK | 76,2 | 73,8 | +2,4 |
| Corpus no visto espanol | 71,3 (streaming 71,8) | 69,5 | +1,8 |
| Microfono de banda limitada | 73,5 | 72,3 | +1,2 |
| `ears_shout` | no disponible | no disponible | +0,4 |
| `ears_speech` | no disponible | no disponible | +0,3 |

Fine-tuning equiparado de 30 epocas sobre hablante no visto (`VCTK p225`, fuentes limpias):

| Metrica | v3 | v2 |
|---|---|---|
| VC Score | 74,84 | 74,07 |
| CV fonetico | 0,9323 | 0,9258 |
| Pitch F1 | 0,8531 (9,70 cents) | 0,8399 (11,08 cents) |
| RMS | 0,9257 | 0,9175 |
| Clics en alta frecuencia | 1 | 5 |
| Peine a 200 Hz | 2,08 dB | 2,21 dB |

## Requisitos de hardware

- VRAM: 1.000 MB en modo streaming y 1.639 MB en modo offline (medido en RTX 3060 Ti).
- GPU recomendadas: RTX 3060 Ti o superior para las cifras reportadas; cualquier GPU con al menos 2 GB de VRAM deberia cubrir el modo offline.
- Cabe en GPU de consumo: si, con 40,8 MB de pesos FP16 y 1–1,7 GB de VRAM.
- Despliegue: Applio (https://github.com/IAHispano/Applio) y HSVC (https://github.com/IAHispano/HSVC); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son para modelos de texto).
- Rendimiento: 84,5x tiempo real en modo offline y 9,8–9,9 ms p50 por bloque de 80 ms en streaming (RTX 3060 Ti).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / muestreo | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HSVC-Base-48k v3 | 21,33 M (generador) | 16–48 kHz, bloques de 80 ms | Pitch F1 0,797; peine 0,41 dB | MIT | Hugging Face |
| HSVC-Base-48k v2 | no disponible | no disponible | Pitch F1 0,780; peine 1,41 dB | no disponible | no disponible (referencia interna) |
| Otros modelos de voice conversion | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card reporta una comparativa interna de 9 modelos en `BENCHMARK.md`, pero no se detallan en la informacion disponible los nombres ni las especificaciones de los competidores.

## Limitaciones y advertencias

- Modelo base preentrenado: su uso directo sin fine-tuning puede dar una similitud de hablante limitada; el flujo previsto es el ajuste por hablante.
- Riesgo de alucinacion acustica: pueden aparecer artefactos en registros extremos, susurros o audio muy ruidoso, aunque se reporta una reduccion del 80% de clics en alta frecuencia frente a v2.
- No es un modelo de lenguaje: no procesa texto ni instrucciones, solo audio-audio.
- Idiomas: se entrenó en 15 idiomas, pero la lista concreta no esta disponible; el rendimiento puede variar entre ellos.
- Licencia MIT: permite uso comercial, pero el usuario es responsable del consentimiento y de los derechos de las voces de origen y destino empleadas.
- Banco de timbre de 661 posiciones: la cobertura de voces fuera de ese banco depende del fine-tuning.
- Cifras de rendimiento medidas en una unica GPU (RTX 3060 Ti); la latencia en otros equipos puede diferir.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion externa muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IAHispano/HSVC-Base-48k_v3_21M
- Dataset de preentrenamiento: https://huggingface.co/datasets/blaise-tk/hsvc-48k-flac-756h
- Repositorio Applio: https://github.com/IAHispano/Applio
- Repositorio HSVC: https://github.com/IAHispano/HSVC
