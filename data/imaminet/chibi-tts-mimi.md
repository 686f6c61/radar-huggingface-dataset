# imaminet/chibi-tts-mimi

## Resumen

chibi-tts-mimi es un modelo de síntesis de voz (text-to-speech) en japonés, derivado de `simulacra-inc/chibi-tts` mediante ajuste fino con la voz del personaje «Mimi» de la marca «Yomi × Mimi». Lo publica el usuario imaminet con licencia Apache-2.0 y está pensado para ejecutarse íntegramente en el navegador (WebAssembly) o en CPU, sin enviar texto a ningún servidor.

El modelo tiene 4.533.451 parámetros y se distribuye únicamente en formato GGUF cuantizado (int4 e int8), con tamaños de fichero de aproximadamente 3,1 MB y 5,1 MB respectivamente. Genera audio a 24 kHz con un tono de lectura calmado y está diseñado para el runtime `chibi-runtime` de Simulacra Inc.

Su relevancia radica en el tamaño extremadamente reducido y en la privacidad: permite integrar lectura en voz alta en páginas web sin backend ni conexión externa. No obstante, no funciona de forma aislada: necesita el modelo complementario `chibi-yomi` para convertir texto en lectura y acento antes de la síntesis.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS derivado de chibi-tts; detalles internos no publicados en la ficha) |
| Parámetros totales | 4.533.451 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no generativo de texto) |
| Tipos de cuantización | int4 y int8 (GGUF) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (int4: ~3,1 MB; int8: ~5,1 MB) |

## Arquitectura y entrenamiento

La ficha del modelo no detalla la arquitectura interna de `chibi-tts`; únicamente se indica que chibi-tts-mimi es un derivado de `simulacra-inc/chibi-tts` (Apache-2.0) y que se distribuye como GGUF cuantizado para el runtime `chibi-runtime`. El pipeline declarado en el Hub es text-to-speech y el modelo produce audio a 24 kHz.

El entrenamiento consistió en un ajuste fino con la herramienta `add-voice` de chibi-tts para añadir el hablante `mimi` durante 1.000 pasos en una Google Colab T4. Los datos de entrenamiento se generaron a partir de audio de referencia derivado de `Irodori-TTS-v4.1-Anime` (voz sintética), sintetizado con `irodori-tts-v5-pdd4` + `w384-48k` (MIT); de ese conjunto se filtraron 733 frases que superaron una comprobación de fonemas con HuBERT. No se documentan detalles sobre el dataset base de chibi-tts ni sobre técnicas de alineación o decodificación.

## Capacidades

- Síntesis de voz en japonés con voz de hablante femenina («Mimi»), tono calmado, a 24 kHz.
- Ejecución local en navegador mediante WebAssembly y en CPU, sin envío de texto a servidores.
- Integración con el runtime `chibi-runtime` y los ficheros GGUF cuantizados int4 e int8.
- Requiere el modelo complementario `chibi-yomi` para la conversión de texto a lectura y acento (no incluido en este repositorio).
- No soporta control de expresiones emocionales ni lectura de fracciones como «1/4» (limitación heredada de chibi-tts / chibi-yomi).
- No dispone de tool calling, razonamiento multi-paso ni capacidades multimodales: es exclusivamente un modelo TTS.

## Casos de uso

- Lectura en voz alta en páginas web: el modelo se carga en el navegador vía WebAssembly y sintetiza texto japonés sin backend, gracias a sus ~3,1 MB en int4, ideal para accesibilidad o contenido interactivo.
- Demos ligeras y prototipos: permite validar experiencias de voz en el cliente con latencia baja en CPU, sin infraestructura de servidores.
- Aplicaciones de privacidad estricta: al no enviar texto a servidores externos, encaja en entornos donde el contenido no puede salir del dispositivo del usuario.
- Personajes virtuales y asistentes con voz consistente: la voz «Mimi» preentrenada ofrece una identidad sonora fija para chatbots o avatares en japonés.
- Contenido educativo o narración de documentos cortos: adecuado para leer párrafos o instrucciones en japonés con una voz neutra y calmada.
- Integración en extensiones o aplicaciones de escritorio basadas en CPU: los GGUF int8 (~5,1 MB) ofrecen algo más de fidelidad sin requerir GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está pensado para ejecutarse en CPU y en navegador (WebAssembly). Con ~4,5 M de parámetros, el consumo de memoria es de unos pocos megabytes (ficheros de 3,1 MB en int4 y 5,1 MB en int8).
- GPU recomendadas: no son necesarias; el entrenamiento se realizó en una Google Colab T4, pero la inferencia está orientada a CPU.
- Cabe en cualquier GPU de consumo y, de hecho, en dispositivos sin GPU.
- Opciones de despliegue: `chibi-runtime` (runtime propio de Simulacra Inc.) en navegador vía WebAssembly o en CPU; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; la ficha solo indica que funciona «a alta velocidad» en navegador y CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chibi-tts-mimi | 4.533.451 | no disponible | GGUF (int4/int8) | Apache-2.0 | Hugging Face + demo web |
| simulacra-inc/chibi-tts | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| simulacra-inc/chibi-yomi | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face (complementario para texto→lectura) |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos base para una comparación cuantitativa más amplia.

## Limitaciones y advertencias

- Solo soporta japonés; no hay capacidades multilingües.
- No permite controlar la emoción ni la expresión de la voz.
- No lee correctamente fracciones como «1/4» (limitación heredada de chibi-tts / chibi-yomi).
- Requiere `chibi-yomi` para funcionar de extremo a extremo; el repositorio solo contiene el modelo de síntesis.
- La voz se entrenó con audio sintético derivado de `Irodori-TTS-v4.1-Anime`, por lo que puede heredar artefactos o sesgos de ese pipeline.
- Riesgo de alucinación no aplica en el sentido habitual (no genera texto), pero sí puede producir pronunciaciones incorrectas en texto fuera del dominio de entrenamiento (733 frases filtradas).
- La licencia Apache-2.0 permite uso personal y comercial; el autor solicita no usar el modelo para suplantar declaraciones oficiales de «Yomi × Mimi» ni con fines contrarios a la moral pública.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB en los metadatos del Hub: conviene verificar la integridad de los ficheros antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/imaminet/chibi-tts-mimi
- Demo en navegador: https://imaminet.github.io/chibi-tts-mimi/
- Repositorio GitHub: https://github.com/imaminet/chibi-tts-mimi
- Modelo base: https://huggingface.co/simulacra-inc/chibi-tts
- Modelo complementario (texto→lectura): https://huggingface.co/simulacra-inc/chibi-yomi
- Runtime: https://github.com/simulacra-inc/chibi-runtime
- Organización Simulacra Inc.: https://huggingface.co/simulacra-inc
- X (Yomi × Mimi): https://x.com/yomimimicf
