# LibraryofCelsus/Qwen4-35B-A3B-Omni-Input-mmproj

## Resumen

`Qwen4-35B-A3B-Omni-Input-mmproj` es un paquete de proyectores multimodales (ficheros `mmproj` en formato GGUF) desarrollado por LibraryofCelsus.com como complemento universal de entrada de visión y audio para el modelo base `Qwen/Qwen4-35B-A3B` de Alibaba Cloud. No es un modelo de lenguaje en si mismo, sino el adaptador que convierte representaciones de imagen y audio en tokens compatibles con el backbone, permitiendo inferencia multimodal en motores GGUF como `llama.cpp`, LM Studio o KoboldCpp.

El objetivo es practico: habilitar entrada de imagen y audio sobre cualquier cuantizacion GGUF de `Qwen4-35B-A3B` con un unico fichero de proyector, evitando la dependencia de runtimes multimodales externos. La revision `v2` actualiza el codificador de audio y el proyector con fine-tuning LLRD de 24 capas, SpecAugment, Q&A on-policy en modo dual y QAT a Q8_0, manteniendo los pesos de visión identicos bit a bit.

Por su tamaño (2120 MiB el proyector omni F16) y su compatibilidad con modos de generacion con y sin razonamiento, resulta relevante para equipos que desplieguan modelos Qwen4 en local con cuantizacion Q4_K_M en GPUs de consumo, aunque sigue siendo una version experimental en desarrollo activo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyector multimodal (mmproj) para modelo base Qwen4-35B-A3B; composicion interna no disponible |
| Parametros totales | No disponible (el alcance del recuento de parametros sin verificar no permite inferir tamaño de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible para el proyector; el ejemplo de uso emplea `-c 32768` |
| Tipos de cuantizacion | F16 (proyector omni y audio completo), Q8_0 (variante audio compacta); el backbone se distribuye aparte, p. ej. Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tres ficheros mmproj) |
| Tamaño del repositorio | 8.5 GB |

Ficheros incluidos:

| Fichero | Tamaño | Descripcion |
|---|---|---|
| `mmproj-Qwen4-35B-A3B-Omni-Input-F16.gguf` | 2120 MiB | Proyector universal Visión + Audio (`v2`), recomendado |
| `mmproj-Qwen4-35B-A3B-AuT-Audio-F16.gguf` | 1262 MiB | Proyector solo audio en F16 (`v2`) |
| `mmproj-Qwen4-35B-A3B-AuT-Audio-Q8_0.gguf` | 691 MiB | Proyector solo audio compacto Q8_0, ~46% menor (`v2`) |

## Arquitectura y entrenamiento

El modelo base declarado es `Qwen/Qwen4-35B-A3B`, que por su denominacion (`A3B`) corresponde a una arquitectura Mixture-of-Experts con aproximadamente 35.000 millones de parametros totales y 3.000 millones activos; los datos detallados de arquitectura del backbone no estan disponibles en la informacion proporcionada. El repositorio aporta unicamente los proyectores `mmproj` en GGUF, documentados como un adaptador de entrada universal de vision y audio para cualquier cuantizacion del backbone en motores libmtmd.

El proceso de entrenamiento descrito en la model card corresponde a la revision `v2`: fine-tuning con Layer-wise Learning Rate Decay (LLRD) de 24 capas sobre el codificador de audio y el proyector, aumento de datos SpecAugment, generacion de Q&A on-policy en modo dual (con y sin etiquetas think) y cuantizacion consciente del entrenamiento (QAT) a Q8_0. Los pesos de vision se mantuvieron identicos bit a bit respecto a `v1`. La model card no documenta el dataset empleado, el numero de tokens de entrenamiento ni el uso explicito de RLHF o DPO.

## Capacidades

- Generacion de texto derivada del backbone Qwen4-35B-A3B, con doble modo de generacion: razonamiento activado y desactivado (etiquetas think presentes o no).
- Entrada de imagen: vision integrada en el proyector omni F16, con pesos de vision sin cambios respecto a `v1`.
- Entrada de audio: reconocimiento de voz, preguntas habladas, efectos de sonido y audio ambiental.
- Soporte de tareas image-text-to-text y audio-text-to-text.
- Integracion nativa con `llama.cpp`, en concreto `llama-server` y `llama-mtmd-cli`.
- Compatibilidad declarada con LM Studio 2.86.1+, KoboldCpp 1.127.1+ y otros backends GGUF/libmtmd que implementen soporte para el modelo base Qwen4.
- Tool calling, function calling, agentes y razonamiento multi-paso: heredados del backbone, no documentados especificamente para el proyector en la informacion proporcionada.
- Idiomas: no disponibles.

