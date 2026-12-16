# crsren/bs-roformer-mega-piano-bass-drums-onnx

## Resumen

BS-RoFormer MVSep Mega (piano, bass and drums) es una exportación a ONNX del modelo de separación de fuentes musicales BS-RoFormer Mega de MVSep, recortado a tres salidas (piano, bajo y batería) y optimizado para ejecutarse en el navegador mediante onnxruntime-web sobre WebGPU. Lo publica el usuario crsren y está pensado para la aplicación Keybed, que descompone canciones en el cliente sin necesidad de servidor.

El modelo original es una variante de 53 stems desarrollada por ZFTurbo y el equipo de MVSep, entrenada con arquitectura BS-RoFormer (Band-Split RoFormer), un transformer con separación por bandas de frecuencia y atención rotatoria. Esta versión elimina las cabezas de máscara del resto de instrumentos y exporta el grafo en fp16 para reducir el tamaño y permitir inferencia en WebGPU.

Su relevancia radica en que demuestra que la separación de fuentes de alta calidad puede ejecutarse íntegramente en el navegador con un modelo de apenas 0,1 GB de repositorio, lo que abre la puerta a herramientas de audio en cliente sin infraestructura de GPU en servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BS-RoFormer (Band-Split RoFormer, transformer con atención rotatoria y split por bandas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (procesa chunks de audio de 4 s, 176.400 muestras a 44,1 kHz) |
| Tipos de cuantizacion | fp16 (exportación ONNX) |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (fp16) |

## Arquitectura y entrenamiento

El modelo se basa en BS-RoFormer, una arquitectura de separación de fuentes musicales que combina un split por bandas de frecuencia con un transformer de atención rotatoria (RoFormer). La STFT se ejecuta fuera del grafo: n_fft 2048, hop 512, ventana Hann periódica y centrado con bordes reflejados al estilo de `torch.stft`. El modelo procesa chunks de 4 segundos (176.400 muestras a 44,1 kHz) en estéreo.

La entrada son dos tensores `spec_real` y `spec_imag` de forma `[1, 2, 1025, 345]` en float32, y la salida son `out_spec_real` y `out_spec_imag` de forma `[1, 3, 2, 1025, 345]`, correspondientes a los espectros enmascarados de piano, bajo y batería en ese orden. Todo el resto (voces, guitarra y otros instrumentos) se obtiene restando esas tres salidas de la mezcla original.

Los pesos proceden del modelo `mvsep_mega_model_bs_roformer_53_stems_v1` de ZFTurbo y el equipo de MVSep, publicado bajo licencia MIT en Music-Source-Separation-Training v1.0.21. La exportación sigue el pipeline de elicwhite/bs-roformer-web, eliminando las cabezas de máscara de los demás stems. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Separación de fuentes musicales en tres stems: piano, bajo y batería.
- Obtención del residuo (voces, guitarra, otros) por resta de las tres salidas respecto a la mezcla.
- Ejecución en navegador mediante onnxruntime-web con backend WebGPU.
- Inferencia en fp16 para reducir el consumo de memoria y ancho de banda.
- Procesamiento por chunks de 4 segundos a 44,1 kHz en estéreo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de audio, no de texto).

## Casos de uso

- Descomposición de canciones en el navegador: la aplicación Keybed usa el modelo para separar piano, bajo y batería directamente en el cliente con WebGPU, sin enviar el audio a un servidor.
- Herramientas de práctica musical: un pianista o bajista puede aislar su instrumento de una mezcla para estudiar la parte, gracias a la salida dedicada de piano o bajo.
- Karaoke y eliminación de instrumentos: restando piano, bajo y batería de la mezcla se obtiene una pista con voces y guitarra que sirve como base para cantar.
- Educación musical y transcripción asistida: separar la batería o el bajo facilita la transcripción rítmica o de línea de bajo con herramientas posteriores.
- Producción de remixes y mashups: disponer de stems separados en el navegador permite reequilibrar o sustituir instrumentos sin salir de la aplicación web.
- Aplicaciones de audio sin backend: al ejecutarse en WebGPU, el modelo permite ofrecer separación de fuentes en aplicaciones estáticas o PWA sin coste de infraestructura de GPU.
- Prototipado e investigación: el grafo ONNX exportado sirve como referencia para integrar BS-RoFormer en pipelines de audio en otros entornos (Python, C++, navegador).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,1 GB y los pesos están en fp16, por lo que el consumo en memoria es reducido y compatible con GPUs integradas y discretas de gama media.
- GPU recomendadas: cualquier GPU con soporte WebGPU (Chrome, Edge, navegadores basados en Chromium); en servidor, GPUs con CUDA para onnxruntime.
- Cabe en GPU consumer: sí, al estar en fp16 y con un tamaño de repositorio de 0,1 GB.
- Opciones de despliegue: onnxruntime-web con WebGPU (objetivo principal), onnxruntime en Python/C++ para servidor o escritorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| BS-RoFormer MVSep Mega (este, 3 stems ONNX) | no disponible | chunks de 4 s a 44,1 kHz | MIT | Hugging Face (crsren) |
| BS-RoFormer MVSep Mega 53 stems (original) | no disponible | chunks de audio | MIT | Music-Source-Separation-Training v1.0.21 |
| Demucs (htdemucs) | no disponible | audio estéreo | MIT | Repositorio Meta / Hugging Face |

El modelo original de 53 stems ofrece muchas más salidas (todos los instrumentos) pero no está exportado a ONNX para navegador. Demucs es una alternativa ampliamente usada para separación en 4 stems (voces, batería, bajo, otros) con licencia MIT, pero no está orientada a WebGPU ni a la separación específica de piano.

## Limitaciones y advertencias

- Solo produce tres stems (piano, bajo, batería); el resto se obtiene por resta, lo que puede arrastrar artefactos de las máscaras.
- La STFT debe replicarse exactamente fuera del grafo (n_fft 2048, hop 512, Hann periódica, centrado reflejado); cualquier desviación degrada la calidad.
- Procesa chunks de 4 segundos, por lo que puede haber discontinuidades en las fronteras si no se aplica solapamiento y reconstrucción.
- No se han publicado métricas de calidad (SDR, SI-SDR) en la información disponible.
- Licencia MIT: permite uso comercial con atribución a ZFTurbo / MVSep.
- El modelo está pensado para WebGPU; en navegadores sin soporte WebGPU no funcionará el backend previsto.
- No hay información sobre sesgos del dataset de entrenamiento ni sobre el rendimiento en géneros musicales poco representados.

## Enlaces

- Hugging Face: https://huggingface.co/crsren/bs-roformer-mega-piano-bass-drums-onnx
- Repositorio original de pesos: https://github.com/ZFTurbo/Music-Source-Separation-Training/releases/tag/v1.0.21
- Confirmación de licencia: https://github.com/ZFTurbo/Music-Source-Separation-Training/issues/245
- Pipeline de exportación: https://github.com/elicwhite/bs-roformer-web
