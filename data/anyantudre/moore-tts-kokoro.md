# anyantudre/moore-tts-kokoro

## Resumen

Moore TTS Kokoro es un modelo de síntesis de voz (text-to-speech) especializado en el idioma mossi (código ISO `mos`), una lengua gur hablada principalmente en Burkina Faso por más de siete millones de personas. El modelo es un fine-tuning de Kokoro-82M, el conocido TTS ligero de hexgrad, y ha sido adaptado por el usuario anyantudre para cubrir una lengua de bajos recursos que apenas cuenta con sistemas de voz neuronal disponibles.

La relevancia del modelo reside en su carácter de recurso lingüístico: traslada la arquitectura eficiente de Kokoro (82 millones de parámetros, pesos de pequeño tamaño) a un dominio donde la mayoría de los TTS comerciales no ofrecen cobertura. Con un repositorio de apenas 0,3 GB, está pensado para despliegues ligeros y para experimentación académica en preservación y accesibilidad lingüística.

No obstante, se trata de un modelo con muy poca tracción pública (12 descargas y 2 likes en el momento de la consulta), acceso restringido mediante gated access y una licencia CC BY-NC 4.0 que prohíbe el uso comercial. La información técnica publicada en la model card es escasa, por lo que varios apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Kokoro-82M, arquitectura StyleTTS2-like con decoder ligero; detalles del fine-tuning no publicados) |
| Parametros totales | no disponible (el modelo base Kokoro-82M tiene 82 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (TTS por fragmentos de texto; Kokoro base procesa secuencias cortas de fonemas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | mossi (`mos`) |
| Licencia | CC BY-NC 4.0 (uso no comercial) |
| Formato de pesos | no disponible (repositorio de 0,3 GB; Kokoro base distribuye en PyTorch y ONNX) |

## Arquitectura y entrenamiento

El modelo parte de hexgrad/Kokoro-82M, un TTS neuronal de 82 millones de parámetros diseñado para inferencia muy ligera y con calidad competitiva en inglés. La adaptación al mossi consiste en un fine-tuning sobre ese checkpoint, presumiblemente con un corpus de audio-texto en `mos`. No se han publicado en la información disponible detalles sobre el número de horas de audio, la composición del dataset, el proceso de alineamiento fonético ni si se aplicaron técnicas de aumento de datos o normalización específicas para la lengua.

Tampoco se documentan innovaciones técnicas propias más allá de la herencia del modelo base. Kokoro emplea un estilo de arquitectura con encoder de texto, predictor de prosodia y decoder basado en StyleTTS2, con un módulo de estilo que condiciona la voz; el fine-tuning probablemente reutiliza esa estructura y adapta el vocabulario de fonemas al inventario del mossi. Cualquier afirmación adicional sobre el entrenamiento sería especulativa.

## Capacidades

- Síntesis de voz a partir de texto en mossi (`mos`), orientada a lectura de frases y generación de audio inteligible.
- Herencia de las capacidades del modelo base Kokoro: inferencia rápida y pesos ligeros aptos para CPU.
- Posible soporte de condicionamiento de estilo/voz según el mecanismo del modelo base, aunque no se documenta en la model card.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-step (no aplica a un TTS).
- No se documenta capacidad multilingüe: el tag de idioma es únicamente `mos`.
- No se documenta voice cloning explícito pese al tag `voice-cloning`; su presencia en los tags sugiere alguna forma de condicionamiento de hablante, pero no hay detalles publicados.
- No se documentan capacidades de visión, audio de entrada ni modo thinking.

## Casos de uso

- Accesibilidad para hablantes de mossi: convertir textos administrativos, sanitarios o educativos en audio para población con baja alfabetización, aprovechando que el modelo cubre una lengua sin TTS comercial.
- Preservación lingüística: generar corpus de audio sintético en `mos` para documentación, diccionarios hablados o materiales de aprendizaje de la lengua.
- Investigación en TTS de bajos recursos: servir como línea base reproducible para comparar fine-tunings de Kokoro en lenguas africanas con pocos datos.
- Integración en aplicaciones de lectura en voz alta offline: al ser un modelo de 0,3 GB derivado de Kokoro, puede ejecutarse en dispositivos modestos o en CPU dentro de aplicaciones locales.
- Locución para radios comunitarias y contenidos divulgativos en Burkina Faso: generación de avisos y pódcast en mossi sin depender de hablantes nativos para cada grabación.
- Prototipos de asistentes conversacionales en mossi: combinado con un LLM y un ASR en la misma lengua, puede formar parte de un pipeline de voz completo para atención básica, siempre que se respete la licencia no comercial.
- Evaluación de inteligibilidad y naturalidad por parte de lingüistas: uso del modelo como objeto de estudio para medir MOS en lenguas de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: muy baja; al derivar de un modelo de 82 millones de parámetros y con un repositorio de 0,3 GB, la inferencia en FP32 requiere del orden de cientos de MB, aunque no se publica una cifra oficial.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobradamente suficiente; también es viable en CPU.
- Cabe en GPU consumer: sí, con amplio margen, incluidas GPUs de gama baja e integradas.
- Opciones de despliegue: al ser un fine-tuning de Kokoro, es probable que funcione con el ecosistema de Kokoro (PyTorch/ONNX) y con envoltorios comunitarios; no se documenta soporte oficial para vLLM, TGI, llama.cpp ni Ollama (estos últimos no aplican a TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Moore TTS Kokoro (este) | no disponible (base 82M) | mossi | CC BY-NC 4.0 | Restringido (gated) | Fine-tuning comunitario, sin benchmarks publicados |
| hexgrad/Kokoro-82M | 82M | inglés y otros | Apache 2.0 (modelo base) | Abierto | Referencia ligera y muy extendida; sin cobertura de mossi |
| MMS-TTS (Meta) | variable por lengua | más de 1.100 lenguas | CC BY-NC 4.0 | Abierto | Cubre muchas lenguas de bajos recursos, pero no se confirma mossi |
| Coqui XTTS v2 | ~467M | 17 lenguas | Coqui Public Model License (no comercial) | Abierto | Multilingüe y con clonación, pero sin mossi |

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohíbe el uso comercial; cualquier producto o servicio de pago que lo integre infringe los términos.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que añade fricción a la reproducibilidad.
- Información técnica muy escasa: no se publican datos de entrenamiento, métricas MOS, benchmarks ni detalles de arquitectura del fine-tuning.
- Riesgo de alucinación acústica y errores de pronunciación: al ser un fine-tuning sobre una lengua de bajos recursos, es esperable una cobertura fonética incompleta y artefactos en palabras poco frecuentes.
- Sesgos de voz: si el corpus de fine-tuning era limitado en hablantes (género, edad, región), el modelo reproducirá esa distribución y podría no representar la variación dialectal del mossi.
- Cobertura monolingüe: solo se declara `mos`; mezclar texto en francés (lengua oficial de Burkina Faso) u otras lenguas puede degradar la salida.
- Sin garantías de producción: la baja adopción (12 descargas) y la ausencia de validación externa desaconsejan su uso en sistemas críticos sin evaluación previa.
- El tag `voice-cloning` no está respaldado por documentación; no debe asumirse clonación de voz fiable sin pruebas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anyantudre/moore-tts-kokoro
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Repositorio Kokoro (hexgrad): https://github.com/hexgrad/kokoro
- Perfil del autor: https://huggingface.co/anyantudre
