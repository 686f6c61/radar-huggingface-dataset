# apptor/apptor-tiny-tts

## Resumen

apptor-tiny-tts es un modelo de síntesis de voz (text-to-speech) en alemán desarrollado por apptor, diseñado específicamente para ejecutarse en CPU con un coste computacional mínimo. Con 4,5 millones de parámetros y un único archivo ONNX de 21 MB, el modelo es capaz de generar audio a 24 kHz aproximadamente 40 veces más rápido que el tiempo real usando cuatro hilos de CPU. Incluye dos voces sintéticas, `F2` (femenina) y `M2` (masculina), y está construido sobre la arquitectura y la receta de entrenamiento de tiny-voca de n4ze3m, reentrenado desde cero para el idioma alemán.

El modelo resuelve el problema de la síntesis de voz de calidad aceptable en entornos sin GPU, como aplicaciones de escritorio, navegadores o sistemas embebidos. Desde noviembre de 2026 elimina la dependencia de eSpeak NG mediante un modelo G2P (grafema a fonema) propio de 12 MB, de modo que todo el pipeline solo requiere `onnxruntime`, `numpy` y `num2words`. Además, incorpora un vocoder Vocos en formato ONNX int8 de 17 MB que filtra la salida y reduce el zumbido característico del generador interno.

La relevancia actual del modelo radica en su licencia Apache-2.0 (con el vocoder bajo MIT), que permite uso comercial sin restricciones, y en su huella mínima: el repositorio completo ocupa 0,1 GB. Esto lo convierte en una alternativa práctica frente a modelos TTS alemanes de mayor tamaño y con licencias más restrictivas, como el modelo Phonon, que es CC BY-NC 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | tiny-voca (red neuronal ligera para TTS) + vocoder Vocos; G2P con conv + BiGRU + CTC |
| Parametros totales | 4,5 M (modelo TTS); G2P 12 MB; Vocos int8 17 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | maximo 512 tokens de fonemas por llamada |
| Tipos de cuantizacion | Vocos en int8; modelo TTS en ONNX float32 |
| Idiomas soportados | aleman (de) |
| Licencia | Apache-2.0 (modelo y G2P); MIT (vocoder Vocos) |
| Formato de pesos | ONNX (modelo TTS, G2P, Vocos int8); PyTorch state dict (.pt) para Vocos |

## Arquitectura y entrenamiento

El modelo TTS sigue la receta de tiny-voca: una red ligera que transforma tokens de fonemas en audio a 24 kHz, con entradas `tokens` y `stress` (int64), `voice` (índice entero), y parámetros de control `speed`, `pitch_shift` y `pitch_range` (float32). La salida incluye `audio` (float32) y `durations`. El front-end de texto realiza normalización de números, fechas y horas en alemán, y el G2P sustituye a eSpeak NG en tiempo de ejecución; se entrenó sobre las lecturas de eSpeak de aproximadamente 480.000 palabras, con un 98% de coincidencia en palabras no vistas.

Los datos de entrenamiento consisten en unas 12 horas de voz sintética alemana (aproximadamente 15.000 enunciados) generadas con Qwen3-TTS 1.7B Base usando dos de sus voces integradas, sobre frases de Mozilla Common Voice alemán (CC0). Los enunciados se filtraron con Whisper. El modelo se entrenó durante 82.000 pasos en una RTX 3090 (unas 10 horas), y el vocoder Vocos se ajustó finamente durante unos 60.000 pasos en una RTX 5060 Ti, tomando como entrada la forma de onda del propio modelo y como objetivo la grabación original. El inventario fonético consta de 67 símbolos alemanes.

## Capacidades

- Síntesis de voz en alemán a 24 kHz con dos voces: `F2` (femenina) y `M2` (masculina).
- Control de velocidad, desplazamiento de tono (`pitch_shift`) y rango de tono (`pitch_range`).
- Normalización de números, fechas y horas en alemán (por ejemplo, "3. Mai", "18:30", "12,50 Euro").
- Conversión de grafema a fonema sin dependencia de eSpeak NG, ejecutable en navegador.
- Funcionamiento en CPU con solo `onnxruntime`, `numpy` y `num2words`.
- Vocoder opcional Vocos para mejorar la calidad tímbrica (activado por defecto).
- Integración con flash-voice mediante un servidor HTTP compatible.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo TTS).
- No soporta visión ni audio de entrada.

## Casos de uso

