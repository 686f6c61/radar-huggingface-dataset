# Mark1015/wholetype-voice-tw

## Resumen

wholetype-voice-tw es un modelo de síntesis de voz (text-to-speech) publicado por Mark1015 con el identificador Mark1015/wholetype-voice-tw. Se trata de una adaptación en ONNX de Luigini/PrimeTTS v2.1 orientada a generar voces en mandarín de Taiwán (zh-TW) y en inglés, incluyendo frases que mezclan ambos idiomas, para su uso en la aplicación de macOS WholeType como lector de texto en voz alta. Incluye tres voces sintéticas: una femenina (sid 0), un hombre joven (sid 1) y un hombre de mediana edad (sid 2).

El modelo emplea una arquitectura MB-iSTFT-VITS con salida de audio a 16 kHz y mantiene exactamente el mismo formato de entrada y salida que PrimeTTS v2.1, por lo que el código existente para ese modelo funciona sin cambios. El repositorio ocupa aproximadamente 0,1 GB y el archivo principal es wholetype_tw_3voice.onnx.

Su relevancia es limitada: cuenta con 0 descargas y 0 likes en el momento de la consulta, y su utilidad principal es como ejemplo de destilación de un modelo VITS hacia ONNX para despliegue en aplicaciones de escritorio con requisitos de inferencia muy ligeros. La licencia Apache-2.0 permite uso comercial y modificaciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MB-iSTFT-VITS (VITS con generador multi-banda iSTFT) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de síntesis de voz; segmentos por texto de entrada) |
| Tipos de cuantización | no disponible (formato ONNX; se desconoce si hay cuantización int8 implementada) |
| Idiomas soportados | zh (mandarín de Taiwán), en; también frases mixtas zh/en |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (archivo wholetype_tw_3voice.onnx) |

## Arquitectura y entrenamiento

El modelo es una variante MB-iSTFT-VITS, un modelo generativo del tipo VAE-GAN para TTS que sustituye el decodificador iSTFT convencional por uno multi-banda iSTFT para reducir coste de cómputo. La entrada consta de los tensores `x`, `tone`, `lang` (int64, con forma `[1, T]` e id 0 en blanco entre símbolos), `x_lengths`, `sid`, `noise_scale` (0,667) y `length_scale` (1,0), y la salida es `wav` en float a 16 kHz. La tabla de símbolos sigue el orden de `frontend_bopomofo.py` de PrimeTTS, y el texto debe convertirse a bopomofo con tonos (chino) y ARPAbet (inglés) mediante un frontend externo que no se incluye en el repositorio.

El punto de partida fueron los pesos publicados de Luigi/PrimeTTS v2.1 (Apache-2.0), tal como se distribuyen en PrismLive/PrismVoice-TW; el encoder posterior y los discriminadores, ausentes en el archivo publicado, se entrenaron desde cero. El audio de entrenamiento se generó de forma sintética con OpenFormosa/BlueMagpie-TTS-v2 (Apache-2.0): cada voz se creó a partir de una descripción textual y una semilla fija, sin grabaciones de personas reales. Las frases de texto provienen de las publicadas con PrimeTTS (mandarín de Taiwán, inglés y mezcla). Cada clip se transcribió con Qwen3-ASR y se descartó si el error de caracteres era del 5 % o superior, quedando 18.066 clips (25,3 horas) para el entrenamiento. El entrenamiento duró 245.000 pasos con batch 24 en un Apple silicon Mac con PyTorch MPS.

## Capacidades

- Síntesis de voz en mandarín de Taiwán (zh-TW), inglés y frases mixtas zh/en.
- Tres voces seleccionables mediante el parámetro `sid`: 0 femenina madura y cálida, 1 masculina joven y clara, 2 masculina de mediana edad y grave.
- Control de duración mediante `length_scale` y de variabilidad mediante `noise_scale`.
- Salida de audio a 16 kHz en formato float.
- Ejecución en formato ONNX, compatible con runtimes de inferencia ONNX en distintos entornos.
- Sin capacidad de tool calling, agentes, visión ni razonamiento multi-paso: es un modelo exclusivamente TTS.

## Casos de uso

