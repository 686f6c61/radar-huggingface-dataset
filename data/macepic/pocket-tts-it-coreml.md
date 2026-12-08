# MacEpic/pocket-tts-it-coreml

## Resumen

Pocket TTS Italian for Core ML es la conversión a Core ML del modelo de síntesis de voz Pocket TTS de Kyutai, en su variante italiana. Lo desarrolla MacEpic a partir del modelo base `kyutai/pocket-tts-without-voice-cloning` (concretamente la carpeta `languages/italian`), y mantiene los pesos y el tokenizador originales sin modificaciones más allá de la conversión de formato. Su propósito es permitir la inferencia local de texto a voz en italiano sobre el ecosistema Apple (macOS, iOS, iPadOS), aprovechando las ventajas de Core ML en cuanto a aceleración por GPU y Neural Engine.

La relevancia actual del modelo reside en su tamaño contenido: el repositorio ocupa 0,2 GB y el bundle declara 15 ficheros con un total de 398.574.893 bytes, lo que lo hace viable en dispositivos de consumo sin necesidad de infraestructura de servidor. Se trata de un modelo de seis capas según la model card, orientado a la generación de audio a partir de texto con voces predefinidas (estelle, alba, anna y bill) derivadas de grabaciones con licencias CC0 y CC BY 4.0.

La ficha se basa exclusivamente en la información publicada en Hugging Face y en la model card; no se dispone de datos de benchmarks, arquitectura detallada ni especificaciones de entrenamiento más allá de lo indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para síntesis de voz (text-to-speech), seis capas, según la model card; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo base figura como `quantized` en los tags de Hugging Face) |
| Idiomas soportados | italiano (it) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Core ML (bundle con `bundle.json`, 15 ficheros, 398.574.893 bytes); voces en formato `emb` de xn-ptts |
| Tamano del repositorio | 0,2 GB |
| Libreria de despliegue | coreml |
| Modelo base | kyutai/pocket-tts-without-voice-cloning |
| Herramienta de conversion | xn-ptts 0.6.0 (Apache 2.0 / MIT) |

## Arquitectura y entrenamiento

La model card describe el modelo como el modelo de seis capas de Kyutai para italiano, extraído de la carpeta `languages/italian` del repositorio base. No se especifican el número de parámetros, la composición del dataset de entrenamiento, el número de tokens ni si hubo etapas de RLHF o DPO. La conversión se realizó con el ejemplo `export_coreml` de la herramienta xn-ptts 0.6.0, que además es capaz de leer el bundle resultante; el fichero `bundle.json` lista cada archivo con su tamaño y su hash SHA-256.

Las voces incluidas en `voices/` se generaron con el codificador de voces de `kyutai/pocket-tts` a partir de grabaciones recortadas de silencio, anteponiendo el token `bos_before_voice` del modelo y almacenando el resultado en el formato `emb` de xn-ptts. Las grabaciones de origen son: `unmute-prod-website/developpeuse-3.wav` (voz estelle, CC0), `alba-mackenna/casual.wav` (voz alba, CC BY 4.0), `vctk/p228_023_enhanced.wav` del corpus VCTK (voz anna, CC BY 4.0) y `voice-zero/bill_boerst.wav` de Voice-Zero/LibriVox (voz bill, CC0).

## Capacidades

- Síntesis de voz (text-to-speech) en italiano a partir de texto de entrada.
- Cuatro voces predefinidas: estelle, alba, anna y bill.
- Inferencia local en el ecosistema Apple mediante Core ML.
- Ejecución sin clonación de voz: el modelo base es la variante `without-voice-cloning`, por lo que no se ofrece clonación de voces arbitrarias.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.
- Cobertura multilingüe limitada al italiano según el campo `language`.

## Casos de uso

