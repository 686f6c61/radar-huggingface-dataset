# BuilderHelm/Cohere-Transcribe-2-Nano-CoreML

## Resumen

Cohere Transcribe 2 Nano Core ML es una conversión al formato Core ML del modelo de reconocimiento automático del habla (ASR) Cohere Transcribe 2 Nano, desarrollado originalmente por Cohere Labs y adaptado por BuilderHelm AI para su ejecución local en Apple Silicon. El modelo base cuenta con 450 millones de parámetros y está diseñado para transcripción multilingüe offline directamente en el dispositivo, sin necesidad de conexión a servicios en la nube.

La conversión divide el modelo en dos componentes empaquetados como `.mlpackage`: un codificador (encoder) de ventana fija de 35 segundos y 128 bins mel, y un decodificador autorregresivo FP16 compartido entre ambas variantes. Se ofrecen dos builds: uno INT8 por defecto (529,4 MB) con cuantización simétrica por canal y cómputo FP16, y uno FP16 de referencia (886,8 MB). El build INT8 reduce un 40,3% el peso respecto al FP16 manteniendo una precisión equivalente en las pruebas realizadas.

El modelo cubre 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino mandarín) y está pensado para aplicaciones de dictado, subtitulado y transcripción en tiempo real sobre macOS 15+ con Apple Neural Engine. Su licencia Apache 2.0 y su reducido tamaño lo hacen adecuado para integración en productos de escritorio sin dependencia de infraestructura externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR (conversión Core ML del modelo Cohere Transcribe 2 Nano) |
| Parametros totales | 450 M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio fija de 35 segundos (WINDOW_FRAMES = 3501, 128 bins mel); decodificador con KV cache de 512 slots (límite de generación de 512 tokens) |
| Tipos de cuantizacion | INT8 simétrico por canal (encoder, cómputo FP16) y FP16 sin cuantizar (encoder de referencia); decodificador siempre FP16 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML `.mlpackage` (NanoEncoderINT8, NanoEncoderFP16, NanoDecoderFP16); tokenizer.json, config.json, processor_config.json, generation_config.json |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer encoder-decoder típico de los sistemas ASR modernos, con un encoder que procesa ventanas de audio de 35 segundos representadas como 128 bins mel y un decoder autorregresivo que genera tokens de texto uno a uno. La conversión a Core ML mantiene el contrato de entrada/salida del modelo original: el encoder aplica enmascaramiento explícito mediante `feature_length`, un reescalado de RMSNorm previo al cuadrado y pesos INT8 por canal en el build cuantizado. El decoder compartido gestiona un KV cache de auto-atención de 512 slots en el host, alineado con el límite de generación de 512 tokens de Cohere.

No se realizó reentrenamiento ni fine-tuning durante la conversión: el vocabulario, las plantillas de prompt y la configuración del frontend de audio a 16 kHz se mantienen sin modificar respecto al checkpoint original. La model card no detalla la composición del dataset de entrenamiento del modelo base ni si se aplicaron técnicas de RLHF o DPO; únicamente se indica que la evaluación se realizó sobre el split de test público de `google/fleurs` (9.911 grabaciones, 32,73 horas). La innovación técnica destacable de esta conversión es la cuantización INT8 del encoder con preservación de precisión, validada tanto en el piloto multilingüe como en pruebas de retención sobre inglés.

## Capacidades

- Transcripción de voz a texto multilingüe en 14 idiomas, con detección del idioma de entrada proporcionado por el usuario.
- Funcionamiento completamente offline sobre Apple Silicon, sin dependencia de red ni de servicios externos.
- Procesamiento de audio en ventanas fijas de 35 segundos con enmascaramiento de longitud variable.
- Decodificación autorregresiva greedy con límite de 512 tokens por generación.
- Modo de transcripción `verbatim` (literal) según la evaluación realizada.
- Ejecución sobre Apple Neural Engine (`CPU_AND_NE`), CPU exclusiva (`CPU_ONLY`) y GPU (`CPU_AND_GPU`), con validación en M5 físico y VMs M1.
- Integración mediante Core ML, compatible con el stack nativo de Apple (macOS 15+).
- No se documentan capacidades de tool calling, agentes, visión, audio de salida ni modo de razonamiento extendido.

## Casos de uso

- Dictado por voz en aplicaciones de escritorio macOS: el modelo procesa ventanas de 35 segundos en local sobre el Neural Engine, lo que permite integrar dictado multilingüe en editores de texto sin enviar audio a servidores externos.
- Subtitulado automático de reuniones y videollamadas: con 14 idiomas y un decoder de 512 tokens, puede generar transcripciones por segmentos de audio en tiempo cuasi real dentro de una app nativa de macOS.
- Transcripción de notas de voz y podcasts: el tamaño reducido del build INT8 (529 MB) permite empaquetarlo dentro de una aplicación de escritorio que transcriba archivos de audio largos dividiéndolos en ventanas de 35 segundos.
- Accesibilidad para personas con discapacidad auditiva: la ejecución 100% offline garantiza privacidad del audio y disponibilidad sin conexión, adecuada para herramientas de subtitulado en directo.
- Procesamiento de audio confidencial en entornos regulados: al no requerir red, encaja en flujos donde el audio no puede salir del dispositivo (sanidad, legal, banca).
- Investigación en ASR multilingüe: el build FP16 de referencia permite reproducir resultados de paridad y comparar el impacto de la cuantización INT8 frente al modelo original.
- Aplicaciones de transcripción embebidas en macOS con despliegue ligero: la distribución como `.mlpackage` compilado localmente simplifica la integración en apps del App Store sin binarios específicos por dispositivo.

