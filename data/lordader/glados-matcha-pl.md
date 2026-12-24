# LordAder/glados-matcha-pl

## Resumen

GLaDOS-inspired Polish TTS (Matcha) es un modelo de síntesis de voz (text-to-speech) en polaco que genera una voz robótica fría inspirada en el personaje GLaDOS de los videojuegos Portal. Lo desarrolla el usuario LordAder como un fine-tune del modelo Matcha-TTS-PL-v2 (de machinekind), partiendo de su variante de voz `female_voxcpm_2`. El objetivo es dotar de una voz característica a un asistente doméstico local (Home Assistant) sin depender de servicios en la nube.

El modelo convierte texto directamente en audio con una arquitectura acústica Matcha-TTS acoplada a un vocoder HiFi-GAN, y ocupa aproximadamente 34,8 millones de parámetros. Su relevancia reside en que es un ejemplo de fine-tune especializado y ligero (el repositorio completo ocupa 0,1 GB) que funciona íntegramente en local, incluso en CPU, con un coste de cómputo de unos 0,37 segundos por frase. Es un proyecto fan, no comercial por diseño, con licencia CC BY-SA 4.0 que hereda de su modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matcha-TTS (modelo acústico no autorregresivo por flujo de coincidencia) + vocoder HiFi-GAN |
| Parametros totales | 34.787.043 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes cuantizadas publicadas) |
| Idiomas soportados | polaco (pl) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (repositorio de 0,1 GB) |

## Arquitectura y entrenamiento

El modelo sigue el diseño Matcha-TTS, un sintetizador de voz no autorregresivo basado en el emparejamiento por flujo (flow matching, similar a un modelo de difusión continua), combinado con un vocoder neuronal HiFi-GAN que transforma las representaciones acústicas en forma de onda. La salida es un array numpy float32 a 22050 Hz. El fine-tune parte de Matcha-TTS-PL-v2 (voz `female_voxcpm_2`) y ajusta tanto el modelo acústico como el vocoder.

Los datos de entrenamiento consisten en 6840 clips sintéticos (aproximadamente 9,5 horas). Las frases en polaco se generaron con Matcha-TTS-PL-Edge-v2, y después un modelo de conversión de voz RVC (creado por la comunidad y entrenado sobre la voz de GLaDOS) modificó el timbre y la melodía. Cada clip fue verificado con Whisper. El entrenamiento se realizó en un único Mac con Apple Silicon: 10 000 pasos del modelo acústico y 9000 pasos del vocoder HiFi-GAN. Los datos de entrenamiento no se publican y el repositorio no contiene grabaciones del juego originario.

## Capacidades

- Síntesis de voz en polaco con un único timbre robótico inspirado en GLaDOS.
- Conversión directa de texto a habla: no es un convertidor de voz (voice changer) que transforme un audio existente.
- Control de velocidad mediante el parámetro `tempo`: valores superiores a 0,93 ralentizan el habla y valores inferiores la aceleran.
- Variación de entonación mediante el parámetro `seed`, que cambia la lectura de una misma frase.
- Lectura de ciertas palabras inglesas en inglés.
- Uso local sin nube, con una API sencilla en Python (`GladosTTS`).
- Lectura de números: el modelo no los declina por casos, por lo que conviene escribirlos en palabras previamente.

## Casos de uso

- Asistente doméstico con Home Assistant: el modelo se integra como motor TTS local para anunciar estados del hogar ("Dobrze, zgasiłam światło w salonie"), sin enviar texto a servicios externos y con latencia baja (0,37 s por frase en CPU).
- Notificaciones de automatización del hogar: avisos en voz robótica para eventos como puertas abiertas, alarmas o recordatorios, procesados en el propio dispositivo Apple Silicon o incluso en Raspberry Pi con suficiente margen de tiempo.
- Prototipos de videojuegos o mods fan en polaco: una voz robótica con carácter para NPCs o terminales de un juego independiente, siempre respetando las restricciones de la licencia y sin implicar afiliación con Valve.
- Generación de audio para mods de Portal en polaco: doblaje fan de textos escritos por la comunidad para su uso en contenido no comercial.
- Investigación en TTS ligero: base de partida para experimentos sobre voces sintéticas reducidas (34,8 M de parámetros) que quepan en hardware de consumo.
- Contenido educativo o de demostración sobre síntesis de voz no autorregresiva (Matcha-TTS) y vocoders HiFi-GAN, con una implementación reproducible de 0,1 GB.
- Accesibilidad: lectura en voz alta de textos polacos en aplicaciones locales para personas con dificultades visuales, siempre marcando el audio como sintético.
- Pruebas de integración en pipelines ligeros: API Python sencilla para automatizar la generación de clips en lotes para escenarios de test.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MOS, UTMOS, etc.) en la información disponible. El autor publica una evaluación propia y reducida sobre 16 frases fuera del entrenamiento, sin números, con errores medidos por Whisper y sin valoraciones de oyentes:

