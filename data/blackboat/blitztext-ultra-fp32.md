# Blackboat/blitztext-ultra-fp32

## Resumen

Blitztext Ultra FP32 es una exportación a ONNX en precisión completa (fp32) del modelo de reconocimiento automático del habla Parakeet Ultra de Moondream, a su vez derivado de NVIDIA Parakeet TDT 0.6B v3. Lo publica Blackboat como parte de su aplicación Blitztext para Windows, que descarga y ejecuta estos ficheros localmente en el PC del usuario. No se ha entrenado ni cuantizado nada: el trabajo consiste en exportar los pesos a grafos ONNX separados (encoder, decoder y joiner) compatibles con un transductor NeMo en sherpa-onnx, y en eliminar la cabeza de detección de actividad de voz (VAD).

El modelo resuelve transcripción de voz a texto multilingüe (24 idiomas europeos, incluidos español, alemán, inglés, francés, italiano, portugués, ruso y la mayoría de lenguas oficiales de la UE) con audio mono a 16 kHz y salida con puntuación y mayúsculas. Su relevancia práctica está en que ofrece un pipeline ASR de código abierto (CC BY 4.0) ejecutable en CPU sin dependencias de nube, con métricas medidas y reproducibles: un WER del 4,54 % en el conjunto de test alemán de FLEURS.

La arquitectura es un transductor TDT (Token-and-Duration Transducer) de tipo Parakeet, con encoder, decoder y joiner separados. El repositorio ocupa 2,5 GB y el fichero principal de pesos del encoder (`encoder.data`) ronda los 2,44 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor TDT (Token-and-Duration Transducer) tipo Parakeet; grafos ONNX separados de encoder, decoder y joiner |
| Parametros totales | No disponible de forma explícita; el modelo base es NVIDIA Parakeet TDT 0.6B v3 (aproximadamente 0,6 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR; la ventana depende del chunking del encoder y de la configuración de sherpa-onnx) |
| Tipos de cuantizacion | Solo fp32 (sin cuantizar); el autor indica que no se aplicó cuantización |
| Idiomas soportados | 24: en, de, fr, es, it, pt, ru, uk, hr, sl, lv, lt, et, fi, sv, da, nl, pl, cs, sk, hu, ro, bg, el, mt |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (encoder.onnx + encoder.data, decoder.onnx, joiner.onnx); tokens.txt; librería onnx / sherpa-onnx |

## Arquitectura y entrenamiento

El modelo es un transductor TDT de la familia Parakeet. En lugar de un encoder-decoder clásico con atención cruzada, un transductor combina un encoder acústico, un decoder de predicción y un joiner que produce, en cada paso, tanto el token emitido como la duración (cuántos frames avanzar). La exportación de Blackboat separa esos tres componentes en grafos ONNX independientes pensados para el runtime sherpa-onnx: `encoder.onnx` junto con `encoder.data` (los pesos reales del encoder, que deben residir en la misma carpeta), `decoder.onnx` y `joiner.onnx`, más un `tokens.txt` con el vocabulario.

No se realizó entrenamiento adicional ni cuantización en esta exportación: es una conversión directa de los pesos de Parakeet Ultra de Moondream (revisión `73175eb7aeb0d82f1e2a6b53b3aabc10a90bcd0b`) a fp32, con la única modificación de omitir la cabeza de VAD. La decodificación empleada en las mediciones fue greedy sobre CPU. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo original usó RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) offline: audio mono a 16 kHz como entrada, texto con puntuación y mayúsculas como salida.
- Multilingüe: 24 idiomas europeos según la lista del modelo original (en, de, fr, es, it, pt, ru, uk, hr, sl, lv, lt, et, fi, sv, da, nl, pl, cs, sk, hu, ro, bg, el, mt).
- Transducción TDT con predicción de duración, lo que permite emitir varios tokens por frame y acelerar la decodificación.
- Ejecución en CPU mediante sherpa-onnx, sin GPU ni servicios en la nube.
- Integración en aplicación de escritorio: los ficheros están empaquetados para la app Blitztext for Windows, que valida tamaño y SHA-256 de cada fichero.
- No incluye detección de actividad de voz (VAD): esa cabeza se eliminó en la exportación.
- No es un modelo de generación de texto, razonamiento, código, visión ni tool calling; sus capacidades se limitan a ASR.

## Casos de uso

