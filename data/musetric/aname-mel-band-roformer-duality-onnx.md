# musetric/aname-mel-band-roformer-duality-onnx

## Resumen

`musetric/aname-mel-band-roformer-duality-onnx` es una exportación a ONNX del modelo de separación de fuentes `Aname-Tommy/Mel-Band-Roformer_Duality`, un Mel-Band RoFormer orientado a separar voces e instrumental en pistas musicales. Lo publica el proyecto `musetric` para su runtime `packages/ai`, que ejecuta inferencia en el navegador mediante `onnxruntime-web` sobre WebGPU, tanto en GPU de escritorio como en GPU móvil.

A diferencia de un checkpoint de PyTorch listo para usar, este repositorio contiene únicamente el núcleo de red neuronal: recibe una representación STFT precalculada por el host y devuelve máscaras complejas por bin de frecuencia. La STFT, la iSTFT, el troceado en ventanas y el empaquetado complejo se ejecutan en el host (WGSL y FFT en el navegador). El grafo incluye las tablas de gather y promedio de bandas mel, de modo que no hacen falta ficheros auxiliares de tablas.

El repositorio pesa aproximadamente 0,5 GB y se distribuye bajo licencia Apache-2.0, la misma que los pesos originales. Según la model card, `musetric` ya no ejecuta este núcleo en producción: desde el PR `musetric/musetric#1141` utiliza un modelo destilado a partir de él, `musetric/mel-band-roformer-duality-kara2-student-onnx`. Este repositorio se mantiene para las builds que lo fijan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mel-Band RoFormer (transformer con atención por bandas mel) |
| Parametros totales | no disponible (pesos fp16 de 456.274.828 B en `.onnx.data`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana temporal fija T = 1100 frames (~11 s a 44,1 kHz, hop 441) |
| Tipos de cuantizacion | fp16 en pesos, fp32 en entradas y salidas del grafo |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset `ai.onnx` 23, IR 10), ficheros `duality_core_t1100.onnx` y `duality_core_t1100.onnx.data` |

## Arquitectura y entrenamiento

El modelo es un Mel-Band RoFormer: un transformer que opera sobre una representación STFT y aplica atención sobre bandas mel, con una cabeza de máscaras que produce máscaras complejas por bin de frecuencia. La exportación ONNX conserva el transformer y la cabeza de máscaras, con las tablas de gather y promedio de bandas mel incrustadas en el grafo. La firma es `stft_repr` (float32, `[1, 2050, T, 2]`) como entrada y `masks` (float32, `[1, 2050, T, 2]`) como salida, con T = 1100.

La model card documenta varias decisiones de implementación relevantes para la estabilidad numérica en WebGPU. La atención se divide por el eje de consultas en bloques de 128 filas para reducir el tensor de scores por capa de `[60, 8, T, T]` a `[15, 8, 128, T]`, lo que baja el pico de 1110 MiB a 64,5 MiB en fp16 y evita el límite de 256 MiB de los storage buffers en móvil. Las RMSNorm usan el operador fusionado `ai.onnx::RMSNormalization` en fp16 con `epsilon = 1e-9`, acumulando la suma de cuadrados en f32 dentro del shader. El band split se ejecuta en fp32 porque las GPU Adreno leen los subnormales fp16 (por debajo de 6,1e-5) como cero, y entre el 12 y el 18 % de los valores de una STFT musical caen en ese rango; con el band split en fp32, la distancia respecto al proveedor CPU de onnxruntime pasa de 20-25 dB a 38-42 dB en Adreno 660 y 750.

Los datos de entrenamiento de los pesos originales no están documentados en la model card. El modelo upstream se ajustó con fragmentos de 15 s, mientras que esta exportación usa una ventana estática de T = 1100 frames, redondeada a múltiplo de cuatro. No se detalla si hubo RLHF, DPO u otras fases de ajuste.

## Capacidades

- Separación de voces e instrumental (source separation) a partir de una representación STFT precalculada.
- Inferencia en cliente y en el borde mediante WebGPU con `onnxruntime-web`, en GPU de escritorio y móvil.
- Salida de máscaras complejas por bin, ya agregadas y promediadas desde las bandas mel, listas para aplicarse sobre la STFT del host.
- Ejecución sin ficheros auxiliares de tablas: las tablas de bandas mel están incrustadas en el grafo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de audio.
- No es un checkpoint de PyTorch reutilizable en otros frameworks de entrenamiento; es una exportación solo de inferencia.

## Casos de uso

