# Anthropic-ai/aiaudiogg

## Resumen

ViiTorVoice-NAR es un sistema de síntesis de voz no autorregresivo publicado en el repositorio `Anthropic-ai/aiaudiogg` de Hugging Face. Se trata de un paquete de modelos locales orientados a clonación de voz, edición local de habla y control de emoción y rasgos paralingüísticos. El componente principal (el LLM generador de tokens de habla) está construido sobre el modelo base Qwen/Qwen3-0.6B, con 0,6 mil millones de parámetros, y se acompaña de un códec de audio discreto (DualCodec), un extractor de características semánticas (W2V-BERT 2.0) y un alineador forzado (Qwen3-ForcedAligner-0.6B).

La relevancia del proyecto reside en su enfoque modular: cada componente se carga de forma independiente y el modelo puede generar tokens de habla condicionados por texto, tokens de audio de referencia, máscaras de edición, condiciones de duración y etiquetas de emoción. El repositorio ocupa 11,6 GB y se distribuye bajo licencia Apache 2.0, con soporte declarado para chino, inglés, japonés y coreano.

No obstante, conviene señalar que la información disponible es escasa: no se documentan datos de entrenamiento detallados, cifras de benchmarks ni requisitos de hardware específicos, y el repositorio no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM generador de tokens de habla no autorregresivo (NAR) basado en Qwen3-0.6B, con códec de audio discreto DualCodec, extractor W2V-BERT 2.0 y alineador forzado Qwen3-ForcedAligner-0.6B |
| Parametros totales | 0,6 mil millones en el componente LLM; el resto de componentes no especifica recuento |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se mencionan formatos onnx y safetensors en las etiquetas) |
| Idiomas soportados | Chino (zh), inglés (en), japonés (ja), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y ONNX |
| Tamano del repositorio | 11,6 GB |
| Pipeline | Text-to-speech |
| Modelo base | Qwen/Qwen3-0.6B |

## Arquitectura y entrenamiento

El sistema se organiza en cinco componentes con responsabilidades separadas. El componente central es un LLM no autorregresivo (`llm/0p6_emotion/`) que genera tokens de habla objetivo a partir de texto, tokens de habla de referencia (prompt), máscaras de edición, condiciones de duración y etiquetas de emoción o eventos no verbales. Este LLM parte de Qwen/Qwen3-0.6B, un transformer de 0,6 mil millones de parámetros. El códec DualCodec convierte la forma de onda en tokens discretos de libros de códigos y decodifica los tokens generados de vuelta a audio. W2V-BERT 2.0 extrae características semánticas que alimentan al codificador de DualCodec. El alineador forzado Qwen3-ForcedAligner-0.6B alinea audio y texto y proporciona marcas de tiempo para la edición local. Por último, la carpeta `assets/` contiene ficheros auxiliares como tokens de silencio precalculados.

El modelo se entrenó o ajustó con los datasets `amphion/Emilia-Dataset`, `amphion/Emilia-NV` y `simon3000/genshin-voice`, según los metadatos de la model card. No se especifica el número de tokens de entrenamiento, la composición detallada del dataset, ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable es el enfoque no autorregresivo combinado con edición local mediante máscaras y alineación forzada, lo que permite modificar solo una región de un enunciado manteniendo estable el resto del audio.

## Capacidades

- Clonación de voz: síntesis de habla nueva a partir de texto preservando las características del hablante del audio de referencia.
- Edición local de habla: sustitución de una región concreta de un enunciado manteniendo el resto del audio sin cambios, apoyándose en el alineador forzado y las máscaras de edición.
- Control de emoción y rasgos paralingüísticos: condicionamiento de la generación mediante etiquetas de emoción y eventos vocales no verbales.
- Condicionamiento por duración: el modelo acepta condiciones de duración para ajustar la longitud del habla generada.
- Soporte multilingüe en cuatro idiomas: chino, inglés, japonés y coreano.
- Generación de audio a partir de tokens discretos mediante DualCodec.
- Alineación audio-texto con marcas de tiempo mediante Qwen3-ForcedAligner-0.6B.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso, al tratarse de un modelo de síntesis de voz.

## Casos de uso

