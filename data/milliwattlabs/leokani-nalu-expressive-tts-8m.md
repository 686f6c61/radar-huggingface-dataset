# milliwattlabs/leokani-nalu-expressive-tts-8M

## Resumen

Leokani Nalu es un modelo de síntesis de voz (text-to-speech) en inglés de 8,41 millones de parámetros desarrollado por Milliwatt Labs. Su particularidad es que planifica la entonación, el timbre y el volumen de cada frase antes de pronunciarla, de modo que las preguntas y las afirmaciones reciben melodías distintas. La voz incluida de serie se llama Claire y tiene acento británico.

El modelo está empaquetado en un único grafo ONNX por archivo y se ejecuta en una CPU convencional sin GPU ni conexión de red. La entrada consta de identificadores de fonemas, velocidad, un ruido de estilo de 32 valores y los tres parámetros de la regla de exclamación; la salida es audio mono a 24 kHz. El texto se convierte a fonemas mediante Leokani G2P 1.3, un fonemizador propio incluido en el repositorio dentro de la carpeta `g2p/`.

Esta versión 1.1 corrige dos defectos de la 1.0: un zumbido en algunas palabras y tonos agudos breves entre 6 y 12 kHz. Para ello incorpora un vocoder nuevo y un paso final que atenúa esos tonos, a costa de velocidad (16,3 veces tiempo real frente a 24,1 en un núcleo Arm). El modelo es relevante por su tamaño reducido (9,7 MB en int8), su licencia propia no estándar y su vocación de despliegue en dispositivos sin acelerador gráfico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de síntesis de voz en un único grafo ONNX; el autor no detalla la topología interna (no disponible) |
| Parametros totales | 8.409.031 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; el modelo planifica y sintetiza frase a frase |
| Tipos de cuantizacion | fp32, fp16 (pesos fp16 con cómputo fp32) e int8 (int8 dinámico de onnxruntime con `reduce_range`) |
| Idiomas soportados | Inglés (en) |
| Licencia | milliwatt-labs-model-license (licencia propia, etiqueta `license: other`) |
| Formato de pesos | ONNX (no hay pesos PyTorch) |

Además, el repositorio incluye `config.json`, el ejecutor de referencia `leokani_nalu_onnx.py`, el fonemizador `g2p/` y `goldens.json` para validar portes. Los tres archivos ONNX ocupan 34,1 MB (fp32), 17,3 MB (fp16) y 9,7 MB (int8).

## Arquitectura y entrenamiento

El modelo se distribuye como un gráfico ONNX autocontenido que recibe identificadores de fonemas, parámetro de velocidad, un vector de ruido de estilo de 32 valores y los tres ajustes de la regla de exclamación, y devuelve audio mono a 24 kHz. La descripción del autor indica que la red planifica primero el ritmo, el tono y el volumen de cada frase y después la pronuncia, lo que explica que preguntas y afirmaciones difieran en contorno melódico. La versión 1.1 sustituye el vocoder por uno nuevo que reduce el zumbido y añade un paso final que atenuación los tonos entre 6 y 12 kHz, manteniendo los mismos nombres de archivo, entradas y longitudes de salida.

No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del conjunto de datos, el uso de RLHF o DPO ni la estructura interna de capas. Sí se documenta el procedimiento de evaluación: un conjunto de prueba de 240 frases (60 preguntas sí/no, 30 interrogativas declarativas, 20 interrogativas de coletilla, 60 interrogativas con partícula, 10 interrogativas alternativas y 60 afirmaciones), sintetizadas con semillas 0 y 1 para obtener 480 clips por archivo.

## Capacidades

- Síntesis de voz en inglés a partir de texto con conversión previa a fonemas mediante Leokani G2P 1.3.
- Planificación prosódica por frase: el modelo decide ritmo, tono y volumen antes de generar el audio.
- Diferenciación de entonación entre tipos de frase: el 95,8 % de las preguntas sí/no (fp32) terminan en tono ascendente, frente al 3,3 % de las afirmaciones.
- Control de velocidad ajustable entre 0,75 y 1,5.
- Variación de estilo mediante ruido de 32 valores seleccionado con una semilla; la misma combinación de texto, velocidad y semilla produce siempre el mismo audio.
- Regla de exclamación con tres entradas configurables.
- Ejecución en CPU sin GPU y sin conexión de red; también disponible en WebAssembly (recomendado el archivo fp16 en navegador).
- Salida de audio mono a 24 kHz.
- No se documenta soporte de tool calling, capacidades de agente, multilingüismo más allá del inglés, visión ni audio de entrada.

## Casos de uso

- Radio por internet y boletines informativos: Epoch Modulation, un grupo de emisoras, ya renderiza parte de su programación hablada con Leokani Nalu y la voz Claire en un servidor CPU convencional, gracias a la síntesis frase a frase con audio disponible en cuanto se renderiza cada frase.
- Respuestas habladas de asistentes y aplicaciones: el modelo produce audio a 24 kHz con 3,9 palabras por segundo y velocidad ajustable de 0,75 a 1,5, lo que permite adaptar el ritmo al contexto de una interfaz conversacional.
- Lectura de texto de formato largo en dispositivos sin GPU: el proceso frase a frase evita mantener una ventana de contexto larga y el archivo int8 de 9,7 MB cabe en memoria muy limitada.
- Anuncios y avisos automatizados: la regla de exclamación y la distinción entre preguntas y afirmaciones permiten generar avisos con entonación adecuada al tipo de mensaje.
- Síntesis en el navegador sin enviar datos: la demo oficial ejecuta el archivo fp16 en WebAssembly, con una desviación de log-mel L1 de 2e-5 frente a la ejecución nativa en 82 líneas, adecuado para aplicaciones que no pueden sacar el texto del cliente.
- Integración en sistemas de megafonía o kioscos embebidos: con 16,3 veces tiempo real en un núcleo Arm para fp32, un solo núcleo puede servir varias líneas simultáneas de audio.
- Validación de portes a otras plataformas: `goldens.json` proporciona los identificadores de fonemas, los ajustes de la regla de exclamación, el número de muestras, el RMS de salida y el ruido de estilo para las semillas 0 a 3 en 26 líneas, lo que permite verificar una implementación alternativa.

