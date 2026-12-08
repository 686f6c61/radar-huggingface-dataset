# bonsaiai/whisper-large-v3-turbo

## Resumen

`bonsaiai/whisper-large-v3-turbo` es una conversión del modelo de reconocimiento automático del habla `openai/whisper-large-v3-turbo` de OpenAI, empaquetada por el proyecto bonsaiai para ejecutarse directamente sobre unidades de procesamiento neuronal (NPU) en lugar de GPU o CPU. El repositorio no contiene los pesos originales en formato transformers, sino exportaciones específicas para dos familias de hardware: NPUs AMD XDNA2 (arquitectura Strix Point y posteriores, vía IRON) y el Apple Neural Engine (vía Core AI). Los pesos se almacenan en tablas de 8 bits, lo que reduce el tamaño de descarga a aproximadamente 1 GB por plataforma.

El modelo hereda las capacidades del Whisper large-v3-turbo original: transcripción de voz a texto en 99 idiomas, con marcas de tiempo y detección de idioma. La contribución de bonsaiai es exclusivamente de despliegue: permite ejecutar el modelo en hardware de bajo consumo sin necesidad de convertirlo previamente, mediante su propia CLI (`bonsaiai-audio transcribe`) y un sistema de descarga selectiva que solo trae los ficheros que la NPU de la máquina puede ejecutar.

Es relevante para desarrolladores que quieran inferencia de ASR local en portátiles y equipos de escritorio con NPU integrada (Ryzen AI, Apple Silicon), donde el consumo energético y la latencia son críticos. No es un modelo entrenado desde cero ni un fine-tune: es una cuantización y reempaquetado del checkpoint oficial, y no funciona con transformers, llama.cpp ni ONNX Runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo), exportado a formato NPU (IRON para AMD XDNA2, Core AI para Apple Neural Engine) |
| Parametros totales | no disponible (el modelo base Whisper large-v3-turbo tiene 809 M según su model card oficial; este repo no lo declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, heredada de Whisper) |
| Tipos de cuantizacion | Tablas de 8 bits (lut8 en la exportación Core AI); pesos cuantizados a 8 bits |
| Idiomas soportados | 99 idiomas (heredado del modelo base; el repo no lista idiomas explícitamente) |
| Licencia | MIT |
| Formato de pesos | Formato propietario bonsaiai: `amd-xdna2/*` (IRON), `coreai/*` y `coreai-<chip>/*` (Core AI), más `any/tables.safetensors` y tokenizer |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper large-v3-turbo: un transformer encoder-decoder con atención estándar, entrenado por OpenAI sobre datos de audio multilingüe y optimizado para reducir el número de capas del decoder respecto a large-v3 (de 32 a 4 capas en el decoder), lo que acelera la inferencia manteniendo calidad cercana al modelo grande. Este repositorio no aporta entrenamiento adicional: es una conversión de pesos (cuantización a 8 bits y exportación a IRON y Core AI) del commit `41f01f3fe87f28c78e2fbf8b568835947dd65ed9` del modelo original.

La innovación técnica relevante aquí no está en el modelo sino en el pipeline de despliegue de bonsaiai: exportación a IRON para NPUs AMD XDNA2, compilación ahead-of-time por chip para el Neural Engine de Apple (`coreai-h13g` para M1, `h14g` M2, `h15g` M3, `h16g` M4, `h17g` M5 y sus variantes c/s/d), y un esquema de descarga selectiva que evita bajar el checkpoint completo. El repositorio separa las tablas de embeddings y el tokenizer (`any/`) de las exportaciones por plataforma, de modo que cada máquina descarga solo lo que su NPU ejecuta.

## Capacidades

