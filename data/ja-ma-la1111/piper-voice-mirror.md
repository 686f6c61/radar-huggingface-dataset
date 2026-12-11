# Ja-Ma-La1111/piper-voice-mirror

## Resumen

Piper voice mirror es un repositorio espejo que recopila 88 modelos de voz del sistema de síntesis de voz Piper TTS, empaquetados en formato ONNX y organizados para su uso directo con el mod Create: Station Voices de Minecraft. No se trata de un modelo de lenguaje ni de un modelo entrenado por el autor del repositorio: es una colección curada de voces ya existentes, redistribuidas con una estructura de manifiesto (`manifest.json`) que el mod consume para asignar voces a entidades y estaciones del juego. El autor del repositorio es el usuario Ja-Ma-La1111 y el repositorio ocupa 6,2 GB.

La relevancia de este espejo es práctica: agrupa en un único punto de descarga 75 voces en 13 variantes lingüísticas, con especial presencia del inglés estadounidense (21 voces, 27 modelos), alemán (8 voces, 10 modelos) y neerlandés, francés y polaco (5-6 voces cada uno). Para el desarrollador que integra Piper en una aplicación o en un mod, esto evita tener que localizar y descargar cada voz por separado desde los repositorios originales de Rhasspy.

Al no ser un modelo único, las especificaciones de arquitectura, parámetros y contexto no aplican de forma agregada: cada voz es un modelo acústico Piper independiente con su propio tamaño y licencia. La licencia del repositorio es mixta (`mixed-licenses`), ya que cada voz conserva la licencia de su creador y del conjunto de datos original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Piper TTS (modelos acusticos VITS/ONNX por voz; no disponible el detalle por voz) |
| Parametros totales | no disponible (variable por voz; no declarado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (los modelos se distribuyen en ONNX; no se declaran variantes cuantizadas) |
| Idiomas soportados | de_DE, en_GB, en_US, es_AR, es_ES, es_MX, fr_FR, ja_JA, nl_NL, pl_PL, pt_BR, ru_RU, zh_CN |
| Licencia | mixta (`mixed-licenses`); cada voz conserva la licencia de su creador y dataset; el `manifest.json` es MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Cada entrada del repositorio es un modelo de síntesis de voz Piper, el sistema TTS neuronal de código abierto mantenido por Rhasspy. Piper emplea modelos acústicos ligeros exportados a ONNX, pensados para inferencia en CPU con baja latencia, y se apoya en un sintetizador fonético externo (eSpeak NG) para la conversión de texto a fonemas. El repositorio no aporta información sobre el entrenamiento de cada voz: ni número de tokens, ni composición del dataset, ni si hubo ajuste fino o técnicas de alineamiento. Esos datos, según la propia model card, están en el fichero `MODEL_CARD` de la carpeta de cada voz.

La innovación aquí no es arquitectónica sino de empaquetado: el repositorio normaliza la estructura de carpetas y añade un `manifest.json` (licencia MIT) que el mod Create: Station Voices usa para descubrir y cargar las voces. La model card no documenta ninguna técnica adicional de decodificación, atención o entrenamiento.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto, con 88 modelos acústicos en 13 variantes lingüísticas.
- Cobertura multilingüe: alemán, inglés británico y estadounidense, español (Argentina, España y México), francés, japonés, neerlandés, polaco, portugués brasileño, ruso y chino.
- Múltiples voces por idioma para variar timbre y estilo (hasta 21 voces en en_US).
- Integración directa con el mod Create: Station Voices mediante el manifiesto incluido.
- Inferencia en CPU gracias al formato ONNX, sin requerir GPU.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes: es exclusivamente un componente de síntesis de voz.
- No se declara soporte de clonación de voz, emoción ni control de prosodia más allá de lo que ofrezca cada modelo Piper original.

## Casos de uso

- Doblaje de entidades en Minecraft: el mod Create: Station Voices usa el `manifest.json` para asignar una voz Piper concreta a cada estación o NPC, de modo que el jugador escucha anuncios y diálogos sintetizados en el idioma de su partida.
- Aplicaciones de accesibilidad: integración de Piper en lectores de pantalla o asistentes domésticos que necesitan TTS local sin conexión, eligiendo entre las voces en_GB o es_ES según el usuario.
- Sistemas de anuncios en kioscos y transporte: generación de avisos pregrabados o dinámicos en varios idiomas (de_DE, fr_FR, nl_NL, pl_PL) con inferencia en CPU en hardware embebido.
- Videojuegos y prototipos indie: sustitución de locuciones provisionales por voces sintéticas en 13 idiomas durante el desarrollo, sin coste por llamada a API.
- Automatización de contenidos multilingües: generación por lotes de narraciones para vídeos o podcasts en español de España, México y Argentina con voces distintas por región.
- Pruebas de pipelines TTS: banco de comparación de 88 modelos Piper bajo una estructura homogénea para evaluar latencia, naturalidad y cobertura fonética antes de fijar una voz en producción.
- Asistentes de voz offline en dispositivos sin GPU: al ser ONNX y ligero, encaja en Raspberry Pi o mini-PC donde un TTS basado en GPU no es viable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de naturalidad (MOS), latencia ni comparaciones con otros sistemas TTS.

## Requisitos de hardware

- VRAM: no aplica; los modelos Piper están diseñados para inferencia en CPU. No se declara uso de GPU.
- GPU recomendadas: no disponible; no es un requisito del repositorio.
- CPU: cualquier CPU x86-64 o ARM moderna puede ejecutar modelos Piper; el repositorio no especifica mínimos. El tamaño total del repo (6,2 GB) corresponde a las 88 voces, no a un único modelo en memoria.
- Cabe en hardware de consumo y en placas tipo Raspberry Pi, siempre que se use el runtime ONNX adecuado.
- Opciones de despliegue: el runtime oficial de Piper (rhasspy/piper), ONNX Runtime, y el mod Create: Station Voices para el caso de Minecraft. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS de este tipo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Piper voice mirror (este repo) | Coleccion de 88 voces Piper | 13 variantes | ONNX | Mixta por voz; manifiesto MIT | Hugging Face, 0 descargas |
| Piper TTS original (rhasspy/piper) | Sistema TTS y voces upstream | Multiples | ONNX | MIT (software); voces con licencias propias | GitHub y Hugging Face |
| Coqui TTS / XTTS | TTS neuronal con clonación | Multiples | PyTorch | MPL-2.0 (varía por modelo) | GitHub |
| eSpeak NG | TTS formántico | Muy amplio | Binario | GPL-3.0 | GitHub |

La comparación con Coqui TTS y eSpeak NG es orientativa: este repositorio no publica métricas que permitan comparar calidad. Frente a Piper original, la diferencia es de curaduría y empaquetado, no de modelo.

## Limitaciones y advertencias

- No es un modelo único: cualquier evaluación de calidad debe hacerse voz por voz, consultando el `MODEL_CARD` de cada carpeta.
- Licencia mixta: cada voz arrastra la licencia de su creador y de su dataset. Antes de uso comercial hay que revisar la licencia de la voz concreta; el MIT solo cubre el `manifest.json`.
- El repositorio registra 0 descargas y 0 likes, sin pipeline declarado ni idiomas etiquetados en Hugging Face: la trazabilidad y el mantenimiento no están garantizados.
- La model card no documenta el origen exacto de cada voz ni la fecha de captura respecto a los repositorios upstream, por lo que puede haber divergencias con las versiones oficiales de Piper.
- Calidad y naturalidad variables según la voz y el idioma; las variantes con una sola voz (es_AR, ja_JA) ofrecen muy poca diversidad de timbre.
- Un TTS puede producir errores de pronunciación en nombres propios, siglas y números; no hay mecanismo de corrección declarado.
- No apto para tareas de lenguaje, razonamiento o generación de texto: usarlo fuera de su propósito no dará resultados útiles.
- El uso previsto está acoplado al mod Create: Station Voices; otros consumidores tendrán que interpretar el `manifest.json` por su cuenta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Ja-Ma-La1111/piper-voice-mirror
- Piper TTS (upstream): https://github.com/rhasspy/piper
- Create: Station Voices (mod): https://www.curseforge.com/minecraft/mc-mods/create-station-voices
