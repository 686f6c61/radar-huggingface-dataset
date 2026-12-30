# actnowai/NeuTTS-Mini-1

## Resumen

NeuTTS Mini 1 (paquete redistribuido por ActNow para AudioSmith) es un modelo de texto a voz (TTS) multilingüe con capacidad de clonación de voz, pensado para inferencia en dispositivo. Los pesos son idénticos a los de `neuphonic/neutts-mini-1`, empaquetados junto con las voces `.mtv` oficiales de NeuTTS 2.1.0 para una descarga verificada de un solo clic dentro de AudioSmith.

El repositorio contiene aproximadamente 37 millones de parámetros de pesos y ocupa 0,3 GB, en formato GGUF cuantizado a q8_0 (backbone y decoder) más un voice encoder GGUF y artefactos Core ML. Cubre nueve idiomas (inglés, francés, alemán, español, portugués, italiano, coreano, chino y japonés) y su licencia NeuTTS Open License v1.1 permite uso gratuito en investigación, personal y comercial por debajo de un millón de dólares de ingresos anuales.

Es relevante ahora porque permite desplegar síntesis de voz clonada de calidad razonable sin GPU de datacenter, con cuantización q8_0 y soporte nativo en herramientas de escritorio como AudioSmith, además de ofrecer una alternativa de pesos abiertos frente a APIs propietarias de TTS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (backbone y decoder separados en GGUF; artefactos Core ML incluidos) |
| Parametros totales | 37.043.409 (metadatos del Hub) |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | q8_0 (backbone y decoder en GGUF); Core ML `.mlmodelc` |
| Idiomas soportados | en, fr, de, es, pt, it, ko, zh, ja |
| Licencia | neutts-open-license-1.1 (otros componentes: Apache 2.0, BSD 3-Clause) |
| Formato de pesos | GGUF, Core ML |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo (tipo de backbone, mecanismo de atención, diseño del decoder vocacional) ni sobre el dataset de entrenamiento, número de tokens o fases de ajuste (RLHF, DPO, etc.). Lo que sí se sabe es que el paquete se compone de tres piezas: un backbone `neutts-backbone-q8_0.gguf`, un decoder `neutts-decoder-q8_0.gguf` y un voice encoder `neutts-voice-encoder-q8_0.gguf` derivado de Qwen3-TTS-Tokenizer-12Hz (Alibaba Cloud) bajo Apache 2.0. Adicionalmente se incluyen artefactos Core ML (`.mlmodelc`) para ejecución en Apple Silicon.

Un detalle técnico relevante es que el tokenizador/voice encoder proviene de un modelo de Alibaba, mientras que el diccionario japonés procede de Open JTalk 1.11 / NAIST-jdic (BSD 3-Clause). Las voces `.mtv` incluidas derivan de corpus abiertos (FLEURS CC BY 4.0, VCTK CC BY 4.0, Common Voice CC0 1.0, FLoRes CC BY-SA 4.0), lo que condiciona las obligaciones de atribución si se redistribuyen.

## Capacidades

- Síntesis de voz (text-to-speech) multilingüe en nueve idiomas.
- Clonación de voz a partir de las voces `.mtv` oficiales o de muestras del usuario (la model card lo etiqueta como `voice-cloning`).
- Ejecución en dispositivo (on-device) gracias a la cuantización q8_0 y a los artefactos Core ML.
- Integración con AudioSmith para descarga verificada y uso de un clic.
- Soporte de voces en stock: inglés, francés, alemán, español, portugués, italiano, coreano, chino y japonés.
- No consta soporte de tool calling, function calling, razonamiento multi-paso ni capacidades de visión o audio de entrada.

## Casos de uso

- Audiolibros y narración en varios idiomas: el modelo permite generar voz natural en nueve idiomas con las voces `.mtv`, útil para convertir libros electrónicos o artículos en audio sin depender de servicios en la nube.
- Asistentes de escritorio y aplicaciones de accesibilidad: al ejecutarse en dispositivo vía GGUF o Core ML, puede integrarse en lectores de pantalla, sistemas de ayuda a personas con discapacidad visual o aplicaciones de escritura por voz en local.
- Doctores y prototipos de videojuegos o animación: la clonación de voz permite asignar timbres distintos a personajes y generar líneas de diálogo en múltiples idiomas sin contratar actores de voz para cada idioma.
- Podcats y contenido educativo generado automáticamente: con cuantización q8_0 (~0,3 GB) se puede desplegar en portátiles Apple Silicon o en un servidor modesto para producir boletines de noticias o cursos narrados.
- Atención al cliente con voces personalizadas: clonar y fijar un timbre corporativo, generando respuestas TTS en varios idiomas desde texto generado por un LLM previo.
- Localización de contenido: traducir guiones y regenerar la voz en el idioma destino con la misma identidad de voz, reduciendo costes de doblaje en marketing y formación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 0,3 GB con pesos cuantizados a q8_0; la inferencia cabe con comodidad en CPU moderna y en GPUs de gama media.
- En Apple Silicon, los artefactos Core ML permiten ejecución nativa sin GPU discreta.
- GPU recomendadas: no hay datos oficiales; por el tamaño (~37 M de parámetros) cabe en RTX 3060, RTX 4060, RTX 4090 o incluso en iGPU, sobrado en A100/H100 si se quieren lotes grandes.
- Opciones de despliegue: llama.cpp (formato GGUF), Core ML en plataformas Apple, integración con AudioSmith; no consta soporte oficial de vLLM o TGI (TTS personalizado).
- Latencia y throughput: no disponibles; esperables en tiempo real o superior para textos cortos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuTTS Mini 1 (este) | ~37 M | No disponible | 9 | NeuTTS Open License 1.1 | Hugging Face, GGUF + Core ML |
| Alternativas de TTS en la categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de modelos comparables concretos con datos verificables (parámetros, contexto, licencia y benchmarks).

## Limitaciones y advertencias

- La licencia NeuTTS Open License v1.1 es gratuita hasta 1.000.000 USD de ingresos anuales; por encima requiere licencia comercial de Neuphonic. Es un umbral relevante para startups en producción.
- Algunos componentes tienen licencias distintas (Apache 2.0 para el voice encoder, BSD 3-Clause para el diccionario japonés) y las voces `.mtv` derivan de corpus con obligaciones de atribución (CC BY 4.0, CC BY-SA 4.0). Revisar `THIRD_PARTY_NOTICES.md` y `voices/VOICES.md` antes de redistribuir.
- No se han publicado resultados de benchmarks; no hay garantías de calidad de audio comparable a modelos comerciales.
- No consta información sobre sesgos, alucinaciones o robustez ante textos adversos.
- El modelo está pensado para TTS; no es un LLM de propósito general y no debe usarse para razonamiento o chat.
- La clonación de voz plantea riesgos de suplantación; verificar consentimiento y cumplimiento normativo (por ejemplo, normativa de IA de la UE) antes de usar voces clonadas en producción.
- No se especifica longitud máxima de texto de entrada ni contexto; conviene trocear entradas largas por precaución.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/actnowai/NeuTTS-Mini-1
- Modelo base: https://huggingface.co/neuphonic/neutts-mini-1
- Repositorio NeuTTS (voces oficiales, versión 2.1.0): https://github.com/neuphonic/neutts