- Clonación de voz para doblaje: el modelo genera habla en el idioma objetivo preservando el timbre del hablante original a partir de un audio de referencia, lo que resulta adecuado para doblar contenido audiovisual manteniendo la identidad vocal.
- Edición de locuciones en producción: en un estudio de doblaje o podcast, se puede corregir una frase concreta de una grabación sin regenerar todo el audio gracias a las máscaras de edición y al alineador forzado con marcas de tiempo.
- Audiolibros y narración con control emocional: las etiquetas de emoción y eventos no verbales permiten ajustar el tono de la narración por secciones, útil para contenido educativo o ficción.
- Asistentes de voz multilingües: el soporte de chino, inglés, japonés y coreano lo hace adecuado para sistemas de atención al cliente o interfaces conversacionales en mercados asiáticos.
- Localización de contenido para redes sociales: generación rápida de pistas de voz en varios idiomas a partir de un mismo guion, reutilizando la voz del creador mediante clonación.
- Prototipado de sistemas TTS personalizados: al ser un paquete modular con pesos abiertos bajo Apache 2.0, permite a desarrolladores integrar y ajustar cada componente (códec, alineador, LLM) en pipelines propios.
- Generación de datos sintéticos de habla: útil para aumentar datasets de entrenamiento de modelos de reconocimiento de voz con voces y emociones controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 11,6 GB, por lo que el almacenamiento en disco debe contemplar ese tamaño más los ficheros temporales de carga.
- El componente LLM tiene 0,6 mil millones de parámetros; en precisión de 16 bits se estiman aproximadamente 1,2 GB de VRAM solo para ese componente, a lo que hay que sumar DualCodec, W2V-BERT 2.0 y el alineador.
- No se especifican GPU recomendadas ni estimaciones oficiales de VRAM para el conjunto completo.
- Por el tamaño del LLM, es plausible que el componente principal quepa en GPU de consumo (por ejemplo, RTX 3090 o RTX 4090), pero la memoria total del sistema completo no está documentada.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el repositorio se presenta como un conjunto de modelos locales con estructura de directorios propia que debe mantenerse sin cambios salvo que se actualice el código de carga.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| ViiTorVoice-NAR (este) | 0,6B en LLM + códec y alineador | No disponible | Apache 2.0 | TTS no autorregresivo con clonación y edición local |
| Qwen3-0.6B | 0,6B | No disponible | Apache 2.0 | LLM de texto base del que parte este sistema |
| Otros sistemas TTS open source | No disponible | No disponible | Variable | No se dispone de datos comparables en la información proporcionada |

La comparativa con alternativas de la misma categoría (sistemas TTS con clonación y edición) no está disponible en la información proporcionada; únicamente se conoce el modelo base Qwen3-0.6B, que es un LLM de texto y no un sistema TTS.

## Limitaciones y advertencias

- La información publicada es escasa: no hay benchmarks, ni detalles de entrenamiento, ni requisitos de hardware documentados, lo que dificulta evaluar su calidad frente a alternativas.
- El repositorio no registra descargas ni interacciones, lo que sugiere un proyecto reciente o poco validado por la comunidad.
- Riesgo de alucinación y artefactos de audio: al ser un modelo generativo de habla, puede producir pronunciaciones incorrectas o artefactos, especialmente en idiomas o voces poco representadas en los datasets de entrenamiento.
- Cobertura lingüística limitada a chino, inglés, japonés y coreano; no se declara soporte para castellano.
- La clonación de voz plantea riesgos de uso indebido (suplantación de identidad, deepfakes de audio); aunque la licencia es Apache 2.0, conviene verificar los términos de uso de los submodelos y de los datasets empleados.
- La model card advierte de que se deben consultar los términos de licencia y uso del proyecto upstream y de cada submodelo, ya que el paquete agrega componentes de distinta procedencia.
- La estructura de directorios debe mantenerse sin cambios salvo que se modifique el código de carga, lo que añade fragilidad en el despliegue.
- No se documenta si el modelo admite uso comercial sin restricciones más allá de la licencia Apache 2.0 declarada.

## Enlaces

- Hugging Face: https://huggingface.co/Anthropic-ai/aiaudiogg
- Herramienta de traducción de audio asociada: https://aiaudiotranslate.space/
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset Emilia: https://huggingface.co/datasets/amphion/Emilia-Dataset
- Dataset Emilia-NV: https://huggingface.co/datasets/amphion/Emilia-NV
- Dataset genshin-voice: https://huggingface.co/datasets/simon3000/genshin-voice
