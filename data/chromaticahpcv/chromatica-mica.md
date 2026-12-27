# ChromaticaHPCV/Chromatica-Mica

## Resumen

Chromatica-Mica es un modelo de conversión de voz basado en RVC v2 (Retrieval-based Voice Conversion) desarrollado por ChromaticaHPCV. Los pesos están entrenados a partir de audio sintético generado con Kokoro-82M (voz af_mica) mediante Applio, sin grabaciones de personas reales. El modelo emplea ContentVec como extractor de características y un decoder HiFi-GAN a 48 kHz.

El repositorio contiene únicamente los artefactos de inferencia para conversión de voz: el checkpoint `Mica.pth` (57,5 MB) y el índice `Mica.index` (31,6 MB, 10.000 vectores KMeans). No se trata del modelo Kokoro original, sino de nuevos pesos entrenados sobre la salida de ese modelo. Resulta relevante en el contexto actual de modelos de voz sintética por su licencia permisiva (Apache 2.0) y su origen completamente sintético, lo que evita problemas de consentimiento de voces reales.

Su tamaño reducido y su naturaleza de adaptador sobre un framework conocido (RVC/Applio) permiten prototipar pipelines de conversión de voz en GPU de gama de consumo. Cabe señalar que el repositorio es muy reciente (24 de diciembre de 2026) y no registra descargas ni interacciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RVC v2 (ContentVec + HiFi-GAN, 48 kHz) |
| Parámetros totales | no disponible (checkpoint de 57.534.049 bytes) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pth`) + índice `.index` (KMeans) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura RVC v2 a 48 kHz: utiliza ContentVec como encoder de contenido lingüístico y un vocoder HiFi-GAN para reconstruir la señal de audio. Fue entrenado sobre 200 frases en inglés (14 minutos y 37 segundos en total) generadas con Kokoro-82M empleando la voz `af_mica` de kokoro-voices. No se utilizaron grabaciones de personas reales en ningún momento.

El ajuste fino se realizó con Applio durante 250 épocas, partiendo de sus pesos preentrenados de RVC v2 a 48 kHz. La indexación de características se construyó con KMeans almacenando 10.000 vectores. No se documenta en la model card ninguna etapa adicional de alineación por preferencias, ni detalles sobre hiperparámetros de entrenamiento más allá de la duración y las épocas.

## Capacidades

- Conversión de voz (voice conversion) sobre una voz sintética de referencia, orientada a modelos RVC v2.
- Compatible con pipelines RVC/Applio para inferencia de conversión de voz a 48 kHz.
- Búsqueda por similitud sobre un índice de 10.000 vectores para condicionar la conversión.
- Salida en inglés únicamente.
- No soporta generación de texto, tool calling, razonamiento, código, visión ni multimodalidad textual.
- No se documentan modos think, agentes ni capacidades multilingües.

## Casos de uso

- Prototipado de RVC en investigación: permite probar la conversión de voz en un framework estándar (Applio) con pesos ligeros de 57,5 MB sin depender de grabaciones reales.
- Personajes de videojuegos o ficción: la voz de origen es completamente sintética, lo que simplifica la gestión de derechos de imagen y consentimiento en proyectos comerciales.
- Doblage y locución en inglés: conversión de interpretaciones grabadas hacia la voz Mica para proyectos de contenido en inglés.
- Pipelines de doblaje con GPU de gama de consumo: el tamaño reducido del checkpoint permite ejecutar la inferencia en GPU modestas dentro de flujos de postproducción.
- Investigación sobre datos sintéticos: permite comparar conversiones sobre voces generadas con Kokoro frente a voces humanas, útil para estudios sobre sesgo o calidad en TTS.
- Integración en aplicaciones de accesibilidad: transformación de audio de entrada hacia una voz consistente en inglés para sistemas de lectura o asistentes.
- Benchmarking del propio framework: los archivos `.pth` y `.index` sirven para validar la cadena ContentVec + HiFi-GAN + búsqueda KMeans en RVC v2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta el hash SHA-256 de los archivos, el origen del audio de entrenamiento, el número de épocas (250), la duración de los datos (14 min 37 s) y el tamaño del índice (10.000 vectores KMeans). No constan métricas de calidad de conversión, MOS, PESQ ni comparaciones objetivas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Por el tamaño del checkpoint (57,5 MB), cabe esperar un requisito muy moderado dentro de RVC v2, aunque no se documenta cifra concreta.
- GPU recomendadas: no disponible. Por formularlo como estimación a partir del framework RVC, funciona en GPU de gama de consumo (RTX 3060, RTX 4090) y también en CPU para pruebas, pero no se cita oficialmente.
- Despliegue: integración con Applio (repositorio de entrenamiento e inferencia citado). No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo de voz.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño del repo | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| Chromatica-Mica | RVC v2 (48 kHz) | 0,2 GB | Apache 2.0 | inglés | Hugging Face |
| Kokoro-82M (hexgrad) | TTS | 82M parámetros declarados | Apache 2.0 | multilingüe | Hugging Face |
| Voces RVC v2 de la comunidad | RVC v2 (40–48 kHz) | variable | variable por repo | variable | Hugging Face / Applio |

No se dispone de más datos comparativos publicados para modelos de este tipo y tamaño específico; las alternativas genéricas de TTS no son directamente comparables porque Chromatica-Mica es un convertidor de voz, no un generador de texto-a-voz. Para Kokoro-82M se conoce el tamaño de 82M parámetros por su nombre; el resto de modelos RVC de la comunidad no están individualizados en la información disponible.

## Limitaciones y advertencias

- El idioma de entrenamiento es exclusivamente inglés, así que la calidad fuera del inglés no está garantizada.
- El modelo se entrenó sobre 14 min 37 s de audio sintético; el volumen de datos es reducido y puede limitar la generalización frente a timbres, acentos o entonaciones no representadas.
- Al ser una voz completamente sintética, no reproduce una voz humana real, pero su uso comercial debe cumplir con la licencia Apache 2.0 y con la licencia CC0 1.0 de la voz `af_mica` original.
- Riesgo de alucinación en el sentido de artefactos o inestabilidad en la salida de audio si la entrada difiere del dominio de entrenamiento; no se han publicado evaluaciones objetivas.
- El autor declara explícitamente que Chromatica HPCV no está afiliado a hexgrad, n33kos ni al proyecto Kokoro; no debe atribuirse soporte oficial de esos proyectos.
- No se documenta compatibilidad con frameworks de inferencia distintos de RVC/Applio.
- Repositorio muy reciente (diciembre de 2026) con cero descargas y cero likes; no existen aún pruebas de la comunidad que confirmen calidad o estabilidad.
- No se debe reinvindicar como un Kokoro modificado: son pesos RVC v2 nuevos entrenados sobre audio Kokoro.

## Enlaces

- Hugging Face: https://huggingface.co/ChromaticaHPCV/Chromatica-Mica
- Modelo de audio base (Kokoro-82M): https://huggingface.co/hexgrad/Kokoro-82M
- Repositorio de voces Kokoro: https://github.com/n33kos/kokoro-voices
- Framework de entrenamiento (Applio): https://github.com/IAHispano/Applio
