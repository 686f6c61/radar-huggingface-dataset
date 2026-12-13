# Gaze-tovich-377/DanichAI60-v3-beta

## Resumen

DanichAI60-v3-beta es un proyecto de investigación de generación de vídeo publicado por el autor independiente Gaze-tovich-377 en Hugging Face. No es un modelo de difusión al uso: la propuesta es una arquitectura propia en la que cada fotograma se representa como una rejilla fija de 704×704 tokens direccionables, cada uno con cuatro parámetros semánticos (brillo, color base, desenfoque/nitidez y una corrección RGB dispersa). El modelo modifica esos parámetros en lugar de generar píxeles mediante ruido gaussiano, y la memoria de vídeo se direcciona como `[frame, y, x, token parameter]` con una capacidad implementada de 1.080 fotogramas.

El repositorio contiene únicamente resultados intermedios medidos: el códec neuronal propio y el modelo de layout espacial están validados sobre un conjunto de retención inmutable, mientras que el prior de escena (el componente que debería generar vídeo nuevo a partir de un código binario de 128 bits) sigue en fase piloto y sus dos primeros checkpoints fueron rechazados por incoherencia temporal. El autor declara explícitamente que el generador texto-a-vídeo final no está terminado y que la comprensión de prompts se aplaza hasta superar la "victory gate" definida en la model card.

Por tanto, la relevancia práctica actual es la de un artefacto de investigación reproducible (1,3 GB de pesos en PyTorch, con hashes SHA-256 publicados) más que la de un modelo desplegable en producción. Resulta interesante por su enfoque de códec tokenizado con velocidad de decodificación muy alta y por su política de actualización temporal con caché de fondo, pero no debe evaluarse como un generador de vídeo funcional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Propietaria: rejilla fija de tokens 704×704 con cuatro parámetros semánticos por token; códec neuronal, autoencoder de layout espacial (latente 176×176) y prior de escena sobre código binario discreto de 128 bits |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; memoria de vídeo implementada de 1.080 fotogramas con forma `[1080, 704, 704, 6]` |
| Tipos de cuantizacion | no disponible (pesos distribuidos en punto flotante PyTorch, `weights/*.pt`) |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`.pt`); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura abandona la difusión (explícitamente no usa Wan diffusion, MaskGIT ni ruido gaussiano de imagen) y tampoco emplea un decodificador de imagen externo. Cada fotograma es un campo fijo de 704×704 tokens inicialmente blancos; cada token tiene dirección `[y, x]` fija y cuatro parámetros semánticos: brillo entero 0..100, color base entero 0..14, desenfoque/nitidez entero 0..100 (0 nítido, 100 borroso) y una corrección RGB exacta y dispersa de tres canales uint8. La corrección se regulariza con zona muerta para evitar que se convierta en una copia RGB encubierta: sobre datos de códec excluidos, el 32,72 % de los canales de corrección son exactamente cero.

El diseño temporal es de actualización selectiva: se preserva el fotograma anterior y solo se modifican regiones marcadas como rojo (cambio obligatorio) y amarillo (vecinos que pueden cambiar para mantener bordes y movimiento), mientras el fondo verde permanece en caché salvo actualización remota solicitada. El controlador puede seleccionar regiones desconectadas. El códec se entrenó con tres vídeos de origen completamente excluidos como conjunto de retención (12 fotogramas completos de 704×704), y el modelo de layout se entrenó con 51 fuentes manteniendo esas tres excluidas. El prior de escena se entrenó con un discriminador de pares que aprende la distribución y relación temporal de fotogramas adyacentes reales; la versión v3 añade ciclado sobre la variedad de layout, emparejamiento de movimiento real y emparejamiento de gradiente espacial, junto con una búsqueda autónoma de 216 combinaciones de tamaño de código binario, anchura del modelo, tasa de aprendizaje y perfil de pérdidas, penalizando explícitamente el colapso estático. No se documentan número de tokens de entrenamiento, composición del dataset ni fases de RLHF o DPO.

## Capacidades

