# Lucasgitguy-co/Rumble-2.3-ONNX

## Resumen

Rumble-2.3-ONNX es la exportación a formato ONNX del modelo de reconocimiento automático del habla Rumble-2.3, desarrollado por Lucasgitguy-co. El modelo sigue el diseño Qwen3-ASR y está empaquetado específicamente para su uso con la librería sherpa-onnx, lo que permite ejecutar inferencia de ASR en entornos locales sin dependencia de PyTorch. El repositorio incluye grafos ONNX separados para el frontend convolucional, el encoder y el decoder, junto con los ficheros del tokenizador, en versiones de precisión completa (FP32) y cuantización dinámica INT8.

El modelo base Rumble-2.3 se presenta como la mejor opción medida para galés (según FLEURS y Common Voice), aunque la propia model card advierte de que la "gate" de calidad ha fallado: para suajili recomienda usar Rumble-2.1 o Rumble-2.2, y para el resto de idiomas el original Rumble-2-Flash es igual o ligeramente mejor. El decoder emplea una caché KV fija de 512 posiciones compartida entre prompt, tokens de audio y salida, lo que limita el audio a fragmentos de unos 25 segundos. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (encoder-decoder con frontend convolucional), exportado a grafos ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 512 posiciones de caché KV (compartidas entre prompt, audio y salida); audio de hasta ~25 segundos |
| Tipos de cuantizacion | FP32 (encoder.onnx 669 MB, decoder.onnx 1.6 GB) e INT8 dinámico (encoder.int8.onnx 169 MB, decoder.int8.onnx 407 MB) |
| Idiomas soportados | no disponible en la ficha; la model card reporta evaluaciones en galés, suajili, neerlandés, alemán, japonés e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (conv_frontend.onnx, encoder.onnx, decoder.onnx y variantes .int8.onnx) + ficheros de tokenizador |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3-ASR, un esquema encoder-decoder con un frontend convolucional que procesa el audio antes de pasarlo al encoder y al decoder autorregresivo. Los grafos ONNX se exportaron desde los safetensors BF16 fusionados del modelo Rumble-2.3 mediante el script `scripts/qwen3-asr/export_onnx.py` de sherpa-onnx (commit a6c85a24), con los parámetros `--max-total-len 512 --verify`. El paso de verificación confirmó coincidencia con PyTorch, con una diferencia máxima en los logits del decoder de 0,0016. La versión INT8 corresponde a la cuantización dinámica de pesos que aplica dicho script.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. El decoder utiliza una caché KV fija de 512 posiciones compartida entre el prompt, los tokens de audio y la salida, lo que condiciona la longitud máxima del audio procesable (aproximadamente 25 segundos por fragmento).

## Capacidades

- Reconocimiento automático del habla (ASR) offline mediante sherpa-onnx.
- Soporte de selección explícita de idioma en la decodificación (por ejemplo, `set_option("language", "Welsh")`).
- Decodificación greedy con límite configurable de tokens nuevos (`max_new_tokens`, por ejemplo 400).
- Ejecución en dos precisiones: FP32 para máxima fidelidad e INT8 para menor huella de memoria.
- Integración con sherpa-onnx 2.0.3 mediante `OfflineRecognizer.from_qwen3_asr`.
- Procesamiento de audio mono a 16 kHz (ejemplo con librosa).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción de audio en gallego: el modelo es la mejor opción medida del proyecto para galés según FLEURS y Common Voice, por lo que resulta adecuado para transcribir grabaciones en ese idioma con sherpa-onnx.
- Subtitulado de clips cortos: con audio de hasta ~25 segundos por fragmento y una caché KV de 512 posiciones, encaja en pipelines de subtitulado por segmentos.
- Dictado offline en aplicaciones de escritorio: al ejecutarse como grafos ONNX con sherpa-onnx, no requiere PyTorch ni conexión a red, lo que facilita su integración en herramientas locales.
- Procesamiento por lotes de grabaciones de voz: la versión INT8 (encoder 169 MB, decoder 407 MB) reduce el consumo de memoria y permite desplegar transcripción masiva en servidores modestos.
- Evaluación comparativa de ASR multilingüe: la model card proporciona tasas de error por idioma (galés, suajili, neerlandés, alemán, japonés, inglés) que sirven para decidir entre Rumble-2.3 y otras variantes del proyecto.
- Integración en sistemas embebidos o de borde: el formato ONNX y la cuantización INT8 facilitan la ejecución en dispositivos con recursos limitados mediante sherpa-onnx.
- Transcripción de audio en inglés, neerlandés o alemán: aunque no es la mejor opción del proyecto para estos idiomas, la model card reporta tasas de error competitivas (3,13 % en inglés, 4,10 % en alemán, 4,23 % en neerlandés con Transformers).