| Métrica | Referencia (Matcha + RVC) | Este modelo |
|---|---|---|
| Tasa de error de caracteres (CER) | 0,2 % | 0,3 % |
| Frases sin error | 14/16 | 14/16 |
| Tono mediano | 164 Hz | 164 Hz |
| Tiempo medio de cálculo en CPU | no disponible | 0,37 s por frase |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 34,8 millones de parámetros y pesos safetensors de 0,1 GB, la inferencia cabe con holgura en cualquier GPU con más de 1 GB de VRAM.
- GPU recomendadas: no se especifican; el autor lo probó en macOS con Apple Silicon (aceleración por Metal/CPU). Cualquier GPU NVIDIA consumer (RTX 3060 en adelante) es sobrada, aunque no hay datos de rendimiento publicados para GPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en entornos sin GPU dedicada.
- Funciona en CPU: sí, el autor reporta 0,37 s por frase en CPU; el entrenamiento se realizó en un solo Mac con Apple Silicon.
- Opciones de despliegue: Python 3.12 con `matcha-tts==0.0.7.2`, `huggingface_hub` y la librería incluida (`glados_tts.py`). Requiere compilador de C porque `matcha-tts` compila un módulo pequeño. No consta soporte oficial para vLLM, llama.cpp o TGI (son herramientas de modelos de lenguaje y no aplican a este TTS).
- Latencia y throughput estimados: 0,37 s por frase en CPU (media, según el autor); sin datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LordAder/glados-matcha-pl | TTS polaco, voz robótica | 34,8 M | no aplica / no disponible | CER 0,3 % en test propio de 16 frases | CC BY-SA 4.0 | Hugging Face, 0 descargas, 0 likes |
| machinekind/Matcha-TTS-PL-v2 (modelo base) | TTS polaco | no disponible | no disponible | no disponible en la información | no disponible en la información | Hugging Face |
| Matcha-TTS-PL-Edge-v2 (sintetizador usado en el dataset) | TTS polaco | no disponible | no disponible | no disponible en la información | no disponible en la información | no disponible en la información |

No se dispone de datos comparativos de benchmarks ni de parámetros de los modelos de referencia, más allá de la relación de fine-tune indicada en la model card.

## Limitaciones y advertencias

- Un solo hablante y solo polaco; algunas palabras inglesas se leen en inglés.
- Los números deben escribirse como palabras: el modelo no los declina por casos.
- Las frases muy largas deben dividirse para evitar degradación.
- No es un voice changer; si se necesita transformar voz existente, este modelo no lo cubre.
- Alto riesgo de alucinación fonética en textos con caracteres especiales, extranjerismos o números; la evaluación propia es muy pequeña (16 frases) y se basa en transcripción con Whisper, sin valoración humana, por lo que el CER real puede ser distinto.
- Licencia CC BY-SA 4.0 (heredada del modelo base): obliga a atribución y a compartir las obras derivadas con la misma licencia; además, es un proyecto fan no comercial por diseño.
- Restricciones de propiedad intelectual: GLaDOS y Portal son de Valve; el modelo no está afiliado ni respaldado por Valve ni por la actriz Ellen McLain, y la licencia no concede derechos sobre el personaje ni sobre la voz de la actriz.
- Uso responsable obligatorio: etiquetar el audio como sintético, no suplantar a Valve, a la actriz ni a otras personas, y no usar el modelo para fraude.
- Los datos de entrenamiento no se publican y el repositorio no contiene grabaciones del juego; no es posible auditar la composición exacta del dataset.
- Riesgo de sesgos inherentes a voces sintéticas y a la voz de referencia (tono, acento, estereotipos de género u origen) no analizado por el autor.
- El repositorio tiene 0 descargas y 0 likes, con fecha de creación en diciembre de 2026; no hay evidencia de uso en producción.
- Dependencia de `matcha-tts==0.0.7.2` y de un compilador de C; la instalación puede requerir aislamiento de build.

## Enlaces

- Hugging Face: https://huggingface.co/LordAder/glados-matcha-pl
- Modelo base: https://huggingface.co/machinekind/Matcha-TTS-PL-v2
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Muestras de audio: https://huggingface.co/LordAder/glados-matcha-pl/resolve/main/samples/1.wav (y 2.wav, 3.wav, 4.wav)
- Ejecutable de ejemplo: `glados_tts.py` dentro del repositorio del modelo
