# litert-community/Audio8-TTS-Realistic-0.6b

## Resumen

Audio8-TTS-Realistic-0.6b es un modelo de síntesis de voz (text-to-speech) con clonación de voz zero-shot, publicado por el colectivo litert-community como conversión a LiteRT del modelo original Edge0/Audio8-TTS-Realistic-Air (antes denominado Edge0/Audio8-TTS-Realistic-0.6b). Su rasgo diferencial es que todo el pipeline está empaquetado para ejecución completamente en dispositivo (on-device), con cinco grafos LiteRT: dos grafos autorregresivos (slow AR y fast AR) cuantizados a int8, el decodificador del códec neural (en dos ventanas de decodificación) y el codificador del códec.

El modelo resuelve el problema de desplegar TTS de calidad realista con clonación de voz en móviles Android sin depender de la nube: la conversión se hizo con litert-torch 0.9.4 y ai-edge-quantizer 0.9.0 para LiteRT 2.2.0, y emplea un diseño DualAR inspirado en Fish Audio S2 Pro. Soporta 23 idiomas e incluye una app Android de ejemplo en Kotlin, voces de referencia empaquetadas y un bucle de ejecución en Python para escritorio. En pruebas publicadas por los autores, un Pixel 11 Pro alcanza un factor de tiempo real de 0,853 y un Galaxy S26, de 0,797, ambos por debajo de 1, lo que indica que el audio está listo antes de terminar de reproducirse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DualAR (inspirada en Fish Audio S2 Pro): transformer lento de 24 capas que predice un token semántico por trama de audio (2.048 muestras, 46 ms a 44,1 kHz), transformer rápido de 4 capas que predice las 10 codebooks del códec trama a trama, más códec neural (codificador y decodificador) |
| Parametros totales | 0,6b (según denominación del modelo; el desglose por grafo no está disponible) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en número exacto; el prompt se prefill en bloques de 256 posiciones (último bloque de hasta 64 mediante la firma `prefill_64`), máximo de 512 tramas por generación y frases de hasta 49 tokens en la app Android |
| Tipos de cuantizacion | Grafos AR con pesos int8 y activaciones float (cuantización dinámica de rango); el resto de grafos no detalla cuantización |
| Idiomas soportados | 23: zh, en, ja, ko, de, fr, es, it, ru, ar, fi, hi, id, ms, nl, no, pl, pt, sv, th, tr, vi, yue |
| Licencia | Apache 2.0 (la app Android de ejemplo incluye además una licencia MIT propia) |
| Formato de pesos | LiteRT / TFLite (cinco grafos), tokenizer del repositorio origen, voces de referencia, bucle Python y app Android |

## Arquitectura y entrenamiento

El modelo emplea un esquema autorregresivo dual (DualAR): un transformer lento de 24 capas genera un token semántico por trama de audio —de 2.048 muestras, lo que equivale a 46 ms a 44,1 kHz—, y un transformer rápido de 4 capas genera secuencialmente las 10 codebooks del códec neural correspondientes a esa trama. El códec transforma las tramas en audio. Los grafos LiteRT de los dos bucles autorregresivos llevan pesos int8 con activaciones float (cuantización de rango dinámico) y se ejecutan en CPU; el decodificador del códec se ejecuta en GPU en la app Android, con verificación al cargar (correlación de 0,99 contra la salida CPU empaquetada) y caída a CPU si la check falla.

No se dispone de información sobre la composición del dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO; se trata de una conversión a LiteRT del modelo Edge0/Audio8-TTS-Realistic-Air, que a su vez se construyó sobre Audio8-TTS-Preview-0.6b, y la model card no detalla el etrenamiento. La clonación de voz es zero-shot: el modelo recibe una grabación de referencia de hasta 10 segundos y su transcripción exacta, y reproduce la voz para nuevo texto; el transcript debe coincidir exactamente con el audio de referencia. Sino se aporta referencia, el modelo habla sin voz clonada.

## Capacidades

- Síntesis de voz (text-to-speech) en 23 idiomas, incluidos chino, inglés, japonés, coreano, español, alemán, francés, italiano, ruso, árabe, hindi y cantonés.
- Clonación de voz zero-shot a partir de un clip de hasta 10 segundos y su transcripción exacta.
- Generación sin voz de referencia (voz por defecto).
- Ejecución completamente on-device en Android (Kotlin, LiteRT 2.2.0 CompiledModel API) y en escritorio (Python con ai-edge-litert).
- Control de muestreo: temperatura, top-p, top-k y semilla configurables; por defecto temperatura 0,7, top-p 0,9, top-k 50 y hasta 512 tramas.
- Re-draw con conciencia de repetición del repositorio origen.
- Aceleración de códec en GPU con verificación automática de integridad y fallback a CPU.
- Caché de pesos empaquetados por XNNPACK en Android para acelerar cargas sucesivas.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada (ASR) ni modo thinking.

## Casos de uso

