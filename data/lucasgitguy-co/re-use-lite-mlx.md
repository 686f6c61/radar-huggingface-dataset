# Lucasgitguy-co/RE-USE-Lite-MLX

## Resumen

RE-USE Lite MLX es una versión destilada, no oficial, del modelo de mejora de voz NVIDIA NemotronLabs RE-USE, adaptada para ejecutarse sobre Apple Silicon mediante la librería mlx-audio. El modelo original es un sistema universal de realce de habla que corrige ruido, reverberación, clipping y pérdida de ancho de banda en entradas de 8 a 48 kHz. El estudiante conserva el encoder y los dos decodificadores del profesor, pero reduce los 30 bloques TFMamba a solo 4, lo que da un total de 2.382.659 parámetros frente a los 9.607.747 del modelo docente (4,0x más pequeño).

El autor publica el modelo con una compuerta de calidad fallida de forma explícita: el estudiante es 5,51x más rápido a 16 kHz, pero pierde calidad frente al profesor, especialmente en el conjunto degradado con reverberación, filtrado paso bajo y clipping (PESQ 0,783 del profesor). Se distribuye tal cual para inspección, no para producción de alta calidad.

La relevancia actual reside en su tamaño reducido y su soporte nativo para MLX en Apple Silicon, lo que permite ejecutar realce de voz en hardware de consumo con un coste computacional muy bajo, a cambio de una merma de calidad medible y documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder + decodificadores del profesor con 4 bloques TFMamba (Mamba) de los 30 originales |
| Parametros totales | 2.382.659 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa audio en fragmentos de 5 s por defecto; chunk_seconds=None para una pasada completa) |
| Tipos de cuantizacion | Float32 (pesos en safetensors); existen variantes GGUF f32 y f16 en otro repositorio |
| Idiomas soportados | Inglés (en) |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (MLX); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mejora de voz basada en Mamba: reutiliza el encoder y ambos decodificadores del profesor NVIDIA NemotronLabs RE-USE y conserva únicamente 4 de sus 30 bloques TFMamba, seleccionados de forma equiespaciada. La destilación se realizó sobre salidas del profesor generadas a partir de dos recortes aleatorios de 24.000 muestras por clip de entrenamiento del dataset VoiceBank-DEMAND, a 8, 16, 24 y 48 kHz, con reverberación sintética, filtrado paso bajo y clipping añadidos.

La función de pérdida combina términos de magnitud estilo SEMamba, fase anti-wrapped, complejo, tiempo y consistencia contra el profesor, más un 0,3x de los mismos términos contra habla limpia donde es válido. Se entrenó con AdamW y schedule coseno en una GPU NVIDIA L4 en Modal. Los pesos se mantienen en float32 porque el modelo es pequeño y el escaneo de Mamba es sensible a la precisión.

## Capacidades

- Realce de voz universal: eliminación de ruido, desreverberación, declipping y extensión de ancho de banda.
- Procesamiento de audio de entrada entre 8 y 48 kHz; calidad medida oficialmente a 8 y 16 kHz.
- Salida audio-a-audio (pipeline audio-to-audio).
- Procesamiento por fragmentos de 5 segundos por defecto, con opción de una sola pasada para el audio completo.
- Ejecución en Apple Silicon mediante MLX (mlx-audio 0.6.6).
- No soporta tool calling, agentes, visión ni otras capacidades multimodales.
- Solo inglés; no se ha evaluado en otros idiomas, canto ni grabaciones de campo muy ruidosas.

## Casos de uso

- Limpieza de grabaciones de voz para podcasts o reuniones: el modelo elimina ruido de fondo y reverberación en audio de 16 kHz, adecuado para contenido hablado en inglés grabado en entornos domésticos.
- Preprocesado de audio para pipelines de ASR: al mejorar la relación señal-ruido (SI-SDR de 8,4 a 18,4 dB en VoiceBank-DEMAND), puede aumentar la precisión de sistemas de reconocimiento automático posteriores.
- Restauración de archivos de audio comprimidos o con ancho de banda limitado: la extensión de ancho de banda permite reconstruir frecuencias altas perdidas en grabaciones telefónicas o de baja calidad.
- Corrección de clipping en grabaciones saturadas: el modelo declippea señales distorsionadas por saturación, útil en archivística y recuperación de material antiguo.
- Prototipado en Apple Silicon: gracias a su tamaño de 2,38 M de parámetros y su ejecución en MLX, permite experimentar con realce de voz en un Mac sin GPU dedicada.
- Evaluación educativa de técnicas de destilación: el repositorio documenta métricas completas frente al profesor, lo que lo convierte en un caso de estudio de compresión de modelos de audio.
- Procesamiento por lotes offline: al ser un modelo bidireccional no apto para streaming, encaja en tareas de postproducción donde el audio completo está disponible.

## Benchmarks y rendimiento

Resultados publicados por el autor (VoiceBank-DEMAND test, comparación con profesor de 30 bloques):

