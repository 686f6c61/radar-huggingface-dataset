# khanhphan/sonabooks-vieneu-onnx

## Resumen

SonaBooks VieNeu ONNX es un paquete de pesos en formato ONNX Runtime del sistema de síntesis de voz VieNeu-TTS v3, empaquetado por el usuario khanhphan para su uso en la aplicación lectora SonaBooks para Android. No se trata de un modelo entrenado desde cero ni de un ajuste fino: es una conversión y reempaquetado de los pesos originales de VieNeu-TTS v3 Turbo y Nano, desarrollados por Phạm Nguyễn Ngọc Bảo (pnnbao97), publicados bajo licencia Apache-2.0. El objetivo es ejecutar TTS neuronal en el propio teléfono sin conexión, con un consumo de memoria y latencia compatibles con un dispositivo móvil.

El repositorio contiene dos variantes con estrategias de empaquetado distintas. La variante Turbo fusiona en un único grafo ONNX el backbone de estilo Qwen3 (12 capas, GroupQueryAttention con caché KV y rotatoria), el decodificador acústico de 1 capa desenrollado para los 16 codebooks y las cabezas de salida con el muestreo, produciendo una trama de códec de 80 ms por llamada, con pesos MatMul cuantizados a int8 (~178 MB). La variante Nano conserva los cuatro grafos originales (text encoder, duration predictor, vector estimator y codec decoder) con los pesos float32 de 1024 elementos o más almacenados en float16 (~141 MB, ~204 MB con el diccionario del fonemizador).

La relevancia de este paquete es práctica: demuestra que un TTS de calidad puede ejecutarse en un móvil Android con ONNX Runtime a ~22 ms por trama en un Dimensity 9500, lo que habilita lectores de libros, asistentes de accesibilidad y aplicaciones de voz sin depender de la nube. Los idiomas soportados son vietnamita (vi) e inglés (en).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal; Turbo: backbone estilo Qwen3 (12 capas, GroupQueryAttention con KV cache y rotary) + decodificador acústico de 1 capa + cabezas de salida; Nano: text encoder + duration predictor + vector estimator + codec decoder |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa texto por tramas; sin ventana de contexto declarada) |
| Tipos de cuantizacion | Turbo: int8 (MatMulNBitsQuantizer, 8 bits, bloque 32, simétrico, accuracy level 4); Nano: float16 en pesos ≥1024 elementos con Cast a float32 |
| Idiomas soportados | vietnamita (vi), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (ONNX Runtime); ficheros externos `.dataN` para partes >40 MB |

## Arquitectura y entrenamiento

El modelo original VieNeu-TTS v3 es un sistema de síntesis de voz con dos variantes: Turbo, orientada a calidad y velocidad, y Nano, orientada a huella reducida. La variante Turbo emplea un backbone autorregresivo de estilo Qwen3 con 12 capas, atención GroupQueryAttention con caché KV y embeddings rotatorios, seguido de un decodificador acústico de 1 capa que se desenrolla para los 16 codebooks del códec. La generación de cada trama de 80 ms incluye muestreo con temperatura 0.8, top-k 25, top-p 0.95 y penalización de repetición 1.2, más una cabeza de texto que predice el token de fin de habla (6 = end). La variante Nano sigue un esquema no autorregresivo por etapas: codificador de texto, predictor de duración, estimador de vector y decodificador de códec.

En este repositorio no se ha reentrenado nada: los pesos son idénticos a los originales y solo cambia el empaquetado. La conversión Turbo se realizó reconstruyendo el grafo con la API helper de ONNX a partir de `update/model.safetensors` en BF16, verificando contra la exportación ONNX original (coseno del hidden state del prompt 1.0 y mismos códigos greedy), y después cuantizando los pesos MatMul con `MatMulNBitsQuantizer` de ONNX Runtime. La variante Nano se limita a almacenar en float16 los pesos float32 de 1024 elementos o más, con un `Cast` posterior a float32 que ONNX Runtime pliega al cargar, de modo que la velocidad es la misma que la original; frente a esta, el audio difiere en 32–38 dB SNR con las mismas semillas de ruido. Turbo requiere además ficheros externos no incluidos: el códec MOSS-Audio-Tokenizer-Nano (`moss_audio_tokenizer_decode_step.onnx` y `moss_audio_tokenizer_decode_shared.data`), el `tokenizer.json` del repo Turbo y el diccionario sea-g2p.

## Capacidades

