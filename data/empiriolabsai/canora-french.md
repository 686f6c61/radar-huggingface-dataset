# empiriolabsai/canora-french

## Resumen

Canora French es un modelo de síntesis de voz (text-to-speech) en francés desarrollado por EmpirioLabs. Se trata de un fine-tuning de hexgrad/Kokoro-82M, el conocido modelo TTS de 82 millones de parámetros, adaptado específicamente al idioma francés con dos voces integradas: `camille` (femenina) y `louis` (masculina). El modelo mantiene la arquitectura y el tamaño del modelo base, lo que le permite cargarse con el paquete estándar `kokoro` de Python y ejecutarse con la misma velocidad que Kokoro-82M.

El modelo resuelve el problema de la síntesis de voz en francés de calidad con licencia permisiva: ofrece una inteligibilidad (WER de 5,34% a 6,21%) y una naturalidad (UTMOS de 3,98 a 4,10) superiores a todas las voces Piper en francés evaluadas y a la propia voz francesa de Kokoro-82M (`ff_siwis`). Incluye un módulo de conversión de texto a fonemas específico para francés que maneja correctamente números, fechas, horas y precios tal como los pronuncia un hablante nativo.

Su relevancia actual radica en que combina un tamaño muy reducido (82 millones de parámetros, archivo ONNX int8 de 115 MB), licencia Apache 2.0 para uso comercial y pesos en formato ONNX en precisión completa, media e int8, lo que facilita el despliegue tanto en servidor con ONNX Runtime como en navegador mediante transformers.js.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Kokoro-82M (modelo TTS basado en StyleTTS 2, según el tag `style_text_to_speech_2`) |
| Parámetros totales | 82 millones |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Precisión completa, media precisión (half) e int8 (ONNX); PyTorch nativo |
| Idiomas soportados | Francés (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (paquete `kokoro`) y ONNX (full, half, int8) |

## Arquitectura y entrenamiento

Canora French es un fine-tuning de hexgrad/Kokoro-82M, un modelo de síntesis de voz de 82 millones de parámetros etiquetado en Hugging Face con el tag `style_text_to_speech_2`, lo que lo vincula a la familia StyleTTS 2. El modelo conserva la arquitectura del base, de modo que su rendimiento computacional coincide con el de Kokoro-82M en la misma máquina. La inferencia se realiza mediante el paquete estándar `kokoro` de Python, complementado con un módulo de conversión de texto a fonemas de un solo archivo incluido en el repositorio, que invoca a `espeak-ng`.

No se dispone en la información proporcionada de detalles sobre el volumen de datos de entrenamiento, la composición del dataset, ni sobre si se emplearon técnicas de RLHF o DPO (poco habituales en TTS). La model card sí documenta la evaluación del modelo sobre 200 frases francesas no vistas durante el entrenamiento, con transcripción automática mediante `openai/whisper-large-v3` para calcular el WER y estimación automática de naturalidad mediante UTMOS. Una innovación destacable es el tratamiento específico de números, fechas, horas y precios, que se leen como lo haría un hablante francés nativo, algo que suele fallar en sistemas TTS genéricos.

## Capacidades

- Síntesis de voz en francés con dos voces: `camille` (femenina) y `louis` (masculina).
- Lectura correcta de números, fechas, horas y precios según la convención oral francesa (por ejemplo, "14 h 35", "3,50 €").
- Salida de audio de alta inteligibilidad (WER de 5,34% a 6,21%) y naturalidad estimada alta (UTMOS de 3,98 a 4,10).
- Identificación como francés nativo por parte de `whisper-large-v3` con probabilidad media de 1,00 en ambas voces.
- Ejecución en el paquete estándar `kokoro` de Python, sin modificaciones.
- Exportación a ONNX en precisión completa, media e int8, compatible con ONNX Runtime y transformers.js.
- No soporta tool calling, function calling, razonamiento multi-paso ni otras capacidades de modelos de lenguaje: es exclusivamente un modelo TTS.
- Capacidad multilingüe limitada al francés; no se documentan otros idiomas.

## Casos de uso

- Audiolibros y narración en francés: con dos voces diferenciadas, el modelo permite generar narraciones largas alternando `camille` y `louis` para diálogos o secciones, con una velocidad de 5,0x a 5,9x tiempo real que hace viable procesar horas de texto en minutos.
- Asistentes de voz y atención al cliente en francés: el modelo puede sintetizar respuestas dinámicas en tiempo real gracias a su reducido tamaño y a la velocidad de inferencia, integrándose en pipelines de telefonía o chat de voz.
- Lectura de datos estructurados: su tratamiento correcto de números, fechas, horas y precios lo hace adecuado para sistemas que leen horarios de transporte, precios de productos o informes financieros en francés.
- Síntesis en navegador sin servidor: los pesos ONNX int8 (115 MB) permiten ejecutar el modelo del lado del cliente mediante transformers.js, habilitando aplicaciones web de accesibilidad o lectura de contenido sin infraestructura de backend.
- Sistemas de accesibilidad para personas con discapacidad visual: el modelo puede convertir contenido web o documentos en audio francés de forma local y con licencia Apache 2.0, sin costes de API.
- Generación de contenido multimedia y vídeo: para doblaje automatizado o generación de pistas de voz en francés en pipelines de producción de vídeo, con dos voces disponibles para variedad.
- Prototipado rápido de productos de voz: el tamaño reducido y la compatibilidad con el paquete `kokoro` permiten integrar el modelo en entornos de desarrollo con recursos limitados, incluidos portátiles sin GPU dedicada.

## Benchmarks y rendimiento

Resultados medidos por EmpirioLabs el 2026-11-23 sobre 200 frases francesas no vistas, con transcripción mediante `openai/whisper-large-v3` y naturalidad estimada con UTMOS (escala 1 a 5):

| Sistema | WER | UTMOS |
|---|---:|---:|
| Canora French `camille` | 6,21% | 4,10 |
| Canora French `louis` | 5,34% | 3,98 |
| Kokoro-82M `ff_siwis` | 6,11% | 3,73 |
| Piper `fr_FR-siwis-medium` | 6,48% | 3,49 |
| Piper `fr_FR-tom-medium` | 6,79% | 2,95 |
| Piper `fr_FR-upmc-medium` | 9,74% | 3,25 |
| Piper `fr_FR-siwis-low` | 10,51% | 3,40 |
| Piper `fr_FR-gilles-low` | 11,73% | 3,59 |
| Piper `fr_FR-mls_1840-low` | 19,11% | 2,95 |
| Piper `fr_FR-mls-medium` | 31,66% | 3,07 |

Resultados con el archivo ONNX int8 sobre las mismas frases: `camille` 6,84% WER y UTMOS 2,92; `louis` 5,57% WER y UTMOS 3,33.

Velocidad medida sobre 60 frases con 4 hilos de un AMD EPYC 9534 (segundos de audio por segundo de cómputo): PyTorch 5,0x tiempo real, ONNX precisión completa 5,0x, ONNX int8 5,9x.

Identificación de idioma (probabilidad media de francés según `whisper-large-v3`): `camille` 1,00, `louis` 1,00; el resto de voces entre 0,98 y 1,00.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 82 millones de parámetros, el modelo en precisión completa ocupa aproximadamente 330 MB en memoria, y el archivo ONNX int8 es de 115 MB.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer moderna es suficiente. El modelo puede ejecutarse en CPU sin problema.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU y en navegador.
- Opciones de despliegue: paquete `kokoro` de Python con PyTorch, ONNX Runtime (precisión completa, media o int8) y transformers.js para navegador. Requiere `espeak-ng` instalado para el módulo de texto a fonemas.
- Latencia y throughput: 5,0x tiempo real con PyTorch y ONNX full, 5,9x con ONNX int8, medidos en un AMD EPYC 9534 con 4 hilos. El rendimiento depende del procesador y del número de hilos.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | WER (francés) | UTMOS | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| Canora French | 82 M | fr | 5,34–6,21% | 3,98–4,10 | Apache 2.0 | PyTorch, ONNX |
| Kokoro-82M (`ff_siwis`) | 82 M | múltiples | 6,11% | 3,73 | Apache 2.0 | PyTorch, ONNX |
| Piper `fr_FR-siwis-medium` | no disponible | fr | 6,48% | 3,49 | MIT (Piper) | ONNX |
| Piper `fr_FR-tom-medium` | no disponible | fr | 6,79% | 2,95 | MIT (Piper) | ONNX |

Canora French mejora la naturalidad (UTMOS) respecto a todas las alternativas evaluadas y ofrece una inteligibilidad comparable o superior a las mejores voces Piper y a la voz francesa de Kokoro-82M, manteniendo el mismo tamaño y licencia permisiva que el modelo base.

## Limitaciones y advertencias

- Solo soporta francés; no se documentan capacidades en otros idiomas.
- Solo dispone de dos voces (`camille` y `louis`); no hay control de estilo, emoción ni velocidad documentado en la información disponible.
- La cuantización int8 degrada la naturalidad de forma notable: UTMOS baja de 4,10 a 2,92 en `camille` y de 3,98 a 3,33 en `louis`, aunque el WER se mantiene razonable.
- Los benchmarks proceden del propio desarrollador (EmpirioLabs) y se basan en métricas automáticas (WER con Whisper y UTMOS), no en evaluaciones humanas.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos; como modelo TTS, el riesgo principal es la pronunciación incorrecta de términos no cubiertos por el módulo de texto a fonemas.
- Requiere `espeak-ng` instalado en el sistema para el módulo de conversión de texto a fonemas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Kokoro-82M y de las dependencias (`espeak-ng`).
- No se dispone de información sobre el dataset de entrenamiento, lo que limita la evaluación de posibles sesgos de pronunciación o cobertura léxica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/empiriolabsai/canora-french
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/empiriolabsai/canora-text-to-speech
- Web de EmpirioLabs: https://empiriolabs.ai
- Plataforma de EmpirioLabs: https://platform.empiriolabs.ai
- Todos los modelos de EmpirioLabs: https://huggingface.co/empiriolabsai
- Discord de EmpirioLabs: https://discord.gg/bM52azW4ZD
