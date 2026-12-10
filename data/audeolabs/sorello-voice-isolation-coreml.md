# audeolabs/sorello-voice-isolation-coreml

## Resumen

Sorello Voice Isolation Core ML es un paquete de modelos de audio convertidos a Core ML para su ejecución local en Apple Silicon, desarrollado por Audeo Labs como componente opcional de su aplicación de dictado local Sorello. No se trata de un modelo de lenguaje ni de un transformer generativo, sino de un pipeline de tres componentes especializados en procesamiento de voz: segmentación de hablantes (pyannote/segmentation-3.0), verificación de hablante (Wespeaker ResNet34-LM) y separación de fuentes de voz (MossFormer2_SS_16K).

El paquete resuelve un problema concreto: aislar la voz del usuario de otras voces y ruidos de fondo durante el dictado, de modo que el motor de reconocimiento de voz solo reciba la señal del hablante principal. Se distribuye como descarga separada del modelo de transcripción estándar (audeolabs/kea-b-0.1-coreml) y solo se obtiene cuando el usuario activa la función "Only my voice" en el laboratorio experimental de la app.

La relevancia actual radica en su enfoque de inferencia totalmente local sobre Neural Engine y GPU de Apple, sin dependencia de servicios en la nube, y en su empaquetado con manifiesto de digests SHA-256 y atribución de licencias upstream. El repositorio ocupa 0,1 GB y contiene únicamente la carpeta `macos26/`, con un tamaño declarado de 137.384.470 bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline Core ML de tres componentes: segmentación de hablantes (pyannote/segmentation-3.0), encoder de hablante ResNet34 (Wespeaker VoxCeleb-LM) y separación de fuentes MossFormer2_SS_16K |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 para el encoder de hablante y MossFormer2; precisión del modelo de segmentación no especificada; embeddings AS-Norm en FP32 (`asnorm_cohort.f32bin`) |
| Idiomas soportados | no disponible (procesamiento acústico independiente del idioma) |
| Licencia | Mixta: MIT (segmentación), CC-BY-4.0 (encoder de hablante y cohorte AS-Norm), Apache-2.0 (MossFormer2) |
| Formato de pesos | `.mlmodelc` (Core ML compilado), `.f32bin` y `.json` para la cohorte AS-Norm |
| Plataforma | macOS 26 o posterior, Apple Silicon |
| Tamano del paquete | 137.384.470 bytes (carpeta `macos26/`) |
| Frecuencia de muestreo | 16 kHz (indicado por el nombre MossFormer2_SS_16K) |
| Verificación de integridad | Manifiesto `bundle.json` con SHA-256 por archivo; SHA-256 del manifiesto: `a6467ce14dd5c9bc422f613180d1b8016efec168002044fbe8895d47f94ba371` |

## Arquitectura y entrenamiento

El paquete no entrena modelos propios: es una conversión a Core ML de tres modelos upstream en revisiones concretas y fijadas. La segmentación de hablantes proviene de pyannote/segmentation-3.0 (revisión `e66f3d3b9eb0873085418a7b813d3b369bf160bb`), un modelo de diarización que detecta turnos de habla y solapamientos. El encoder de hablante es una conversión FP16 de Wespeaker/wespeaker-voxceleb-resnet34-LM (revisión `f0c48c298fd835726c27956a5d617bad7115627e`), una ResNet34 entrenada para verificación de hablante sobre VoxCeleb. La separación de fuentes usa una conversión FP16 de alibabasglab/MossFormer2_SS_16K (revisión `407cb030cd66340918ebb6c8cc63b18f8592cdbe`), un modelo de separación de habla a 16 kHz.

El componente de normalización de puntuaciones AS-Norm se materializa como una cohorte de 40 embeddings medios de hablante de 256 dimensiones, normalizados en L2, derivados de LibriSpeech `dev-clean` (OpenSLR SLR12). Según la model card, esta cohorte no contiene formas de onda de audio ni texto, solo los vectores agregados. El pipeline combina segmentación, extracción de embedding, comparación contra la cohorte y separación para producir una señal de voz aislada.

