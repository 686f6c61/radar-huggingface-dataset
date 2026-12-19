# inspirebek/gapiring-large-c

## Resumen

Gapiring Large C es un motor de inferencia de texto a voz (TTS) escrito íntegramente en C para el modelo Gapiring Large v2, un modelo de síntesis de voz en uzbeko de 327 millones de parámetros desarrollado originalmente por islomov y adaptado por inspirebek. El repositorio no contiene un modelo nuevo en sentido estricto, sino una reimplementación completa del pipeline de inferencia (etapa de acondicionamiento de texto, modelo de lenguaje principal, flow LM y decodificador Mimi) sin dependencias de ONNX Runtime, junto con pesos reempaquetados en int4.

La propuesta resuelve un problema práctico de despliegue: el modelo original requiere ONNX Runtime y ocupa 345,9 MB en pesos int8, mientras que esta versión reduce el peso a 217,4 MB, el pico de RAM de 786,8 MB a 358,1 MB y acelera la síntesis de 6 enunciados de 7.581,2 ms a 2.509,2 ms en un Apple M5 (factor de tiempo real de 7,65× a 21,8×). La calidad se mantiene según la métrica CER de ASR (0,2522 frente a 0,2565).

Es relevante porque demuestra que un TTS de calidad puede ejecutarse en dispositivos móviles (Snapdragon 675) y en entornos sin Python ni runtime de terceros, con solo un compilador de C, libm y pthread.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptación de Kyutai Pocket TTS: acondicionador de texto, LM principal, flow LM y decodificador Mimi; inferencia en C personalizado |
| Parametros totales | 327 millones |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int4 grupo 128 (pack principal), int8-conv (pack Mimi); pesos originales int8 |
| Idiomas soportados | Uzbeko (uz), inglés (en) |
| Licencia | MIT (código); pesos CC BY 4.0 en el repositorio de pesos |
| Formato de pesos | Packs `.bin` personalizados (derivados de ONNX int8); el modelo base usa ONNX |

## Arquitectura y entrenamiento

El motor implementa las cuatro etapas del pipeline de Gapiring Large v2 en C: acondicionador de texto, modelo de lenguaje principal, flow LM y decodificador Mimi. Los pesos se derivan exclusivamente de los pesos int8 de la variante Large, sin sustituir por modelos más pequeños Edge o Nano. El motor incluye kernels NEON, SME, AVX2 y AVX-VNNI con despacho en tiempo de ejecución mediante sondeo de CPUID, pool de hilos y guardado/clonado de estado de voz.

No se dispone de información sobre el entrenamiento del modelo base Gapiring Large v2 (número de tokens, composición del dataset, uso de RLHF o DPO). La innovación técnica destacable es la eliminación completa de sesiones ONNX Runtime en la configuración de envío, la cuantización int4 con grupo 128 y la inferencia en dispositivos móviles con decodificación por lotes multi-secuencia y pipelining opcional de Mimi.

## Capacidades

- Síntesis de voz (text-to-speech) en uzbeko e inglés.
- Inferencia autocontenida en C: el CLI `gap_tts` solo requiere compilador de C, libm y pthread.
- Guardado y clonado de estado de voz.
- Decodificación por lotes multi-secuencia y pipelining opcional de Mimi.
- Wrapper de Python (`PocketC`) con `stream()` y `stream_batch()` opcional.
- Ejecución multiplataforma verificada: macOS Apple Silicon, Linux x86_64, Windows x86_64 y Android arm64.
- Sin soporte de tool calling, agentes ni razonamiento multi-paso (es un modelo TTS).

## Casos de uso

- Síntesis de voz en aplicaciones móviles Android: el motor se ejecuta en un Snapdragon 675 con 53,7 ms por frame a 4 hilos, lo que permite integrar TTS en apps nativas sin ONNX Runtime ni Python.
- Servicios de lectura de texto en uzbeko: el modelo genera audio en tiempo real (factor 21,8× en Apple M5), adecuado para lectores de noticias o accesibilidad.
- Integración en sistemas embebidos o CLIs: el binario `gap_tts` se compila con un solo comando y no requiere dependencias externas, ideal para entornos con restricciones de instalación.
- Generación de audio por lotes en servidores: el harness `bench_server.py` y la decodificación por lotes permiten sintetizar múltiples enunciados en paralelo.
- Clonación de voz y personalización: el guardado y clonado de estado de voz permite reutilizar perfiles de voz en distintas sesiones.
- Pipelines de CI/CD para evaluación de TTS: el benchmark de 6 enunciados y la métrica CER con faster-whisper permiten medir regresiones de calidad automáticamente.

