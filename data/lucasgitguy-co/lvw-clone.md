# Lucasgitguy-co/LvW-Clone

## Resumen
LvW-Clone es un modelo de limpieza de voz (speech enhancement) de 2,38 millones de parámetros, diseñado por el desarrollador independiente Lucasgitguy-co para actuar como preprocesador de muestras ruidosas antes del clonado de voz con ZONOS3-Mini de Zyphra. No es un modelo generativo de audio: es un limpiador de señal que se combina con un modelo externo de clonado. Su tarea es preservar la identidad del hablante (speaker embedding) mientras elimina ruido, de modo que el codificador de hablante de ZONOS3-Mini reciba una muestra más limpia.

El modelo es un fine-tune de RE-USE-Lite-Inworld (4 bloques SEMamba, arquitectura basada en Mamba) entrenado con una función de pérdida que suma la distancia de mejora de RE-USE y un término de similitud de hablante calculado con el codificador MECT-B2 congelado de ZONOS3-Mini. El entrenamiento se realizó en un Apple M4 de 16 GB con MPS, sobre VoiceBank-DEMAND 16 kHz. El pipeline declarado es audio-to-audio y el idioma soportado es únicamente inglés.

La relevancia de esta ficha es doble: por un lado, documenta un experimento de reutilización de modelos pequeños para una tarea concreta; por otro, el propio autor declara explícitamente que la puerta de calidad (release gate) falló. El clonado a partir de la muestra limpiada no supera al clonado a partir de la muestra ruidosa en similitud de hablante en ninguno de los dos conjuntos de prueba, por lo que el modelo no debe activarse por defecto en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SEMamba (4 bloques), fine-tune de RE-USE-Lite-Inworld |
| Parámetros totales | 2.382.659 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp32 (safetensors); variantes GGUF (f16 y otras, según repo GGUF) y MLX |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32), GGUF, MLX |

## Arquitectura y entrenamiento
La arquitectura es un limpiador de voz de 4 bloques SEMamba con 2.382.659 parámetros, heredada de RE-USE-Lite-Inworld. No es un transformer generativo ni un modelo de lenguaje: procesa audio de entrada y devuelve audio limpio (audio-to-audio). El modelo base es un fine-tune de RE-USE-Lite-Inworld, que a su vez deriva del proyecto RE-USE Lite original.

El entrenamiento parte de RE-USE-Lite-Inworld y añade un término de pérdida de hablante: `1 - cos(MECT(cleaned), MECT(clean))`, calculado a través del codificador de hablante congelado de ZONOS3-Mini (MECT-B2, `ownmect_s2`). Los datos son VoiceBank-DEMAND a 16 kHz con las degradaciones del proyecto RE-USE Lite original. Se ejecutaron dos runs: r1 (peso de hablante 0,5, LR pico 3e-5, batch 2, detenido manualmente en el paso 750 de 3.000) y r2 (peso de hablante 2,5, LR pico 1e-4, batch 2 con acumulación doble, 1.500 pasos). Los pesos liberados corresponden al último paso de r2. En validación, la pérdida de hablante bajó de 0,317 (RE-USE-Lite-Inworld) a 0,262, por debajo del 0,274 de las muestras ruidosas; la distancia de mejora subió de 0,264 a 0,276 (4,4%), por encima del límite del 3% fijado para seleccionar checkpoint, por lo que ningún checkpoint superó esa regla y se liberó el run completo en lugar de los pesos iniciales.

## Capacidades
- Limpieza de voz en muestras ruidosas (speech enhancement) para preservar la identidad del hablante.
- Preprocesado específico para el modo embedding del clonado de voz de ZONOS3-Mini (entrada de audio para `speaker_audio_base64` en `/v2/generate`).
- Inferencia standalone en PyTorch con soporte de CUDA, MPS y CPU.
- Ejecución en navegador mediante WebGPU con la variante GGUF (verificado en Chromium headless sobre Apple M4).
- Variante MLX para mlx-audio.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- Capacidad multilingüe: no; solo inglés.
- No dispone de modo thinking ni de visión ni audio generativo propio.

## Casos de uso
- Preprocesado de muestras de referencia para clonado de voz con ZONOS3-Mini: se pasa el audio ruidoso por LvW-Clone y el resultado se entrega como `speaker_audio_base64` en modo embedding; es el caso de uso principal declarado, aunque el autor advierte que no supera al audio ruidoso en similitud.
- Limpieza de grabaciones de campo para transcripción posterior: el modelo reduce el WER de los clones en el conjunto harsh (de 6,12% a 4,74%), lo que puede ser útil en pipelines de ASR con ruido moderado a severo.
- Experimentación académica con modelos de limpieza de voz de muy bajo parámetro: sirve como referencia reproducible de fine-tune con pérdida de hablante sobre SEMamba.
- Despliegue en navegador: la variante GGUF permite ejecutar el limpiador en Chromium con WebGPU sin backend, útil para demos o herramientas cliente.
- Integración en herramientas de grabación (el proyecto webia lo integra, desactivado por defecto) para limpiar muestras antes de enviarlas a un servicio de clonado.
- Evaluación comparativa de limpiadores: sus scripts de evaluación y puntuaciones por clip permiten reproducir la comparación entre RE-USE-Lite-Inworld, LvW-Clone y audio ruidoso.

## Benchmarks y rendimiento
Los resultados publicados por el autor comparan la similitud de hablante (WavLM-base-plus-sv), el WER (Whisper large-v3-turbo, greedy) y DNSMOS de los clones generados por ZONOS3-Mini a partir de distintas muestras. Cada conjunto tiene 48 clips de referencia de 24 hablantes de LibriTTS-R test-clean mezclados con ruido MUSAN.