- Transcripción de voz a texto en 99 idiomas, con detección automática de idioma.
- Generación de marcas de tiempo a nivel de segmento.
- Ejecución sobre NPU: AMD Ryzen AI XDNA2 (Strix Point y posteriores) en Linux (Windows vía XRT no verificado) y Apple Neural Engine en macOS 27 o superior.
- Inferencia local sin GPU dedicada, con consumo de memoria declarado de 2,2 GB (AMD) y 1,2 GB (Apple).
- Descarga selectiva por plataforma mediante `hf download --include "amd-xdna2/*"` o el gestor automático de bonsaiai.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No incluye capacidades de visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripción local en portátiles con Ryzen AI: un equipo con NPU XDNA2 puede transcribir reuniones o notas de voz sin enviar audio a la nube, usando `bonsaiai-audio transcribe -m whisper-large-v3-turbo` y consumiendo unos 2,2 GB de memoria.
- Subtitulado automático en Macs con Apple Silicon: la exportación Core AI compila para el Neural Engine del chip concreto (M1 a M5), permitiendo generar subtítulos con marcas de tiempo en flujos de edición de vídeo locales.
- Actas de reuniones y notas de voz multilingües: la cobertura de 99 idiomas y la detección automática de idioma permiten transcribir conversaciones mixtas sin configurar el idioma manualmente.
- Procesamiento por lotes de archivos de audio en servidores de borde: al ejecutarse en NPU integrada, se puede desplegar en equipos de bajo consumo para transcribir grandes volúmenes de grabaciones sin GPU.
- Accesibilidad: generación de transcripciones en tiempo casi real para personas con discapacidad auditiva en aplicaciones de escritorio, aprovechando la latencia baja de la NPU frente a CPU.
- Investigación en ASR eficiente: sirve como referencia para comparar la calidad de Whisper large-v3-turbo cuantizado a 8 bits en NPU frente a la versión en fp16 en GPU.
- Preprocesado de datasets de voz: transcripción masiva de corpus de audio para etiquetado previo a entrenamiento de otros modelos, en máquinas sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la del modelo base (`openai/whisper-large-v3-turbo`) para datos de calidad y no incluye métricas propias de la versión cuantizada. Tampoco se declaran cifras de latencia ni de throughput por NPU.

## Requisitos de hardware

- NPU AMD Ryzen AI XDNA2 (Strix Point y posteriores): memoria de máquina mínima 8 GB, memoria en ejecución 2,2 GB, descarga 1,11 GB. Linux verificado; Windows vía XRT no verificado.
- Apple Neural Engine (cualquier Mac con Core AI, macOS 27 o superior): memoria mínima 8 GB, memoria en ejecución 1,2 GB, descarga 0,97 GB. Carpetas por chip: `coreai-h13g` (M1), `h14g` (M2), `h15g` (M3), `h16g` (M4), `h17g` (M5) y variantes c/s/d; si no existe carpeta para el chip, se compila `coreai` en el primer uso.
- No se ejecuta en GPU NVIDIA/AMD convencionales, CPU ni en runtime transformers, llama.cpp u ONNX: requiere el runtime bonsaiai.
- Opciones de despliegue: CLI `bonsaiai-audio`, descarga manual con `hf download`, gestor automático de modelos de bonsaiai (`models.yaml`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Ejecución |
|---|---|---|---|---|---|
| bonsaiai/whisper-large-v3-turbo | no declarado (base 809 M) | 30 s por segmento | 99 | MIT | NPU AMD XDNA2 y Apple Neural Engine (runtime bonsaiai) |
| openai/whisper-large-v3-turbo | 809 M | 30 s por segmento | 99 | MIT | GPU/CPU (transformers, faster-whisper, etc.) |
| openai/whisper-large-v3 | 1,55 mil M | 30 s por segmento | 99 | MIT | GPU/CPU |
| Whisper small | 244 M | 30 s por segmento | 99 | MIT | GPU/CPU, incluso en hardware modesto |

La diferencia principal frente a las alternativas es el soporte nativo de NPU y el empaquetado por plataforma; en calidad y cobertura lingüística es equivalente a Whisper large-v3-turbo, y algo inferior a large-v3 en tareas difíciles según la documentación de OpenAI.

## Limitaciones y advertencias

- Solo funciona con el runtime bonsaiai: no es compatible con transformers, llama.cpp, ONNX Runtime ni otras herramientas estándar; `config.json` no es un fichero de configuración de transformers.
- La cuantización a 8 bits puede degradar ligeramente la precisión de transcripción frente al modelo original en fp16, especialmente en audio con ruido o acentos marcados; no se han publicado mediciones de esta degradación.
- Riesgo de alucinación típico de Whisper: en segmentos silenciosos o audio ininteligible puede generar texto inventado; conviene aplicar detección de silencios y filtros de confianza en producción.
- Sesgos heredados del corpus de entrenamiento de OpenAI (dominio de inglés y europeo, posible peor rendimiento en lenguas de bajos recursos y variedades dialectales).
- Cobertura de plataformas limitada: AMD solo verificado en Linux; Apple requiere macOS 27 o superior y compilación en el primer uso si no hay carpeta para el chip.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni comunidad que lo valide.
- La licencia MIT del modelo base se mantiene, pero el formato de pesos y el runtime son específicos de bonsaiai; verificar los términos del proyecto bonsaiai para uso comercial del runtime.
- No apto para tareas que no sean ASR: no hay tool calling, agentes ni razonamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/whisper-large-v3-turbo
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Runtime bonsaiai: https://github.com/shibukawa/bonsaiai
- Commit del modelo base referenciado: `41f01f3fe87f28c78e2fbf8b568835947dd65ed9`
