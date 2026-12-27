# Meshibe/KoeIro-Irodori-TTS-v5-Small-PDD4-CoreML

## Resumen

KoeIro-Irodori-TTS-v5-Small-PDD4-CoreML es una conversión no oficial a Core ML del modelo de síntesis de voz japonés Irodori-TTS v5 Small PDD 4-step, desarrollado originalmente por DeNA. La conversión, publicada por el usuario Meshibe, empaqueta el modelo en formato `.mlmodelc` compilado para ejecutarse en Mac con Apple Silicon y macOS 15 o superior dentro de la aplicación KoeIro.

El modelo resuelve la síntesis de voz en japonés mediante un pipeline de dos etapas: un codificador de texto (KoeEncoder, en FP32) que genera características textuales y predice la duración del habla, y un modelo DiT (Diffusion Transformer) de 4 pasos (KoeDiT4FP16, en FP16) que produce la representación latente del audio. Es relevante porque permite inferencia local de TTS japonés en hardware Apple sin depender de servicios en la nube, aunque no incluye el decodificador de audio necesario para obtener la forma de onda final.

El repositorio ocupa 2,1 GB e incluye 11 archivos ejecutables, un tokenizador japonés y manifiestos de verificación SHA-256. Está publicado bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de texto (KoeEncoder) + Diffusion Transformer (DiT) de 4 pasos; conversión Core ML |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Entrada fija de 32 tokens en el codificador; hasta 128 frames de máscara de salida |
| Tipos de cuantizacion | Pesos FP32 (KoeEncoder) y FP16 (KoeDiT4FP16); no se indican otras cuantizaciones |
| Idiomas soportados | Japonés (ja) |
| Licencia | MIT |
| Formato de pesos | `.mlmodelc` (Core ML compilado), tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

La arquitectura combina dos componentes. KoeEncoder codifica el texto japonés en características y predice la duración de la locución; sus pesos están en FP32 y su tamaño en disco es de 1.371.771.865 bytes. KoeDiT4FP16 es un Diffusion Transformer que predice las actualizaciones latentes en 4 pasos de inferencia; sus pesos están en FP16 y ocupan 763.997.630 bytes. El modelo base es `dena-ai/Irodori-TTS-v5-Small-PDD-4step`, una versión destilada de 4 pasos de Irodori-TTS v5 Small.

La inferencia sigue tres fases: (1) KoeIro divide el texto y añade etiquetas de rango, emoción y hablante; el codificador trabaja con una longitud de entrada fija de 32 tokens; (2) a partir de las características textuales y la duración predicha se construye una máscara de hasta 128 frames; (3) el DiT se ejecuta 4 veces y se recortan los frames válidos. El resultado son representaciones latentes de audio, no una forma de onda: se requiere un decodificador de audio compatible, no incluido en el repositorio.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo original empleó RLHF o DPO en la información proporcionada.

## Capacidades

- Síntesis de voz (text-to-speech) en japonés a partir de texto.
- Predicción de duración del habla mediante el codificador de texto.
- Control de emoción, rango y hablante a través de etiquetas que gestiona la aplicación KoeIro.
- Generación de representaciones latentes de audio en 4 pasos mediante el DiT.
- Ejecución local en Apple Silicon con Core ML.
- No se menciona soporte de tool calling, function calling, agentes ni capacidades multimodales adicionales.
- No se menciona modo de razonamiento explícito ni capacidades de audio de entrada.

## Casos de uso

