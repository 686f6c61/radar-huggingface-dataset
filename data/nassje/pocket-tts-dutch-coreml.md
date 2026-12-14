# Nassje/pocket-tts-dutch-coreml

## Resumen

Pocket TTS Dutch Core ML es una conversión del modelo de síntesis de voz Pocket TTS de Kyutai al formato Core ML de Apple, realizada por el desarrollador Nassje. El modelo original es un sistema de text-to-speech en neerlandés con un transformer de 6 capas que forma parte de la familia Pocket TTS 4.0.1. Esta versión empaqueta los pesos en módulos `.mlmodelc` optimizados para ejecutarse en el Neural Engine de dispositivos Apple (iPhone, iPad y Mac), lo que permite síntesis de voz completamente local y con el dispositivo bloqueado.

La relevancia de esta ficha radica en que demuestra el patrón de despliegue on-device de modelos TTS en el ecosistema Apple: los pesos no se han reentrenado ni ajustado, solo se han convertido y reorganizado siguiendo el esquema de paquetes de idioma de FluidInference (v2.1). El modelo se distribuye con la voz `daan`, derivada de una grabación del hablante 11290 del dataset CML-TTS, y está pensado para la aplicación Brisk, que lo descarga para leer en neerlandés en voz alta.

El tamaño del repositorio es de 0,7 GB y la licencia es CC BY 4.0, tanto para la conversión como para el modelo base. No se dispone de información sobre el número total de parámetros ni sobre la longitud de contexto del modelo original en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 6 capas (Pocket TTS de Kyutai), con decodificador flow y decodificador de audio Mimi |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos en 16 bits (modelo de lenguaje y decodificador flow) y 32 bits (decodificador de sonido); no se documentan otros formatos |
| Idiomas soportados | Neerlandés (nl) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Core ML (`.mlmodelc`), con tokenizer en formato SentencePiece (`tokenizer.model`) y embeddings/voz en `constants_bin/` |

## Arquitectura y entrenamiento

El modelo base es Pocket TTS de Kyutai, un sistema de síntesis de voz que combina un transformer de 6 capas (modelo de lenguaje) con un decodificador flow que genera fotogramas de audio y un decodificador Mimi que convierte esos fotogramas en muestras de audio. La conversión a Core ML reorganiza estos componentes en cuatro módulos: `cond_prefill_ane` (entrada de voz y texto), `flowlm_step_ane` (modelo de lenguaje, ejecutado una vez cada 80 ms de habla), `flow_decoder_fused` (generación de fotogramas de sonido) y `mimi_decoder` (conversión a muestras). Los módulos `_ane` están reescritos para el Neural Engine, de modo que nada se ejecuta en la GPU, lo que permite el funcionamiento con el dispositivo bloqueado.

No se ha realizado ningún entrenamiento ni ajuste fino en esta conversión: los pesos son los de Kyutai, únicamente convertidos y reorganizados. El tokenizer se ha reescrito desde `tokenizer.json` al formato `tokenizer.model` de SentencePiece. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo original utilizó RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en neerlandés a partir de texto de entrada.
- Generación de audio en tiempo real con pasos de 80 ms por fotograma de habla.
- Ejecución on-device en el Neural Engine de Apple, sin conexión a red.
- Funcionamiento con el dispositivo bloqueado (no requiere GPU).
- Voz integrada `daan`, derivada del hablante 11290 del dataset CML-TTS.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Lectura en voz alta en aplicaciones iOS/macOS: la app Brisk descarga el modelo y lee texto en neerlandés en el dispositivo, incluso con la pantalla bloqueada, gracias a la ejecución en el Neural Engine.
- Accesibilidad para personas con discapacidad visual: integración en lectores de pantalla o apps de asistencia que necesiten síntesis de voz neerlandesa local y sin latencia de red.
- Aprendizaje de idiomas: reproducción de pronunciación neerlandesa en apps educativas que requieran TTS offline en iPhone o iPad.
- Asistentes de voz embebidos: generación de respuestas habladas en neerlandés dentro de apps de productividad o domótica, sin depender de servicios en la nube.
- Audiolibros y podcasts generados: conversión de texto largo a audio en neerlandés en dispositivos Apple, con procesamiento local y privacidad de los datos.
- Prototipado de interfaces de voz: uso del paquete Core ML como referencia para desarrolladores que quieran integrar TTS neerlandés en apps Swift o SwiftUI mediante Core ML.
- Traducción y doblaje local: combinación con modelos de traducción on-device para generar audio neerlandés a partir de texto en otros idiomas, manteniendo todo el pipeline en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo se ejecuta en el Neural Engine y la GPU no se utiliza en la versión `_ane`.
- GPU recomendadas: no aplica para la versión actual; la versión anterior (`cond_prefill.mlmodelc` y `flowlm_step.mlmodelc`) se ejecuta en la GPU del dispositivo Apple.
- Compatibilidad con GPU de consumo: el modelo está diseñado para iPhone, iPad y Mac con Neural Engine; no se documenta soporte para GPUs NVIDIA o AMD.
- Opciones de despliegue: Core ML en apps iOS/macOS; la app Brisk 1.0 a 1.2 descarga la versión anterior desde el commit `b61d8271307a1b8f4f97dcf7b44715421cda55b9`.
- Latencia y throughput: no disponibles; se documenta un paso del modelo de lenguaje cada 80 ms de habla, pero no se especifican tiempos de inferencia totales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Pocket TTS Dutch Core ML (este) | no disponible (6 capas) | no disponible | Neerlandés | CC BY 4.0 | Core ML | Hugging Face |
| kyutai/pocket-tts | no disponible (6 capas) | no disponible | Multilingüe (incluye neerlandés) | CC BY 4.0 | no disponible | Hugging Face |
| FluidInference/pocket-tts-coreml | no disponible | no disponible | Multilingüe (paquetes de idioma) | no disponible | Core ML | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta neerlandés; no se documentan otros idiomas.
- No se han publicado benchmarks ni métricas de calidad de síntesis (MOS, WER, etc.).
- El modelo no ha sido entrenado ni ajustado; cualquier limitación del Pocket TTS original se hereda.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero Kyutai exige no imitar ni clonar la voz de una persona sin su consentimiento explícito y legal.
- La voz `daan` proviene de una grabación real del dataset CML-TTS; su uso debe respetar las condiciones de dicha licencia.
- La versión `_ane` requiere Neural Engine; en dispositivos sin él, debe usarse la versión anterior basada en GPU.
- No se documentan sesgos específicos, pero al ser un modelo entrenado con datos de habla, puede reflejar sesgos acústicos y lingüísticos del corpus original.
- Riesgo de alucinación no aplica directamente a TTS, pero puede producir pronunciaciones incorrectas o artefactos en texto fuera de dominio.

## Enlaces

- [Hugging Face: Nassje/pocket-tts-dutch-coreml](https://huggingface.co/Nassje/pocket-tts-dutch-coreml)
- [Modelo base: kyutai/pocket-tts](https://huggingface.co/kyutai/pocket-tts)
- [FluidInference/pocket-tts-coreml](https://huggingface.co/FluidInference/pocket-tts-coreml)
- [Scripts de conversión de FluidInference](https://github.com/FluidInference/mobius)
- [App Brisk](https://briskapp.pages.dev)
- [Dataset CML-TTS (OpenSLR 146)](https://www.openslr.org/146/)
