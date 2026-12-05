# alifthi/persian-TTS

## Resumen

Persian TTS es un modelo de síntesis de voz (text-to-speech) de extremo a extremo para persa (farsi), desarrollado por Ali Fathi y publicado en Hugging Face. Se basa en la arquitectura VITS y parte de una inicialización del modelo base de Piper (`_base_model`, entrenado sobre LibriTTS-R con 904 hablantes), sobre el que se ha hecho fine-tuning exclusivamente con corpus cuya licencia permite uso comercial. El resultado es un modelo compacto (repo de 0,4 GB) que genera audio a 22050 Hz con siete voces distintas.

El modelo resuelve la necesidad de un TTS persa con licencia permisiva (CC-BY-4.0) y compatible con el ecosistema Piper, lo que facilita su integración en pipelines existentes mediante la convención de entrada/salida ONNX de Piper. Se distribuye en tres formatos (PyTorch, ONNX y TensorFlow SavedModel + TFLite), lo que cubre tanto despliegue en servidor como en dispositivos móviles o embebidos.

Es relevante porque el soporte TTS de calidad para persa es escaso en el ecosistema abierto, y este modelo ofrece una alternativa con trazabilidad clara de datos de entrenamiento y licencias, además de un frontend fonémico basado en espeak-ng (idioma `fa`). El modelo se entrenó durante 120000 pasos y está pensado para inferencia ligera más que para síntesis de gran escala.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end, fine-tuned desde Piper `_base_model`) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantización | no disponible (se distribuye en precisión original; ONNX y TFLite disponibles) |
| Idiomas soportados | persa (farsi, `fa`) |
| Licencia | CC-BY-4.0 (requiere atribución) |
| Formato de pesos | safetensors (`generator.safetensors`), ONNX (`onnx/model.onnx`), TensorFlow SavedModel y TFLite (`tf/`) |

Otros datos técnicos: frecuencia de muestreo de 22050 Hz, 7 hablantes (definidos en `config.json` y `speakers.json`), 120000 pasos de entrenamiento, entrada de texto como fonemas IPA de espeak-ng para `fa` con la tabla de fonemas de Piper.

## Arquitectura y entrenamiento

El modelo es un VITS de extremo a extremo, una arquitectura generativa que combina un codificador de texto, un prior variacional y un decodificador de audio con discriminadores adversariales en entrenamiento. Se inicializa desde el `_base_model` de Piper (MIT), entrenado sobre LibriTTS-R (904 hablantes), y se hace fine-tuning sobre corpus persas. La inferencia sigue la convención de E/S de Piper: la entrada son identificadores de fonemas y longitudes, más los parámetros `scales` (`noise_scale`, `length_scale` y un tercer valor no usado) y el identificador de hablante (`sid`).

Los datos de entrenamiento son cuatro corpus con licencias compatibles con uso comercial: FLEURS (CC-BY-4.0, 7,1 horas), GPTInformal-Persian (CC0-1.0, 6,1 horas), Mana-TTS (CC0-1.0, 98,26 horas) y Persian-Speech-Dataset (MIT, 0,37 horas), sumando aproximadamente 111,8 horas. Se evitó deliberadamente la voz *lessac* de Piper por su licencia de investigación (Blizzard 2013). El frontend de texto usa espeak-ng con el idioma `fa`, que es GPL-3.0 y necesario en tiempo de inferencia.

## Capacidades

- Síntesis de voz a partir de texto persa, con salida de audio a 22050 Hz.
- Siete voces o hablantes seleccionables mediante el parámetro `sid`.
- Control de velocidad mediante `length_scale` (valores mayores producen habla más lenta) y de variabilidad mediante `noise_scale`.
- Inferencia en ONNX Runtime, TensorFlow y TFLite, lo que permite despliegue en servidor, móvil y embebido.
- Compatibilidad con la convención de E/S de Piper, lo que facilita su uso con herramientas del ecosistema Piper.
- Conversión de texto a fonemas IPA persas mediante espeak-ng (idioma `fa`).
- No soporta tool calling, function calling, agentes, visión, audio de entrada ni modo de razonamiento; es exclusivamente un modelo TTS.

## Casos de uso