- Lectura de texto en voz alta en la aplicación WholeType para macOS: el modelo está diseñado exactamente para este escenario, con tres timbres distintos y soporte de frases mixtas zh/en que encaja en un lector de documentos en chino tradicional con términos técnicos en inglés.
- Integración en aplicaciones de escritorio con recursos de inferencia reducidos: al ser ONNX de 0,1 GB, puede ejecutarse en dispositivos sin GPU dedicada mediante ONNX Runtime, lo que lo hace idóneo para asistentes de accesibilidad o lectores de pantalla locales.
- Prototipado de pipelines TTS en mandarín de Taiwán: permite generar audio de forma local sin depender de servicios en la nube y con licencia Apache-2.0, adecuado para pruebas de UX o demos internas.
- Generación de audio para contenido educativo en inglés con apoyo en chino: la mezcla zh/en permite leer materiales de aprendizaje de idiomas o documentación técnica con referencias en inglés.
- Evaluación comparativa de modelos VITS: al compartir formato con PrimeTTS v2.1, puede usarse como referencia en tests de calidad (CER) o de latencia frente a otros modelos ONNX de la misma familia.
- Aplicaciones de rehabilitación o accesibilidad auditiva: las voces claras y bien diferenciadas (joven, madura, grave) permiten seleccionar el timbre más adecuado para usuarios con distintas necesidades de claridad. No hay casos de uso de clonación de voz real: el modelo no está entrenado con grabaciones de personas.

## Benchmarks y rendimiento

Se ha publicado una evaluación de ida y vuelta con Qwen3-ASR 1.7B sobre 120 frases no vistas (75 chinas, 25 mixtas y 20 en inglés), midiendo el error de caracteres (CER):

| Voz | CER |
|---|---|
| 0, femenina | 1,07 % |
| 1, masculina | 1,44 % |
| 2, masculina | 1,14 % |
| PrimeTTS v2.1 speaker 0, mismas frases | 1,24 % |

El autor advierte que esta métrica solo mide palabras incorrectas o poco claras, no la precisión tonal ni la naturalidad, e incluye los errores del reconocedor. El paso de entrenamiento se eligió entre ocho candidatos evaluados sobre estas frases y 28 adicionales.

## Requisitos de hardware

- No se indican requisitos de VRAM explícitos; el tamaño del repositorio es de 0,1 GB, lo que sugiere una huella de memoria muy reducida.
- Cabe en GPUs de consumo de gama media y baja (por ejemplo, RTX 3060 o superiores) y en CPU mediante ONNX Runtime.
- El modelo se entrenó en un Apple silicon Mac con PyTorch MPS, por lo que el despliegue en Apple Silicon es plenamente viable.
- Opciones de despliegue: ONNX Runtime (nativo del formato), integración en aplicaciones macOS, y cualquier runtime que ejecute modelos ONNX; no se documentan vLLM, llama.cpp ni TGI, que no son aplicables a este formato.
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wholetype-voice-tw | MB-iSTFT-VITS | zh-TW, en | 16 kHz | Apache-2.0 | ONNX, 0 descargas, 0 likes |
| PrimeTTS v2.1 (Luigi) | VITS / MB-iSTFT-VITS | zh, en | no disponible | Apache-2.0 | Pesos publicados; base del modelo |
| PrismVoice-TW | no disponible | zh-TW, en | no disponible | no disponible | Repositorio con léxico compatible |
| BlueMagpie-TTS-v2 (OpenFormosa) | no disponible | zh-TW | no disponible | Apache-2.0 | Usado como generador del audio de entrenamiento |

El modelo se diferencia de PrimeTTS v2.1 por: distribución ONNX en un solo archivo, tres voces (una femenina y dos masculinas) y mandarín de Taiwán enfocado a la aplicación WholeType. Su CER medio (en torno al 1,2 %) es comparable al de PrimeTTS v2.1 (1,24 %) en las mismas frases.

## Limitaciones y advertencias

- Algunos oyentes perciben un ligero carácter sintético o metálico en la voz.
- Los nombres propios en inglés, las abreviaturas y los términos técnicos son la fuente más habitual de errores.
- La salida está limitada a 16 kHz y a chino e inglés; no hay soporte para otros idiomas.
- El frontend de texto (conversión a bopomofo con tonos y a ARPAbet) no está incluido; es necesario aportarlo con un léxico compatible como el de PrismVoice-TW, lo que añade una dependencia externa.
- No se han usado grabaciones de personas reales: todas las voces son sintéticas y no pueden usarse para suplantar a nadie. El autor pide etiquetar el audio como generado por IA.
- La evaluación publicada (CER) no mide naturalidad ni precisión tonal y presenta una metodología realizada por el propio autor con un reconocedor automático.
- Aunque la licencia Apache-2.0 permite uso comercial, el modelo modifica PrimeTTS v2.1, por lo que conviene revisar las condiciones del modelo base y de PrismVoice-TW si se redistribuye.
- El repositorio tiene 0 descargas y 0 likes y fue creado el mismo día de la consulta: no hay evidencia externa de uso en producción ni validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mark1015/wholetype-voice-tw
- Modelo base PrimeTTS: https://huggingface.co/Luigi/PrimeTTS
- PrismVoice-TW (léxico de frontend compatible): https://huggingface.co/PrismLive/PrismVoice-TW
- BlueMagpie-TTS-v2 (generador del audio de entrenamiento): https://huggingface.co/OpenFormosa/BlueMagpie-TTS-v2
