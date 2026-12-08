# Aratako/Irodori-TTS-v5-Small-Quantized

## Resumen

Irodori-TTS-v5-Small-Quantized es la variante cuantizada del modelo de síntesis de voz (text-to-speech) en japonés Irodori-TTS-v5-Small, desarrollado por Aratako. El modelo base resuelve el problema de generar habla natural en japonés a partir de texto, con capacidades adicionales de clonación de voz, diseño de voz mediante texto (con captions separadas de Voice y Style), control por etiquetas y continuación de audio existente. Esta versión cuantizada emplea las herramientas de post-training quantization de torchao para reducir el peso del checkpoint desde los 4.528 MiB del original en FP32 hasta aproximadamente 1.2-1.4 GiB según la variante.

La relevancia de esta ficha radica en que permite desplegar un sistema TTS japonés con clonación de voz en GPUs de consumo, algo que el checkpoint FP32 dificulta. Se ofrecen cinco variantes de cuantización (INT8 W8A16, INT8 W8A8, INT4 W4A16, FP8 weights-only y FP8 dynamic), todas validadas en tiempo de ejecución sobre NVIDIA CUDA. El modelo base es un sistema de difusión con codificadores de texto, captions, referencia de hablante y un transformer de difusión, aunque la model card no detalla el número exacto de parámetros ni la longitud de contexto.

La licencia es MIT, lo que facilita el uso comercial, pero se añaden restricciones éticas explícitas contra la suplantación de identidad y la generación de desinformación. El modelo está pensado exclusivamente para japonés y no se han publicado benchmarks de calidad de audio para las variantes cuantizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basado en difusión con text encoder, caption encoder, speaker reference encoder, prefix encoder y diffusion Transformer; cuantización torchao sobre capas Linear compatibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 W8A16, INT8 W8A8, INT4 W4A16 (group size 128), FP8 weights-only (BF16 activations), FP8 dynamic |
| Idiomas soportados | japonés (ja) |
| Licencia | MIT (con restricciones éticas adicionales) |
| Formato de pesos | safetensors (checkpoints torchao) |

## Arquitectura y entrenamiento

El modelo base Irodori-TTS-v5-Small es un sistema de síntesis de voz que combina varios componentes: un codificador de texto, un codificador de captions (para las descripciones de Voice y Style), un codificador de referencia de hablante (para clonación de voz), un codificador de prefijo y un transformer de difusión. La generación de audio se realiza mediante difusión, y el modelo admite continuación de audio existente además de generación desde cero.

La versión cuantizada aplica quantización post-entrenamiento con torchao sobre las capas Linear compatibles de los backbones del text encoder, caption encoder, speaker reference encoder, prefix encoder y diffusion Transformer. Las capas no soportadas (projectors, AdaLN, timestep embedding, duration prediction y otras) permanecen en BF16. Los checkpoints se generaron con el script `quantize_checkpoint.py` del repositorio, usando el perfil `core` por defecto. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz en japonés a partir de texto.
- Clonación de voz usando audio de referencia del hablante.
- Diseño de voz mediante texto, con captions separadas de Voice y Style.
- Control por etiquetas (tags) para modular la generación.
- Continuación de audio existente.
- Inferencia con precisión BF16 (`--model-precision bf16`).
- Variantes cuantizadas con el mismo conjunto de entradas y opciones que el modelo base.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- Capacidad multilingüe limitada al japonés.

## Casos de uso

- Generación de audiolibros en japonés: el modelo puede sintetizar narraciones largas con control de estilo mediante captions de Voice y Style, y continuar audio existente para mantener coherencia entre fragmentos.
- Clonación de voz para doblaje personal: con un audio de referencia del hablante, se puede generar nuevo contenido hablado en japonés con su timbre, útil para proyectos de accesibilidad o contenido personal.
- Asistentes de voz embebidos: la variante INT4 W4A16 (1.213 MiB) cabe en GPUs de consumo con compute capability 8.0 o superior, lo que permite desplegar TTS local en estaciones de trabajo sin depender de la nube.
- Prototipado de interfaces conversacionales en japonés: el control por etiquetas permite ajustar el tono (por ejemplo, `[calm, measured narration]`) sin reentrenar, acelerando la iteración de UX de voz.
- Generación de contenido para videojuegos y animación: el diseño de voz por texto permite crear voces de personajes sin necesidad de actores de doblaje, con captions que definen estilo y timbre.
- Investigación en TTS y cuantización: las cinco variantes permiten comparar el impacto de INT8, INT4 y FP8 en la calidad de audio y en el uso de VRAM, usando el mismo pipeline de inferencia.
- Accesibilidad: conversión de texto a voz para personas con discapacidad visual en entornos japoneses, con la ventaja de ejecución local y licencia MIT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la calidad de salida de las variantes cuantizadas no se evaluó con benchmarks; solo se validó que cada variante se carga y genera habla en NVIDIA CUDA.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.2-1.4 GiB para los pesos cuantizados, más overhead de activaciones y del resto de componentes en BF16.
- GPU recomendadas: NVIDIA CUDA en general; para INT4 W4A16 se requiere Ampere o superior (compute capability 8.0+); para FP8 se requiere Ada, Hopper o Blackwell (compute capability 8.9+).
- Cabe en GPU de consumo: sí, especialmente la variante INT4 W4A16 en GPUs Ampere o más recientes (por ejemplo, RTX 30xx/40xx).
- Opciones de despliegue: el repositorio oficial Irodori-TTS con entorno CUDA 12.8 (`uv sync --extra cu128`), CLI (`infer.py`), Gradio y soporte de LoRA y control según la guía de inferencia. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- CPU, ROCm e Intel XPU: dependen de los kernels disponibles de PyTorch y torchao y no han sido validados para esta release.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no incluye comparativas con otros sistemas TTS. Se indica "no disponible".

## Limitaciones y advertencias

- Solo soporta japonés; no es multilingüe.
- No se han evaluado benchmarks de calidad de audio para las variantes cuantizadas, por lo que el impacto de la cuantización en la naturalidad y fidelidad de la voz es desconocido.
- La ejecución en CPU, ROCm e Intel XPU no está validada.
- Las variantes FP8 requieren hardware Ada, Hopper o Blackwell; las INT4 requieren Ampere o superior.
- Riesgo de alucinación en el sentido de que una voz generada solo desde texto o captions puede parecerse por coincidencia a una persona real; la model card lo describe como un artefacto probabilístico del espacio latente.
- Restricciones éticas adicionales a la licencia MIT: prohibición de suplantar la voz de individuos sin consentimiento explícito, prohibición de generar deepfakes o discursos sintéticos engañosos, y exención de responsabilidad para los desarrolladores.
- Uso comercial permitido por MIT, pero sujeto a las restricciones éticas y a la legislación aplicable en la jurisdicción del usuario.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica poca validación comunitaria.
- No se documentan sesgos específicos más allá de los derivados del dataset de entrenamiento, que no se detalla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aratako/Irodori-TTS-v5-Small-Quantized
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- Repositorio de código: https://github.com/Aratako/Irodori-TTS
- Guía de inferencia y control: https://github.com/Aratako/Irodori-TTS/blob/main/docs/inference.md
- torchao: https://github.com/pytorch/ao
- Licencia MIT: https://choosealicense.com/licenses/mit/
