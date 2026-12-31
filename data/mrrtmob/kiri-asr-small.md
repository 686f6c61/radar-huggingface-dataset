# mrrtmob/kiri-asr-small

## Resumen

Kiri ASR Small es un modelo de reconocimiento automático del habla (ASR) en streaming para jemer (khmer) e inglés, desarrollado por el usuario mrrtmob y publicado en Hugging Face bajo licencia Apache 2.0. Con 23,84 millones de parámetros, está diseñado para transcribir audio en tiempo real mientras la persona habla, con una latencia de chunk de 320 ms y un contexto izquierdo de 2,56 s.

El modelo emplea una arquitectura Zipformer transducer causal con seis stacks de dos capas cada uno, un decodificador sin estado y un joiner que puntúa el siguiente token. Se distribuye en formato ONNX (con los pesos PyTorch originales en `model.safetensors`) y puede ejecutarse en CPU de portátil aproximadamente 20 veces más rápido que el tiempo real, así como íntegramente en navegador mediante la librería `kiri-asr-js` sin servidor.

Su relevancia radica en cubrir un hueco poco atendido: ASR en streaming para jemer con un modelo pequeño, de código abierto y desplegable en dispositivos de consumo. La versión community es gratuita; existe una versión Pro en kiritts.com para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer transducer causal (streaming) |
| Parametros totales | 23.842.558 (~23,8 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Contexto izquierdo de 2,56 s; chunk de 320 ms |
| Tipos de cuantizacion | No disponible (se distribuyen pesos ONNX y safetensors; no se detallan variantes cuantizadas) |
| Idiomas soportados | Jemer (km), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (inferencia) y safetensors (pesos PyTorch de origen) |

## Arquitectura y entrenamiento

El modelo es un transducer Zipformer en streaming. La entrada es audio mono a 16 kHz convertido en características log-mel de 80 bins a 100 frames por segundo. El encoder es un Zipformer causal con seis stacks de dos capas cada uno, anchos de encoder de 192, 256, 256, 256, 256 y 256, y anchos feed-forward de 512, 768, 768, 768, 768 y 768. Procesa el audio en chunks de 320 ms con 2,56 s de contexto izquierdo y produce un vector cada 40 ms. El decodificador es sin estado y observa los dos últimos tokens; el joiner combina la salida del encoder con la del decodificador para puntuar el siguiente token (incluido el token de "nada todavía"). Un paso de búsqueda selecciona los tokens y los realimenta al decodificador, lo que permite emitir texto sin esperar al final de la grabación.

El vocabulario de salida consta de 542 unidades: 500 piezas SentencePiece compartidas entre jemer e inglés, 16 signos de puntuación y 26 letras mayúsculas inglesas. No se dispone en la información proporcionada de datos sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en streaming para jemer e inglés, con emisión incremental de transcripciones parciales.
- Modo offline sobre ficheros de audio (WAV, FLAC, OGG, MP3) con cualquier frecuencia de muestreo, remuestreada internamente a 16 kHz.
- Streaming en tiempo real desde micrófono, llamadas telefónicas o websockets mediante la API `create_stream()` / `feed()` / `finish()`.
- Ejecución en navegador y en Node mediante `kiri-asr-js`, con decodificación de audio en el dispositivo y sin envío de datos a servidor.
- Soporte de búsqueda greedy y beam search (el beam search mejora el CER en ambos idiomas).
- Salida con puntuación y mayúsculas inglesas incluidas en el vocabulario.
- Inferencia en CPU de portátil a aproximadamente 20 veces más rápido que el tiempo real.
- No se documentan capacidades de tool calling, agentes, visión, audio bidireccional ni modo de razonamiento.

## Casos de uso

- Transcripción en directo de reuniones y videollamadas: la API de streaming permite alimentar chunks de audio y mostrar el texto parcial mientras se habla, con 320 ms de latencia de chunk y 2,56 s de contexto izquierdo, suficiente para dictado y subtitulado en vivo.
- Subtitulado en navegador sin servidor: `kiri-asr-js` decodifica el audio en el dispositivo, lo que permite ofrecer subtítulos en jemer e inglés en aplicaciones web sin costes de infraestructura ni problemas de privacidad de datos.
- Atención al cliente telefónica en jemer: el modelo puede transcribir llamadas en streaming desde un websocket y alimentar un sistema posterior de análisis o enrutamiento, con un coste de cómputo bajo al ejecutarse en CPU.
- Dictado y accesibilidad en aplicaciones de escritorio: la inferencia a ~20x tiempo real en CPU de portátil permite integrar dictado en tiempo real en herramientas ofimáticas o de notas sin GPU.
- Procesamiento por lotes de grabaciones multilingües: la API `transcribe()` acepta WAV, FLAC, OGG y MP3 con cualquier frecuencia de muestreo, adecuada para archivos de entrevistas o podcasts en jemer e inglés.
- Transcripción en el borde (edge) para dispositivos con recursos limitados: 23,8 M de parámetros y formato ONNX permiten desplegar el modelo en Raspberry Pi o móviles para aplicaciones de campo en zonas con conectividad limitada.
- Investigación en ASR de bajos recursos para jemer: al ser Apache 2.0 y con pesos PyTorch en safetensors, sirve como base para fine-tuning o como baseline reproducible en estudios sobre lenguas de bajos recursos.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son de tasa de error de caracteres (CER) sobre el split de test de FLEURS en modo streaming, eliminando espacios y puntuación antes de puntuar.

| Conjunto de test | Clips | Greedy | Beam search |
|---|---|---|---|
| FLEURS jemer (`km_kh`) test | 771 | 9,64 % | 9,22 % |
| FLEURS inglés (`en_us`) test | 647 | 11,52 % | 10,83 % |

No se han publicado resultados de otros benchmarks (WER, MMLU, etc.) ni comparativas con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 23,8 M de parámetros en FP32 los pesos ocupan aproximadamente 95 MB, y el repositorio completo pesa 0,2 GB. Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no se especifican; el modelo está optimizado para CPU y no se detallan requisitos de GPU.
- Cabe en GPU de consumo: sí, con gran margen, aunque el caso de uso principal declarado es CPU.
- Opciones de despliegue: ONNX Runtime (formato principal), paquete Python `kiri-asr` (instalable desde git), librería JavaScript `kiri-asr-js` para navegador y Node. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo ASR de este tipo.
- Latencia y throughput: aproximadamente 20 veces más rápido que el tiempo real en CPU de portátil; latencia de chunk de 320 ms; salida de encoder cada 40 ms. No se detallan valores concretos de throughput por hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto / modo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kiri ASR Small | 23,8 M | jemer, inglés | Streaming, contexto izquierdo 2,56 s, chunk 320 ms | Apache 2.0 | Hugging Face, GitHub, demo web |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de modelos comparables de la misma categoría (ASR en streaming para jemer con tamaño similar) para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Cobertura lingüística limitada a jemer e inglés; no se documenta soporte para otras lenguas.
- El vocabulario de mayúsculas se limita al alfabeto inglés (26 letras), lo que puede condicionar la normalización de texto.
- El modo de evaluación reportado es streaming con eliminación de espacios y puntuación; el CER en condiciones reales con ruido, acentos o audio telefónico puede ser peor que los valores publicados sobre FLEURS.
- Riesgo de alucinación en segmentos de silencio o ruido no cuantificado en la información disponible; los modelos transducer pueden emitir tokens espurios en audio no verbal.
- La versión publicada es la "community"; el autor indica que la versión Pro (en kiritts.com) está orientada a producción, por lo que no se garantiza soporte ni mantenimiento de esta versión.
- Licencia Apache 2.0 permite uso comercial y modificación, pero conviene verificar las condiciones de la versión Pro si se requiere soporte.
- No se documentan datos de entrenamiento, sesgos conocidos ni evaluaciones de robustez; los resultados se limitan a dos splits de FLEURS.
- La latencia de 320 ms por chunk y el contexto izquierdo de 2,56 s imponen un límite práctico a la dependencia de contexto largo en la transcripción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrrtmob/kiri-asr-small
- Repositorio de código: https://github.com/mrrtmob/kiri-asr
- Demo en navegador: https://kiriasr.blizzer.tech/
- Versión Pro: https://www.kiritts.com
- Librería JavaScript: `kiri-asr-js` (citada en la model card, sin URL directa en la información disponible)
- Figura de arquitectura: `architecture.svg` (referenciada en la model card del repositorio)
