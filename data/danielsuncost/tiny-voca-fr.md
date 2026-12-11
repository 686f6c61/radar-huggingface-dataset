# DanielSuncost/tiny-voca-fr

## Resumen

tiny-voca-fr es un modelo de síntesis de voz (text-to-speech) en francés estándar, desarrollado por DanielSuncost como adaptación al francés del modelo original tiny-voca de n4ze3m. Se trata de un modelo extremadamente compacto: 4,5 millones de parámetros y unos 18 MB de peso total incluyendo el generador de forma de onda, lo que le permite ejecutarse en CPU o directamente en el navegador mediante su exportación a ONNX.

El modelo resuelve el problema de la síntesis de voz francesa de alta calidad en entornos con recursos muy limitados, donde modelos TTS convencionales de cientos de millones de parámetros resultan inviables. Ofrece dos voces fijas (una femenina y una masculina) y genera audio a 24 kHz a partir de identificadores de fonemas producidos por el front-end de eSpeak NG para francés.

Su relevancia actual radica en su posición en el Open TTS Leaderboard: ocupa el cuarto puesto de 24 modelos franceses de voz fija, con un WER compuesto de 2,49 y un RTFx de 50,4, compitiendo con modelos hasta dos órdenes de magnitud más grandes. La licencia Apache-2.0 facilita su adopción tanto en investigación como en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal con front-end de fonemas (eSpeak NG) y generador de forma de onda; exportación ONNX |
| Parametros totales | 4,5 millones (0,0045 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en PyTorch y ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | francés (fr) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`tiny-voca-fr.pt`) y ONNX (`onnx/model.onnx`) |

## Arquitectura y entrenamiento

El modelo es una adaptación al francés del tiny-voca original. La entrada no es texto crudo sino identificadores de fonemas generados por el front-end de eSpeak NG para francés (`fr-fr`), junto con información de estrés, un identificador de voz, y parámetros de control de velocidad, desplazamiento de tono y rango de tono. La salida es audio float32 a 24 kHz más las duraciones por token en frames. El generador de forma de onda emplea excitación mixta: mezcla ruido en la mitad de la potencia de pulso por encima de 1 kHz, lo que elimina la mayor parte del zumbido mecánico típico de vocoders ligeros sin añadir parámetros adicionales.

El entrenamiento utilizó datos sintéticos: Qwen3-TTS 1.7B Base (Apache-2.0) leyó 9.200 frases en dos voces diseñadas con Qwen3-TTS VoiceDesign. De ellas, 8.000 provienen del recolector de frases de Common Voice (CC0) y 1.200 son plantillas para números, precios, horas y fechas. Los clips se filtraron con Whisper large-v3-turbo y se alinearon con wav2vec2, resultando en 14,1 horas de audio utilizadas durante 100.000 pasos de entrenamiento.

## Capacidades

- Síntesis de voz en francés estándar a 24 kHz con dos voces fijas: FR_F1 (femenina, cuarenta y tantos, cálida y clara) y FR_M1 (masculina, cincuenta y tantos, grave y calmada).
- Control de prosodia mediante parámetros de velocidad, desplazamiento de tono y rango de tono en la inferencia ONNX.
- Manejo correcto de fenómenos fonéticos franceses complejos: liaison, h aspiré, vocales nasales, distinción tu/tout y œuf/œufs, según las pruebas de pronunciación del autor.
- Generación de duraciones por token, útil para alineación y control de ritmo.
- Ejecución en CPU y en navegador gracias a la exportación ONNX.
- No soporta clonación de voz ni voces adicionales a las dos incluidas.
- No dispone de tool calling, razonamiento multi-paso ni capacidades multimodales más allá de la síntesis de voz.

## Casos de uso

- Lectura de notificaciones y alertas en aplicaciones francófonas: el modelo puede sintetizar mensajes cortos en tiempo real en el dispositivo del usuario, sin depender de servicios en la nube, gracias a su tamaño de 18 MB y su ejecución en CPU.
- Accesibilidad para personas con discapacidad visual: integración en lectores de pantalla o extensiones de navegador que conviertan texto francés en voz, aprovechando la exportación ONNX para funcionar íntegramente en el navegador.
- Asistentes de voz embebidos en dispositivos de bajo consumo: su reducido consumo de recursos permite desplegarlo en Raspberry Pi, routers o dispositivos IoT que necesiten respuestas habladas en francés.
- Generación de audiolibros o contenido educativo: las dos voces fijas permiten narrar materiales didácticos o de divulgación con una calidad de pronunciación verificada (WER del 0 % en frases de prueba no vistas).
- Locuciones para sistemas de transporte público o anuncios automatizados: la plantilla de entrenamiento incluye números, precios, horas y fechas, lo que lo hace adecuado para mensajes estructurados como horarios y tarifas.
- Pruebas y prototipado de interfaces conversacionales: los desarrolladores pueden generar audio de prueba en francés de forma local y rápida (RTFx de 50,4 en CPU) sin costes de API ni latencia de red.
- Sistemas de respuesta de voz interactiva (IVR) de bajo coste: el control de velocidad y tono permite adaptar la locución a distintos contextos de atención telefónica automatizada.

