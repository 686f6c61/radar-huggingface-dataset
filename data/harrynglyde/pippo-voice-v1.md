# harrynglyde/pippo-voice-v1

## Resumen

Pippo's voice v1 es un paquete de voz (voice pack) para síntesis de texto a voz en inglés, publicado por el desarrollador harrynglyde en Hugging Face. No se trata de un modelo de lenguaje generalista, sino de un artefacto de inferencia TTS: un fine-tune del decodificador de códec de Kyutai Pocket TTS (modelo base `kyutai/pocket-tts-without-voice-cloning`, variante english_2026-10) junto con un conjunto de estados de voz, estados emocionales, canciones y efectos de sonido. Su propósito es dar voz a Pippo, un compañero de voz offline para niños de 4 a 12 años, en aplicaciones de Windows e iOS que descargan el paquete una sola vez y sintetizan completamente en el dispositivo, sin conexión a internet.

El modelo tiene 109.502.146 parámetros reales según los pesos en safetensors, con un repositorio de 0,2 GB, lo que lo sitúa en la categoría de TTS ultraligero apto para ejecución en CPU. La voz es sintética: se diseñó a partir de una descripción textual con Qwen3-TTS VoiceDesign (licencia Apache-2.0) y no reproduce la voz de ninguna persona real. Esta característica, junto con la licencia CC-BY-4.0 y la verificación por SHA-256 de cada fichero, lo hace relevante para despliegues educativos y de acompañamiento infantil donde la privacidad (procesamiento local) y la trazabilidad de los artefactos son requisitos críticos.

