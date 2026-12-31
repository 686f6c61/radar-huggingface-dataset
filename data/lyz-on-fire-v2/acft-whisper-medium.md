# lyz-on-fire-v2/acft-whisper-medium

## Resumen

acft-whisper-medium es un ajuste fino (finetune) no oficial del modelo de reconocimiento automático del habla openai/whisper-medium, publicado por el usuario lyz-on-fire-v2. Lo relevante de este modelo es que aplica el método ACFT (Audio Context Finetuning) de FUTO para que Whisper funcione con contextos de audio cortos, en lugar de los 30 segundos fijos que procesa la versión original.

El problema que aborda es de eficiencia práctica: Whisper siempre procesa 30 segundos de audio aunque la grabación dure cinco. whisper.cpp permite reducirlo con el parámetro `-ac` (--audio-ctx), pero el modelo original tiende a repetirse con ventanas cortas. Este finetune está entrenado para dar resultados equivalentes con contexto corto a los que el original obtiene con contexto completo. Los pesos se distribuyen en formato GGML para whisper.cpp y aplicaciones basadas en él.

Se trata de un modelo comunitario sin respaldo de FUTO ni OpenAI. FUTO publica versiones ACFT de whisper tiny, base y small, pero no de medium; esta ficha cubre precisamente ese hueco. El modelo conserva la arquitectura y las capacidades multilingües del whisper-medium original, aunque el entrenamiento se realizó con grabaciones en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder de Whisper (whisper-medium) |
| Parámetros totales | 769 M (whisper-medium estándar) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio configurable en whisper.cpp con `-ac` (por defecto Whisper usa 30 s; rango típico 160-1500 unidades, donde 1 s = 50 unidades) |
| Tipos de cuantización | q4_0, q5_0, q8_0 y pesos 16-bit (ggml-model.bin) |
| Idiomas soportados | Multilingüe (modelo no basado en whisper-medium.en); entrenamiento solo con grabaciones en inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGML (.bin) para whisper.cpp; no compatible con Transformers |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-medium y conserva su arquitectura Transformer encoder-decoder con 769 millones de parámetros y capacidades multilingües. El ajuste fino aplica el método ACFT (Audio Context Finetuning) de FUTO: se entrena al modelo con un contexto de audio acortado y ligeramente variado para que sus estados ocultos del decodificador coincidan con los del modelo original congelado procesando el contexto completo, mediante una pérdida de error cuadrático medio (MSE).

El dataset de entrenamiento es FLEURS `en_us` (split de entrenamiento), con 2.595 grabaciones de hasta 29 segundos. Se realizaron 20.760 pasos de entrenamiento con batch size 1 (equivalente a unas 8 épocas), usando el optimizador Adam con learning rate 1e-6, en un AMD Ryzen 7 2700X y una Radeon RX 480 de 8 GB mediante Vulkan. Una particularidad importante respecto a la receta original de FUTO: el entrenamiento se interrumpió varias veces, por lo que algunas grabaciones se usaron más veces que otras y el estado del optimizador se reinició en varias ocasiones.

## Capacidades

- Reconocimiento automático del habla (ASR) en modo multilingüe heredado de whisper-medium.
- Funcionamiento con contextos de audio cortos mediante el parámetro `-ac` de whisper.cpp, lo que reduce el tiempo de inferencia en grabaciones breves.
- Compatibilidad con la fórmula de cálculo del contexto de FUTO: ac = segundos × 50 + 32 (mínimo 160, máximo 1500).
- Integración con FUTO Keyboard en Android mediante importación directa del archivo `.bin`.
- Detección del idioma y transcripción en los idiomas cubiertos por whisper-medium.
- No incluye vision, audio-out, tool calling ni capacidades de agente; es un modelo exclusivamente de ASR.

## Casos de uso