## Benchmarks y rendimiento

Tasa de error en porcentaje sobre las mismas 20 muestras de test de FLEURS por idioma (semilla 2101), decodificación greedy e idioma indicado. La model card advierte de que 20 muestras es una muestra pequeña y que diferencias de uno o dos puntos entre filas son mayoritariamente ruido.

| Runtime y ficheros | Galés | Suajili | Neerlandés | Alemán | Japonés (CER) | Inglés |
|---|---:|---:|---:|---:|---:|---:|
| Transformers (safetensors, MPS fp16) | 35,69 | 31,41 | 4,23 | 4,10 | 6,90 | 3,13 |
| ONNX FP32 (sherpa-onnx) | 34,07 | 30,94 | 5,03 | 4,10 | 6,90 | 3,13 |
| ONNX INT8 (sherpa-onnx) | 35,08 | 31,65 | 4,83 | 4,71 | 7,45 | 3,55 |

Ambas variantes ONNX se mantienen dentro de aproximadamente 1,5 puntos respecto a Transformers en estas muestras. La model card señala que, para Rumble-2.2, sherpa-onnx quedaba entre 3 y 6 puntos por detrás en galés, mientras que con este modelo esa brecha no aparece en estas muestras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repositorio es de 3,0 GB y la versión INT8 reduce el encoder a 169 MB y el decoder a 407 MB, además del frontend convolucional de 42 MB.
- GPU recomendadas: no disponible; el ejemplo de la model card se ejecuta con sherpa-onnx en CPU con `num_threads=4`.
- Cabe en GPU de consumo: no disponible de forma explícita, aunque el tamaño de los grafos INT8 sugiere que es viable en GPUs de consumo.
- Opciones de despliegue: sherpa-onnx (versión probada 2.0.3) mediante `OfflineRecognizer.from_qwen3_asr`; el modelo base se evaluó también con Transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (galés, FLEURS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rumble-2.3-ONNX | no disponible | 512 posiciones de caché KV | 34,07 % (FP32) / 35,08 % (INT8) | Apache 2.0 | Hugging Face, sherpa-onnx |
| Rumble-2.3 (Transformers) | no disponible | no disponible | 35,69 % | Apache 2.0 | Hugging Face |
| Rumble-2.2 | no disponible | no disponible | sherpa-onnx 3-6 puntos por detrás en galés | no disponible | Hugging Face |
| Rumble-2-Flash | no disponible | no disponible | igual o ligeramente mejor en el resto de idiomas | no disponible | Hugging Face |

## Limitaciones y advertencias

- La model card indica explícitamente "Gate: FAILED": Rumble-2.3 solo es la mejor opción medida para galés; para suajili recomienda Rumble-2.1 (voz leída) o Rumble-2.2 (Common Voice), y para el resto de idiomas el original Rumble-2-Flash es igual o ligeramente mejor.
- El decoder tiene una caché KV fija de 512 posiciones compartida entre prompt, tokens de audio y salida, por lo que el audio debe limitarse a unos 25 segundos por fragmento.
- Los benchmarks se basan en solo 20 muestras por idioma, por lo que diferencias de uno o dos puntos son mayoritariamente ruido.
- La cuantización INT8 introduce una degradación moderada respecto a FP32 (por ejemplo, 35,08 % frente a 34,07 % en galés; 7,45 % frente a 6,90 % en japonés).
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación ni limitaciones idiomáticas más allá de los datos reportados.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Reson8/Rumble-2-Flash.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/Rumble-2.3-ONNX
- Modelo base: https://huggingface.co/Lucasgitguy-co/Rumble-2.3
- Modelo base original: https://huggingface.co/Reson8/Rumble-2-Flash
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
