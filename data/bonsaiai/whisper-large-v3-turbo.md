# bonsaiai/whisper-large-v3-turbo

## Resumen

`bonsaiai/whisper-large-v3-turbo` es una conversión cuantizada de `openai/whisper-large-v3-turbo`, el modelo de reconocimiento automático del habla (ASR) de OpenAI, empaquetada por el proyecto bonsaiai para ejecutarse directamente sobre unidades de procesamiento neuronal (NPU) en lugar de GPU o CPU. El repositorio no contiene pesos en formato transformers, GGUF estándar ni ONNX, sino exports específicos por acelerador: AMD XDNA2 (Ryzen AI), Apple Neural Engine vía Core AI, y Qualcomm Hexagon (QNN v73/v81 y ggml-hexagon).

El modelo base es un transformer encoder-decoder de ~809 millones de parámetros con capacidad de transcripción en 99 idiomas, marcas de tiempo y detección de idioma. Esta conversión mantiene esas capacidades en tablas de 8 bits, con un peso total en disco de 6,3 GB repartido entre los distintos formatos de exportación. Es relevante porque permite ejecutar ASR de alta calidad en portátiles con NPU integrada (Ryzen AI Strix Point, Snapdragon X/X2, Mac con Neural Engine) sin depender de GPU dedicada, con requisitos de memoria de 1,2 a 2,2 GB en ejecución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parámetros totales | 808.878.080 (~809 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (ventana de audio de 30 s en Whisper estándar) |
| Tipos de cuantización | Tablas de 8 bits (lut8 en Core AI, 8-bit en ggml-hexagon y QNN) |
| Idiomas soportados | 99 (según model card del autor) |
| Licencia | MIT |
| Formato de pesos | Exports propietarios bonsaiai por NPU: `amd-xdna2` (IRON), `coreai`/`coreai-<chip>`, `qnn-v73`, `qnn-v81`, `ggml-hexagon` (GGUF), más `any/tables.safetensors` y tokenizer |

## Arquitectura y entrenamiento

El modelo base `openai/whisper-large-v3-turbo` es un transformer encoder-decoder derivado de Whisper large-v3, con el decoder reducido a 4 capas (frente a las 32 del large-v3 completo), lo que explica el tamaño de ~809 M de parámetros. Está entrenado por OpenAI sobre pares audio-texto multilingües y soporta transcripción, traducción y marcas de tiempo a nivel de segmento.

Esta conversión no reentrena el modelo: cuantiza los pesos a 8 bits y los compila para cada backend de NPU. En el caso de `qnn-<arch>`, los contextos ya están compilados por el driver del HTP correspondiente, de modo que la máquina no necesita compilar nada en tiempo de ejecución. En `coreai`, la compilación se realiza en el Mac la primera vez (o se usa la carpeta `coreai-<chip>` precompilada para el Neural Engine concreto). En `ggml-hexagon` se emplea el backend Hexagon de ggml sobre un archivo GGUF. No se han publicado detalles sobre el proceso de cuantización (calibración, método exacto) en la información disponible.

## Capacidades

- Transcripción automática de voz en 99 idiomas con detección automática de idioma.
- Generación de marcas de tiempo (timestamps) a nivel de segmento.
- Traducción de audio a texto en inglés (capacidad heredada de Whisper).
- Ejecución en NPU sin GPU dedicada: AMD XDNA2, Apple Neural Engine, Qualcomm Hexagon.
- Inferencia en 8 bits con huella de memoria reducida (1,2–2,2 GB en ejecución).
- No soporta tool calling, function calling ni modo agente: es un modelo ASR puro.
- No tiene capacidades de visión, razonamiento multi-paso ni generación de texto libre más allá de la transcripción.

## Casos de uso

- Transcripción local en portátiles con NPU: en un Ryzen AI Strix Point o un Snapdragon X, el modelo transcribe audio en 8 bits usando 1,4–2,2 GB de memoria, sin GPU ni conexión a la nube, adecuado para aplicaciones de privacidad (reuniones, notas de voz).
- Subtitulado y actas de reuniones: la salida con timestamps permite generar subtítulos sincronizados y actas segmentadas en herramientas de productividad que corren en Windows on Arm o macOS.
- Dictado por voz en aplicaciones de escritorio: integración mediante el CLI `bonsaiai-audio transcribe -m whisper-large-v3-turbo` para convertir voz a texto en editores o asistentes locales.
- Pipeline de transcripción multilingüe en servidores edge: con 99 idiomas y detección automática, se puede desplegar en dispositivos con NPU Qualcomm para transcripción de llamadas o atención al cliente sin enviar audio a terceros.
- Accesibilidad: generación de transcripciones en tiempo casi real para personas con discapacidad auditiva en entornos donde no hay GPU disponible.
- Procesamiento por lotes de archivos de audio en Mac: usando el export `coreai` compilado una vez, se pueden transcribir carpetas completas de audio aprovechando el Neural Engine con bajo consumo energético.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la del modelo base (`openai/whisper-large-v3-turbo`) para evaluar calidad, pero no incluye métricas propias de la versión cuantizada.

## Requisitos de hardware

- VRAM/memoria en ejecución: 2,2 GB en AMD XDNA2, 1,2 GB en Apple Neural Engine, 1,4 GB en Qualcomm Hexagon (QNN y ggml).
- Memoria mínima de máquina: 8 GB según la tabla del autor.
- Descarga por plataforma: 1,11 GB (AMD XDNA2), 0,97 GB (Core AI), 0,88 GB (QNN y ggml-hexagon).
- GPU recomendadas: no aplica; el modelo está diseñado exclusivamente para NPU. No se ejecuta con transformers, llama.cpp estándar ni ONNX Runtime.
- Cabe en consumer: sí, en portátiles con Ryzen AI (Strix Point o posterior), Snapdragon X/X2 y Mac con Neural Engine (M1–M5 y variantes c/s/d).
- Opciones de despliegue: únicamente el runtime `bonsaiai` (`bonsaiai-audio transcribe -m whisper-large-v3-turbo`), que descarga automáticamente la carpeta correspondiente a la NPU detectada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto audio | Licencia | Ejecución en NPU | Disponibilidad |
|---|---|---|---|---|---|
| bonsaiai/whisper-large-v3-turbo | ~809 M | No disponible (Whisper estándar: 30 s) | MIT | Sí (AMD XDNA2, Apple ANE, Qualcomm Hexagon) | Hugging Face, runtime bonsaiai |
| openai/whisper-large-v3-turbo | ~809 M | 30 s | MIT | No (requiere GPU/CPU con transformers o similar) | Hugging Face |
| openai/whisper-large-v3 | ~1,55 B | 30 s | MIT | No | Hugging Face |
| whisper-small | ~244 M | 30 s | MIT | Parcial vía ggml/whisper.cpp en CPU | Hugging Face |

La ventaja diferencial de esta conversión es la ejecución nativa en NPU con cuantización a 8 bits y empaquetado por acelerador; el modelo base ofrece la misma calidad sin cuantizar pero requiere GPU o CPU.

## Limitaciones y advertencias

- Solo funciona con el runtime `bonsaiai`; no es compatible con transformers, llama.cpp ni ONNX, y `config.json` no es un config de transformers.
- La cuantización a 8 bits puede degradar ligeramente la precisión de transcripción frente al modelo original en audio con ruido o acentos poco representados; no se han publicado métricas que lo cuantifiquen.
- Riesgo de alucinación típico de Whisper en silencios, música o audio de baja calidad (repeticiones, texto inventado).
- La cobertura de los 99 idiomas es desigual; el rendimiento en idiomas con pocos datos de entrenamiento es inferior.
- Licencia MIT heredada del modelo base; permite uso comercial, pero conviene verificar los términos del runtime bonsaiai por separado.
- La disponibilidad de carpetas por chip es limitada: un Mac sin carpeta `coreai-<chip>` debe compilar en el primer uso, lo que añade latencia inicial.
- El soporte de Windows para AMD XDNA2 está marcado como "no comprobado todavía" en la model card.
- Repositorio con muy poca tracción (110 descargas, 0 likes) y creado en diciembre de 2026; la madurez del ecosistema bonsaiai no está contrastada.

## Enlaces

- Hugging Face: https://huggingface.co/bonsaiai/whisper-large-v3-turbo
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Runtime bonsaiai: https://github.com/shibukawa/bonsaiai