- **Síntesis de voz local en aplicaciones de escritorio para macOS**: el modelo se integra como componente TTS dentro de una app nativa Core ML, aprovechando la inferencia en Apple Silicon sin conexión a internet.
- **Lectura de textos largos en japonés**: KoeIro divide el texto en fragmentos y el codificador fija 32 tokens por entrada, permitiendo encadenar segmentos y gestionar la entonación por etiquetas.
- **Asistentes de voz en japonés en Mac**: el modelo entrega representaciones latentes que, pasadas por un decodificador compatible, se reproducen como voz para interfaces conversacionales locales.
- **Herramientas de accesibilidad**: lectura en voz alta de documentos o notificaciones en aplicaciones de productividad para macOS con hardware Apple.
- **Prototipado de TTS con control de emoción**: las etiquetas de rango y emoción que procesa KoeIro permiten experimentar con diferentes estilos de locución sin entrenar un modelo propio.
- **Integración en pipelines de audio offline**: al ser un `.mlmodelc` compilado, puede cargarse en proyectos Swift/Core ML sin depender de un entorno Python para la inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM/memoria estimada**: el repo pesa 2,1 GB en disco; los pesos en memoria son aproximadamente 1,37 GB en FP32 (KoeEncoder) más 764 MB en FP16 (KoeDiT4FP16), más el tokenizador.
- **GPU recomendadas**: Apple Silicon (Mac). No se indican modelos concretos de GPU CUDA (A100, H100, RTX 4090).
- **Consumer GPU**: no está destinado a GPU de consumo NVIDIA. Está orientado a Mac con Apple Silicon y macOS 15 o superior.
- **Opciones de despliegue**: Core ML (`.mlmodelc` compilado), cargable desde Swift/Core ML; requiere la aplicación KoeIro y un decodificador de audio compatible no incluido.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| KoeIro-Irodori-TTS-v5-Small-PDD4-CoreML (esta ficha) | Conversión Core ML | 32 tokens de entrada, 128 frames | MIT | Nativo Core ML para macOS/Apple Silicon |
| dena-ai/Irodori-TTS-v5-Small-PDD-4step | Modelo base original | no disponible | no disponible | Hugging Face |
| ModernBERT-ja | Codificador de texto japonés | no disponible | MIT (según `LICENSES/ModernBERT.txt`) | Hugging Face |

No se dispone de datos comparativos de rendimiento ni de otros modelos TTS japoneses en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta japonés; no hay capacidades multilingües documentadas.
- El modelo produce representaciones latentes de audio; sin el decodificador de audio compatible no se obtiene una forma de onda.
- La longitud de entrada del codificador está fijada a 32 tokens y la máscara de salida a 128 frames, lo que limita la duración por segmento.
- En textos largos o con notación especial, la segmentación y la pronunciación pueden variar según dónde se divida el texto.
- Riesgo de uso indebido: el propio autor advierte de no emplear el modelo para suplantar a otras personas o engañar oyentes; debe verificarse la titularidad y el consentimiento de voces y hablantes.
- La conversión es no oficial y no está respaldada por DeNA, Aratako ni SB Intuitions.
- Depende de una versión concreta del modelo base y de los archivos de `manifest.json`; deben combinarse archivos de la misma revisión.
- No se dispone de datos sobre sesgos ni sobre tasas de alucinación/artefactos vocales más allá de la advertencia sobre segmentación y pronunciación.

## Enlaces

- Hugging Face: https://huggingface.co/Meshibe/KoeIro-Irodori-TTS-v5-Small-PDD4-CoreML
- Modelo base (Irodori-TTS v5 Small PDD 4-step): https://huggingface.co/dena-ai/Irodori-TTS-v5-Small-PDD-4step
- Revisión del modelo base: https://huggingface.co/dena-ai/Irodori-TTS-v5-Small-PDD-4step/tree/a18e2a2f21398e3b870af86110804d551a6d216c
- Manifiesto de verificación: https://huggingface.co/Meshibe/KoeIro-Irodori-TTS-v5-Small-PDD4-CoreML/blob/main/manifest.json
- Contenido de conversión y origen (`NOTICE.md`): https://huggingface.co/Meshibe/KoeIro-Irodori-TTS-v5-Small-PDD4-CoreML/blob/main/NOTICE.md
- Licencia de Irodori-TTS: https://huggingface.co/Meshibe/KoeIro-Irodori-TTS-v5-Small-PDD4-CoreML/blob/main/LICENSE
- Licencia de ModernBERT-ja: https://huggingface.co/Meshibe/KoeIro-Irodori-TTS-v5-Small-PDD4-CoreML/blob/main/LICENSES/ModernBERT.txt
