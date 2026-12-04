# archivartaunik/SmallBE_TTS_Advanced

## Resumen

SmallBE TTS Advanced, publicado por el usuario archivartaunik bajo el identificador `archivartaunik/SmallBE_TTS_Advanced`, es un modelo compacto de síntesis de voz (text-to-speech) para el idioma bielorruso. Se distribuye principalmente en formato ONNX y se ejecuta mediante `onnxruntime`, con un tamaño de repositorio de aproximadamente 0,1 GB. El modelo se apoya en la arquitectura `tiny-voca-it` e incorpora un vocoder neuronal integrado, lo que permite generar audio a 24 kHz de forma totalmente local y sin dependencias de red.

La propuesta técnica del modelo combina una red acústica de 4,54 millones de parámetros con un vocoder neuronal de 2,22 millones de parámetros, además de un front-end fonético offline compuesto por `BelG2P` y el modelo de acentuación `StressML`. Esta combinación resuelve el problema de la conversión texto-a-fonema (G2P) en bielorruso sin necesidad de servicios externos, un aspecto crítico para un idioma con recursos limitados y con reglas de acentuación no triviales.

El modelo resulta relevante porque ofrece una alternativa ligera y desplegable en entornos con recursos modestos para una lengua de bajos recursos, con dos voces predefinidas (`MALE1` y `FEMALE1`) y control de velocidad, tono y rango de entonación. Su licencia Apache-2.0 para los pesos facilita su integración en proyectos comerciales, aunque los módulos de normalización y G2P procedentes de BelVoice tienen licencia LGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | tiny-voca-it (red acústica + vocoder neuronal integrado) |
| Parametros totales | 4.543.051 (red acústica) + 2.224.578 (vocoder) = 6.767.629 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (max_tokens = 512, max_frames = 3000, ≈ 32 s por frase) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos ONNX en precisión original y checkpoints PyTorch) |
| Idiomas soportados | bielorruso (be) |
| Licencia | Apache-2.0 (pesos y arquitectura); LGPL-3.0 (módulos BelVoice) |
| Formato de pesos | ONNX (`tiny-voca-be-vocoder.onnx`, `tiny-voca-be-dsp.onnx`), PyTorch (`best_inference.pt`, `vocoder.pt`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `tiny-voca-it`, una red acústica compacta de 4.543.051 parámetros entrenada durante 42.000 pasos con EMA de 0,999. El vocoder neuronal integrado cuenta con 2.224.578 parámetros y se entrenó durante 60.000 pasos mediante destilación a partir de `charactr/vocos-mel-24khz`. La frecuencia de muestreo es de 24.000 Hz con un hop de 256 muestras, y el vocabulario consta de 106 símbolos que combinan fonemas IPA, signos de puntuación y tokens especiales.

El front-end fonético es completamente offline: integra `BelG2P 1.1.0-SNAPSHOT` (compilado a TeaVM JavaScript), diccionarios de acentuación `GrammarDB`, normalización de números y el modelo neuronal de acentuación `StressML` en formato ONNX (`models/stress-ml.onnx`). Los datos de entrenamiento provienen de tres datasets de audio en bielorruso: `fosters/dzhordzh-oruel-1984-valer-budzevich-output_original`, `fosters/viktar_prau_dzin_output_original` y `fosters/ivan_ptashnikau_output_original`. No se especifica en la información disponible el número total de horas de audio ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Síntesis de voz en bielorruso a 24 kHz con dos voces: `MALE1` (índice 0) y `FEMALE1` (índice 1).
- Conversión texto-a-fonema (G2P) completamente offline mediante `BelG2P` y `StressML`, con normalización de números y acentuación automática.
- Control de velocidad de habla (`speed`, valor 1.0 = normal).
- Control de desplazamiento de tono (`pitch_shift`, ±0.058 ≈ ±1 semitono) y rango de entonación (`pitch_range`).
- Procesamiento de frases de hasta 512 tokens y 3000 frames (aproximadamente 32 segundos por frase); el texto largo se divide automáticamente en frases.
- Dos variantes de inferencia: una con vocoder neuronal integrado (`tiny-voca-be-vocoder.onnx`, ~28 MB) y otra ligera con vocoder DSP source-filter (`tiny-voca-be-dsp.onnx`, ~18,8 MB).
- Ejecución en Python vía `onnxruntime` o en Node.js (v22+) sin Python, ambas 100% offline.
- Entrada alternativa de IPA precalculado mediante `--ipa` para evitar dependencias de Node.js o Java.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- **Lectura de textos largos en bielorruso**: el modelo divide automáticamente el texto en frases y sintetiza cada una con control de velocidad y tono, adecuado para audiolibros o lectura de documentos en una lengua con pocos recursos TTS.
- **Accesibilidad para personas con discapacidad visual**: integración en lectores de pantalla o aplicaciones de asistencia que necesiten una voz bielorrusa offline, sin depender de servicios en la nube.
- **Sistemas de anuncios y avisos automatizados**: generación de mensajes de voz en transporte público, aeropuertos o comercios, donde la latencia baja y la ejecución local (sin red) son requisitos.
- **Aplicaciones educativas de aprendizaje de bielorruso**: pronunciación de vocabulario y frases con control de velocidad para facilitar la comprensión auditiva, usando las dos voces disponibles.
- **Prototipado de asistentes conversacionales en bielorruso**: el modelo puede servir como capa de salida de voz en un pipeline de asistente, combinado con un LLM y un ASR, gracias a su pequeño tamaño (~28 MB en ONNX) y a la inferencia offline.
- **Generación de contenido multimedia localizado**: doblaje o narración de vídeos y pódcast en bielorruso con ajuste de tono y velocidad, ejecutable en una máquina de desarrollo convencional.
- **Investigación en TTS para lenguas de bajos recursos**: el modelo y su front-end G2P offline sirven como base reproducible para experimentos con `tiny-voca-it` y para comparar vocoder neuronal frente a DSP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo ONNX principal ocupa ~28 MB y la variante DSP ~18,8 MB, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 3060, RTX 4090, A100, H100) puede ejecutar el modelo, aunque por su tamaño la CPU es suficiente en la mayoría de casos.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en dispositivos de gama baja.
- Opciones de despliegue: `onnxruntime` en Python (`speak_local.py`), Node.js v22+ (`speak_local.mjs`), y `onnxruntime-web` con WASM para entornos web.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| SmallBE TTS Advanced | 6,77 M (acústico + vocoder) | 512 tokens / 3000 frames | bielorruso | Apache-2.0 (LGPL-3.0 en módulos BelVoice) | ONNX, PyTorch |
| SmallBE TTS (versión previa) | no disponible | no disponible | bielorruso | Apache-2.0 | no disponible |
| tiny-voca-it (arquitectura base) | no disponible | no disponible | italiano (según proyecto original) | Apache-2.0 | no disponible |
| charactr/vocos-mel-24khz (vocoder de referencia) | no disponible | no disponible | multilingüe (vocoder) | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de estos modelos entre sí.