No se documentan en la información disponible detalles sobre el número de tokens, composición del dataset de entrenamiento, ni procesos de RLHF o DPO, ya que no son modelos generativos de lenguaje. Tampoco se especifican innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Detección de actividad de voz (VAD) y segmentación de turnos de habla mediante pyannote/segmentation-3.0.
- Verificación de hablante: extracción de embeddings de 256 dimensiones con ResNet34 y comparación mediante normalización AS-Norm contra una cohorte de referencia.
- Separación de fuentes de voz a 16 kHz con MossFormer2, orientada a aislar la voz objetivo del resto de señales.
- Aislamiento de la voz del usuario ("Only my voice") para alimentar el motor de transcripción con una señal limpia.
- Ejecución totalmente local sobre Core ML en Apple Silicon, sin llamadas a servicios externos.
- Procesamiento acústico independiente del idioma; no se declaran idiomas concretos.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Dictado en entornos ruidosos: el pipeline segmenta y separa la voz del usuario del ruido de fondo antes de la transcripción, mejorando la precisión del motor STT en oficinas, cafeterías o transporte público.
- Reuniones con varios participantes: la segmentación de pyannote permite distinguir turnos de habla y el aislamiento de la voz del usuario evita que se transcriban las intervenciones de terceros cuando solo se desea dictar.
- Aplicaciones de accesibilidad: usuarios con dificultades motoras o cognitivas que dictan en entornos domésticos con televisión o música de fondo se benefician de la separación de fuentes local.
- Procesamiento de audio confidencial: al ejecutarse íntegramente en el dispositivo, es adecuado para entornos sanitarios, legales o corporativos donde no se permite enviar audio a la nube.
- Preprocesado para pipelines de STT propios: los `.mlmodelc` pueden integrarse en aplicaciones macOS que ya usen Core ML para limpiar la señal antes de un modelo de reconocimiento.
- Filtrado de grabaciones de campo: separación de la voz principal en grabaciones de entrevistas o notas de voz antes de su archivo o transcripción posterior.
- Verificación de hablante en aplicaciones locales: el encoder ResNet34 con AS-Norm puede emplearse para comprobar que la voz captada corresponde al usuario registrado antes de aceptar un dictado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Plataforma obligatoria: macOS 26 o posterior sobre Apple Silicon (M1 o superior). No hay variante para Intel ni para iPhone en este paquete.
- VRAM: no disponible; al ejecutarse sobre Core ML, el consumo corresponde a memoria unificada del SoC, no a VRAM dedicada. El paquete completo ocupa 137 MB en disco.
- GPU recomendadas: no aplica en el sentido tradicional; se ejecuta sobre Neural Engine y GPU integrada de los chips Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra).
- Cabe en cualquier Mac con Apple Silicon; no requiere GPU dedicada.
- Opciones de despliegue: Core ML nativo en macOS; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| audeolabs/sorello-voice-isolation-coreml | Pipeline Core ML (segmentación + verificación + separación) | Audio 16 kHz | Mixta MIT / CC-BY-4.0 / Apache-2.0 | Hugging Face, macOS 26+ Apple Silicon |
| pyannote/segmentation-3.0 | Segmentación de hablantes | Audio | MIT | Hugging Face (upstream) |
| Wespeaker/wespeaker-voxceleb-resnet34-LM | Verificación de hablante | Audio | CC-BY-4.0 | Hugging Face (upstream) |
| alibabasglab/MossFormer2_SS_16K | Separación de fuentes | Audio 16 kHz | Apache-2.0 | Hugging Face (upstream) |

Los tres modelos upstream son los componentes que este paquete empaqueta y convierte; la comparativa con alternativas de la misma categoría (por ejemplo, otros pipelines de diarización o separación) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona ni soporta tool calling; su uso está acotado al procesamiento de audio.
- Dependencia estricta de macOS 26 o posterior y Apple Silicon; no funciona en versiones anteriores ni en hardware Intel.
- Licencia mixta: cada componente conserva su licencia upstream (MIT, CC-BY-4.0, Apache-2.0). El uso comercial debe respetar la CC-BY-4.0 del encoder de hablante y de la cohorte AS-Norm, que exige atribución.
- La cohorte AS-Norm deriva de LibriSpeech `dev-clean`; su representatividad para voces fuera de ese corpus (acentos, idiomas, condiciones acústicas) no está documentada.
- Riesgo de degradación en condiciones de solapamiento severo de voces o ruido no estacionario; no se publican métricas de error (DER, WER tras separación) que permitan cuantificarlo.
- No se declaran idiomas soportados; el rendimiento multilingüe es incierto.
- El paquete se distribuye como descarga separada y solo se obtiene al activar la función experimental en la app Sorello; no está incluido en el bundle estándar ni en la app de iPhone.
- No se implica respaldo de CNRS, los autores de pyannote, WeSpeaker, Alibaba ni OpenSLR.
- La fecha de creación del repositorio (2026-12-10) y el contador de descargas (0) indican un artefacto reciente y sin validación comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/audeolabs/sorello-voice-isolation-coreml
- Repositorio Sorello: https://github.com/audeolabs/sorello
- Sitio de Audeo Labs: https://audeolabs.com
- Modelo de transcripción estándar: https://huggingface.co/audeolabs/kea-b-0.1-coreml
- pyannote/segmentation-3.0: https://huggingface.co/pyannote/segmentation-3.0
- Wespeaker VoxCeleb ResNet34-LM: https://huggingface.co/Wespeaker/wespeaker-voxceleb-resnet34-LM
- MossFormer2_SS_16K: https://huggingface.co/alibabasglab/MossFormer2_SS_16K
- OpenSLR SLR12 (LibriSpeech): https://www.openslr.org/12
- NOTICE del paquete: https://huggingface.co/audeolabs/sorello-voice-isolation-coreml/blob/main/NOTICE