## Casos de uso

- Transcripcion de voz en local: mediante `llama-mtmd-cli` con el proyector `AuT-Audio-F16` y el prompt `<__media__>` seguido del audio, el modelo transcribe el habla, aprovechando el fine-tuning v2 con SpecAugment para mayor robustez ante ruido.
- Asistente conversacional de voz: en `llama-server` con `--mmproj` omni y `-c 32768`, el modelo atiende preguntas habladas con contexto largo de 32768 tokens, adecuado para sesiones de atencion al cliente con historial extenso.
- Analisis mixto de imagen y audio: la variante omni F16 permite enviar capturas y clips en la misma sesion, por ejemplo diagnostico de fallos de interfaz con grabacion de voz del usuario.
- Documentacion accesible: toma de imagenes de pantalla o fotos con narracion de audio para generar descripciones en texto con un modelo Qwen4 cuantizado en Q4_K_M.
- Recepcion de archivos de audio en pipelines internos: solo audio con la variante Q8_0 (691 MiB) reduce el coste de memoria al anadir transcripcion y Q&A hablado a entornos con GPU limitada.
- Clasificacion de sonidos ambientales: uso del proyector omni para etiquetar clips con efectos de sonido o audio de entorno, integrable en un servidor llama.cpp existente.
- Prototipado en escritorio con LM Studio o KoboldCpp: carga del mmproj junto con la cuantizacion GGUF del backbone para pruebas de accesibilidad e interfaz sin infraestructura adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM del proyector: 2,1 GB (omni F16), 1,26 GB (audio F16) o 691 MiB (audio Q8_0), a los que se suma el backbone Qwen4-35B-A3B cuantizado (por ejemplo, Q4_K_M se reparte en dos ficheros segun el ejemplo de arranque; el tamaño total del backbone no esta detallado en la informacion proporcionada).
- El tamaño del repositorio es de 8,5 GB, por lo que el proyector omni F16 cabe holgadamente en tarjetas consumer como RTX 4090 (24 GB) si se suma a una cuantizacion reducida del backbone; no hay datos concretos de la variante que cabe en GPUs de 16 GB o menos.
- GPUs recomendadas: no disponible.
- Opciones de despliegue: `llama-server` y `llama-mtmd-cli` de `llama.cpp` (comandos en la model card con `-ngl 99` y `-c 32768`), LM Studio 2.86.1+, KoboldCpp 1.127.1+ y otros backends libmtmd con soporte para Qwen4.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La model card cita `Qwen/Qwen4-35B-A3B` como backbone y `Qwen/Qwen3-Omni-30B-A3B-Instruct` como modelo de referencia para los componentes de audio, pero no se aportan datos comparativos de parametros, contexto ni rendimiento de esas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Version experimental: la propia model card indica que se trata de un lanzamiento experimental con mejoras en curso, por lo que el comportamiento puede cambiar entre revisiones.
- No es un modelo autonomo: requiere descargar por separado el backbone `Qwen/Qwen4-35B-A3B` en GGUF y emparejarlo en el motor libmtmd.
- Idiomas no documentados: la ficha de Hugging Face marca los idiomas como no disponibles, por lo que no hay verificacion publicada de cobertura multilingue del proyector de audio.
- Riesgo de alucinacion y sesgos: inherentes al backbone Qwen4; la informacion proporcionada no documenta evaluaciones especificas de sesgo o alucinacion para este proyector.
- Compatibilidad condicionada: los backends deben soportar el modelo base Qwen4; LM Studio y KoboldCpp lo hacen a partir de las versiones 2.86.1 y 1.127.1 respectivamente.
- Licencia: Apache 2.0 tanto para el proyector como para los modelos base citados (Qwen4-35B-A3B y Qwen3-Omni-30B-A3B-Instruct), por lo que el uso comercial esta permitido con atribucion.
- Parametros sin verificar: la informacion advierte de que el recuento de parametros no esta verificado, por lo que no se deben extraer conclusiones de tamaño de pesos ni de VRAM a partir de la denominacion `35B-A3B`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LibraryofCelsus/Qwen4-35B-A3B-Omni-Input-mmproj
- Licencia: https://huggingface.co/LibraryofCelsus/Qwen4-35B-A3B-Omni-Input-mmproj/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo de referencia de audio: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Sitio del autor: https://LibraryofCelsus.com