## Benchmarks y rendimiento

El autor reporta resultados de tasa de error de palabras (WER) medida con Whisper large-v3-turbo: 0 % para ambas voces en frases de prueba de pronunciación no vistas (liaison, h aspiré, vocales nasales, tu/tout, œuf/œufs); 0 % (FR_F1) y 4,5 % (FR_M1, igual que el modelo profesor) en frases de prueba reservadas.

En el Open TTS Leaderboard (versión 1.7.3, a fecha 2026-11-24) para francés con voz fija, el modelo ocupa el cuarto puesto de 24:

| Puesto | Modelo | WER ↓ | RTFx ↑ | Tamano (B) |
|---:|---|---:|---:|---:|
| 1 | k2-fsa/OmniVoice | 2,19 | 38,3 | 0,81 |
| 2 | software-mansion/Reverb-TTS | 2,37 | 241,1 | 0,297 |
| 3 | sahilmahendrakar/Paradee-8M-v1.3 | 2,47 | 57,1 | 0,008 |
| **4** | **DanielSuncost/tiny-voca-fr** | **2,49** | **50,4** | **0,0045** |
| 5 | gradium/phonon-40m-fr | 2,52 | 4,9 | 0,0505 |

El WER y el RTFx son el compuesto de los benchmarks CV3, MiniMax y ZTTS2-Eval-Mini (clean). Los resultados se generaron en CPU (host con H200), por lo que el RTFx no es directamente comparable con modelos generados en GPU.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la práctica; el modelo pesa 18 MB y puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. En caso de usar GPU, cualquier tarjeta con soporte para PyTorch u ONNX Runtime sirve (GTX 1050, RTX 3060, A100, H100, etc.), pero no aporta ventajas significativas frente a CPU.
- Cabe holgadamente en cualquier GPU de consumo e incluso en dispositivos embebidos y navegadores.
- Opciones de despliegue: PyTorch (checkpoint `.pt`), ONNX Runtime (CPU o Web), e integración con el paquete Python del repositorio (`tiny_voca.infer`). No se documentan despliegues con vLLM, TGI, llama.cpp ni Ollama, ya que no es un modelo de lenguaje.
- Latencia y throughput: RTFx de 50,4 medido en CPU según el Open TTS Leaderboard, lo que indica que puede generar audio más rápido que tiempo real en hardware convencional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (leaderboard FR) | RTFx | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DanielSuncost/tiny-voca-fr | 0,0045 B | no aplica | 2,49 | 50,4 | Apache-2.0 | Hugging Face, ONNX, PyTorch |
| sahilmahendrakar/Paradee-8M-v1.3 | 0,008 B | no aplica | 2,47 | 57,1 | no disponible en la informacion | Hugging Face |
| gradium/phonon-40m-fr | 0,0505 B | no aplica | 2,52 | 4,9 | no disponible en la informacion | Hugging Face |
| software-mansion/Reverb-TTS | 0,297 B | no aplica | 2,37 | 241,1 | no disponible en la informacion | Hugging Face |

tiny-voca-fr ofrece un WER comparable al de modelos hasta diez veces más grandes, con un tamaño dos órdenes de magnitud inferior y una licencia permisiva explícita.

## Limitaciones y advertencias

- La voz masculina (FR_M1) es menos natural que la femenina; aunque la excitación mixta elimina la mayor parte del zumbido mecánico, puede persistir un rastro tenue. Además, es necesario usar el código actual con estos pesos, ya que versiones anteriores cargan los pesos sin la mezcla de ruido.
- eSpeak NG omite algunas liaison (por ejemplo, *comment‿allez*), añade algunas falsas y pronuncia *fils* (hijo) como [fil].
- Solo hay dos voces fijas; no se soporta clonación de voz ni voces adicionales.
- El modelo solo cubre francés; no hay soporte multilingüe.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero la calidad de la síntesis depende de la corrección del front-end de fonemas: errores en eSpeak NG se propagan al audio.
- No se documentan sesgos demográficos específicos, pero las voces fueron diseñadas sintéticamente con Qwen3-TTS VoiceDesign, lo que puede introducir características prosódicas poco representativas de hablantes reales.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las licencias de las dependencias (eSpeak NG, Qwen3-TTS) en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DanielSuncost/tiny-voca-fr
- Modelo base: https://huggingface.co/n4ze3m/tiny-voca
- Código: https://github.com/DanielSuncost/tiny-voca-fr
- Demo: https://www.suncostlabs.com/tinyvocafr
- Open TTS Leaderboard (francés, versión 1.7.3): https://huggingface.co/spaces/hf-audio/open_tts_leaderboard?version=1.7.3&languages=fr