Conjunto estándar (0 a 10 dB SNR):

| Muestra dada a ZONOS3-Mini | Similitud | WER | DNSMOS |
|---|---:|---:|---:|
| Ruidosa | 0,9371 | 2,74% | 3,216 |
| Limpiada por RE-USE-Lite-Inworld | 0,9270 | 3,12% | 3,245 |
| Limpiada por LvW-Clone | 0,9361 | 3,48% | 3,239 |
| Grabación limpia original | 0,9380 | 2,33% | 3,271 |
| Grabación limpia pasada por LvW-Clone | 0,9384 | 3,64% | 3,303 |

Conjunto harsh (-5 a 5 dB SNR más reverberación):

| Muestra dada a ZONOS3-Mini | Similitud | WER | DNSMOS |
|---|---:|---:|---:|
| Ruidosa | 0,9108 | 6,12% | 2,595 |
| Limpiada por RE-USE-Lite-Inworld | 0,8538 | 5,58% | 2,903 |
| Limpiada por LvW-Clone | 0,8979 | 4,74% | 2,900 |
| Grabación limpia original | 0,9478 | 3,48% | 3,316 |
| Grabación limpia pasada por LvW-Clone | 0,9298 | 4,54% | 3,287 |

Intervalos de confianza bootstrap al 95% para la diferencia de similitud:

| Conjunto | LvW-Clone menos ruidosa | LvW-Clone menos RE-USE-Lite-Inworld |
|---|---|---|
| Estándar | -0,0086 a +0,0078 | +0,0006 a +0,0188 |
| Harsh | -0,0299 a +0,0025 | +0,0238 a +0,0664 |

Puerta de calidad fijada antes de la evaluación:

| Comprobación | Estándar | Harsh |
|---|---|---|
| G1 similitud por encima de ruidosa | falla | falla |
| G1 similitud al menos RE-USE-Lite-Inworld | pasa | pasa |
| G2 WER como máximo ruidosa más 1 punto | pasa | pasa |
| G3 las muestras limpias conservan el 98% de su similitud | pasa | pasa |
| G4 funciona en Chromium con WebGPU | pasa | |

En la última fila del conjunto harsh, ZONOS3-Mini devolvió un clip vacío para una de las 48 muestras; cuenta como fallo (similitud 0, WER 100%) y sin él la similitud sería aproximadamente 0,95.

## Requisitos de hardware
- VRAM estimada para inferencia: mínima, dado el tamaño de 2,38 M de parámetros; los pesos fp32 ocupan unos 9,5 MB.
- GPU recomendadas: cualquier GPU con CUDA; el autor entrenó en Apple M4 con MPS, y la inferencia funciona en CPU.
- Cabe en cualquier GPU de consumo y en CPU; también en navegador con WebGPU (variante GGUF f16 verificada en Chromium headless sobre Apple M4).
- Opciones de despliegue: script `inference.py` en PyTorch (CUDA, MPS o CPU), variante GGUF para audio.cpp y WebGPU, variante MLX para mlx-audio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LvW-Clone | 2.382.659 | no disponible | Limpieza de voz orientada a clonado | Apache 2.0 | Hugging Face (safetensors, GGUF, MLX) |
| RE-USE-Lite-Inworld | no disponible (modelo base) | no disponible | Limpieza de voz general | no disponible | Hugging Face |
| ZONOS3-Mini (Zyphra) | no disponible | no disponible | Clonado de voz (modelo externo, no incluido) | no disponible | Repositorio de Zyphra |

No se dispone de datos de benchmarks de RE-USE-Lite-Inworld ni de ZONOS3-Mini en la información proporcionada para una comparación cuantitativa completa.

## Limitaciones y advertencias
- La puerta de calidad falló: el clonado desde la muestra limpiada no supera al clonado desde la muestra ruidosa en similitud de hablante, ni en el conjunto estándar ni en el harsh. El autor recomienda leer los resultados antes de activarlo.
- En el conjunto estándar, el WER empeora respecto a la muestra ruidosa (3,48% frente a 2,74%), y también empeora al pasar una grabación limpia por el modelo (3,64% frente a 2,33%).
- La distancia de mejora subió un 4,4%, por encima del límite del 3% fijado para seleccionar checkpoint; ningún checkpoint superó la regla y se liberó el run completo.
- El modelo solo soporta inglés.
- No es un modelo generativo: no produce texto, no soporta tool calling ni agentes; cualquier expectativa en ese sentido es incorrecta.
- ZONOS3-Mini no forma parte del repositorio y debe obtenerse por separado; el modelo no está afiliado ni respaldado por Zyphra, NVIDIA ni Inworld.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí hay riesgo de artefactos de audio y de degradación de la señal en muestras ya limpias.
- En la evaluación harsh, ZONOS3-Mini devolvió un clip vacío en una de las 48 muestras, lo que indica fragilidad del pipeline completo.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y el fallo de la puerta de calidad desaconsejan su uso en producción sin validación propia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-Clone
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/LvW-Clone-GGUF
- Variante MLX: https://huggingface.co/Lucasgitguy-co/LvW-Clone-MLX
- Modelo base RE-USE-Lite-Inworld: https://huggingface.co/Lucasgitguy-co/RE-USE-Lite-Inworld
- Repositorio del proyecto: https://github.com/Gitguy268/lvw-clone
- Herramienta webia: https://github.com/Gitguy268/webia
- Repositorio de ZONOS3-Mini: https://github.com/Zyphra/ZONOS3-Mini
- Dataset VoiceBank-DEMAND 16k: https://huggingface.co/datasets/JacobLinCool/VoiceBank-DEMAND-16k
- Dataset LibriTTS-R: https://huggingface.co/datasets/mythicinfinity/libritts_r