La relevancia actual del paquete reside en su enfoque de distribución: es un ejemplo de empaquetado de TTS para producción en dispositivos de consumo, con estados de voz separados del modelo acústico, variantes emocionales (joyful, excited, tender, playful) y contenido pregenerado (canciones infantiles de dominio público y risas). Todo ello bajo una licencia permisiva que permite uso comercial con atribución, salvo la marca "Pippo" y su logotipo, que quedan fuera de la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal basada en Kyutai Pocket TTS (modelo acústico con decodificador de códec); detalles internos de capas no disponibles |
| Parametros totales | 109.502.146 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en safetensors sin cuantizar) |
| Idiomas soportados | en (inglés) |
| Licencia | CC-BY-4.0 (la marca "Pippo" y su logotipo no están cubiertos) |
| Formato de pesos | safetensors (model.safetensors, voice.safetensors, moods/*.safetensors) y tokenizer.json |
| Modelo base | kyutai/pocket-tts-without-voice-cloning (english_2026-10) |
| Pipeline | text-to-speech |
| Tamaño del repositorio | 0,2 GB |
| Fine-tuning | Solo el decodificador de códec, hasta el paso 13.000 |
| Voz | Sintética, diseñada con Qwen3-TTS VoiceDesign (Apache-2.0) |
| Verificación de integridad | SHA-256 por fichero en `engines/pippo-voice/voice-files.json` |

## Arquitectura y entrenamiento

El paquete se construye sobre Kyutai Pocket TTS, un sistema de síntesis de voz orientado a ejecución local. El único componente entrenado por el autor es el decodificador de códec del modelo base, ajustado (fine-tune) sobre habla sintética de la voz diseñada de Pippo hasta el paso 13.000, con el objetivo declarado de hacer esa voz más clara. No se emplearon grabaciones de niños ni de adultos reales en el proceso. El resto del modelo (modelo acústico y tokenizador) procede del modelo base público de Kyutai con configuración english_2026-10.

La voz y los estados emocionales se generaron una sola vez a partir de clips de referencia sintéticos diseñados con el modelo de clonación de voz de Kyutai; las canciones y risas se renderizaron con la propia voz de Pippo. Las canciones incluidas (Twinkle, Twinkle, Little Star; Row, Row, Row Your Boat; Mary Had a Little Lamb) son tradicionales y de dominio público. El paquete sigue el formato de Pocket TTS: `model.safetensors` y `tokenizer.json` con la configuración english_2026-10, y `voice.safetensors` como estado de voz. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO, ya que el autor no los detalla en la model card.

## Capacidades

- Síntesis de texto a voz en inglés con una voz infantil sintética diseñada específicamente para un público de 4 a 12 años.
- Ejecución completamente offline en el dispositivo, sin llamadas a servicios en la nube.
- Variantes emocionales de la misma voz: joyful, excited, tender y playful, además de la voz cotidiana por defecto.
- Reproducción de canciones infantiles pregeneradas y efectos de sonido (risas cortas y largas) incluidos como ficheros WAV.
- Integración con el motor de voz de Pippo escrito en Rust (porte de Kyutai Pocket TTS) para Windows e iOS.
- Compatibilidad con el formato estándar de Pocket TTS, lo que permite su uso con las herramientas de esa librería.
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades de agente: es exclusivamente un modelo TTS.
- No dispone de capacidades de visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Compañero de voz infantil offline: las aplicaciones de Pippo descargan el paquete durante la instalación y sintetizan voz en el dispositivo, lo que garantiza que las conversaciones de menores no salgan del equipo y cumple requisitos estrictos de privacidad infantil.
- Narración de cuentos y contenidos educativos: la ventana de voces emocionales (tender, playful, excited) permite modular el tono según la escena narrativa, algo adecuado para aplicaciones de lectura guiada dirigidas a niños de primaria.
- Actividades de aprendizaje de idiomas para niños: al ser una voz inglesa clara y sintética, sirve para ejercicios de repetición y pronunciación en entornos sin conectividad, como aulas o tablets escolares.
- Aplicaciones de accesibilidad en dispositivos de gama baja: con unos 0,2× tiempo real en 4 hilos de CPU y sin necesidad de GPU, el paquete puede integrarse en equipos Windows modestos o portátiles escolares para lectura en voz alta de textos.
- Contenido pregenerado para juegos y juguetes conectados: las canciones y risas incluidas permiten incorporar respuestas de audio inmediatas sin coste de inferencia en tiempo real en el momento del juego.
- Distribución verificable en cadenas de suministro de software: la comprobación SHA-256 de cada fichero y la fijación de una revisión concreta del repositorio permiten auditar el contenido de voz que se instala en dispositivos de menores, un requisito habitual en entornos regulados.
- Prototipado de asistentes de voz para educación: investigadores pueden usar el paquete como referencia de TTS ligero y de licencia permisiva para comparar latencia y calidad en CPU frente a soluciones en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente reporta un dato de rendimiento operativo: en Windows, el motor de Pippo necesita aproximadamente 0,2× tiempo real sobre 4 hilos de CPU, sin necesidad de tarjeta gráfica.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el escenario de referencia, ya que el autor indica que no se necesita GPU; el paquete está pensado para CPU.
- GPU recomendadas: no disponibles; el diseño apunta a ejecución en CPU (4 hilos) en Windows e iOS.
- ¿Cabe en GPU de consumo? El tamaño del repositorio (0,2 GB) y los 109,5 millones de parámetros sugieren que sí cabría en cualquier GPU de consumo moderna, pero el autor no documenta una ruta de ejecución en GPU.
- Opciones de despliegue: motor de voz de Pippo en Rust (`engines/pippo-voice`) y la librería Pocket TTS de Kyutai; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS de este tipo.
- Latencia y throughput: aproximadamente 0,2× tiempo real en 4 hilos de CPU en Windows, según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Ejecución local | Notas |
|---|---|---|---|---|---|
| Pippo's voice v1 | 109.502.146 | en | CC-BY-4.0 | Sí, CPU (0,2× tiempo real en 4 hilos) | Fine-tune del decodificador de códec de Pocket TTS; voz sintética infantil |
| kyutai/pocket-tts-without-voice-cloning (modelo base) | no disponible | en (variante english_2026-10) | CC-BY-4.0 | Sí | Modelo base público de Kyutai; Pippo solo ajusta el decodificador de códec |
| Qwen3-TTS VoiceDesign | no disponible | no disponible | Apache-2.0 | no disponible | Usado por el autor para diseñar la voz sintética; no es un modelo comparable en despliegue |

No se dispone de datos de benchmarks que permitan comparar la calidad de síntesis con otras alternativas TTS de la misma categoría.

## Limitaciones y advertencias

- El modelo solo sintetiza inglés; no hay soporte multilingüe declarado.
- Es un paquete de voz específico para el personaje Pippo: no está pensado como TTS genérico ni como modelo de lenguaje, y no admite tool calling ni razonamiento.
- La voz es sintética y no clonada de personas reales, pero su uso en aplicaciones infantiles debe acompañarse de controles de contenido apropiados para menores.
- La licencia CC-BY-4.0 exige atribución a Kyutai (Pocket TTS) y al autor del paquete; la marca "Pippo" y su logotipo no están cubiertos por la licencia, por lo que no pueden reutilizarse sin permiso.
- El paquete está diseñado para el motor de voz de Pippo y para el formato de Pocket TTS; su uso fuera de ese ecosistema requiere verificar la compatibilidad con la configuración english_2026-10.
- No se documentan sesgos lingüísticos ni riesgos de alucinación en el sentido de los modelos generativos de texto, pero la calidad de la prosodia y la naturalidad en dominios distintos al infantil no están evaluadas públicamente.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria del rendimiento en producción.
- No se dispone de información sobre cuantizaciones, por lo que no se puede estimar el impacto de reducir precisión en la calidad de la voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harrynglyde/pippo-voice-v1
- Modelo base: https://huggingface.co/kyutai/pocket-tts-without-voice-cloning
- Kyutai (Pocket TTS): https://kyutai.org