- Lectura por voz en aplicaciones de escritorio: el modelo puede sintetizar texto en alemán en tiempo real en CPU, sin GPU, integrándose mediante `onnxruntime` en aplicaciones nativas o Electron.
- Accesibilidad web: al ejecutarse en el navegador (con el G2P propio y ONNX), permite ofrecer lectura de contenido en alemán a usuarios con discapacidad visual sin enviar texto a servidores externos.
- Asistentes de voz embebidos: con 21 MB y 40x tiempo real en cuatro hilos, cabe en dispositivos de recursos limitados como Raspberry Pi o sistemas empotrados para respuestas habladas.
- Generación de audiolibros o podcasts sintéticos: la normalización de números y fechas y el control de velocidad y tono permiten producir narraciones con dos voces alternas.
- Pruebas automatizadas de interfaces de voz: el modelo sirve para generar corpus de audio alemán de forma rápida y reproducible en pipelines de CI, sin depender de servicios en la nube.
- Integración en servidores de voz (flash-voice): al exponer la misma API HTTP que otras voces, se puede desplegar como alternativa Apache-2.0 en un servicio de TTS multi-voz.
- Prototipado de aplicaciones de aprendizaje de idiomas: permite generar pronunciaciones de frases alemanas con dos timbres distintos y ajustar la velocidad para ejercicios de escucha.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Word error rate (Whisper large-v3-turbo) | 5,0% en 16 frases no vistas (F2 4,6%, M2 5,5%) |
| Velocidad de inferencia | ~40x tiempo real en 4 hilos de CPU |
| Coincidencia G2P en palabras no vistas | 98% |

No se han publicado resultados de benchmarks comparativos con otros modelos TTS en la información disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo TTS ocupa 21 MB en disco y el Vocos int8 17 MB, con un consumo de memoria RAM muy reducido.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU. El entrenamiento se realizó en RTX 3090 y RTX 5060 Ti, pero la inferencia no las necesita.
- Cabe en cualquier GPU de consumo e incluso en CPU de gama baja; funciona en navegador.
- Opciones de despliegue: `onnxruntime` (Python), navegador (ONNX Runtime Web), servidor HTTP de flash-voice (`services/tinytts_server.py`), y el script `speak.py` como biblioteca Python.
- Latencia y throughput: aproximadamente 40x más rápido que el tiempo real en cuatro hilos de CPU; el límite es de 512 tokens de fonemas por llamada, por lo que textos largos deben dividirse en frases.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/limite | Idiomas | Licencia | Ejecucion |
|---|---|---|---|---|---|
| apptor-tiny-tts | 4,5 M | 512 tokens de fonemas | Aleman | Apache-2.0 (MIT vocoder) | CPU, navegador |
| Phonon (alemán) | no disponible | no disponible | Aleman | CC BY-NC 4.0 (no comercial) | no disponible |
| Qwen3-TTS 1.7B Base | 1,7 B | no disponible | Multiples | Apache-2.0 | GPU recomendada |
| tiny-voca (original) | no disponible | no disponible | Ingles | Apache-2.0 | CPU |

La comparativa se basa en los datos mencionados en la model card; no se dispone de cifras de rendimiento de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta alemán; las palabras en inglés se pronuncian con fonética alemana.
- La calidad de audio es clara pero no de estudio; sin el vocoder Vocos el sonido presenta un zumbido notable.
- Una "a" larga al final de palabra antes de una coma a veces se alarga ("Anna, ...").
- Las voces son sintéticas (voces integradas de Qwen3-TTS), no clones de personas reales.
- Límite de 512 tokens de fonemas por llamada; es necesario dividir textos largos en frases.
- El G2P tiene un 98% de coincidencia en palabras no vistas, por lo que puede haber errores de pronunciación en términos poco frecuentes.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí puede producir pronunciaciones incorrectas o prosodia imperfecta.
- Licencia Apache-2.0 permite uso comercial; el vocoder Vocos es MIT. La dependencia `num2words` es LGPL-2.1 y se instala por separado.
- No es una versión oficial de tiny-voca; es un reentrenamiento independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/apptor/apptor-tiny-tts
- Variante austriaca: https://huggingface.co/apptor/apptor-tiny-tts-at
- Demo de la variante austriaca: https://tiny-tts.apptor.at
- tiny-voca (arquitectura base): https://github.com/n4ze3m/tiny-voca
- Vocos (vocoder): https://github.com/gemelo-ai/vocos
- Qwen3-TTS (voz de entrenamiento): https://github.com/QwenLM/Qwen3-TTS
- Mozilla Common Voice (textos): https://commonvoice.mozilla.org
- eSpeak NG (fonemas de entrenamiento): https://github.com/espeak-ng/espeak-ng
- flash-voice (integracion): https://github.com/ViktorsGitUser/flash-voice