- Lectura de textos en voz alta en aplicaciones iOS y macOS: el bundle Core ML puede integrarse en una app nativa para convertir artículos, correos o documentos en audio en italiano sin conexión a red, gracias a su tamaño reducido (0,2 GB).
- Accesibilidad para personas con discapacidad visual: la síntesis local en italiano permite leer pantallas y contenidos con baja latencia y sin enviar datos a servidores externos.
- Asistentes de voz embebidos en apps de productividad: el modelo puede generar respuestas habladas en italiano dentro de un flujo de conversación, siempre que el texto se genere con otro componente.
- Audiolibros y contenido educativo: generación por lotes de narraciones en italiano con las cuatro voces disponibles, útil para prototipos de publicaciones habladas.
- Aprendizaje de idiomas: reproducción de frases y ejercicios en italiano con voces variadas para practicar comprensión auditiva.
- Prototipado rápido de interfaces de voz en macOS: al ejecutarse sobre Core ML, permite validar experiencias de voz en un Mac de desarrollo antes de portar a otros entornos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el bundle ocupa aproximadamente 0,2 GB en disco (398.574.893 bytes en 15 ficheros), lo que sugiere un consumo de memoria moderado, pero no se publican cifras de memoria en inferencia.
- GPU recomendadas: no disponibles; al ser un modelo Core ML, el objetivo son los chips Apple (series M y A) con aceleración por GPU y Neural Engine.
- Compatibilidad con GPU de consumo: no se documenta soporte para GPU NVIDIA o AMD; el formato Core ML está orientado a hardware Apple.
- Opciones de despliegue: Core ML y la herramienta xn-ptts 0.6.0, que lee el bundle. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Formato | Tamano | Licencia | Notas |
|---|---|---|---|---|---|
| MacEpic/pocket-tts-it-coreml | Italiano | Core ML | 0,2 GB (repo) | CC BY 4.0 | Conversión del modelo de Kyutai para Apple; cuatro voces |
| kyutai/pocket-tts-without-voice-cloning | Multilingüe (incluye italiano) | Pesos originales de Kyutai | no disponible | CC BY 4.0 | Modelo base sin clonación de voz |
| kyutai/pocket-tts | Multilingüe | Pesos originales de Kyutai | no disponible | no disponible en la información | Variante con clonación de voz |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en italiano; no cubre otros idiomas.
- No incluye clonación de voz: solo están disponibles las cuatro voces predefinidas (estelle, alba, anna y bill).
- No se han publicado benchmarks ni métricas de calidad (MOS, WER) que permitan evaluar la fidelidad de la síntesis.
- La licencia CC BY 4.0 exige atribución a Kyutai y a las fuentes de las voces (kyutai/tts-voices, VCTK, Voice-Zero/LibriVox) en cualquier uso, incluido el comercial.
- Al ser un modelo de síntesis de voz, puede reproducir sesgos prosódicos o de pronunciación presentes en las grabaciones de origen; no se documentan evaluaciones de sesgo.
- El formato Core ML limita el despliegue a hardware y sistemas Apple; no es portable a entornos Linux o Windows sin conversión adicional.
- Riesgo de alucinación no aplica en el sentido habitual de generación de texto, pero pueden producirse artefactos acústicos o pronunciaciones incorrectas en entradas atípicas; no se documenta su comportamiento.
- El repositorio tiene un uso muy reducido (52 descargas, 0 likes), por lo que la madurez y el soporte de la comunidad son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MacEpic/pocket-tts-it-coreml
- Modelo base: https://huggingface.co/kyutai/pocket-tts-without-voice-cloning
- Variante con clonación de voz de Kyutai: https://huggingface.co/kyutai/pocket-tts
- Blog de Kyutai sobre Pocket TTS: https://kyutai.org/blog/2026-01-13-pocket-tts
- Web de Kyutai: https://kyutai.org
- Herramienta xn-ptts: https://github.com/gradium-ai/xn-ptts
- Voces de Kyutai: https://huggingface.co/kyutai/tts-voices
- Corpus VCTK: https://datashare.ed.ac.uk/handle/10283/3443
- Voice-Zero: https://github.com/OwenTyme/voice-zero
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