- Lectura de artículos y documentos en persa: el modelo convierte texto plano en audio inteligible, adecuado para aplicaciones de accesibilidad o de consumo de contenido en movilidad, gracias a su formato ONNX/TFLite ligero.
- Asistentes de voz para persa: integración en aplicaciones de atención al cliente o asistentes domésticos que necesiten respuestas habladas en farsi, con selección de voz según el contexto.
- Audiolibros y podcasts automatizados: generación de narraciones a partir de texto largo, ajustando `length_scale` para controlar el ritmo de lectura.
- Señalización y avisos en transporte o comercio: síntesis de anuncios breves en persa para sistemas de megafonía o aplicaciones móviles, desplegable en TFLite sobre dispositivos de bajos recursos.
- Aprendizaje de idiomas: generación de pronunciaciones de referencia para estudiantes de persa, con la advertencia de que las palabras raras o ambiguas pueden pronunciarse mal.
- Prototipado de interfaces de voz: al ser compatible con la convención de Piper, se puede sustituir por otras voces Piper en un pipeline existente sin cambiar la integración.
- Localización de contenido: doblaje automatizado de textos para productos dirigidos al mercado persa, siempre que se respete la atribución CC-BY-4.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo completo ocupa 0,4 GB, por lo que el modelo es muy ligero y cabe en GPU de gama baja y en CPU.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer reciente (por ejemplo, RTX 3060 o superior) es más que suficiente, y también es viable en CPU.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño del repo (0,4 GB).
- Opciones de despliegue: ONNX Runtime (`onnx/model.onnx`), TensorFlow SavedModel y TFLite (`tf/`), y herramientas compatibles con la convención Piper. No se mencionan vLLM, llama.cpp ni Ollama (no aplican a un TTS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Voces | Licencia | Formatos |
|---|---|---|---|---|---|
| Persian TTS (este modelo) | VITS (Piper) | Persa | 7 | CC-BY-4.0 | safetensors, ONNX, TF/TFLite |
| Piper voces persas | VITS (Piper) | Persa y otros | Variable | MIT (según voz) | ONNX |
| Modelos TTS multilingües genéricos | Variable | Múltiples | Variable | Variable | Variable |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas; la comparación anterior es cualitativa y se limita a parámetros estructurales.

## Limitaciones y advertencias

- La escritura persa omite las vocales cortas, por lo que el modelo las infiere del contexto; palabras raras, nombres propios y homógrafos ambiguos pueden pronunciarse mal. Añadir diacríticos (fatha, kasra, damma) a la entrada ayuda.
- Riesgo de alucinación acústica: como todo TTS generativo, puede producir artefactos o prosodia incorrecta en entradas atípicas.
- Requiere espeak-ng (GPL-3.0) en tiempo de inferencia para la conversión a fonemas, lo que introduce una dependencia con licencia GPL en el pipeline.
- La licencia CC-BY-4.0 exige atribución a Ali Fathi y, además, a LibriTTS-R (Zen et al., Koizumi et al.) y, si se usó, a FLEURS (Conneau et al., Google). La atribución es condición de la licencia, no una cortesía.
- Solo soporta persa; no es multilingüe.
- No hay datos publicados de benchmarks, latencia ni calidad perceptual (MOS), lo que dificulta evaluar su idoneidad en producción frente a alternativas.
- El modelo se entrenó con aproximadamente 111,8 horas de audio, un volumen moderado que puede limitar la cobertura de estilos y dominios.

## Enlaces

- Hugging Face: https://huggingface.co/alifthi/persian-TTS
- GitHub del autor: https://github.com/alifthi
- Piper checkpoints (`_base_model`): https://huggingface.co/datasets/rhasspy/piper-checkpoints
- LibriTTS-R: https://www.openslr.org/141/
- FLEURS: https://huggingface.co/datasets/google/fleurs
- GPTInformal-Persian: https://huggingface.co/datasets/MahtaFetrat/GPTInformal-Persian
- Mana-TTS: https://huggingface.co/datasets/MahtaFetrat/Mana-TTS
- Persian-Speech-Dataset: https://huggingface.co/datasets/SeyedAli/Persian-Speech-Dataset