## Benchmarks y rendimiento

| Medida | fp32 | fp16 | int8 (Arm) |
|---|---:|---:|---:|
| WER (Whisper large-v3) | 0,22 % | 0,26 % | 0,31 % |
| CER | 0,08 % | 0,10 % | 0,12 % |
| Palabras por segundo | 3,90 | 3,90 | 3,88 |
| Preguntas sí/no con final ascendente | 95,8 % | 95,8 % | 95,0 % |
| Afirmaciones con final ascendente | 3,3 % | 3,3 % | 1,7 % |
| Preguntas con partícula con final ascendente | 12,5 % | 12,5 % | 14,2 % |
| Tono mediano | 185,9 Hz | 185,9 Hz | 185,9 Hz |
| UTMOSv2 (escala 1-5) | 3,39 | no disponible | no disponible |

Medido sobre 480 clips (240 líneas con semillas 0 y 1). El rango entre los percentiles 5 y 95 del tono es de 6,2 semitonos. La regla de precisión aplicada al archivo int8 exige un WER no superior en 0,3 puntos al de fp32, al menos un 92 % de preguntas sí/no con final ascendente y como máximo un 12 % de afirmaciones con final ascendente. El log-mel L1 del int8 frente a fp32 no se detalla; sí se indica que en WebAssembly el int8 se aleja del int8 nativo (log-mel L1 de 0,20 en la mediana y 0,42 en el peor caso de 20 líneas), mientras que fp16 en WebAssembly queda a 2e-5 del fp16 nativo en 82 líneas.

## Requisitos de hardware

- VRAM: no requiere GPU. El peso máximo es de 34,1 MB en fp32, 17,3 MB en fp16 y 9,7 MB en int8.
- GPU recomendadas: no aplica; el diseño está orientado a CPU. El repositorio no proporciona especificaciones para GPU.
- Cabe en cualquier GPU de consumo y en CPU de un solo núcleo; el archivo int8 se midió en CPU Arm.
- Opciones de despliegue: ONNX Runtime con el ejecutor de referencia `leokani_nalu_onnx.py`, descargando los archivos con `hf download`. Existe una demo en Hugging Face Spaces que ejecuta fp16 en WebAssembly dentro del navegador. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 16,3 veces tiempo real en fp32 sobre un núcleo Arm (frente a 24,1 de la versión 1.0); la latencia de la primera frase es el tiempo de renderizado de esa frase, ya que el modelo procesa frase a frase.
- Para navegadores se recomienda fp16, no int8, por la divergencia documentada del int8 en WebAssembly.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| Leokani Nalu 8M | 8,41 M | no aplica (por frase) | milliwatt-labs-model-license | ONNX, CPU y WebAssembly |
| Modelos de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de modelos comparables de tamaño y propósito equivalentes, ni de sus resultados de benchmarks, por lo que no es posible establecer una comparativa numérica.

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta multilingüismo.
- Hay una única voz publicada, Claire, con acento británico; el autor anuncia que vendrán más voces.
- El modelo trabaja frase a frase, sin contexto entre frases, por lo que la prosodia a nivel de párrafo no está modelada.
- No existen pesos en PyTorch; cualquier flujo de trabajo que dependa de ellos requiere conversión o uso directo de ONNX.
- El archivo int8 presenta divergencia frente al int8 nativo en WebAssembly (log-mel L1 de 0,20 en mediana), por lo que puede degradarse la calidad en navegadores.
- La licencia no es estándar (milliwatt-labs-model-license, etiqueta `license: other`); es imprescindible consultar `LICENSE-MILLIWATT-LABS.md` antes de cualquier uso comercial, ya que no se detallan en la información disponible las restricciones concretas.
- Riesgo de artefactos de audio: la versión 1.0 presentaba zumbido en algunas palabras y tonos entre 6 y 12 kHz; la 1.1 los reduce, pero no se publican medidas completas de estos artefactos tras la corrección.
- La calidad subjetiva medida con UTMOSv2 es de 3,39 sobre 5 en fp32, un valor moderado, sin dato equivalente para fp16 ni int8.
- Las métricas de inteligibilidad (WER 0,22 %) se calcularon con Whisper large-v3 y su normalizador de texto en inglés; otros evaluadores pueden obtener cifras distintas.
- Este ficha se elabora a 1 de enero de 2027 con los datos disponibles: 46 descargas y 0 likes, por lo que la madurez ecosistema del modelo es incipiente.
- El autor no publica detalles de los datos de entrenamiento ni de sesgos conocidos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/milliwattlabs/leokani-nalu-expressive-tts-8M
- Licencia: https://huggingface.co/milliwattlabs/leokani-nalu-expressive-tts-8M/blob/main/LICENSE-MILLIWATT-LABS.md
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/milliwattlabs/leokani-nalu-demo
- Sitio de Milliwatt Labs: https://milliwattlabs.com
- Epoch Modulation: https://epochmodulation.com/
