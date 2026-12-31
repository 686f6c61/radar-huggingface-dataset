# litert-community/ZONOS3-Mini

## Resumen
ZONOS3-Mini es un modelo de texto a voz (text-to-speech) desarrollado por Zyphra, aquí publicado en versión cuantizada y empaquetada por la comunidad LiteRT para ejecución en CPU y dispositivos Android mediante TFLite. La conversión de litert-community adapta el modelo base Zyphra/ZONOS3-Mini-hf para que pueda ejecutarse sin PyTorch ni Transformers, usando únicamente el runtime AI Edge LiteRT. El modelo genera audio mono a 44.100 muestras por segundo y ofrece diez voces en inglés.

La versión disponible en este repositorio se centra en el inglés: incluye un script de Python (`speak.py`) que lee texto en voz alta en las diez voces inglesas del modelo y una aplicación de ejemplo para Android que reproduce seis frases preparadas. Los archivos `fast_…` están pensados para Python y los gráficos antiguos en `graphs/` para Android. La cuantización reduce el modelo de lenguaje de 3,34 GB a 1,34 GB, lo que acorta el tiempo hasta el primer audio de 1,14 s a 0,40 s en un Mac M4 Max con cuatro hilos de CPU.

El interés actual radica en el despliegue local de síntesis de voz de calidad con latencia baja en hardware sin GPU dedicada: un repositorio de 9,8 GB (1,9 GB de descarga para el flujo de Python), licencia Apache 2.0 y un enfoque puramente inferencia CPU/edge.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de texto a voz; el model card describe un modelo de lenguaje que predice 10 códigos de audio por trama y un decodificador de códec; no se especifica si es transformer, MoE, SSM o híbrido) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card indica que los archivos del LM se reducen de 3,34 GB a 1,34 GB, pero no nombra la técnica de cuantización) |
| Idiomas soportados | Inglés (en) en este repositorio; el modelo base ZONOS3-Mini cubre 43 idiomas según la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (`.tflite`), archivos `english.npz` con tokenizador y embeddings; gráficos antiguos en `graphs/` |

## Arquitectura y entrenamiento
La model card describe un modelo de texto a voz con dos componentes principales: un modelo de lenguaje que, por cada trama de audio de 1/15 de segundo (2.940 muestras a 44.100 Hz), predice diez códigos de audio, y un decodificador de códec que transforma esos códigos en muestras de audio. Las tramas se generan a razón de diez códigos por trama, con los códigos de audio como espacio latente intermedio.

El pipeline de inferencia procesa el texto mediante `zyphra-textnorm`, que convierte números, fechas y unidades en palabras, y un tokenizador incluido en `english.npz` que divide el texto en unidades; una tabla de ese archivo proyecta cada unidad en un vector de 1.024 dimensiones. Esos vectores, junto con los datos de la voz seleccionada, forman el prompt de entrada. El modelo predice códigos trama a trama y el decodificador los convierte en audio; en modo streaming, el decodificador arranca desde el principio y solo devuelve las muestras nuevas.

No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO en la información proporcionada. Tampoco se detalla qué tipo de arquitectura interna emplea el modelo de lenguaje ni el decodificador. Las versiones `fast_…` tienen 1,34 GB de modelo de lenguaje frente a los 3,34 GB de los archivos antiguos, según la model card.

## Capacidades
- Síntesis de voz a partir de texto en inglés, mono, 44.100 muestras por segundo, con salida en piezas (streaming) o como archivo WAV de 16 bits (`PCM_16`).
- Diez voces inglesas: Savannah (por defecto), Wyatt, Imogen, Rupert, Cillian, Jett, Willow, Sakura, Morgana y Thaddeus.
- Control de aleatoriedad mediante semilla (`--seed`), que modifica la lectura; semilla no negativa, 1000 por defecto.
- Normalización de texto con `zyphra-textnorm`: números, fechas y unidades convertidos en palabras.
- Ejecución íntegra en CPU sin PyTorch ni Transformers, mediante AI Edge LiteRT 2.5.0 en Python o LiteRT 2.3.0 en Android.
- Generación por piezas en streaming: la primera pieza llega a las 16 tramas (15 tramas de audio, aproximadamente un segundo), la siguiente a las 48 y 96 tramas.
- Frases de hasta 24 tramas (1,6 s) se entregan en una sola pieza; una llamada genera hasta diez segundos de audio.
- Reutilización de la sesión (`Speaker`) para que la siguiente frase en la misma voz empiece antes.
- En Android, reproducción de seis frases preparadas sin entrada de texto libre.
- No se menciona soporte de tool calling, agentes, razonamiento multilingüe, visión ni audio bidireccional.

## Casos de uso
- Asistentes de voz locales en escritorio: el script `speak.py` usa dos hilos de CPU por defecto y genera hasta diez segundos de audio por llamada, lo que permite leer respuestas en aplicaciones sin GPU dedicada y sin dependencias de PyTorch.
- Notificaciones y avisos en dispositivos Android: la aplicación de ejemplo reproduce frases preparadas en un teléfono arm64 con unos 4,8 GB libres y LiteRT 2.3.0, adecuada para mensajes de sistema o avisos de fábrica con texto fijo.
- Lectura de textos largos en streaming: el modo `stream` entrega piezas desde los 16, 48 y 96 tramas, con lo que el usuario oye el inicio en menos de un segundo (0,40 s en Mac M4 Max con cuatro hilos) mientras se sintetiza el resto.
- Locución de contenidos con varias voces: diez voces inglesas seleccionables por `--voice` permiten alternar narrador y personaje o generar variantes de una misma frase cambiando la semilla.
- Prototipado de audiolibros y demos: la salida WAV `PCM_16` a 44.100 Hz es directamente reproducible y consumible por herramientas de audio; el modelo se integra en scripts de Python que no requieren frameworks de deep learning.
- Normalización de texto antes de la síntesis: `zyphra-textnorm` convierte importes, fechas y unidades en palabras, lo cual evita errores de lectura en contenidos de facturación, precios o deportes.
- Pruebas de pipelines potenciados por modelos de lenguaje: cualquier salida textual de un modelo generativo puede pasar por `speak.py` para convertirse en voz local, por ejemplo en un entorno de desarrollo aislado donde no se quiere usar servicios en la nube.
- Portabilidad desde el modelo base: al partir de Zyphra/ZONOS3-Mini-hf, el repositorio sirve como plantilla para empaquetar otros modelos de texto a voz en LiteRT para Android y Linux.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento encontrados son de latencia medida por el autor:

