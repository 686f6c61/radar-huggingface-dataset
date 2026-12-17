# Lucasgitguy-co/LvW-Stems

## Resumen

LvW-Stems es un modelo de separación de fuentes musicales (music source separation) desarrollado por Lucasgitguy-co que divide audio estéreo en cuatro pistas: voces, batería, bajo y otros. Se distribuye en formato ONNX y está diseñado para ejecutarse en el navegador mediante WebGPU, lo que permite separar pistas de música sin enviar el audio a un servidor. El modelo tiene 9.497.472 parámetros aprendidos y se entrenó desde cero sobre 3,295 horas de extractos de 992 grabaciones distintas de Free Music Archive (FMA), usando pseudo-etiquetas generadas por Spleeter 4stems.

La relevancia del modelo es fundamentalmente técnica: demuestra un pipeline completo de separación de fuentes en el cliente (navegador) con WebGPU, con un factor de tiempo real de 0,086 en un Apple M4 (180 segundos de audio procesados en 15,54 segundos). Sin embargo, el propio autor advierte que el modelo no supera el umbral de calidad de separación en ninguna de las cuatro pistas, con un SDR medio de 2,55 dB frente a los 8,38 dB de htdemucs. Debe considerarse un separador experimental, no una alternativa de producción a Demucs o Spleeter.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red band-split con 7 bloques de convolución temporal y softmax por bin sobre 4 stems |
| Parametros totales | 9.497.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | No aplica (procesamiento por chunks de 256 frames con 32 frames de contexto a cada lado) |
| Tipos de cuantizacion | fp16 e int8 (ambos en ONNX, entradas y salidas float32) |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (lvw-stems-fp16.onnx: 19.014.539 bytes; lvw-stems-int8.onnx: 9.629.674 bytes) |

## Arquitectura y entrenamiento

La red es un band-split network que agrupa 1.024 bins de frecuencia en 32 bandas y aplica 7 bloques de convolución temporal que comparten información entre bandas. Predice un softmax sobre los cuatro stems en cada bin, retiene la fase de la mezcla y extiende la máscara media de cada frame por encima de 11,025 kHz. Esta decisión limita la precisión de separación en instrumentos solapados y en frecuencias altas. La interfaz espera audio estéreo a 44.100 Hz, ventana Hann periódica de 4.096 muestras, hop de 1.024 y FFT directa sin escalar; las características de entrada son la media y la diferencia absoluta de los logaritmos de magnitud de ambos canales, con forma `[1, 256, 1024, 2]`, y la salida es `[1, 256, 1024, 4]` en orden vocals, drums, bass, other.

El entrenamiento se realizó desde cero durante 6.000 pasos de AdamW sobre un Apple M4, con la menor pérdida de validación en el paso 5.500. Los datos fueron 3,295 horas de extractos de 992 grabaciones distintas de FMA (899 con licencia CC BY y 93 con CC0), más 32 grabaciones reservadas para selección de checkpoint. Las pseudo-etiquetas provinieron de Spleeter 4stems (MIT según sus autores; conversión ONNX Apache-2.0), con objetivos de máscaras de ratio de magnitud al cuadrado combinadas entre canales usando la energía de la mezcla. No se usó audio de MUSDB18-HQ para entrenamiento ni selección de checkpoint, solo para evaluación. Tampoco se usaron salidas de Demucs en el entrenamiento del estudiante.

## Capacidades

- Separación de audio estéreo en cuatro stems: voces, batería, bajo y otros.
- Inferencia en navegador mediante WebGPU, con worker dedicado reutilizable entre reproductor portátil y altavoz.
- Procesamiento por chunks con solapamiento y reconstrucción mediante overlap-add con ventana Hann normalizada.
- Retención de la fase de la mezcla original (no se predice fase).
- Ejecución en CPU como fallback (deshabilitado en las pruebas de rendimiento).
- Integración con el proyecto stem-player (PR 32) para reproducción con seeking sobre las pistas separadas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de texto).

