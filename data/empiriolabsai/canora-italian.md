# empiriolabsai/canora-italian

## Resumen

Canora Italian es un modelo de síntesis de voz (text-to-speech) en italiano desarrollado por EmpirioLabs. Se trata de un fine-tune del conocido Kokoro-82M de hexgrad, por lo que hereda su arquitectura ligera de 82 millones de parámetros y su velocidad de inferencia, pero se ha especializado en una única voz femenina llamada `giulia`. El modelo resuelve el problema de disponer de una voz italiana de calidad con licencia permisiva para uso comercial, algo poco frecuente en el ecosistema TTS abierto.

La propuesta de valor se centra en tres ejes: inteligibilidad (menor tasa de error de palabra que las voces italianas de Kokoro y que todas las voces Piper evaluadas), naturalidad (mejor puntuación UTMOS) y ligereza (el archivo ONNX en int8 ocupa 115 MB). Además, normaliza correctamente números, fechas, horas y precios según la convención oral italiana.

El modelo se publica bajo licencia Apache 2.0, se integra con el paquete estándar `kokoro` de Python y ofrece pesos ONNX en precisión completa, media e int8 para ONNX Runtime y transformers.js. Es relevante ahora porque permite desplegar TTS italiano de calidad en navegador o en hardware modesto sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro-82M (modelo TTS basado en StyleTTS2, según el tag `style_text_to_speech_2`) |
| Parametros totales | 82 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; se recomienda mantener llamadas de hasta ~500 fonemas y dividir textos largos en frases) |
| Tipos de cuantizacion | ONNX en precisión completa, media (half) e int8; pesos PyTorch (`.pth`) en el repo |
| Idiomas soportados | italiano (`it`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pth` (PyTorch), ONNX (full, half, int8); voz en `.pt`; configuración en `config.json` |
| Frecuencia de muestreo | 24 kHz (según el ejemplo de `soundfile.write` a 24000) |
| Voces disponibles | una sola: `giulia` (femenina) |
| Tamaño del repo | 0,9 GB |
| Librería | `kokoro` |

## Arquitectura y entrenamiento

Canora Italian es un fine-tune de `hexgrad/Kokoro-82M`, un modelo TTS de 82 millones de parámetros que sigue la línea de StyleTTS2 (así lo indica el tag `style_text_to_speech_2`). La arquitectura es la de Kokoro, por lo que la velocidad de inferencia coincide con la de Kokoro-82M en la misma máquina. El modelo se carga con la clase `KModel` del paquete `kokoro`, y el pipeline requiere un módulo de conversión de texto a fonemas específico para italiano (`g2p_it.py`) que llama a `espeak-ng`.

No se detalla en la información disponible el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente en TTS). La model card sí indica que el modelo se evaluó sobre 200 frases italianas que nunca vio, lo que sugiere un conjunto de validación separado. La innovación destacable es la inclusión de pesos ONNX en tres precisiones para ONNX Runtime y transformers.js, lo que habilita inferencia en navegador, y una normalización explícita de números, fechas, horas y precios a la forma oral italiana.

## Capacidades

- Síntesis de voz en italiano con una única voz femenina (`giulia`).
- Lectura correcta de números, fechas, horas y precios con convención oral italiana (por ejemplo, "14:35" y "1,50 €").
- Salida de audio a 24 kHz.
- Inferencia en PyTorch, ONNX Runtime (full, half, int8) y transformers.js (navegador).
- Integración con el paquete estándar `kokoro` de Python.
- Control de velocidad de habla mediante el tercer argumento de `model(...)` (1.0 es velocidad normal).
- Identificación como italiano por `openai/whisper-large-v3` con probabilidad media de 0.99 o superior.
- No soporta tool calling, agentes, visión, audio de entrada ni modo de razonamiento: es exclusivamente TTS.

## Casos de uso

- **Locución de artículos y boletines en italiano**: el modelo lee textos largos divididos en frases de hasta ~500 fonemas, con normalización de cifras y fechas, adecuado para podcasts o resúmenes de noticias generados automáticamente.
- **Atención al cliente por voz en italiano**: al ser ligero (115 MB en int8) y correr en CPU, se puede desplegar en servidores modestos para respuestas habladas en sistemas IVR o asistentes telefónicos.
- **Accesibilidad web**: integración vía transformers.js para leer contenido de páginas en italiano directamente en el navegador, sin backend ni coste de API.
- **Audiolibros y contenido editorial**: la naturalidad medida (UTMOS 4.31) y la lectura correcta de precios y horas lo hacen apto para narración de material divulgativo o comercial.
- **Avisos y anuncios en transporte público**: la lectura precisa de horas ("alle 14:35 dal binario 5") encaja en sistemas de megafonía automatizada en estaciones y aeropuertos.
- **Prototipado rápido de productos de voz**: al cargarse con el paquete `kokoro` estándar y ofrecer ONNX, permite iterar en demos y MVPs con licencia Apache 2.0 sin fricción legal.
- **E-learning y cursos en italiano**: generación de pistas de audio para módulos formativos, con velocidad ajustable para distintos niveles.

## Benchmarks y rendimiento

Evaluación de EmpirioLabs del 2026-11-24 sobre 200 frases italianas no vistas. WER calculado transcribiendo con `openai/whisper-large-v3` y comparando con el texto original (menor es mejor). UTMOS es una estimación automática de naturalidad en escala 1-5 (mayor es mejor).

| Sistema | WER | UTMOS |
|---|---:|---:|
| **Canora Italian `giulia`** | **2,04%** | **4,31** |
| Kokoro-82M `if_sara` | 2,56% | 4,13 |
| Kokoro-82M `im_nicola` | 2,90% | 4,04 |
| Piper `it_IT-serena-medium` | 4,04% | 3,80 |
| Piper `it_IT-serena-high` | 5,13% | 3,87 |
| Piper `it_IT-paola-medium` | 8,21% | 3,50 |
| Piper `it_IT-riccardo-x_low` | 10,16% | 2,84 |

La versión int8 ONNX obtiene 2,04% WER y UTMOS 3,68 en las mismas frases (misma inteligibilidad, menor naturalidad estimada).

Velocidad medida sobre 60 frases con 4 hilos de un AMD EPYC 7713 (segundos de audio por segundo de cómputo): PyTorch 3,8x tiempo real, ONNX precisión completa 4,3x, ONNX int8 5,0x. La velocidad depende del procesador y del número de hilos; al compartir arquitectura con Kokoro-82M, coincide con este en la misma máquina.

Identificación de idioma: probabilidad media de italiano de 1,00 para `giulia`, igual que las voces nativas comparadas.

## Requisitos de hardware

- **VRAM estimada**: al tener 82 millones de parámetros, el modelo es muy ligero. En PyTorch en fp32 ocupa del orden de 330 MB de pesos; en ONNX int8 el archivo es de 115 MB. Cabe holgadamente en cualquier GPU consumer.
- **GPU recomendadas**: no requiere GPU dedicada; funciona en CPU. Para mayor throughput, cualquier GPU moderna (RTX 3060 en adelante, A100, H100) acelera la inferencia, aunque el cuello de botella suele ser el procesador.
- **Consumer GPU**: sí, cabe en cualquier GPU consumer e incluso en CPU de un portátil o en el navegador vía transformers.js.
- **Opciones de despliegue**: paquete `kokoro` de Python (PyTorch), ONNX Runtime (full, half, int8), transformers.js para navegador. Requiere `espeak-ng` instalado en el sistema para el módulo `g2p_it.py`.
- **Latencia y throughput**: en un AMD EPYC 7713 con 4 hilos, 3,8x tiempo real en PyTorch, 4,3x en ONNX full y 5,0x en ONNX int8 (es decir, entre 3,8 y 5 segundos de audio generados por segundo de cómputo).

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | WER (it) | UTMOS (it) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Canora Italian | 82 M | it | 2,04% | 4,31 | Apache 2.0 | HF, ONNX, transformers.js |
| Kokoro-82M | 82 M | multilingüe | 2,56% (`if_sara`) | 4,13 | Apache 2.0 | HF, ONNX |
| Piper `it_IT-serena-medium` | no disponible | it | 4,04% | 3,80 | MIT (Piper) | Repositorio Piper |
| Piper `it_IT-serena-high` | no disponible | it | 5,13% | 3,87 | MIT (Piper) | Repositorio Piper |

Canora Italian mejora a las voces italianas de Kokoro-82M y a todas las voces Piper evaluadas en inteligibilidad y naturalidad, con la misma licencia permisiva y un tamaño idéntico al de Kokoro. La principal diferencia frente a Kokoro-82M es la especialización: una sola voz italiana optimizada en lugar de un conjunto multilingüe.

## Limitaciones y advertencias

- **Una sola voz**: solo ofrece `giulia` (femenina); no hay variedad de voces ni control de estilo o emoción más allá de la velocidad.
- **Solo italiano**: no soporta otros idiomas; el módulo de fonemas está especializado en italiano.
- **Dependencia de `espeak-ng`**: el pipeline de texto a fonemas requiere este programa instalado, lo que añade un paso de despliegue.
- **Fragmentación de textos largos**: la model card recomienda mantener cada llamada en torno a 500 fonemas y dividir textos mayores en frases; no hay gestión automática de contextos largos.
- **Riesgo de alucinación acústica**: como todo TTS, puede producir pronunciaciones incorrectas en nombres propios, siglas o palabras extranjeras no cubiertas por el módulo de fonemas.
- **Naturalidad en int8**: la versión int8 baja el UTMOS de 4,31 a 3,68, aunque mantiene el WER; conviene evaluar si la pérdida de naturalidad es aceptable en producción.
- **Sesgos**: no se documentan sesgos específicos; al ser una voz sintética única, no representa la diversidad de acentos regionales italianos.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los modelos base y de `espeak-ng` en la cadena de dependencias.
- **Fecha de publicación**: el modelo aparece creado el 2026-11-24, con muy pocas descargas (149) y sin likes; la validación independiente es aún escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/empiriolabsai/canora-italian
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Web de EmpirioLabs: https://empiriolabs.ai
- Todos los modelos de EmpirioLabs: https://huggingface.co/empiriolabsai
- Plataforma: https://platform.empiriolabs.ai
- Discord: https://discord.gg/bM52azW4ZD
- Demo en el navegador (Space): https://huggingface.co/spaces/empiriolabsai/canora-text-to-speech
