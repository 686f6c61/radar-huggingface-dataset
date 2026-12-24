# ayousanz/darian-voice-jp

## Resumen

Darian-Voice-JP es una familia de tres modelos de síntesis de voz (text-to-speech) en japonés desarrollada por el usuario ayousanz sobre la arquitectura Darian, un motor de TTS ultraligero que opera a 24 kHz. Los tres modelos (Clear-JP, Nano-JP y Pico-JP) se distribuyen como pesos cuantizados a 5 bits en archivos `.bin` acompañados de un archivo `.json` con la configuración de preprocesado, con tamaños que van desde los 48 KB de Pico-JP hasta los 501 KB de Clear-JP.

El modelo resuelve la síntesis de voz en entornos con recursos muy limitados: los tres pesos caben en menos de 0,5 MB y la inferencia en WebAssembly alcanza entre 228 y 434 veces el tiempo real en un Apple M4 Max, lo que permite ejecutar TTS en el navegador sin servidor. La entrada no es texto plano, sino una secuencia de símbolos prosódicos en formato ESPnet (fonemas y marcas de acento), que debe generarse mediante un G2P externo como Google Mecari.

Su relevancia radica en la combinación de tamaño mínimo, licencia MIT y entrenamiento íntegramente sobre voz sintética de un personaje ficticio generado con Irodori-TTS v5-Small, lo que evita el uso de grabaciones de personas reales y de corpus como JSUT o JVS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Darian (TTS ultraligero a 24 kHz); detalles internos no disponibles |
| Parametros totales | No disponible (pesos de 48 KB a 501 KB cuantizados a 5 bits) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo TTS; entrada por secuencia de símbolos prosódicos) |
| Tipos de cuantizacion | 5 bits (formato de distribución `.bin`) |
| Idiomas soportados | Japonés (ja) |
| Licencia | MIT (con restricciones éticas heredadas de Irodori-TTS) |
| Formato de pesos | `.bin` (5 bits) + `.json` de configuración de preprocesado; checkpoints de entrenamiento en `.pt` |

## Arquitectura y entrenamiento

Darian es una arquitectura de TTS ultraligero diseñada para ejecución en WebAssembly a 24 kHz. La familia japonesa incluye tres variantes: Clear-JP (501.588 B), Nano-JP (96.981 B) y Pico-JP (48.142 B). Nano y Pico se obtuvieron mediante destilación tomando Clear-JP como modelo profesor. La entrada es una secuencia de símbolos prosódicos en formato ESPnet con fonemas y marcas de acento (`^ $ ? # [ ] _`), y el G2P se realiza fuera del modelo con Google Mecari (pymecari, Apache-2.0) con desvoceado de vocales.

El entrenamiento empleó 6.000 frases del corpus de frases en japonés de Mozilla Common Voice (CC0 1.0) y 8,35 horas de audio sintético a 24 kHz generado con Irodori-TTS v5-Small (MIT) mediante Voice Design a partir de una descripción textual de una voz ficticia de mujer de unos 20 años, clonada con una grabación de referencia para mantener la coherencia de timbre. No se usaron grabaciones de personas reales ni corpus como JSUT o JVS. El repositorio incluye 158 checkpoints `.pt` de las distintas etapas de entrenamiento, junto con `args.json`, `metrics.jsonl` y audios de evaluación.

## Capacidades

- Síntesis de voz en japonés a 24 kHz a partir de secuencias de símbolos prosódicos ESPnet.
- Tres perfiles de calidad/tamaño: Clear-JP (mayor tamaño), Nano-JP y Pico-JP (destilados, mínimos).
- Inferencia en navegador mediante WebAssembly, con G2P y predicción de acento en cliente usando Google Mecari.
- Ejecución en Python, C++, WebAssembly y Unity según el repositorio de código.
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni capacidades de agente: es exclusivamente un modelo TTS.
- No incluye el modelo G2P; la conversión de texto a fonemas debe aportarse externamente.

## Casos de uso

