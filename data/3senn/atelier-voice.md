# 3SENN/atelier-voice

## Resumen

atelier-voice es una conversión a ONNX del modelo de síntesis de voz Pocket TTS de Kyutai, publicada por el desarrollador 3SENN para su uso en el navegador Atelier. El objetivo es ofrecer text-to-speech que se ejecute íntegramente en el dispositivo del usuario, sin enviar texto a ningún servidor, con un coste computacional lo bastante bajo como para funcionar en CPU con pocos hilos. El repositorio incluye dos variantes de idioma: inglés, basada en el modelo `english_18m_2026-10` de 18 millones de parámetros, y neerlandés, basada en el modelo `dutch` de aproximadamente 100 millones de parámetros.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo entrenado desde cero, sino de una derivada cuantizada y exportada de un modelo existente, con licencia CC BY 4.0 y un tamaño total de repositorio de 0,2 GB. La conversión emplea el exportador TorchScript ONNX con opset 17 y una capa de atención que mantiene su estado fuera del grafo, además de cuantización int8 dinámica por canal en las matrices de proyección del transformer.

El modelo está pensado para lectura en voz alta de artículos y respuestas dentro de una interfaz de navegador, con latencias declaradas de ~15 ms hasta el primer audio en inglés y ~25 ms en neerlandés, medidas sobre un Ryzen 5 7600X con dos hilos de CPU. No se han publicado resultados de benchmarks estándar de TTS (MOS, CMOS) en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow-matching language model (transformer) con sampler de un paso, más decoder streaming Mimi |
| Parametros totales | 18M (inglés) / ~100M (neerlandés) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinámica por canal en proyecciones del transformer; fp16 en el resto de pesos (convertidos a fp32 en carga); voces en float16 |
| Idiomas soportados | inglés (en), neerlandés (nl) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (opset 17), tokenizer.json (SentencePiece unigram con byte fallback), ficheros de voz `.f16` |

## Arquitectura y entrenamiento

El modelo base es Pocket TTS de Kyutai, un sistema de síntesis de voz que combina un modelo de lenguaje con flow matching y un decoder neuronal. En esta conversión, el componente `flow_lm.onnx` contiene el modelo de lenguaje con su cabeza de muestreo de un solo paso: cada llamada recibe tokens de texto (o ninguno), el latente previo, ruido, la longitud de caché y las cachés clave/valor por capa con forma `[1, heads, capacity, head_dim]`. Devuelve el siguiente latente, el logit de fin de habla y únicamente las nuevas claves y valores, de modo que el llamador gestiona sus propios buffers de caché. Esta decisión de diseño evita copiar una caché creciente a través del runtime en cada paso, que según la model card dominaba el coste por paso.

El decoder `decoder.onnx` es el decoder Mimi en modo streaming: transforma latentes en audio a 24 kHz (1.920 muestras por latente) y conserva entre llamadas el estado de convolución y la caché de atención de ventana deslizante. Las voces predefinidas se almacenan como prompts en forma de caché clave/valor en float16 con forma `[layers, 2, positions, heads, head_dim]`. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; esos datos corresponden al modelo original de Kyutai y no se reproducen aquí.

La innovación técnica destacable es la cuantización: las matrices de proyección del transformer se cuantizan a int8 de forma dinámica y por canal, mientras que el resto de pesos se guardan en fp16 y se convierten a fp32 al cargar. Según la model card, el error relativo medio de los latentes (teacher-forced) es del 3,3 % en inglés y del 2,0 % en neerlandés, frente al 7,9 % y 7,1 % de la cuantización int8 propia de Kyutai en PyTorch.

## Capacidades

- Síntesis de voz a partir de texto en inglés y neerlandés, con salida de audio a 24 kHz.
- Generación en streaming: el decoder mantiene estado entre llamadas, lo que permite emitir audio de forma incremental con latencias de primer audio muy bajas.
- Selección de voz predefinida: alba, fantine, marius y javert en inglés; daan y alba en neerlandés.
- Funcionamiento íntegro en dispositivo, sin envío de texto a servidores externos.
- Inferencia en CPU con ONNX Runtime (probado con onnxruntime-node 1.31).
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Lectura en voz alta de artículos en un navegador: el modelo se integra en la interfaz de Atelier para convertir texto de páginas web en audio, con la ventaja de que el contenido no sale del equipo del usuario.
- Asistencia de accesibilidad: personas con dificultades de lectura pueden escuchar respuestas y documentos directamente en el navegador, sin depender de servicios en la nube ni de conectividad.
- Aplicaciones de escritorio o web con requisitos de privacidad: al ejecutarse en CPU y en local, encaja en entornos donde el texto no puede transmitirse a terceros, como herramientas internas de empresas o aplicaciones sanitarias.
- Prototipado rápido de interfaces de voz: el tamaño reducido (33 MB en inglés) y el formato ONNX permiten empaquetar el modelo en una aplicación web o Electron sin infraestructura de servidores GPU.
- Lectura de respuestas de un asistente conversacional: la baja latencia hasta el primer audio (~15 ms en inglés) hace viable la reproducción casi inmediata de respuestas cortas generadas por un LLM local.
- Localización neerlandesa de interfaces: la variante `nl/` cubre la lectura de contenido en neerlandés con dos voces, útil para productos dirigidos al mercado neerlandófono.
- Demos y entornos educativos: el repositorio incluye un manifiesto con tamaños y SHA-256 y versiones etiquetadas (`v0.1`), lo que facilita la reproducibilidad en talleres y cursos.

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar de TTS (MOS, CMOS, MUSHRA). Los datos disponibles son métricas internas de fidelidad de la conversión e inteligibilidad medida con Whisper:

| Metrica | Variante | Resultado |
|---|---|---|
| Error relativo medio de latentes (teacher-forced) | Inglés | 3,3 % |
| Error relativo medio de latentes (teacher-forced) | Neerlandés | 2,0 % |
| Error relativo medio de latentes, cuantización int8 de Kyutai en PyTorch | Inglés | 7,9 % |
| Error relativo medio de latentes, cuantización int8 de Kyutai en PyTorch | Neerlandés | 7,1 % |
| WER Whisper (whisper-base.en) | alba (en) | 0,0 % |
| WER Whisper (whisper-base.en) | marius (en) | 0,0 % |
| WER Whisper (whisper-base.en) | javert (en) | 0,0 % |
| WER Whisper (whisper-base.en) | fantine (en) | 3,9 % |
| WER Whisper (whisper-small) | daan (nl) | 4,7 % |
| WER Whisper (whisper-small) | alba (nl) | 7,1 % |
| WER Whisper (whisper-small), modelo PyTorch de Kyutai | daan (nl) | 3,5 % |
| WER Whisper (whisper-small), modelo PyTorch de Kyutai | alba (nl) | 4,7 % |

Velocidad declarada: 12–18× tiempo real en inglés y ~9× en neerlandés, con dos hilos de CPU en un Ryzen 5 7600X. No se han publicado resultados de benchmarks en la información disponible más allá de estas métricas.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es en CPU con ONNX Runtime. El consumo de memoria es bajo dado el tamaño del modelo (33 MB en inglés, 128 MB en neerlandés, más el estado de caché y el decoder).
- GPU recomendadas: no se documentan; el diseño apunta a CPU. No se descarta el uso de GPU mediante ONNX Runtime, pero no hay datos publicados.
- Cabe en cualquier equipo de consumo: el modelo inglés de 18M de parámetros y 33 MB es apto para portátiles modestos; la variante neerlandesa de ~100M y 128 MB también es ligera.
- Opciones de despliegue: ONNX Runtime, en particular onnxruntime-node 1.31 para entornos JavaScript; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato y tarea.
- Latencia y throughput: ~15 ms hasta el primer audio en inglés y ~25 ms en neerlandés; 12–18× tiempo real en inglés y ~9× en neerlandés con dos hilos de CPU (Ryzen 5 7600X).

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Ejecucion |
|---|---|---|---|---|---|
| atelier-voice (esta ficha) | 18M (en) / ~100M (nl) | en, nl | ONNX | CC BY 4.0 | CPU, on-device |
| kyutai/pocket-tts (modelo base) | 18M (en) / ~100M (nl) | en, nl | PyTorch | CC BY 4.0 | CPU/GPU |
| Modelos TTS neuronales de gran tamano (p. ej. familias comerciales) | no disponible | múltiples | no disponible | propietaria | GPU/servidor |

La comparación relevante es con el modelo base de Kyutai: esta conversión mantiene la licencia CC BY 4.0, reduce el error de cuantización frente a la int8 de PyTorch (3,3 % frente a 7,9 % en inglés) y añade el formato ONNX para despliegue en navegador, a costa de una ligera pérdida de inteligibilidad en neerlandés (4,7 % y 7,1 % de WER frente a 3,5 % y 4,7 % del original). No se dispone de datos de benchmarks comparables con otros sistemas TTS en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre inglés y neerlandés; no hay soporte documentado de otros idiomas, incluido el castellano.
- El WER medido con Whisper es una proxy de inteligibilidad, no una evaluación perceptual; no hay MOS ni pruebas con oyentes humanos.
- La variante neerlandesa pierde precisión frente al modelo PyTorch original en las dos voces medidas (daan y alba).
- Riesgo de alucinación acústica y de pronunciación incorrecta en textos con nombres propios, siglas o dominios especializados; no se documentan mecanismos de mitigación.
- Voces excluidas por licencia: cosette y jean no se incluyen por no permitir su redistribución, lo que limita la variedad de voces disponibles.
- La licencia CC BY 4.0 exige atribución a Kyutai y a los donantes de voz; es apta para uso comercial con atribución, pero debe revisarse la cadena de licencias de cada voz (VCTK, CML-TTS, donaciones CC0).
- El autor advierte explícitamente contra el uso para imitar personas reales o para engañar.
- El modelo está pensado para CPU y despliegue en navegador; no se documentan rendimientos en GPU ni en servidores de alta concurrencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día; no hay historial de uso ni validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/3SENN/atelier-voice
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Repositorio de Pocket TTS: https://github.com/kyutai-labs/pocket-tts
- Navegador Atelier: https://github.com/3SENN/atelier
- Voces de Kyutai: https://huggingface.co/kyutai/tts-voices
- Corpus VCTK: https://datashare.ed.ac.uk/handle/10283/3443
- Corpus CML-TTS: https://huggingface.co/datasets/ylacombe/cml-tts
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