## Casos de uso

- **Separación de pistas en el navegador para karaoke o práctica musical**: el modelo se ejecuta íntegramente en el cliente con WebGPU, de modo que el usuario puede subir una canción y obtener la pista de voces o la instrumental sin enviar el audio a un servidor. Es adecuado por su factor de tiempo real de 0,086 en Apple M4 y su tamaño reducido (19 MB en fp16).
- **Reproductor web con control de stems (stem-player)**: la integración con stem-player usa el mismo worker para el reproductor portátil y el altavoz, permitiendo silenciar o aislar stems durante la reproducción. El modelo retiene las pistas terminadas para permitir seeking.
- **Prototipado de pipelines de audio-to-audio en ONNX Runtime**: al distribuirse como ONNX con entradas y salidas float32, se puede integrar en aplicaciones Python o JavaScript sin dependencias de PyTorch. Útil para validar arquitecturas band-split y flujos de cuantización fp16/int8.
- **Educación y demostraciones de separación de fuentes**: el modelo sirve para ilustrar conceptos de máscaras de ratio, band-split networks y cuantización en un caso real con métricas publicadas (SDR por stem en MUSDB18-HQ).
- **Evaluación comparativa de cuantización**: el autor publica el error absoluto medio de máscara en CPU y WebGPU para fp16 e int8 (por ejemplo, 0,0000524 en CPU para fp16 frente a 0,0010162 para int8), lo que permite estudiar el impacto de la cuantización en un modelo de audio real.
- **Procesamiento offline en dispositivos con recursos limitados**: con 9,6 MB en int8 y sin necesidad de GPU dedicada, puede ejecutarse en equipos modestos para tareas no críticas donde la calidad de separación no sea el requisito principal.

## Benchmarks y rendimiento

El autor publica SDR medio de pista completa en estéreo (dB) sobre las 50 canciones de test de MUSDB18-HQ, con un margen permitido de 2,00 dB por stem:

| Stem | htdemucs | LvW-Stems fp16 | Diferencia |
|---|---:|---:|---:|
| Vocals | 8,70 | 2,72 | 5,98 |
| Drums | 9,94 | 3,53 | 6,41 |
| Bass | 8,71 | 2,05 | 6,66 |
| Other | 6,19 | 1,91 | 4,28 |
| Mean | 8,38 | 2,55 | 5,83 |

El modelo no supera el umbral de calidad en ninguno de los cuatro stems. El baseline htdemucs usó el checkpoint 955717e8, sin desplazamientos aleatorios y con 25% de solapamiento; el estudiante se ejecutó con ONNX Runtime en CPU para esta prueba.

Rendimiento en WebGPU: en Playwright Chromium 160.0.8195.19 sobre Apple M4 con 16 GB de memoria, el modelo separó 180 segundos de la pista 614 de FMA en 15,54 segundos, con un factor de tiempo real de 0,086 frente a un límite de 0,5. El tiempo incluye arranque del worker, carga local de pesos fp16, inicialización del modelo, transformadas, inferencia y reconstrucción estéreo; excluye descarga por internet, decodificación de audio y almacenamiento de la librería. El fallback a CPU estaba deshabilitado.

Prueba nula: al desplazar la rejilla de chunks 65.536 muestras, ambos canales de cada stem coincidieron muestra a muestra en ventanas de 4.096 muestras alrededor de las 40 uniones. El error absoluto máximo entre la suma de stems y la mezcla fue de 1,86e-7. No hubo panel de escucha.

Error absoluto medio de máscara (mismo extracto de 256 frames de FMA y checkpoint PyTorch original):

| Archivo ONNX | Bytes | Error en CPU | Error en WebGPU |
|---|---:|---:|---:|
| lvw-stems-fp16.onnx | 19.014.539 | 0,0000524 | 0,0004505 |
| lvw-stems-int8.onnx | 9.629.674 | 0,0010162 | 0,0008997 |