- Dictado por voz en móvil con FUTO Keyboard: el modelo se importa como archivo `.bin` en la app, que ajusta el contexto de audio automáticamente; apto para usuarios que quieran transcripción offline con Whisper de tamaño medium en Android.
- Transcripción de notas de voz cortas en whisper.cpp: grabaciones de 5 a 20 segundos con `-ac` calculado (por ejemplo, 282 para 5 s, 582 para 11 s, 1032 para 20 s) reducen el coste computacional frente a procesar siempre 30 segundos.
- Pipeline de transcripción en servidor con whisper.cpp: modelos cuantizados q5_0 (539 MB) o q4_0 (444 MB) para despliegue en máquinas con recursos limitados, ajustando el contexto según la duración media de los audios.
- Ajuste del equilibrio precisión/velocidad: q8_0 (823 MB) ofrece resultados más cercanos al modelo sin cuantizar que q4_0, útil cuando la fidelidad de la transcripción pesa más que el rendimiento.
- Creación de cuantizaciones propias: el archivo ggml-model.bin de 1,53 GB (pesos de 16 bits) sirve como base para generar cuantizaciones a medida con las herramientas de whisper.cpp.
- Transcripción multilingüe offline con contexto reducido: aunque el entrenamiento fue solo en inglés, el modelo mantiene el comportamiento multilingüe de whisper-medium para entornos sin conexión en los idiomas soportados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye un marcador `@@RESULTS@@` donde irían los resultados de la evaluación ACFT, pero no contiene datos concretos.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño de archivo en formato GGML):
  - q4_0: 444 MB de pesos, más memoria de activaciones.
  - q5_0 (recomendada): 539 MB de pesos.
  - q8_0: 823 MB de pesos.
  - 16-bit: 1,53 GB de pesos.
- GPU recomendadas: no se especifican en la model card. El entrenamiento se realizó en una AMD Radeon RX 480 de 8 GB mediante Vulkan, lo que indica que una GPU de esa gama es suficiente para el ajuste y, con mayor razón, para la inferencia.
- El modelo cabe en GPUs de consumo de 4 GB o más; con q4_0 o q5_0 también es viable en GPUs integradas o incluso en CPU.
- Opciones de despliegue: whisper.cpp (formato nativo, con `whisper-cli -m archivo.bin -l idioma -ac valor -f audio.wav`), FUTO Keyboard (Android) y aplicaciones basadas en whisper.cpp. No es compatible con Transformers.
- Latencia y throughput: no se han medido. La model card indica que no se ha medido el rendimiento en teléfono móvil y que, según FUTO, los modelos medium son lentos en la mayoría de los dispositivos Android.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| acft-whisper-medium (este) | 769 M | Configurable con `-ac` (hasta 30 s) | GGML | Apache 2.0 | Hugging Face, comunidad |
| openai/whisper-medium | 769 M | 30 s fijos | Safetensors, GGML | Apache 2.0 | OpenAI, Hugging Face |
| Whisper ACFT de FUTO (tiny, base, small) | 39 M a 244 M | Configurable con `-ac` | GGML | Apache 2.0 | GitHub de FUTO |
| whisper-medium.en | 769 M | 30 s fijos | Safetensors, GGML | Apache 2.0 | OpenAI, Hugging Face |

La ventaja específica de este modelo frente a whisper-medium es el soporte de contexto corto; frente a las versiones ACFT de FUTO, cubre el tamaño medium, que FUTO no publica. Frente a whisper-medium.en, conserva el soporte multilingüe.

## Limitaciones y advertencias

- ACFT hace que el modelo tolere un contexto corto; no está pensado para mejorar la precisión respecto al original.
- Riesgo de alucinación de texto, especialmente en pasajes con silencio o ruido, como en cualquier modelo Whisper.
- Todo el audio que exceda el valor de `-ac` se corta: un valor demasiado bajo provoca pérdida de contenido transcrito.
- El entrenamiento se hizo solo con grabaciones en inglés (FLEURS en_us); no hay evidencia en la ficha de que el comportamiento con contexto corto se mantenga en otros idiomas.
- El entrenamiento se interrumpió varias veces, con grabaciones usadas de forma desigual y reinicios del estado del optimizador, lo que puede introducir diferencias respecto a la receta oficial de FUTO.
- En FUTO Keyboard, FUTO recomienda tiny, base o small para móviles y considera medium demasiado grande para la mayoría de teléfonos; se espera lentitud, y el autor no ha medido el rendimiento en teléfono.
- Los archivos GGML no funcionan con Transformers: solo con whisper.cpp y aplicaciones basadas en él.
- Modelo comunitario no oficial, sin respaldo ni endoso de FUTO ni de OpenAI.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución derivadas del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lyz-on-fire-v2/acft-whisper-medium
- Modelo base: https://huggingface.co/openai/whisper-medium
- Método ACFT de FUTO: https://github.com/futo-org/whisper-acft
- whisper.cpp: https://github.com/ggml-org/whisper.cpp
- FUTO Keyboard: https://keyboard.futo.org/
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