## Benchmarks y rendimiento

Evaluación sobre el split de test completo de `google/fleurs` (9.911 clips, 32,73 horas) en un Apple M5 con `CPU_AND_NE`, modo `verbatim`, idioma proporcionado y decodificación greedy. WER para 11 idiomas basados en palabras; CER para japonés, coreano y mandarín.

| Idioma | Config | Métrica | Clips | Audio (h) | WER/CER INT8 |
|---|---|---|---:|---:|---:|
| Italiano | it_it | WER | 865 | 3,52 | 1,94% |
| Español | es_419 | WER | 908 | 3,09 | 2,90% |
| Portugués | pt_br | WER | 919 | 3,24 | 3,78% |
| Alemán | de_de | WER | 862 | 3,15 | 4,08% |
| Japonés | ja_jp | CER | 650 | 2,36 | 4,23% |
| Inglés | en_us | WER | 647 | 1,77 | 4,65% |
| Coreano | ko_kr | CER | 382 | 1,33 | 4,71% |
| Francés | fr_fr | WER | 676 | 1,95 | 4,71% |
| Neerlandés | nl_nl | WER | 364 | 0,97 | 5,02% |
| Polaco | pl_pl | WER | 758 | 2,05 | 5,73% |
| Vietnamita | vi_vn | WER | 857 | 3,00 | 6,39% |
| Griego | el_gr | WER | 650 | 1,91 | 7,73% |
| Mandarín | cmn_hans_cn | CER | 945 | 3,07 | 8,82% |

No se han publicado en la información disponible resultados comparativos frente a otros modelos ASR ni métricas de latencia o throughput.

## Requisitos de hardware

- Almacenamiento: 529,4 MB para el build INT8 y 886,8 MB para el FP16, más espacio adicional para la caché compilada de Core ML.
- Memoria: no se especifica VRAM ni RAM mínima; al ejecutarse sobre Neural Engine y CPU/GPU de Apple Silicon, comparte memoria unificada del sistema.
- Hardware validado: Mac con M5 físico (`CPU_AND_NE`) y VMs M1 en GitHub Actions (`CPU_ONLY` y `CPU_AND_GPU`).
- Sistema operativo: macOS 15 o superior.
- Cabe en cualquier Mac con Apple Silicon; no requiere GPU dedicada.
- Despliegue: Core ML nativo; los paquetes se compilan localmente (no se distribuye modelo compilado específico por dispositivo). No aplica vLLM, llama.cpp, Ollama ni TGI, al ser un modelo ASR en formato Core ML.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos de benchmarks frente a otros modelos ASR en la información proporcionada. Como referencia estructural:

| Modelo | Parámetros | Idiomas | Formato | Licencia |
|---|---|---|---|---|
| Cohere Transcribe 2 Nano CoreML (este) | 450 M | 14 | Core ML (INT8/FP16) | Apache 2.0 |
| Cohere Transcribe 2 Nano (base) | 450 M | 14 | safetensors (no confirmado) | Apache 2.0 (según modelo base) |
| Alternativas ASR comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ventana de audio fija de 35 segundos: audios más largos deben segmentarse manualmente antes de la inferencia.
- Límite de generación de 512 tokens por decodificación, lo que puede truncar transcripciones densas en ventanas largas.
- Solo funciona en Apple Silicon con macOS 15+; no es portable a otras plataformas.
- La evaluación se limita a FLEURS, un corpus de dominio acotado; el rendimiento en audio con ruido, acentos marcados o habla espontánea no está documentado.
- Diferencias notables por idioma: el WER/CER varía entre el 1,94% del italiano y el 8,82% del mandarín, lo que desaconseja tratar todos los idiomas como equivalentes.
- Riesgo de alucinación y errores en nombres propios, cifras y terminología técnica, habitual en modelos ASR pequeños.
- No se documentan sesgos específicos ni análisis de robustez por acento o variedad dialectal.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Cohere Transcribe 2 Nano antes de uso comercial.
- Los paquetes deben compilarse localmente; no se distribuye un modelo compilado, lo que añade un paso de build en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BuilderHelm/Cohere-Transcribe-2-Nano-CoreML
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Perfil del autor: https://huggingface.co/BuilderHelm
- Repositorio GitHub: https://github.com/BuilderHelm/BuilderHelmAudio
- ZenVoice (homepage): https://getzenvoice.com
- Descarga ZenVoice para Mac: https://getzenvoice.com/download
- Dataset de evaluación: https://huggingface.co/datasets/google/fleurs
