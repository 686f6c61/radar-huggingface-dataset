# INGMUYLEANG/VoxPocket-v5

## Resumen

VoxPocket-v5 es un modelo de síntesis de voz (text-to-speech) especializado en jemer (khmer), desarrollado por INGMUYLEANG como un ajuste fino de openbmb/VoxCPM1.5. Con 801,7 millones de parámetros y una frecuencia de muestreo de 44,1 kHz, resuelve la generación de voz natural en jemer, incluyendo mezcla de código jemer-inglés, clonación de voz a partir de un clip corto y control de estilo o emoción mediante descripciones textuales.

El modelo es relevante porque el jemer es un idioma con escasos recursos en el ámbito TTS: VoxPocket-v5 ofrece una alternativa compacta (0,89B) que, según los datos del autor, supera en calidad de lectura a su modelo profesor VoxCPM2 (2,38B) siendo 2,7 veces más pequeño, un 33% más rápido y con un 38% menos de consumo energético. Está entrenado sobre 778.028 clips (aproximadamente 1.010 horas de audio único) que combinan voz real jemer y voz sintética destilada de VoxCPM2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base VoxCPM 1.5; librería voxcpm) |
| Parametros totales | 801.729.856 (aproximadamente 0,89B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Jemer (km) e inglés (en), incluyendo mezcla de código jemer-inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |
| Frecuencia de muestreo | 44,1 kHz |
| Modelo base | openbmb/VoxCPM1.5 |
| Tamaño del repositorio | 13,2 GB |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

La arquitectura concreta no está detallada en la información disponible; el modelo se distribuye a través de la librería `voxcpm` y se construye sobre VoxCPM 1.5, un modelo de texto a voz. El entrenamiento parte de la release anterior de VoxPocket (VoxCPM 1.5 ajustado en jemer) y realiza una pasada completa adicional de 43.200 pasos con tasa de aprendizaje 2e-5 con warm-up y batch efectivo de 18 clips.

Los datos de entrenamiento suman 778.028 clips, aproximadamente 1.010 horas de audio único (1.247 horas contando dos veces la voz real): 237 horas de voz real jemer con doble peso para preservar la naturalidad de las voces, unas 600 horas de voz sintética generada por VoxCPM2 y filtrada por un reconocedor de voz (solo se conservan clips con ≤ 15% de error de letras), incluyendo 340 horas de datos nuevos con estilo y emoción (susurro, enfado, alegría, sorpresa, tristeza), lectura larga multi-frase y frases jemer con palabras en inglés, más 157 horas de pares clip de voz + estilo para permitir cambios de tono en voces clonadas.

## Capacidades

- Síntesis de voz en jemer, inglés y mezcla de código jemer-inglés dentro de una misma frase.
- Clonación de voz a partir de un clip de referencia limpio de 4 a 9 segundos acompañado de la transcripción exacta de lo que se dice en él.
- Control de estilo y emoción mediante etiquetas entre paréntesis antes del texto: susurro, enfado, alegría, sorpresa, tristeza, entusiasmo, tono calmado, tono de locutor de noticias.
- Diseño de voz sin clip de referencia, describiendo la voz en texto entre paréntesis (por ejemplo, mujer joven con voz clara y brillante).
- Generación en streaming con un tiempo hasta el primer sonido de 64 ms.
- Parámetros de inferencia ajustables: `cfg_value` (por defecto 2.0) e `inference_timesteps` (por defecto 10).
- No se menciona soporte de tool calling, agentes ni capacidades multimodales distintas del audio de salida.

## Casos de uso

- Atención al cliente en jemer: el modelo puede generar respuestas habladas naturales en jemer con voces clonadas de agentes concretos, manteniendo un tono controlado (calmado, serio) mediante etiquetas de estilo.
- Lectura de noticias y contenidos editoriales: con el estilo "serious and clear news-reader tone" y 44,1 kHz de muestreo, es adecuado para locuciones informativas en jemer; el texto largo debe dividirse en frases y unirse el audio.
- Audiolibros y narración: la clonación de voz permite mantener una voz consistente a lo largo de capítulos, y el control de emoción (alegría, tristeza, sorpresa) aporta expresividad a la narración.
- Contenido para redes sociales con mezcla de código: frases jemer con palabras en inglés se leen de forma coherente, lo que encaja con el habla habitual de creadores de contenido jemeres.
- Accesibilidad y lectura de textos: conversión a voz de documentos, artículos o mensajes para usuarios con discapacidad visual, con la ventaja de un modelo de 0,89B que cabe en GPU de consumo.
- Doblaje y producción de vídeo: generación de pistas de voz con estilo emocional concreto (susurro, enfado, entusiasmo) para escenas o personajes, usando clips de referencia de actores.
- Asistentes de voz embebidos: el bajo consumo (0,80 Wh por minuto de habla, 173 W en una RTX 5090) y el streaming con 64 ms hasta el primer sonido facilitan su integración en aplicaciones interactivas.

## Benchmarks y rendimiento

Evaluación de calidad de lectura sobre 40 frases no vistas en entrenamiento, con el mismo clip de voz, cfg 2.0, 10 pasos y semilla 0; un reconocedor de voz jemer (seanghay/Qwen3-ASR-0.6B-Khmer) transcribe la salida y se cuentan errores de letras jemeres (menor es mejor):

| 40 frases retenidas | Error mediano | Error medio | Frases con > 10% de errores |
|---|---|---|---|
| VoxPocket (esta release) | 4,3% | 6,1% | 8 / 40 |
| VoxPocket (release anterior) | 6,6% | 7,2% | 10 / 40 |
| VoxCPM2 (2,38B) | 4,8% | 7,0% | 12 / 40 |

En una segunda máquina, el mismo test da 3,7% (paso 30.000) frente a 5,1% de la release anterior.

Rendimiento en 1× NVIDIA GeForce RTX 5090:

| Métrica | VoxPocket | VoxCPM2 |
|---|---|---|
| Parámetros | 0,89B | 2,38B |
| Velocidad | 3,6× tiempo real | 2,7× |
| Tiempo hasta el primer sonido (streaming) | 64 ms | 77 ms |
| Memoria GPU pico (texto corto / largo) | 3,8 / 6,3 GB | 6,5 / 8,9 GB |
| Potencia GPU hablando | 173 W | 205 W |
| Energía por minuto de habla | 0,80 Wh | 1,29 Wh |
| RAM de CPU | 1,9 GB | 3,1 GB |

Otros checkpoints publicados en `checkpoints/`:

| Carpeta | Paso de entrenamiento | Error mediano de letras |
|---|---|---|
| (principal) | 30.000 | 3,7% |
| checkpoints/step-35000 | 35.000 | 4,0% |
| checkpoints/step-40000 | 40.000 | 4,0% |
| checkpoints/final-43200 | 43.200 (final) | 4,0% |

## Requisitos de hardware

- VRAM estimada: 3,8 GB en pico para texto corto y 6,3 GB para texto largo, medido en una RTX 5090 con el checkpoint final.
- RAM de CPU: 1,9 GB.
- GPU de referencia del benchmark: NVIDIA GeForce RTX 5090. No se han publicado mediciones para A100, H100, RTX 4090 u otras GPU.
- Cabe en GPU de consumo: por el pico de 3,8-6,3 GB de VRAM, es compatible con GPU de consumo con al menos 8 GB de VRAM, aunque no hay mediciones publicadas fuera de la RTX 5090.
- Opciones de despliegue: librería `voxcpm` (carga con `VoxCPM.from_pretrained`), con `huggingface_hub` para descargar checkpoints concretos. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 3,6× tiempo real en RTX 5090, con 64 ms hasta el primer sonido en streaming; 173 W de consumo durante la síntesis y 0,80 Wh por minuto de habla.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Calidad (error mediano en 40 frases) | Velocidad (RTX 5090) | Licencia |
|---|---|---|---|---|---|
| VoxPocket-v5 | 0,89B | Jemer, inglés | 4,3% | 3,6× tiempo real | Apache 2.0 |
| VoxPocket (release anterior) | No disponible | Jemer, inglés | 6,6% | No disponible | No disponible |
| VoxCPM2 | 2,38B | No disponible | 4,8% | 2,7× tiempo real | No disponible |

No se dispone de datos sobre otros modelos TTS de jemer para comparar.

## Limitaciones y advertencias

- En párrafos muy largos (450+ caracteres) el modelo comete muchos errores y VoxCPM2 rinde mejor en ese caso; el autor recomienda dividir el texto en frases y unir el audio.
- Los clips de referencia para clonación deben ser limpios, de 4 a 9 segundos, y acompañarse de la transcripción exacta de lo que se dice en ellos.
- Las palabras duplicadas con el signo `ៗ` deben escribirse desarrolladas (por ejemplo, `ភ្លាមភ្លាម`) o expandirse en un paso previo de texto.
- El modelo está orientado a jemer e inglés; no hay datos sobre su comportamiento en otros idiomas.
- Parte de los datos de entrenamiento es voz sintética generada por VoxCPM2, filtrada por reconocedor de voz con umbral del 15% de error de letras; esto puede introducir artefactos propios del modelo profesor.
- No se han publicado análisis de sesgos ni evaluaciones de alucinación o contenido inapropiado en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base openbmb/VoxCPM1.5 y del dataset de entrenamiento asociado.
- El repositorio ocupa 13,2 GB, por lo que la descarga completa incluye varios checkpoints; se puede descargar solo la carpeta principal o un checkpoint concreto con `allow_patterns`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/INGMUYLEANG/VoxPocket-v5
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/muyleanging/VoxPocket-TTS-Demo
- Modelo base: https://huggingface.co/openbmb/VoxCPM1.5
- Dataset de entrenamiento: https://huggingface.co/datasets/muyleanging/VoxPocket-TTS-Khmer-Data-Preview
- Reconocedor de voz usado en la evaluación: https://huggingface.co/seanghay/Qwen3-ASR-0.6B-Khmer