| Medida | Valor |
|---|---|
| Tiempo hasta el primer audio de una frase de 4 s (Mac M4 Max, 4 hilos de CPU) | 0,40 s con los archivos `fast_…`; 1,14 s con los archivos anteriores |
| Tamaño del modelo de lenguaje | 1,34 GB (nuevo) frente a 3,34 GB (anterior) |
| Hilos de CPU por defecto | 2 |
| Tamaño de trama | 1/15 s (2.940 muestras a 44.100 Hz) |
| Códigos predichos por trama | 10 |
| Duración máxima por llamada | 10 s |
| Descarga del flujo de Python | 1,9 GB (requiere Python 3.12, Apple Silicon o Linux x86-64) |
| Descarga del flujo Android | 4,7 GB, ~4,8 GB libres en el teléfono, arm64 con adb, LiteRT 2.3.0 |

## Requisitos de hardware
- Inferencia en CPU: viable y comprobada en Mac M4 Max con cuatro hilos; el script usa dos hilos por defecto. No se indica VRAM porque no se usa GPU.
- Memoria en disco: repositorio de 9,8 GB; el flujo de Python descarga 1,9 GB (tokenizador, embeddings, `fast_lm_step_p768.tflite` de ~1,34 GB, `fast_codec_dec_f150.tflite`, `speak.py`) y el flujo Android 4,7 GB.
- Dispositivos Android: teléfono arm64 con depuración USB activada, adb y unos 4,8 GB libres; pensado para la CPU del teléfono.
- GPU dedicadas: no disponibles; la model card no menciona soporte CUDA. No hay datos de VRAM para A100, H100, RTX 4090 u otras.
- Despliegue: AI Edge LiteRT 2.5.0 (`ai-edge-litert`) con NumPy, `tokenizers==0.23.3`, `soundfile` y `zyphra-textnorm` en Python 3.12; LiteRT 2.3.0 en Android. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 0,40 s hasta el inicio del audio en Mac M4 Max con cuatro hilos (frase de 4 s); el modo `pieces=False` (una sola pasada del decodificador) termina antes las frases que saldrían en varias piezas.
- Rendimiento (throughput) global: no disponible; solo se comenta el tiempo hasta el primer audio.

## Comparativa con modelos similares
No hay datos de benchmarks en la información proporcionada para comparar con otros modelos de texto a voz. A título estructural:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Datos de rendimiento |
|---|---|---|---|---|---|
| ZONOS3-Mini para LiteRT (este) | No disponible | No disponible | Apache 2.0 | Hugging Face (litert-community), ejecución CPU/Android | No disponible |
| Zyphra/ZONOS3-Mini-hf (base) | No disponible | No disponible | No disponible en esta ficha | Hugging Face (Zyphra) | No disponible |
| Otros TTS open source | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- El repositorio está orientado solo al inglés (`language: [en]`), aunque el modelo base declara soporte de 43 idiomas; no hay flujo en castellano en este paquete.
- La salida es mono a 44.100 Hz y cada llamada genera como máximo diez segundos de audio; frases más largas requieren concatenar llamadas y gestionar las pausas de las piezas.
- El modo streaming vuelve a arrancar el decodificador en cada pieza, por lo que `pieces=False` es más rápido cuando no se necesita reproducción progresiva.
- La vuelta de Android reproduce seis frases preparadas y no acepta texto libre; además, los gráficos antiguos (`graphs/`) usan float32 y LiteRT 2.3.0, y la model card advierte de que el nuevo modelo de lenguaje necesita un runner distinto.
- Riesgo de alucinación y sesgos: no se documenta nada en la información disponible; como en todo sistema de texto a voz, la pronunciación de nombres propios, siglas o texto no normalizado puede fallar, y la representación de voces depende del dataset de entrenamiento de Zyphra, no detallado aquí.
- Licencia Apache 2.0: permite uso comercial, pero no se especifican condiciones adicionales de Zyphra para el modelo base más allá de las del enlace al commit indicado en la model card; conviene revisar la model card del modelo base antes de producción.
- Requisitos de Python 3.12 y versiones fijas (`ai-edge-litert==2.5.0`, `tokenizers==0.23.3`) pueden complicar la integración en entornos existentes.
- Datos omitidos en la model card: arquitectura interna, parámetros, técnica de cuantización, datasets y benchmarks; cualquier decisión de evaluación debe basarse en la documentación de Zyphra.

## Enlaces
- Modelo en Hugging Face (este repositorio): https://huggingface.co/litert-community/ZONOS3-Mini
- Modelo base (commit referenciado en la model card): https://huggingface.co/Zyphra/ZONOS3-Mini-hf/tree/e39d30df560125d9c434acd5cb0e83e4c2d64e0d
- Página general del modelo base: https://huggingface.co/Zyphra/ZONOS3-Mini-hf
- LiteRT (AI Edge): https://ai.google.dev/edge/litert
- La model card citada no incluye papers, blogs, repositorios adicionales ni demos.