- Codificación y decodificación de vídeo a través de un códec neuronal propietario con cuatro parámetros semánticos por token.
- Reconstrucción de fotogramas completos de 704×704 con corrección RGB dispersa opcional.
- Modelado de layout espacial sobre latentes de 176×176 (versión v7 aceptada).
- Prior de escena piloto que predice pares de latentes de layout consecutivos a partir de un código binario discreto de 128 bits.
- Actualización temporal selectiva con caché de fondo y regiones de movimiento.
- Salida de vídeo 4K a 24 FPS CFR mediante sesiones CUDA/NVENC en paralelo (componente medido, no extremo a extremo).
- Generación texto-a-vídeo: no implementada todavía; la comprensión de prompts escena por escena está deliberadamente aplazada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en representaciones tokenizadas de vídeo: el repositorio permite descargar y verificar byte a byte los checkpoints del códec (`danich_four_parameter_codec_diverse_v5.pt`) y del autoencoder de layout (`danich_layout_ae_4x_v7.pt`) mediante los hashes SHA-256 publicados, lo que facilita reproducir las métricas de retención.
- Estudio de códecs neuronales de baja latencia: el códec alcanza 147,36 fotogramas completos por segundo con corrección RGB y 171,20 sin ella, cifras útiles para comparar frente a códecs neuronales convencionales en tareas de reconstrucción.
- Pipeline de transcodificación y escalado a 4K: la medición de tres sesiones CUDA/NVENC en paralelo convirtiendo un flujo de 12 FPS de fotogramas únicos en 4K CFR 24 FPS (321,48 FPS agregados, 7.200 fotogramas en 22,396 s) sirve como referencia para diseñar etapas de postprocesado y empaquetado.
- Benchmarking de modelos de layout espacial: las versiones v4 a v7 con métricas RGB L1, PSNR, Edge L1 y High-pass L1 sobre el mismo conjunto de retención permiten evaluar metodologías de selección de checkpoints con puertas inmutables.
- Docencia y divulgación sobre arquitecturas generativas alternativas a la difusión: el diseño de rejilla fija con parámetros semánticos y zona muerta en la corrección RGB es un caso didáctico concreto de regularización para evitar canales ocultos.
- Auditoría de fidelidad generativa: las métricas de coincidencias exactas, MAE al vecino más cercano, L1 temporal, L1 de aceleración, porcentaje de píxeles en movimiento y estabilidad de fondo de los priors v1 y v2 ofrecen un marco replicable para detectar copia de fotogramas de origen y colapso estático.

## Benchmarks y rendimiento

Códec propio sobre retención de tres vídeos excluidos (12 fotogramas completos de 704×704):

| Códec | RGB L1 ↓ | PSNR ↑ | Fotogramas completos/s ↑ |
|---|---:|---:|---:|
| brillo + color | 0,026478 | 29,363 dB | 172,16 |
| + nitidez | 0,022627 | 30,338 dB | 171,20 |
| + corrección RGB exacta dispersa | 0,007951 | 38,593 dB | 147,36 |

Modelo de layout espacial (51 fuentes de entrenamiento, tres excluidas):

| Modelo | RGB L1 ↓ | PSNR ↑ | Edge L1 ↓ | High-pass L1 ↓ |
|---|---:|---:|---:|---:|
| layout v4 | 0,016683 | 31,038 dB | 0,029034 | 0,010587 |
| layout v5 | 0,014975 | 31,870 dB | 0,027862 | 0,010248 |
| layout v6 | 0,013939 | 32,504 dB | 0,027073 | 0,010043 |
| layout v7 | 0,013315 | 32,918 dB | 0,026437 | 0,009849 |

Prior de escena piloto (checkpoints rechazados):

| Prior | Coincidencias exactas | MAE al origen más cercano | L1 temporal | L1 de aceleración | Píxeles en movimiento | Fondo estable |
|---|---:|---:|---:|---:|---:|---:|
| v1 | 0 | 40,958 | 42,986 | no disponible | no disponible | no disponible |
| v2 | 0 | 38,444 | 46,996 | 81,141 | 70,39 % | 7,93 % |

Velocidad de generación y salida 4K:

| Medición | Resultado |
|---|---:|
| Composición de layout 704×704, batch 16, RTX 5090 | 160,37 fotogramas/s |
| Fotogramas de salida 4K verificados | 7.200 |
| Tiempo de pared | 22,396 s |
| Throughput agregado 3840×2160 | 321,48 FPS |
| Requerido para una hora en cinco minutos | 288 FPS |
| Tiempo proyectado para una hora de salida 4K | 268,76 s (4:28,8) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni equivalentes de vídeo como VBench) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 1,3 GB, lo que sugiere que los checkpoints del códec y del layout caben holgadamente en GPUs de consumo, pero no se documenta el consumo real en inferencia.
- GPU recomendadas: el autor reporta mediciones en una RTX 5090 para la composición de layout a 704×704 con batch 16; no se especifican requisitos para otras GPU.
- Cabe en GPU de consumo: sí para los componentes publicados (códec y layout), a falta de cifras de VRAM; el prior de escena está en fase piloto y no se distribuye como componente validado.
- Opciones de despliegue: no disponible. No hay integración documentada con vLLM, llama.cpp, Ollama ni TGI; los pesos son ficheros `.pt` de PyTorch que requieren el código propio del autor, que la model card indica que se publicará junto con los pesos en la victory gate.
- Latencia y throughput: 147,36 fotogramas completos/s con corrección RGB y 171,20 sin ella en el códec; 160,37 fotogramas/s en composición de layout 704×704 con batch 16 en RTX 5090; 321,48 FPS agregados a 3840×2160 con tres sesiones CUDA/NVENC paralelas. Todas son mediciones de componentes, no de un pipeline completo generador-a-4K.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / resolución | Licencia | Estado |
|---|---|---|---|---|---|
| DanichAI60-v3-beta | Rejilla fija de tokens con códec neuronal propio | no disponible | 704×704, memoria de 1.080 fotogramas | AGPL-3.0 | Investigación; generador texto-a-vídeo no terminado |
| Wan (difusión de vídeo) | Difusión | no disponible en la información | no disponible | no disponible | Referenciado solo como enfoque descartado por el autor |
| MaskGIT | Generación enmascarada de tokens | no disponible en la información | no disponible | no disponible | Referenciado solo como enfoque descartado por el autor |

No se dispone de datos de rendimiento de alternativas en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa fiable. Las referencias a Wan y MaskGIT aparecen únicamente como enfoques que el autor declara no utilizar.

## Limitaciones y advertencias

- El generador texto-a-vídeo no está completo: la model card indica explícitamente que la página reporta resultados intermedios y no reclama un generador prompt-a-vídeo terminado.
- Los dos primeros checkpoints del prior de escena fueron rechazados por falta de coherencia temporal (L1 temporal de 42,986 y 46,996; fondo estable del 7,93 % en v2).
- Las métricas del códec validan el codificador/decodificador, no un generador de escenas independiente; el propio autor lo advierte.
- La velocidad de 160,37 fotogramas/s corresponde a una composición aprendida de secuencias de entrada, no a prueba de generación independiente de escenas.
- Las cifras de 4K son mediciones de componentes; falta una ejecución concurrente de una hora de generador a 4K antes de poder afirmar el objetivo de cinco minutos extremo a extremo.
- No hay datos publicados sobre sesgos, alucinación, cobertura de idiomas ni robustez, al no existir todavía componente de comprensión de prompts.
- La licencia AGPL-3.0 impone obligaciones copyleft fuertes: cualquier uso en red del software derivado exige publicar el código fuente correspondiente, lo que condiciona su integración en productos comerciales cerrados.
- No se han publicado benchmarks estándar ni comparaciones cuantitativas con otros modelos de vídeo.
- El repositorio registra 0 descargas y 0 likes, y no cuenta con validación externa de la comunidad.
- No se distribuye código de inferencia junto con los pesos en el momento de la consulta, solo los checkpoints con sus hashes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gaze-tovich-377/DanichAI60-v3-beta
- Pesos del códec: `weights/danich_four_parameter_codec_diverse_v5.pt` (SHA-256 incluido en la model card)
- Pesos del autoencoder de layout: `weights/danich_layout_ae_4x_v7.pt` (SHA-256 incluido en la model card)
- Paper, blog, repositorio de código y demos: no disponible en la información proporcionada.