| Conjunto | Métrica | Ruidoso | Profesor (30 bloques) | RE-USE Lite | Ratio |
|---|---|---:|---:|---:|---:|
| VBD test, 16 kHz | PESQ WB | 1,971 | 3,083 | 2,822 | 0,915 |
| VBD test, 16 kHz | ESTOI | 0,787 | 0,890 | 0,865 | 0,972 |
| VBD test, 16 kHz | SI-SDR (dB) | 8,445 | 19,152 | 18,425 | 0,962 |
| VBD test, 16 kHz | DNSMOS OVRL | 2,697 | 3,291 | 3,227 | 0,980 |
| VBD test, 8 kHz | PESQ NB | 2,946 | 3,907 | 3,668 | 0,939 |
| VBD test, 8 kHz | ESTOI | 0,786 | 0,887 | 0,862 | 0,972 |
| VBD test, 8 kHz | SI-SDR (dB) | 8,443 | 19,086 | 18,493 | 0,969 |
| Degradado (reverb/low-pass/clipping) | PESQ WB | 1,392 | 2,546 | 1,994 | 0,783 |
| Degradado | ESTOI | 0,471 | 0,811 | 0,708 | 0,873 |
| Degradado | SI-SDR (dB) | -7,794 | 3,860 | 0,537 | 0,139 |
| Degradado | DNSMOS OVRL | 1,913 | 3,289 | 3,109 | 0,945 |

Velocidad: 5,51x más rápido a 16 kHz, 6,33x a 8 kHz y 12,43x en el conjunto degradado (PyTorch, Apple M4 GPU). Consistencia entre formatos respecto a PyTorch en CPU (SI-SDR): mlx 51,1 dB peor archivo / 66,9 dB media; gguf-f32 61,6 / 70,9 dB; gguf-f16 58,6 / 63,2 dB; navegador 59,5 / 69,1 dB.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en float32 dado el tamaño de 2,38 M de parámetros; cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: Apple Silicon (M1 en adelante) para la variante MLX; NVIDIA L4 o superior para la variante PyTorch; cualquier GPU con más de 1 GB de VRAM.
- Cabe en GPU de consumo: sí, en todas las RTX y en Apple Silicon.
- Opciones de despliegue: mlx-audio 0.6.6 (MLX), PyTorch (safetensors), GGUF mediante audio.cpp y WebGPU en navegador.
- Latencia y throughput: 5,51x más rápido que el profesor a 16 kHz en Apple M4; no se publican cifras absolutas de latencia por archivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / audio | Calidad (PESQ WB 16 kHz) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| RE-USE Lite MLX | 2,38 M | 8-48 kHz, offline | 2,822 | openmdw-1.1 | Hugging Face (MLX, PyTorch, GGUF, WebGPU) |
| NVIDIA NemotronLabs RE-USE (profesor) | 9,61 M | 8-48 kHz, offline | 3,083 | no disponible en la información | Hugging Face (nvidia) |
| Modelos SEMamba / MP-SENet | no disponible | 16 kHz típicamente | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Compuerta de calidad fallida declarada por el autor: PESQ 0,915 en vbd16, 0,939 en vbd8 y 0,783 en el conjunto degradado, por debajo del umbral del 95 % fijado antes del entrenamiento.
- Pérdida severa en el conjunto degradado: SI-SDR de 0,537 dB frente a 3,860 dB del profesor (ratio 0,139).
- Solo entrenado y evaluado en inglés (VoiceBank-DEMAND, habla leída); otros idiomas, canto y grabaciones de campo muy ruidosas están menos probados.
- Modelo bidireccional offline: no apto para streaming en tiempo real; puede suprimir hablantes solapados.
- Riesgo de artefactos y alucinaciones acústicas en señales muy degradadas, dado el bajo rendimiento en el conjunto con reverberación y clipping.
- Licencia openmdw-1.1: verificar los términos antes de uso comercial; el autor no está afiliado ni respaldado por NVIDIA.
- Los datos de velocidad proceden del port PyTorch con Mamba puro en PyTorch (sin mamba_ssm CUDA), por lo que pueden no reflejar el rendimiento en MLX.
- Repositorio con 42 descargas y 0 likes: ecosistema muy limitado, sin validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/RE-USE-Lite-MLX
- Versión PyTorch: https://huggingface.co/Lucasgitguy-co/RE-USE-Lite
- Versión GGUF: https://huggingface.co/Lucasgitguy-co/RE-USE-Lite-GGUF
- Demo WebGPU: https://lucasgitguy-co-re-use-lite-web.static.hf.space/
- Space de la demo: https://huggingface.co/spaces/Lucasgitguy-co/RE-USE-Lite-web
- Modelo profesor: https://huggingface.co/nvidia/NVIDIA-NemotronLabs-RE-USE
- Código de entrenamiento: https://github.com/Gitguy268/re-use-lite
- Dataset: https://huggingface.co/datasets/JacobLinCool/VoiceBank-DEMAND-16k