- Accesibilidad en Android: la app de ejemplo sintetiza frases introducidas por el usuario en uno de los dos idiomas voces empaquetadas o en la voz del propio usuario; el factor de tiempo real inferior a 1 (0,853 en Pixel 11 Pro, 0,797 en Galaxy S26) permite leer texto antes de que termine de reproducirse.
- Clonación de la propia voz para comunicación asistida: el flujo «Record my voice (10 s)» graba al usuario leyendo una frase que la app muestra, usando esa frase como transcripción exacta, y genera después frases nuevas con su timbre, todo sin salida a la nube.
- Audiolibros y narración offline en 23 idiomas: frases de hasta 49 tokens en Android permiten encadenar párrafos, con muestreo configurable (temperatura, top-p, top-k) para ajustar naturalidad frente a estabilidad.
- Prototipado de TTS en escritorio: el bucle `audio8_tts_litert.py` con `--threads`, `--temperature`, `--seed` y voces registradas sirve para evaluar voces y comparar muestreo con el ejemplo del modelo origen (temperatura 0,8, top-p 0,95, top-k 50).
- Integración en aplicaciones móviles sin conectividad: los grafos LiteRT con pesos int8 en CPU y códec en GPU, más la caché de pesos empaquetados (≈365 MB en los móviles medidos), reducen el coste de arranque en cargas repetidas.
- Asistentes de voz locales y avisos de sistema: la ventana de contexto de 512 tramas (≈23,5 segundos de audio a 46 ms por trama) acota las locuciones a producciones cortas y controladas.
- Investigación en TTS on-device: el paquete incluye los cinco grafos, el tokenizer, dos voces de referencia y el código de la app, lo que facilita reproducir las mediciones y experimentar con cuantización LiteRT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible. Los únicos datos medidos publicados son de rendimiento en dispositivo, mediana de 6 ejecuciones (2026-11-03), sobre una frase inglesa de 18 tokens:

| Dispositivo | Audio generado | Factor de tiempo real (RTF) |
|---|---|---|
| Pixel 11 Pro | 5,48 s | 0,853 |
| Galaxy S26 | 6,36 s | 0,797 |

Se documenta además que, en un Apple M4 Max con ai-edge-litert 2.2.0, generar las tramas de cuatro frases de prueba alcanzó un pico de 2.074,7 MiB de memoria residente, frente a 1.670,6 MiB con la primera versión del grafo lento sin `prefill_64`.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no hay cifra oficial de VRAM; en CPU de escritorio se midió un pico de 2.074,7 MiB de memoria residente (Apple M4 Max, ai-edge-litert 2.2.0) generando las tramas de cuatro frases.
- GPU recomendadas: no se especifican modelos de GPU de servidor; la ruta de GPU documentada es la decodificación del códec en móviles Android (Pixel 11 Pro y Galaxy S26), con fallback automático a CPU.
- Dispositivos consumer verificados: Pixel 11 Pro (RTF 0,853) y Galaxy S26 (RTF 0,797); en escritorio funciona íntegramente en CPU con 4 hilos por defecto.
- Opciones de despliegue: app Android (Kotlin, LiteRT 2.2.0 CompiledModel API) bajo `android/`; bucle Python de escritorio con ai-edge-litert, tokenizers (<1), soundfile, scipy, numpy y huggingface_hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato TFLite.
- Almacenamiento y peso: repositorio de 2,1 GB; en móvil, el archivo de caché de pesos empaquetados por XNNPACK ocupa 365.205.496 bytes en Pixel 11 Pro y 365.259.896 bytes en Galaxy S26.
- Latencia y throughput: los RTF citados (inferiores a 1 en ambos móviles) implican generación más rápida que la reproducción; no se publican cifras de throughput para escritorio.

## Comparativa con modelos similares

No se han publicado en la información disponible datos comparativos con otros modelos TTS de LiteRT o de tamaños similares. Se resumen las alternativas identificadas en el propio repositorio:

| Modelo | Relación | Parámetros | Contexto / formato | Licencia |
|---|---|---|---|---|
| Edge0/Audio8-TTS-Realistic-Air (antes 0.6b) | Modelo origen, sin conversión LiteRT | 0,6b | PyTorch (formato del repositorio origen) | Apache 2.0 (según el repo de conversión) |
| Audio8-TTS-Preview-0.6b | Base del modelo origen | 0,6b | no disponible | no disponible |
| Fish Audio S2 Pro | Inspiración arquitectónica (DualAR) | no disponible | no disponible | no disponible |

No se identifican otras alternativas directamente comparables (mismo tamaño y formato LiteRT) en la información proporcionada.

## Limitaciones y advertencias

- La transcripción de la grabación de referencia debe coincidir exactamente con el audio; una transcripción incorrecta degrada la clonación.
- La model card remite a su sección Limitations para el caso de una voz clonada hablando un idioma distinto al de su grabación; no se detallan aquí sus consecuencias.
- En la app Android, la longitud de frase está limitada a 49 tokens y la generación a 512 tramas; textos más largos deben trocearse.
- El re-draw con conciencia de repetición y los parámetros de muestreo por defecto no son los del modelo origen (temperatura 0,8, top-p 0,95, top-k 50 frente a 0,7, 0,9, 50), lo que puede producir diferencias de calidad respecto al original.
- La ejecución en GPU depende de que la correlación al cargar supere 0,99; si no, cae a CPU sin aviso al usuario final salvo por la documentación.
- Los grafos AR llevan cuantización int8 en pesos con activaciones float, con impacto no cuantificado en la fidelidad de audio frente al modelo origen.
- La memoria residente en escritorio depende del número de firmas de prefill empaquetadas por XNNPACK (2.074,7 MiB frente a 1.670,6 MiB con el primer grafo); conviene tenerlo en cuenta en máquinas con poca RAM.
- No se detallan sesgos lingüísticos ni riesgos de alucinación específicos; como modelo de voz clonada, el uso de voces de terceros exige consentimiento y sujeta a la normativa aplicable.
- La licencia Apache 2.0 permite uso comercial; el código de la app Android se distribuye bajo MIT.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/Audio8-TTS-Realistic-0.6b
- Modelo origen: https://huggingface.co/Edge0/Audio8-TTS-Realistic-Air
- App Android y sus instrucciones: https://huggingface.co/litert-community/Audio8-TTS-Realistic-0.6b/tree/main/android y https://huggingface.co/litert-community/Audio8-TTS-Realistic-0.6b/blob/main/android/README.md