- Dictado por voz en aplicaciones de escritorio: la app Blitztext descarga estos ficheros y transcribe en local con sherpa-onnx; el modelo encaja porque funciona en CPU y produce texto ya puntuado y con mayúsculas, listo para insertar en un editor.
- Transcripción de reuniones y notas de voz en el propio equipo: al ejecutarse offline no envía audio a terceros, lo que simplifica el cumplimiento de privacidad; el audio debe remuestrearse a mono 16 kHz.
- Subtitulado y transcripción de contenido en varios idiomas europeos: la cobertura de 24 idiomas permite un único pipeline para material en alemán, francés, español, italiano, portugués, neerlandés, polaco, etc.
- Búsqueda y archivado de grabaciones: transcribir llamadas o grabaciones de atención al cliente para indexarlas y hacerlas consultables; el WER medido en alemán (4,54 % en habla leída) da una referencia de calidad para decidir si el resultado es suficiente.
- Aplicaciones de accesibilidad: entrada de texto por voz para usuarios con dificultades motoras, ejecutándose localmente sin latencia de red.
- Prototipos de investigación en ASR: como referencia reproducible en ONNX fp32 para comparar con variantes cuantizadas o con otros backends, partiendo de la revisión fijada del modelo original.
- Integración en pipelines de sherpa-onnx propios: aunque el autor no da soporte fuera de su app, los grafos son estándar de sherpa-onnx y pueden cargarse en otras aplicaciones que usen ese runtime.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Condiciones |
|---|---|---|---|
| FLEURS alemán (split de test completo) | WER | 4,54 % (intervalo de confianza del 95 %: 4,13 a 4,96) | 862 grabaciones, 18.664 palabras tras normalización, 3,15 horas de habla leída; decodificación greedy en CPU; 4 hilos; Windows Server 2025 x64; Intel Xeon 6973P-C; intervalo por bootstrap de 10.000 muestras |

El autor indica que midió alemán e inglés, pero solo publica la cifra de alemán. No hay resultados publicados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) porque el modelo es exclusivamente ASR. El propio autor advierte que el habla leída de FLEURS es más fácil que el dictado cotidiano, por lo que en grabaciones reales cabe esperar cifras distintas.

## Requisitos de hardware

- VRAM/RAM: al ser fp32 y ejecutarse en CPU, no requiere VRAM; el encoder en fp32 ocupa unos 2,44 GB en disco y debe cargarse en memoria, por lo que conviene disponer de al menos 3-4 GB de RAM libre para el proceso.
- GPU recomendadas: no aplica; el autor midió con CPU (Intel Xeon 6973P-C, 4 hilos). No se documenta uso de GPU.
- GPU de consumo: no es necesario; el modelo está pensado para ejecutarse en PC con CPU.
- Opciones de despliegue: sherpa-onnx (runtime objetivo, con grafos encoder/decoder/joiner); la app Blitztext for Windows como empaquetado oficial. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo ASR ONNX.
- Latencia y throughput: no disponibles; no se publican cifras de tiempo real ni de factor de tiempo real (RTF).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Blitztext Ultra FP32 (esta ficha) | ~0,6 B (base Parakeet TDT 0.6B v3) | No disponible | WER 4,54 % en FLEURS alemán | CC BY 4.0 | ONNX fp32 en Hugging Face (Blackboat) |
| NVIDIA Parakeet TDT 0.6B v3 | ~0,6 B | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (NVIDIA); es el modelo base |
| Moondream Parakeet Ultra | No disponible | No disponible | No disponible en esta ficha | CC BY 4.0 (según el autor) | Hugging Face (moondream); es el modelo original exportado |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas ASR de otros autores (por ejemplo, Whisper); no se inventan cifras.

## Limitaciones y advertencias

- La exportación está pensada y probada solo para la app Blitztext for Windows; el autor no testea ni da soporte a otros usos, aunque los ficheros puedan funcionar con otro software sherpa-onnx.
- Los nombres de fichero, el layout y la etiqueta `v1` siguen lo que espera la app, que además verifica tamaño y SHA-256; modificar los ficheros rompe esa verificación.
- Se eliminó la cabeza de VAD: no hay detección de actividad de voz integrada, por lo que la app o el pipeline debe gestionar los silencios.
- Solo se ha medido alemán (y, según el autor, inglés); el rendimiento en los otros 22 idiomas declarados no está verificado en esta exportación.
- El WER de 4,54 % corresponde a habla leída de FLEURS; en dictado real, ruido de fondo, acentos o audio telefónico el error será mayor.
- Requiere audio mono a 16 kHz; no se documenta soporte de otros formatos o frecuencias de muestreo.
- Licencia CC BY 4.0: permite uso comercial, pero exige atribución a Moondream y NVIDIA y mantener la nota sobre los cambios de Blackboat. Moondream y NVIDIA no respaldan esta exportación ni la app.
- Riesgo de alucinación propio de ASR: en audio ruidoso o silencioso el transductor puede emitir texto espurio; no hay mecanismo de confianza documentado.
- No se publican cifras de latencia, throughput ni consumo de memoria en ejecución.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Blackboat/blitztext-ultra-fp32
- Modelo original (Moondream Parakeet Ultra): https://huggingface.co/moondream/parakeet-ultra/tree/73175eb7aeb0d82f1e2a6b53b3aabc10a90bcd0b
- Modelo base de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
