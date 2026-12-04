# isfs/libra-tts-rk3588

## Resumen

Libra-TTS RK3588 es un componente de inferencia optimizado para hardware, no un modelo completo. Se trata concretamente del vocoder decodificador del modelo Libra-TTS de Ekam, convertido a formato RKNN en precisión FP16 mediante RKNN-Toolkit2 v2.5.0 y dirigido a la NPU del SoC Rockchip RK3588 (3 núcleos, 6 TOPS). El autor de la conversión es el usuario isfs, y el modelo base subyacente es Ekam/Libra-TTS, publicado bajo licencia Apache 2.0.

El repositorio contiene únicamente el fichero `decoder_rk3588_fp16.rknn` (unos 0,3 GB en total), que no puede generar voz por sí solo: requiere el resto de componentes del modelo original (talker y predictor en ONNX, más tokenizer y configuración) ejecutándose en CPU. La propuesta es una arquitectura de inferencia híbrida CPU + NPU: el transformer autorregresivo y el predictor de código acústico corren en los cuatro núcleos Cortex-A76 del RK3588 vía ONNX Runtime, mientras que el decodificador de códec se descarga en la NPU.

Es relevante porque permite ejecutar TTS neural de calidad en placas SBC de bajo consumo (RK3588), un escenario típico de dispositivos embebidos, kioscos o asistentes locales, donde no hay GPU dedicada. La salida es audio a 24 kHz con tramas de 12,5 Hz y chunks fijos de 8 tramas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS con transformer autorregresivo (talker) + predictor de código acústico + decodificador de códec (vocoder); el componente de este repo es el decodificador compilado a RKNN |
| Parametros totales | no disponible (el repo solo incluye el decodificador; `talker.onnx` ~1,11 GB y `predictor.onnx` ~175 MB en el modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de atención causal de 71 tramas en el decodificador) |
| Tipos de cuantizacion | FP16 (decodificador RKNN); FP32 / INT8 para los componentes ONNX en CPU |
| Idiomas soportados | en, zh, ja, ko, de, fr, ru, pt, es, it, ar, hi, nl, pl, tr, vi (16 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | RKNN (`.rknn`) para NPU; ONNX para los componentes CPU del modelo base |

## Arquitectura y entrenamiento

El modelo base Libra-TTS es un sistema de síntesis de voz neural con una arquitectura en tres etapas: un transformer autorregresivo (talker) que genera códigos acústicos, un predictor residual que refina esos códigos y un decodificador de códec (vocoder) que convierte los códigos en forma de onda de audio. La conversión aquí presentada afecta solo a la tercera etapa: el decodificador se compiló con RKNN-Toolkit2 2.5.0 para `target_platform="rk3588"` en FP16, con un tamaño de chunk fijo de 8 tramas y preservación de estado recurrente/KV causal de 23 tensores (ventana de atención de 71 tramas).

El decodificador trabaja a 24 kHz, con 1920 muestras por trama a una tasa de 12,5 Hz. Los chunks parciales (menos de 8 tramas) se rellenan con padding y se recortan automáticamente en el wrapper de inferencia. No se dispone de información sobre el dataset de entrenamiento, número de tokens ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en 16 idiomas, incluyendo español, inglés, chino, japonés, coreano, alemán, francés, ruso, portugués, italiano, árabe, hindi, neerlandés, polaco, turco y vietnamita.
- Generación de audio a 24 kHz con calidad de códec neural.
- Soporte de selección de voz (el ejemplo de la model card usa `voice="nina"`).
- Inferencia híbrida CPU + NPU: el decodificador se ejecuta en la NPU del RK3588 y el resto del pipeline en los núcleos Cortex-A76.
- Ejecución en dispositivos embebidos sin GPU dedicada.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Asistentes de voz locales en dispositivos embebidos: el pipeline híbrido permite sintetizar respuestas habladas en una placa RK3588 sin conexión a la nube, usando la NPU para el decodificador y la CPU para el resto.
- Kioscos interactivos y señalización digital: integración de TTS multilingüe en pantallas informativas o puntos de atención al público con hardware de bajo coste.
- Domótica y electrodomésticos con interfaz hablada: respuestas de voz en tiempo real en dispositivos del hogar que incorporan un RK3588.
- Lectura de textos y accesibilidad: conversión de texto a voz para personas con discapacidad visual en dispositivos portátiles de bajo consumo.
- Sistemas de navegación o automoción embebida: anuncios de voz locales con latencia controlada y sin dependencia de servicios externos.
- Prototipado de productos de voz en SBC: validación de experiencias de voz antes de migrar a hardware dedicado, aprovechando el soporte de 16 idiomas.
- Educación y aprendizaje de idiomas: generación de pronunciaciones en múltiples idiomas en dispositivos autónomos de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: SoC Rockchip RK3588 con NPU de 3 núcleos (6 TOPS) y driver `rknpu` instalado.
- El decodificador RKNN ocupa unos 0,3 GB (repo completo); el talker ONNX pesa ~1,11 GB y el predictor ~175 MB, que se ejecutan en CPU.
- Memoria: no se especifica RAM mínima; el pipeline completo requiere cargar en memoria los componentes ONNX y el modelo RKNN.
- No cabe en GPU consumer porque no está pensado para GPU: es específico de la NPU del RK3588.
- Despliegue: `rknn-toolkit-lite2` para la NPU y `onnxruntime` para la CPU, con el paquete `libra-tts[onnx]`.
- Se recomienda fijar el proceso a los núcleos Cortex-A76 (cores 4-7) con `taskset -c 4-7` para evitar los núcleos Cortex-A55 de eficiencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / tramas | Idiomas | Licencia | Hardware |
|---|---|---|---|---|---|
| Libra-TTS RK3588 (este repo) | Decodificador TTS compilado a RKNN | Chunks de 8 tramas, ventana de 71 | 16 | Apache 2.0 | NPU RK3588 + CPU |
| Ekam/Libra-TTS (base) | Pipeline TTS completo (ONNX) | no disponible | 16 | Apache 2.0 | CPU/GPU genérica |
| Otros TTS embebidos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos TTS en la información proporcionada.

## Limitaciones y advertencias

- El repositorio contiene solo el decodificador: no genera voz por sí solo; es imprescindible descargar `talker.onnx`, `predictor.onnx`, tokenizer y configuración desde Ekam/Libra-TTS.
- Dependencia estricta de hardware Rockchip RK3588 y del driver NPU `rknpu`; no es portable a otras plataformas sin recompilación.
- El chunk fijo de 8 tramas obliga a padding y recorte en chunks parciales, lo que puede introducir artefactos en los bordes si el wrapper no se implementa correctamente.
- No se documentan sesgos, tasas de alucinación ni evaluación de calidad de audio en la información disponible.
- El rendimiento depende de la correcta asignación de núcleos; sin `taskset` puede degradarse al usar los núcleos de eficiencia.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Ekam/Libra-TTS.
- No se especifican requisitos de memoria RAM ni latencias, lo que dificulta planificar producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/isfs/libra-tts-rk3588
- Modelo base: https://huggingface.co/Ekam/Libra-TTS
- RKNN-Toolkit2: https://github.com/rockchip-linux/rknn-toolkit2
- Paquete libra-tts: la model card indica instalación vía `pip install "libra-tts[onnx]"` desde un repositorio de GitHub no especificado en la información disponible.