## Limitaciones y advertencias

- El modelo solo soporta bielorruso (`be`); no se documentan capacidades multilingües.
- La longitud máxima por frase es de 512 tokens y 3000 frames (≈ 32 segundos); textos más largos se dividen automáticamente, lo que puede afectar a la prosodia en los cortes.
- Solo dispone de dos voces (`MALE1` y `FEMALE1`), lo que limita la variedad de hablantes.
- No se documentan datos sobre sesgos, riesgo de alucinación acústica ni evaluación de calidad subjetiva (MOS) en la información disponible.
- La licencia Apache-2.0 cubre los pesos y la arquitectura, pero los módulos de normalización, acentuación y TeaVM de BelVoice tienen licencia LGPL-3.0, lo que puede condicionar su uso comercial si se redistribuyen dichos módulos.
- El uso del front-end G2P offline completo requiere Node.js v22+ en el PATH; sin él, hay que proporcionar el IPA manualmente o usar el fallback JVM/Space.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación en producción.
- La fecha de creación indicada (2026-12-03) es futura respecto a la fecha habitual de consulta, lo que conviene verificar antes de citar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/archivartaunik/SmallBE_TTS_Advanced
- Versión previa: https://huggingface.co/archivartaunik/SmallBE_TTS
- Arquitectura base tiny-voca-it: https://github.com/carbogninalberto/tiny-voca-it
- Apoyo al proyecto: https://buymeacoffee.com/tuteishygpt
- Dataset de entrenamiento 1: https://huggingface.co/datasets/fosters/dzhordzh-oruel-1984-valer-budzevich-output_original
- Dataset de entrenamiento 2: https://huggingface.co/datasets/fosters/viktar_prau_dzin_output_original
- Dataset de entrenamiento 3: https://huggingface.co/datasets/fosters/ivan_ptashnikau_output_original