- Karaoke en el navegador: el host captura o carga una pista, calcula la STFT por ventanas de ~11 s, ejecuta el núcleo en WebGPU y aplica las máscaras para reconstruir la pista instrumental con iSTFT, todo sin subir el audio a un servidor.
- Edición de audio en aplicaciones web: separar voces de una mezcla para aplicar procesado (compresión, reverb, corrección tonal) solo a la pista vocal dentro de un editor basado en navegador.
- Muestreo y remezcla: extraer la pista vocal de un tema para construir bases de samples o remezclas, aprovechando que el modelo devuelve máscaras aplicables a la STFT original.
- Procesado en el borde en dispositivos móviles: al estar empaquetado para WebGPU con bloques de atención de 128 filas y band split en fp32, es adecuado para GPUs Adreno y Mali donde un transformer completo no cabría en memoria.
- Pipeline de audio en dos etapas: usar este núcleo como primera etapa de separación y encadenar después un modelo de transcripción o de análisis tonal sobre la pista vocal aislada.
- Evaluación y benchmarking de separación en cliente: permite medir calidad (por ejemplo, SDR frente al proveedor CPU de onnxruntime) y latencia en distintos adaptadores WebGPU sin infraestructura de servidor.
- Reproducción de builds fijadas: proyectos que necesitan una versión concreta del núcleo de separación pueden fijar este repositorio aunque `musetric` haya migrado al modelo estudiante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye mediciones de fidelidad numérica del band split en fp32 frente al proveedor CPU de onnxruntime: 20-25 dB de distancia en Adreno 660 y 750 antes del cambio, y 38-42 dB después, frente a 38-42 dB en escritorio. No hay cifras de SDR, SIR ni SAR del modelo.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 456.274.828 B (~435 MiB) en fp16; el grafo ONNX añade 7,3 MB. El pico de activaciones depende de la ventana y del troceado de atención; la model card cita 64,5 MiB para el tensor de scores por capa con el esquema de bloques de 128 filas, y 387 MiB si se usara un bloque RMSNorm en fp32.
- GPU recomendadas: cualquier adaptador con soporte WebGPU; la model card menciona GPU de escritorio y GPU móviles (Adreno 660 y 750 como referencia de pruebas).
- Cabe en GPU de consumo: sí, el tamaño de pesos (~435 MiB) es compatible con GPU de consumo con WebGPU; no se detallan modelos concretos como RTX 4090 o similares.
- Opciones de despliegue: `onnxruntime-web` con proveedor WebGPU (uso previsto), y proveedor CPU de onnxruntime para comparación o respaldo. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La model card indica que las mediciones de tiempos se hicieron sobre el núcleo vocal anterior (`musetric/vocal-separation-roformer-onnx`), con la misma forma de tensores, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Ventana | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `musetric/aname-mel-band-roformer-duality-onnx` (este) | Mel-Band RoFormer, ONNX fp16, WebGPU | T = 1100 (~11 s) | Apache-2.0 | Hugging Face, ~0,5 GB | Núcleo de red; requiere host para STFT/iSTFT |
| `Aname-Tommy/Mel-Band-Roformer_Duality` | Mel-Band RoFormer, pesos originales | Ajustado con fragmentos de 15 s | Apache-2.0 | Hugging Face | Modelo base del que deriva esta exportación |
| `musetric/mel-band-roformer-duality-kara2-student-onnx` | Estudiante destilado, ONNX | no disponible | no disponible | Hugging Face | Sustituye a este núcleo en `musetric` desde el PR #1141 |
| `musetric/vocal-separation-roformer-onnx` | RoFormer vocal, ONNX | Misma forma de tensores | no disponible | Hugging Face | Núcleo anterior; usado para medir tiempos de esta exportación |

No se dispone de datos de parámetros ni de rendimiento de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Ventana temporal fija de T = 1100 frames (~11 s), redondeada a múltiplo de cuatro; el modelo upstream se ajustó con fragmentos de 15 s, por lo que la ventana es más corta que la de entrenamiento.
- No es un checkpoint de PyTorch utilizable directamente: sin un host que calcule la STFT, aplique las máscaras y ejecute la iSTFT, el modelo no produce audio.
- La procedencia de los datos de entrenamiento de los pesos originales no está documentada, lo que dificulta evaluar sesgos y riesgos de derechos sobre el material de entrenamiento.
- La exportación es solo de inferencia; no sirve para reentrenar ni para integrarse en otros frameworks de entrenamiento.
- El band split en fp32 es necesario para evitar errores en GPU Adreno; ejecuciones en fp16 completo en esos adaptadores degradan la calidad de las máscaras entre 20 y 25 dB.
- El uso de `epsilon = 1e-9` en las RMSNorm fp16 evita NaN en filas con valores muy pequeños (bordes de STFT con padding, tramas silenciosas, características de banda muerta); cambiar ese valor puede reintroducir inestabilidad numérica.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones de los pesos upstream y del material de entrenamiento no documentado.
- El proyecto ya no usa este núcleo en producción; quien lo adopte debe asumir que no recibirá mejoras y que la alternativa activa es el modelo estudiante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/musetric/aname-mel-band-roformer-duality-onnx
- Modelo base: https://huggingface.co/Aname-Tommy/Mel-Band-Roformer_Duality
- Modelo estudiante sustituto: https://huggingface.co/musetric/mel-band-roformer-duality-kara2-student-onnx
- Núcleo vocal anterior: https://huggingface.co/musetric/vocal-separation-roformer-onnx
- Repositorio `musetric`: https://github.com/musetric/musetric
- PR de migración al estudiante: https://github.com/musetric/musetric/pull/1141
- Issue sobre precisión en Adreno: https://github.com/musetric/musetric/issues/971
- Paper de referencia (arXiv:2310.01809): https://arxiv.org/abs/2310.01809