Solo fp16 se probó en el split completo de MUSDB18-HQ y se cronometró en el reproductor.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo pesa 19 MB en fp16 y 9,6 MB en int8, por lo que la huella de memoria es mínima.
- GPU recomendadas: el autor solo reporta pruebas en Apple M4 con 16 GB de memoria usando WebGPU. No se publican resultados en A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: sí, por tamaño (menos de 20 MB) y por ejecutarse en WebGPU en un chip Apple M4; no se detallan otras GPU de consumo.
- Opciones de despliegue: ONNX Runtime (CPU y WebGPU), navegador Chromium con WebGPU, worker dedicado del proyecto stem-player. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de audio).
- Latencia y throughput: 15,54 segundos para 180 segundos de audio en Apple M4 con WebGPU (RTF 0,086). No se publican cifras de throughput en CPU ni en otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Stems | SDR medio (MUSDB18-HQ) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LvW-Stems | 9.497.472 | 4 | 2,55 dB | MIT | ONNX en Hugging Face, repo GitHub |
| htdemucs (baseline) | no disponible | 4 | 8,38 dB | Código MIT; pesos restringidos a uso científico | Repo facebookresearch/demucs |
| Spleeter 4stems | no disponible | 4 | no disponible en la información | MIT según autores; conversión ONNX Apache-2.0 | Hugging Face (Best-Practice/spleeter-4stems-onnx) |

Spleeter se usó como fuente de pseudo-etiquetas, no como baseline de evaluación. No se publican comparativas con otros separadores (por ejemplo, Open-Unmix o Demucs v4 completo) en la información disponible.

## Limitaciones y advertencias

- El modelo falla el umbral de calidad de separación en los cuatro stems; el propio autor lo describe como separador experimental.
- Se espera fuga entre instrumentos, especialmente entre bajo y batería.
- La máscara media se extiende por encima de 11,025 kHz, lo que limita la separación de instrumentos solapados y de frecuencias altas.
- No se predice fase: se retiene la fase de la mezcla, lo que puede introducir artefactos en la reconstrucción.
- No hubo panel de escucha; la validación de fronteras entre chunks es numérica (error máximo 1,86e-7), no perceptual.
- El SDR se midió solo con fp16 en el split completo; int8 solo se evaluó en un extracto de 256 frames.
- Los datos de entrenamiento provienen de FMA con licencias CC BY y CC0, pero las pseudo-etiquetas dependen de Spleeter, cuyas salidas heredan las limitaciones del profesor.
- MUSDB18-HQ está restringido a investigación educativa y no comercial; se usó solo para evaluación.
- Los pesos de htdemucs están restringidos por su mantenedor a uso científico; no se usaron salidas de Demucs en el entrenamiento.
- La licencia MIT del modelo no exime de cumplir las licencias de los datos y herramientas de terceros usados en el pipeline.
- No se dispone de información sobre sesgos, idiomas (no aplica) ni comportamiento en otros idiomas o dominios musicales distintos de FMA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-Stems
- Pesos fp16: https://huggingface.co/Lucasgitguy-co/LvW-Stems/resolve/main/lvw-stems-fp16.onnx
- Pesos int8: https://huggingface.co/Lucasgitguy-co/LvW-Stems/resolve/main/lvw-stems-int8.onnx
- Repositorio fuente: https://github.com/Gitguy268/LvW-Stems
- Integración en stem-player (PR 32): https://github.com/Gitguy268/stem-player/pull/32
- Spleeter 4stems (paper): https://doi.org/10.21105/joss.02154
- Conversión ONNX de Spleeter: https://huggingface.co/Best-Practice/spleeter-4stems-onnx
- Free Music Archive: https://github.com/mdeff/fma
- MUSDB18-HQ: https://doi.org/10.5281/zenodo.3338373
- htdemucs (issue de licencia): https://github.com/facebookresearch/demucs/issues/327
