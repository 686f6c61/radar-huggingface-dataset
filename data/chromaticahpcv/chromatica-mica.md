# ChromaticaHPCV/Chromatica-Mica

## Resumen

Chromatica-Mica es un modelo de conversión de voz (voice conversion) en formato RVC v2, desarrollado por ChromaticaHPCV como parte de su sistema Chromatica HPCV RT. No es un modelo de lenguaje: se trata de pesos entrenados para transformar una voz de entrada en la voz sintética "Mica", manteniendo el contenido lingüístico del audio original. El repositorio contiene dos artefactos: `Mica.pth` (57,5 MB, pesos del generador) y `Mica.index` (135,4 MB, índice de características para la recuperación de timbre).

El modelo parte de los pesos preentrenados de RVC v2 a 48 kHz y se ha afinado durante 250 épocas con la herramienta Applio sobre un corpus de voz completamente sintética: 200 frases en inglés (14 minutos y 37 segundos) generadas con Kokoro-82M usando la voz `af_mica` de kokoro-voices. La relevancia de esta ficha es acotada: se trata de un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, orientado a un pipeline concreto (Chromatica HPCV RT) y no a un uso general.

La licencia es Apache 2.0 y el idioma declarado es inglés. El tamaño total del repositorio es de 0,2 GB, lo que refleja que se distribuyen únicamente los pesos y el índice, sin código de inferencia ni tokenizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RVC v2 (Retrieval-based Voice Conversion), 48 kHz, con extractor de características ContentVec y vocoder HiFi-GAN |
| Parametros totales | No disponible (los pesos `Mica.pth` ocupan 57.534.049 bytes; no se declara el recuento de parámetros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de audio, no de texto) |
| Tipos de cuantizacion | No disponible (se distribuyen pesos en formato `.pth` de PyTorch, sin versiones cuantizadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 (con texto CC0 1.0 adicional para la voz `af_mica` en `LICENSE-af_mica-CC0.txt`) |
| Formato de pesos | PyTorch (`.pth`) más índice de recuperación (`.index`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura estándar de RVC v2 (Retrieval-based Voice Conversion). El pipeline consta de tres componentes: un extractor de características ContentVec que codifica el contenido fonético del audio de entrada, un generador entrenado que transforma esas características al timbre objetivo y un vocoder HiFi-GAN que reconstruye la forma de onda a 48 kHz. El fichero `Mica.index` implementa el mecanismo de recuperación (retrieval) característico de RVC: almacena vectores de características del corpus de entrenamiento para inyectar detalles de timbre durante la inferencia.

El entrenamiento se realizó con Applio (proyecto de IAHispano) durante 250 épocas, partiendo de los pesos preentrenados de RVC v2 a 48 kHz. El corpus de entrenamiento es exclusivamente voz sintética: 200 frases en inglés con una duración total de 14 minutos y 37 segundos, generadas con Kokoro-82M (hexgrad) usando la voz `af_mica` de kokoro-voices (n33kos). No se utilizó ninguna grabación de persona real. No se documentan detalles sobre función de pérdida, tamaño de lote, tasa de aprendizaje ni estrategia de aumento de datos.

## Capacidades

- Conversión de voz (voice conversion): transforma el timbre de una locución de entrada al timbre "Mica" conservando el contenido lingüístico y la prosodia del audio original.
- Salida de audio a 48 kHz mediante vocoder HiFi-GAN.
- Extracción de características fonéticas con ContentVec, lo que permite procesar audio de hablantes distintos al del entrenamiento.
- Recuperación de timbre mediante índice (`Mica.index`), que aporta detalle acústico procedente del corpus de entrenamiento.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento ni etiquetas think.
- Idioma de trabajo: inglés (el corpus de entrenamiento es en inglés).

## Casos de uso

- Doblaje y localización de contenido: el modelo permite sustituir la voz de un locutor por la voz Mica en material en inglés, manteniendo la sincronía y la prosodia originales gracias a la conversión basada en contenido fonético.
- Prototipado de personajes para videojuegos o animación: al estar entrenado con voz sintética y no con grabaciones de personas reales, se reduce la exposición a problemas de consentimiento de voz en fases de diseño.
- Integración en pipelines de Chromatica HPCV RT: el repositorio está pensado explícitamente para ese sistema, por lo que su uso principal es alimentar ese runtime concreto.
- Generación de audio de relleno en producción audiovisual: para locuciones en inglés de baja criticidad donde se requiere una voz consistente y no se necesita calidad de estudio.
- Investigación en conversión de voz: sirve como caso de estudio de un pipeline completamente sintético (Kokoro-82M como generador de datos, Applio como entrenador) reproducible con herramientas abiertas.
- Pruebas de evaluación de RVC v2 a 48 kHz: permite comparar el comportamiento de pesos afinados 250 épocas sobre un corpus pequeño y sintético frente a otros checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas objetivas (MOS, similitud de hablante, error de pitch, etc.) ni comparaciones cuantitativas con otros checkpoints de RVC.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Por el tamaño de los artefactos (57,5 MB de pesos y 135,4 MB de índice), el modelo es ligero y cabe holgadamente en GPU de consumo; una estimación razonable es de 1 a 2 GB de VRAM incluyendo el vocoder HiFi-GAN y el extractor ContentVec, aunque el autor no publica cifras.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 4 GB de VRAM debería ser suficiente; no se documentan requisitos específicos para A100, H100 ni RTX 4090.
- GPU de consumo: sí, cabe en tarjetas de gama media y baja (por ejemplo, series RTX 30/40 de entrada), siempre que se disponga de CUDA para PyTorch.
- Opciones de despliegue: el formato `.pth` más `.index` es el nativo de RVC v2 y Applio; no se distribuyen pesos en GGUF, ONNX ni safetensors, por lo que no aplica llama.cpp, Ollama, vLLM ni TGI (son runtimes de modelos de lenguaje, no de conversión de voz).
- Latencia y throughput: no disponibles. No se publican mediciones de tiempo real ni de factor de tiempo real (RTF).

## Comparativa con modelos similares

| Modelo | Tipo | Frecuencia de muestreo | Corpus de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chromatica-Mica | RVC v2 (voice conversion) | 48 kHz | 200 frases sintéticas en inglés (14 min 37 s) | Apache 2.0 | Hugging Face (0 descargas) |
| Checkpoints RVC v2 genéricos | RVC v2 (voice conversion) | 40-48 kHz | Variable, habitualmente voz real | Variable según autor | Repositorios comunitarios de RVC |
| Kokoro-82M | TTS (síntesis de voz) | No disponible en la información | No disponible en la información | Apache 2.0 | Hugging Face (hexgrad) |

Kokoro-82M no es un competidor directo: es un modelo de texto a voz que se usó aquí como generador de datos de entrenamiento, no como alternativa de conversión de voz. No se dispone de datos comparativos de rendimiento entre Chromatica-Mica y otros checkpoints de RVC v2.

## Limitaciones y advertencias

- Corpus de entrenamiento muy reducido: 200 frases y 14 minutos y 37 segundos de audio, lo que limita la cobertura fonética y prosódica y puede degradar la calidad en entradas alejadas del dominio de entrenamiento.
- Entrenamiento exclusivamente sintético: la voz se derivó de audio generado por Kokoro-82M, por lo que hereda las características y posibles artefactos del TTS de origen.
- Idioma único: solo inglés; el comportamiento con audio en otros idiomas no está documentado.
- Sin métricas publicadas: no hay evaluaciones objetivas ni subjetivas que permitan estimar la calidad esperada en producción.
- Riesgo de artefactos y alucinaciones acústicas: como todo modelo RVC, puede introducir ruido, inestabilidad de pitch o distorsión en segmentos con solapamiento de hablantes, música o ruido de fondo.
- Restricciones de licencia: los pesos son Apache 2.0, pero la voz `af_mica` de origen está bajo CC0 1.0; conviene conservar ambos textos de licencia en cualquier redistribución.
- Falta de soporte y mantenimiento: el repositorio tiene cero descargas y cero likes, y no se declara afiliación con hexgrad, n33kos ni el proyecto Kokoro; no hay garantía de soporte ni de actualizaciones.
- Dependencia de un runtime concreto: está pensado para Chromatica HPCV RT; fuera de ese entorno puede requerir adaptación manual de los ficheros `.pth` y `.index`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ChromaticaHPCV/Chromatica-Mica
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Voces Kokoro (kokoro-voices, n33kos): https://github.com/n33kos/kokoro-voices
- Applio (herramienta de entrenamiento RVC): https://github.com/IAHispano/Applio