- Lectura de texto en el navegador: integración del `.bin` y el `.json` en una aplicación web con WebAssembly permite leer frases en japonés sin backend, con un coste de descarga inferior a 0,5 MB.
- Asistentes de voz embebidos en dispositivos con poca memoria: Pico-JP (48 KB) y Nano-JP (97 KB) caben en microcontroladores o entornos restringidos donde no es viable un TTS convencional.
- Aplicaciones de accesibilidad: narración de contenido en japonés en lectores de pantalla o interfaces web con latencia baja gracias a la inferencia a 228-434x tiempo real.
- Videojuegos y experiencias interactivas: voces de personaje ficticio con licencia MIT y sin dependencia de grabaciones reales, adecuadas para diálogos dinámicos generados en tiempo de ejecución.
- Prototipado de sistemas de voz en Unity: el repositorio proporciona integración en Unity, útil para pruebas de interfaz hablada en japonés.
- Generación de datos sintéticos de voz: el modelo puede producir audio etiquetado para aumentar datasets de ASR o TTS en japonés, siempre respetando las restricciones éticas.
- Demostraciones educativas de TTS: el tamaño reducido y la licencia permisiva facilitan su uso en cursos y talleres sobre síntesis de voz y cuantización.

## Benchmarks y rendimiento

| Voz | Tamaño | CER en kana | CER en caracteres | Velocidad en navegador (x tiempo real) |
|---|---|---|---|---|
| Clear-JP | 501.588 B | 1,7 % | 3,3 % | 228x |
| Nano-JP | 96.981 B | 1,1 % | 3,3 % | 368x |
| Pico-JP | 48.142 B | 0,65 % | 3,1 % | 434x |

Los CER son estimaciones sobre 21 frases de evaluación transcritas con `kotoba-tech/kotoba-whisper-v2.0`; no miden errores de acento y no se ha medido MOS humano. La velocidad se midió en Apple M4 Max con Chrome 159 headless, WebAssembly, un solo hilo y 21 frases.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos; el consumo real depende del runtime y del G2P externo.
- GPU recomendadas: no requiere GPU; el modelo está pensado para CPU y WebAssembly.
- Cabe en cualquier GPU consumer y en dispositivos sin GPU dedicada, incluidos navegadores y entornos embebidos.
- Opciones de despliegue: Python, C++, WebAssembly (demo en navegador) y Unity, según el repositorio de código.
- Latencia y throughput: 228x (Clear), 368x (Nano) y 434x (Pico) tiempo real en Apple M4 Max con WebAssembly y un hilo; no hay datos para otras plataformas.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Licencia | Notas |
|---|---|---|---|---|
| Darian-Voice-JP (Pico) | TTS japonés | 48 KB | MIT | WebAssembly, voz sintética |
| Darian-Voice-JP (Clear) | TTS japonés | 501 KB | MIT | Mayor calidad de la familia |
| Irodori-TTS v5-Small | TTS japonés | No disponible | MIT | Usado como generador de datos; incluye Voice Design |
| Kokoro / otros TTS ligeros | TTS multilingüe | No disponible | No disponible | No hay datos comparativos en la información disponible |

No se dispone de comparativas publicadas con otros modelos TTS en la información proporcionada.

## Limitaciones y advertencias

- La entrada debe ser una secuencia de símbolos prosódicos ESPnet; no acepta texto plano directamente y requiere un G2P externo (Google Mecari).
- Los CER son estimaciones automáticas con Whisper y no miden errores de acento; no hay evaluación MOS humana.
- La voz es ficticia y sintética; se heredan las restricciones éticas de Irodori-TTS: no suplantar personas reales, no clonar voces sin consentimiento y no generar audio engañoso (fraude, desinformación, deepfakes).
- El modelo está sujeto a un formulario de acceso restringido (`extra_gated_prompt`) que exige declarar el uso previsto y aceptar las restricciones.
- Riesgo residual: no se conoce el corpus de entrenamiento de Irodori-TTS (aunque se indica que no incluye JSUT ni JVS), por lo que no se puede verificar si sus condiciones afectan a este modelo derivado.
- La marca de agua SilentCipher presente en las salidas de Irodori-TTS podría no sobrevivir a la conversión a 24 kHz y al reentrenamiento; no se ha verificado.
- Solo soporta japonés; no hay capacidades multilingües.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ayousanz/darian-voice-jp
- Código (rama de soporte japonés): https://github.com/ayutaz/Darian-Voice/tree/feature/japanese-support
- Repositorio Darian original: https://github.com/AustinAWay/Darian-Voice
- Demo en navegador: https://ayutaz.github.io/Darian-Voice/
- Irodori-TTS v5-Small: https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- Mozilla Common Voice: https://github.com/common-voice/common-voice
