# MacEpic/fluid-speech-pro-coreml

## Resumen

Fluid Speech Pro es un modelo de reconocimiento automático del habla (ASR) multilingüe desarrollado por FluidVoice. Este repositorio concreto, publicado por el usuario MacEpic, distribuye los modelos compilados en formato Core ML de Apple, lo que permite ejecutar la inferencia de forma nativa y optimizada en hardware de Apple (chips de la serie M y A). El modelo base es FluidVoice-Labs/fluid-speech-pro y deriva de la arquitectura Parakeet TDT 0.6B v3 de NVIDIA, combinada con componentes de Moondream Parakeet Ultra.

El modelo resuelve la transcripción de voz a texto en 25 idiomas europeos, con especial orientación a despliegues en local sobre macOS e iOS sin necesidad de infraestructura de GPU dedicada. Su relevancia actual radica en que ofrece una alternativa de ASR multilingüe empaquetada para el ecosistema Core ML, con un tamaño de repositorio de 0,7 GB y licencia permisiva CC BY 4.0.

La arquitectura subyacente es del tipo Parakeet TDT (Token-and-Duration Transducer), un modelo encoder-decoder con decodificación conjunta, empaquetado en cuatro submodelos Core ML: Preprocessor, Encoder, Decoder y JointDecision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (Token-and-Duration Transducer), empaquetado en Core ML |
| Parametros totales | no disponible (el modelo base Parakeet TDT es de 0,6B; el total exacto de esta variante no se especifica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen modelos Core ML compilados, sin detalle de precision) |
| Idiomas soportados | 25: búlgaro, croata, checo, danés, neerlandés, inglés, estonio, finlandés, francés, alemán, griego, húngaro, italiano, letón, lituano, maltés, polaco, portugués, rumano, eslovaco, esloveno, español, sueco, ruso, ucraniano |
| Licencia | CC BY 4.0 |
| Formato de pesos | Core ML compilado (.mlmodelc), más config.json y vocabulario JSON |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Parakeet TDT 0.6B v3 de NVIDIA, un transducer con codificador, decodificador y una red de decisión conjunta que predice tanto el token como su duración (Token-and-Duration Transducer). Esta variante se distribuye como cuatro submodelos Core ML compilados independientes: `Preprocessor.mlmodelc`, `Encoder.mlmodelc`, `Decoder.mlmodelc` y `JointDecision.mlmodelc`, junto con `config.json` y `parakeet_vocab.json`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste fino supervisado o preferencias. La model card indica que el modelo se construye sobre NVIDIA Parakeet TDT 0.6B v3 y Moondream Parakeet Ultra, ambos bajo CC BY 4.0, pero no detalla el proceso de adaptación de FluidVoice. Los archivos distribuidos son idénticos byte a byte a los del repositorio fuente FluidVoice-Labs/fluid-speech-pro-coreml en el commit indicado (652.324.639 bytes en total).

## Capacidades

- Reconocimiento automático del habla (voz a texto) en 25 idiomas europeos.
- Transcripción multilingüe con un único modelo, sin necesidad de cargar un modelo distinto por idioma.
- Ejecución nativa en el ecosistema Apple mediante Core ML, con aceleración en chips de la serie M y A.
- Inferencia local sin conexión a servicios en la nube.
- No se documentan capacidades de traducción, diarización de hablantes, marcas de tiempo por palabra ni detección de idioma automática en la información disponible.

## Casos de uso

- Transcripción de reuniones en local sobre macOS: el modelo puede procesar audio de reuniones y generar actas de texto sin enviar datos a la nube, aprovechando la ejecución Core ML en chips Apple Silicon.
- Subtitulado de vídeo en 25 idiomas europeos: adecuado para pipelines de generación de subtítulos en producciones multilingües, dado el soporte amplio de lenguas eslavas, germánicas, románicas y bálticas.
- Dictado por voz en aplicaciones iOS y macOS: integrable como componente de reconocimiento en apps nativas que requieran transcripción en tiempo real sin dependencia de red.
- Accesibilidad y transcripción de notas de voz: conversión de grabaciones personales a texto en dispositivos Apple, con privacidad por diseño al no salir el audio del dispositivo.
- Procesamiento de audio de atención al cliente: transcripción de llamadas en centros de contacto europeos para análisis de calidad y búsqueda sobre el texto generado.
- Investigación en lingüística computacional: corpus de audio multilingüe transcribible localmente para estudios comparativos entre las 25 lenguas soportadas.
- Archivado y digitalización de material audiovisual: generación de transcripciones indexables para bibliotecas y archivos que operen en varios idiomas europeos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo está compilado para Core ML, por lo que requiere hardware Apple (chips M1 en adelante o chips A series compatibles) para su ejecución nativa.
- Tamaño del repositorio de 0,7 GB (652.324.639 bytes en los archivos del modelo), lo que da una idea del espacio en disco necesario; la VRAM o memoria unificada requerida no se especifica.
- No está pensado para GPUs NVIDIA ni para despliegue en servidores x86 convencionales; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Fluid Speech Pro (este repo) | base 0,6B (Parakeet TDT) | 25 europeos | Core ML | CC BY 4.0 | Optimizado para Apple |
| NVIDIA Parakeet TDT 0.6B v3 | 0,6B | multilingüe (no detallado aquí) | NeMo / safetensors | CC BY 4.0 | Modelo base de referencia |
| Moondream Parakeet Ultra | no disponible | no disponible | no disponible | CC BY 4.0 | Componente del que deriva |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona en el ecosistema Apple por estar compilado en Core ML; no es portable a otras plataformas sin reconversión.
- No se documentan métricas de precisión (WER) ni benchmarks, lo que impide evaluar su calidad frente a alternativas.
- No se especifica la longitud máxima de audio procesable ni el contexto temporal admitido.
- Riesgo de alucinación en audio con ruido, acentos no representados en el entrenamiento o solapamiento de hablantes; no hay datos que lo cuantifiquen.
- La licencia CC BY 4.0 permite uso comercial, pero exige atribución explícita: "Fluid Speech Pro by FluidVoice. Built on NVIDIA Parakeet TDT 0.6B v3 and Moondream Parakeet Ultra."
- Este repositorio es una redistribución de terceros (MacEpic) de los archivos de FluidVoice; conviene verificar la integridad con el `bundle.json` incluido.
- No se documentan sesgos lingüísticos específicos por idioma.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MacEpic/fluid-speech-pro-coreml
- Modelo base: https://huggingface.co/FluidVoice-Labs/fluid-speech-pro
- Repositorio fuente Core ML: https://huggingface.co/FluidVoice-Labs/fluid-speech-pro-coreml
- Commit fuente: https://huggingface.co/FluidVoice-Labs/fluid-speech-pro-coreml/tree/3b9d38a93d606f84011e5a0a669b7ea146375a22
- NVIDIA Parakeet TDT 0.6B v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Moondream Parakeet Ultra: https://huggingface.co/moondream/parakeet-ultra
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