- Síntesis de voz (text-to-speech) en vietnamita e inglés, con voces predefinidas del proyecto original.
- Generación de audio por tramas de códec de 80 ms en la variante Turbo, con control de muestreo (temperatura, top-k, top-p, penalización de repetición).
- Predicción de duración y estimación de vector en la variante Nano, con fonemización basada en el diccionario sea-g2p.
- Ejecución local en Android mediante ONNX Runtime, sin conexión a red.
- Inferencia con caché KV y attention rotatoria en Turbo, lo que permite generación incremental trama a trama.
- No soporta tool calling, function calling, agentes, visión, audio de entrada ni modo de razonamiento: es exclusivamente un modelo de síntesis de voz.
- Multilingüismo limitado a vi y en; no se declaran otros idiomas.

## Casos de uso

- Lectores de libros y aplicaciones de lectura en Android: el paquete está pensado para la app SonaBooks, que sintetiza el texto de un libro en el propio dispositivo; la variante Turbo a ~22 ms por trama permite reproducir voz de forma fluida sin depender de servicios en la nube.
- Accesibilidad para personas con discapacidad visual: integración en lectores de pantalla o apps de lectura asistida que necesitan TTS offline con latencia baja y sin coste por petición.
- Aprendizaje de idiomas: reproducción de texto vietnamita e inglés con voces predefinidas para practicar pronunciación y comprensión auditiva en el móvil.
- Audiolibros y podcasts generados localmente: conversión de textos largos a audio por tramas de 80 ms, almacenando el resultado sin enviar contenido a servidores externos.
- Asistentes de voz embebidos en apps Android: el modelo puede integrarse en un pipeline de ONNX Runtime dentro de la app para responder con voz a consultas, siempre que el texto esté en vi o en.
- Prototipado de TTS en dispositivos de gama media: la variante Nano (~141 MB, ~204 MB con el fonemizador) es adecuada para probar síntesis de voz en hardware con recursos limitados antes de escalar a Turbo.
- Investigación en TTS eficiente: el repositorio sirve como referencia de cómo fusionar un backbone autorregresivo con decodificador y muestreo en un único grafo ONNX cuantizado a int8, útil para estudiar técnicas de empaquetado y cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta datos de latencia y fidelidad: ~22 ms por trama en un Dimensity 9500 para Turbo, y una diferencia de 32–38 dB SNR frente al original para Nano con las mismas semillas de ruido.

## Requisitos de hardware

- VRAM/RAM estimada: Turbo ~178 MB de pesos int8 más caché KV y estados intermedios; Nano ~141 MB (~204 MB con el diccionario del fonemizador). El consumo total de memoria en el dispositivo no está declarado.
- GPU recomendadas: no se especifican GPU de escritorio; el objetivo declarado es un teléfono Android con ONNX Runtime. La referencia de rendimiento es un SoC Dimensity 9500.
- ¿Cabe en GPU de consumo? No hay datos para GPUs de consumo; por tamaño (menos de 200 MB de pesos) cabría en cualquier GPU moderna, pero no se han publicado pruebas.
- Opciones de despliegue: ONNX Runtime (librería declarada, `onnxruntime`), con integración en Android. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: ~22 ms por trama de 80 ms en Dimensity 9500 para Turbo, lo que implica un factor de tiempo real superior a 3x en ese dispositivo. No hay datos de throughput para Nano ni para otros dispositivos.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros modelos TTS comparables (parámetros, contexto, rendimiento o licencia) que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Solo cubre vietnamita e inglés; no se declaran otros idiomas, por lo que no es adecuado para TTS multilingüe general.
- Es un derivado empaquetado, no un modelo nuevo: cualquier limitación del VieNeu-TTS v3 original (calidad de voz, cobertura fonética, sesgos de los datos de entrenamiento) se hereda íntegramente.
- La variante Turbo requiere ficheros externos no incluidos en el repositorio (códec MOSS-Audio-Tokenizer-Nano, `tokenizer.json` y diccionario sea-g2p); sin ellos el modelo no funciona.
- Los ficheros grandes se dividen en partes `.dataN` que deben mantenerse junto a su `.onnx`; un empaquetado incorrecto rompe la carga.
- La cuantización int8 de Turbo y el float16 de Nano introducen degradación: en Nano la diferencia es de 32–38 dB SNR frente al original, lo que puede ser audible en según qué contenido.
- No hay benchmarks publicados, por lo que la calidad objetiva frente a otros TTS no está cuantificada.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar la atribución al autor original (Phạm Nguyễn Ngọc Bảo / pnnbao97) y a VieNeu-TTS.
- No soporta tool calling, agentes ni razonamiento; no debe evaluarse como modelo de lenguaje general.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/khanhphan/sonabooks-vieneu-onnx
- Modelo base Turbo: https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo
- Modelo base Nano: https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Nano
- Proyecto VieNeu-TTS en GitHub: https://github.com/pnnbao97/VieNeu-TTS
- Diccionario sea-g2p: https://github.com/pnnbao97/sea-g2p
- Códec MOSS-Audio-Tokenizer-Nano ONNX: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano-ONNX