## Benchmarks y rendimiento

| Metrica | Gapiring Large v2 original (ONNX int8) | Gapiring Large C (motor C) |
|---|---|---|
| CER de ASR, media (menor es mejor) | 0,2565 | 0,2522 |
| Síntesis de 6 enunciados (Apple M5) | 7.581,2 ms (2 hilos) | 2.509,2 ms (1 hilo) |
| Síntesis de 6 enunciados (AMD EPYC, 1 hilo) | 29,49 s | 27,67 s (−6,2%) |
| Latencia del primer audio (AMD EPYC, 1 hilo) | 148 ms | 379 ms (2,6× más lento) |
| Factor de tiempo real | 7,65× | 21,8× |
| Peso total de archivos | 345,9 MB | 217,4 MB |
| Pico de RAM (benchmark) | 786,8 MB | 358,1 MB |
| Bucle por frame en móvil (Snapdragon 675) | No medido | 53,7 ms a 4 hilos (síncrono) |

Condiciones: velocidad medida en dos ejecuciones calentadas en el mismo Apple M5 con la misma carga de 6 enunciados (original: 2 hilos, ~58 s de audio; motor C: 1 hilo, 54,65 s de audio). Calidad medida en comparación ASR en el mismo entorno (faster-whisper large-v3-turbo en Modal). En AMD EPYC (mediana de 3 ejecuciones calentadas, 1 hilo cada una), el original es mejor para latencia del primer audio; el motor C es mejor para síntesis de archivo completo.

## Requisitos de hardware

- VRAM/RAM: pico de RAM de 358,1 MB en benchmark; pesos de 217,4 MB.
- GPU recomendadas: no requiere GPU; la inferencia es en CPU. No se han publicado datos de GPU.
- Cabe en GPU de consumo: no aplica (ejecución en CPU).
- Plataformas verificadas: macOS Apple Silicon (con rutas SME si la CPU lo expone), Linux x86_64 (AVX2 base, AVX-VNNI con despacho runtime), Windows x86_64 (zig cc, AVX-VNNI runtime), Android arm64 (Snapdragon 675 con dotprod/LSE/RCPC).
- Opciones de despliegue: CLI `gap_tts` (solo compilador C, libm, pthread), wrapper Python `PocketC` (requiere numpy, tokenizers, onnxruntime y soundfile), `bench_server.py` para servidor.
- Latencia y throughput: 21,8× tiempo real en Apple M5; 27,67 s totales para 6 enunciados en AMD EPYC a 1 hilo; 53,7 ms por frame en Snapdragon 675 a 4 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (CER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gapiring Large C | 327 M | No disponible | 0,2522 | MIT (código) / CC BY 4.0 (pesos) | Hugging Face (código y pesos) |
| Gapiring Large v2 (original) | 327 M | No disponible | 0,2565 | No disponible en la información | Hugging Face (`islomov/gapi-uz-gapiring-v2`) |
| Kyutai Pocket TTS | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han encontrado datos de otros modelos TTS en uzbeko en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta uzbeko e inglés; no hay evidencia de otros idiomas.
- Riesgo de alucinación en la síntesis: errores de pronunciación o contenido no fiel al texto de entrada; el CER medio de 0,2522 indica una tasa de error significativa.
- La latencia del primer audio en AMD EPYC es 2,6× peor que el original (379 ms frente a 148 ms); el original es preferible para arranques en vivo en esa CPU.
- La licencia del código es MIT, pero los pesos están bajo CC BY 4.0 en un repositorio separado; verificar atribución en uso comercial.
- El repositorio de código no incluye los pesos; hay que descargarlos del repositorio de pesos enlazado.
- Los logs de investigación, micro-benchmarks y notas internas de desarrollo no se incluyen.
- El wrapper Python y el benchmark requieren dependencias adicionales (numpy, tokenizers, onnxruntime, soundfile), aunque el núcleo en C no.
- No se dispone de información sobre sesgos del modelo base ni sobre su proceso de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inspirebek/gapiring-large-c
- Repositorio de pesos: https://huggingface.co/inspirebek/gapiring-large-c-model
- Modelo base: https://huggingface.co/islomov/gapi-uz-gapiring-v2
