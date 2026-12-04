# empiriolabsai/canora-german

## Resumen

Canora German es un modelo de síntesis de voz (text-to-speech) en alemán desarrollado por EmpirioLabs. Se trata de un ajuste fino (finetune) del conocido Kokoro-82M de hexgrad, un modelo TTS de 82 millones de parámetros que destaca por su reducido tamaño y su velocidad de inferencia. Canora German añade dos voces específicas en alemán, `lena` (femenina) y `jonas` (masculina), y se distribuye con pesos ONNX en precisión completa, media precisión e int8, además de cargarse con el paquete estándar `kokoro` de Python.

El modelo resuelve el problema de la síntesis de voz en alemán de calidad con un coste computacional mínimo: el archivo ONNX int8 ocupa solo 115 MB, lo que permite ejecutarlo en CPU y en el navegador mediante transformers.js. Según las mediciones del autor, supera en inteligibilidad (menor tasa de error de palabras) a todas las voces de Piper probadas y alcanza una naturalidad (UTMOS) superior a la de Thorsten-Voice/Kokoro y a las voces Piper evaluadas.

Su relevancia actual radica en que ofrece una alternativa libre bajo licencia Apache 2.0, apta para uso comercial, con un rendimiento que iguala o supera a alternativas establecidas en alemán, y con un formato ligero que facilita el despliegue en entornos con recursos limitados, aplicaciones web y dispositivos de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro-82M (modelo TTS basado en StyleTTS 2, según tag `style_text_to_speech_2`) |
| Parametros totales | 82 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX en precisión completa, media precisión (fp16) e int8 |
| Idiomas soportados | Alemán (`de`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (precisión completa, fp16, int8); compatible con el paquete `kokoro` de Python |

## Arquitectura y entrenamiento

Canora German hereda la arquitectura de Kokoro-82M, un modelo de síntesis de voz de 82 millones de parámetros etiquetado como `style_text_to_speech_2`, lo que lo vincula a la familia StyleTTS 2. El modelo se distribuye como un ajuste fino del checkpoint base `hexgrad/Kokoro-82M`, adaptado específicamente al alemán con dos voces. Incluye un módulo de conversión de texto a fonemas en un único archivo que utiliza `espeak-ng`, y se carga con el paquete estándar `kokoro`.

No se dispone de información detallada sobre el volumen de datos de entrenamiento, la composición del corpus ni si se aplicaron técnicas de RLHF o DPO. El autor indica que el modelo maneja correctamente números, fechas, horas y precios tal como los pronuncia un hablante nativo de alemán, lo que sugiere un trabajo específico de normalización textual y fonemización para el idioma. La innovación técnica principal es la inclusión de pesos ONNX optimizados para ONNX Runtime y transformers.js, con una versión int8 de solo 115 MB que mantiene una calidad competitiva.

## Capacidades

- Síntesis de voz en alemán con dos voces: `lena` (femenina) y `jonas` (masculina).
- Lectura correcta de números, fechas, horas y precios según la convención del alemán hablado.
- Generación de audio en formato de onda a partir de texto, con salida compatible con el paquete `kokoro`.
- Inferencia en CPU mediante ONNX Runtime y en el navegador mediante transformers.js.
- Ejecución en precisión completa, fp16 e int8, con distintos compromisos de calidad y velocidad.
- No soporta tool calling, function calling ni razonamiento multi-paso (es un modelo TTS, no un LLM).
- Capacidad multilingüe limitada al alemán; no se documentan otras lenguas.
- No dispone de modo de razonamiento (thinking mode), visión ni audio de entrada.

## Casos de uso

- Audiolibros y lectura de textos largos: el modelo convierte texto en voz con una naturalidad (UTMOS 4.16) superior a las alternativas Piper y Thorsten-Voice/Kokoro, adecuada para narración continua en alemán.
- Asistentes de voz y atención al cliente: al ser ligero (82 M de parámetros) y ejecutable en CPU, puede integrarse en sistemas de respuesta de voz interactiva (IVR) con latencia baja y sin GPU dedicada.
- Accesibilidad web: la versión ONNX int8 (115 MB) y el soporte de transformers.js permiten leer contenido de páginas web en el navegador sin instalar software ni enviar datos a un servidor.
- Anuncios y avisos con cifras: la lectura correcta de precios, horas y fechas (por ejemplo, "14:35 Uhr" o "3,50 €") lo hace idóneo para sistemas de megafonía, transporte público y comercio electrónico.
- Contenido multimedia y vídeo: generación de locuciones en alemán para vídeos, pódcast y material formativo, con dos voces disponibles para alternar narradores.
- Prototipado y pruebas de producto: su reducido tamaño y la licencia Apache 2.0 permiten incorporarlo en pipelines de CI/CD y entornos de desarrollo sin coste de licencia ni infraestructura GPU.
- Dispositivos de borde y sistemas embebidos: la velocidad de 4,6x tiempo real en ONNX int8 sobre CPU permite su despliegue en hardware modesto para interfaces por voz locales.

## Benchmarks y rendimiento

Resultados medidos por EmpirioLabs el 2026-11-21 sobre 200 frases alemanas no vistas, con transcripción mediante `openai/whisper-large-v3`. WER (tasa de error de palabras, menor es mejor) y UTMOS (naturalidad estimada, 1 a 5, mayor es mejor).

| Sistema | WER | UTMOS |
|---|---:|---:|
| Canora German `lena` | 4,03% | 4,16 |
| Canora German `jonas` | 3,32% | 4,16 |
| Thorsten-Voice/Kokoro | 3,78% | 3,57 |
| Piper `de_DE-pavoque-low` | 5,04% | 3,66 |
| Piper `de_DE-thorsten-medium` | 5,04% | 3,38 |
| Piper `de_DE-kerstin-low` | 5,99% | 3,53 |
| Piper `de_DE-thorsten-high` | 6,29% | 3,24 |
| Piper `de_DE-kerstin-medium` | 6,34% | 3,61 |
| Piper `de_DE-thorsten-low` | 6,65% | 3,31 |
| Piper `de_DE-eva_k-x_low` | 7,05% | 3,29 |
| Piper `de_DE-karlsson-low` | 7,65% | 3,56 |
| Piper `de_DE-mls-medium` | 15,96% | 2,68 |
| Piper `de_DE-ramona-low` | 18,58% | 2,56 |

Identificación de idioma (probabilidad media de alemán según `whisper-large-v3`): `lena` 1,00, `jonas` 0,99; el resto de voces entre 0,98 y 1,00.

Calidad de la versión int8 sobre las mismas frases: `lena` 4,18% WER y UTMOS 3,46; `jonas` 3,37% WER y UTMOS 3,74.

Velocidad medida sobre 60 frases en 4 hilos de un AMD EPYC 7513 (segundos de audio por segundo de cómputo): PyTorch 3,3x tiempo real, ONNX precisión completa 3,8x, ONNX int8 4,6x.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo está pensado para inferencia en CPU. En GPU, el consumo es mínimo dado el tamaño de 82 M de parámetros (el archivo int8 es de 115 MB).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) puede ejecutarlo sobradamente; no se requiere A100 ni H100.
- Cabe en cualquier GPU consumer e incluso en CPU y en el navegador.
- Opciones de despliegue: paquete `kokoro` de Python, ONNX Runtime (precisión completa, fp16 e int8) y transformers.js. Requiere `espeak-ng` instalado para el módulo de texto a fonemas.
- Latencia y throughput: 3,3x tiempo real en PyTorch, 3,8x en ONNX fp32 y 4,6x en ONNX int8, medidos en 4 hilos de un AMD EPYC 7513. El rendimiento depende del procesador y del número de hilos.

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma | WER (mejor voz) | UTMOS | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| Canora German | 82 M | Alemán | 3,32% | 4,16 | Apache 2.0 | ONNX, kokoro |
| Thorsten-Voice/Kokoro | 82 M (Kokoro-82M) | Alemán | 3,78% | 3,57 | no disponible en la información | Kokoro |
| Piper `de_DE-pavoque-low` | no disponible | Alemán | 5,04% | 3,66 | no disponible en la información | Piper |
| Piper `de_DE-thorsten-high` | no disponible | Alemán | 6,29% | 3,24 | no disponible en la información | Piper |

Canora German ofrece el mejor WER y UTMOS entre los sistemas comparados en la evaluación del autor, con la ventaja adicional de una licencia Apache 2.0 explícita para uso comercial y formatos ONNX ligeros.

## Limitaciones y advertencias

- Solo soporta alemán; no se documentan otras lenguas.
- Solo dispone de dos voces (`lena` y `jonas`); no hay control de estilo, emoción ni clonación de voz.
- Los benchmarks proceden del propio autor (EmpirioLabs) y no de una evaluación independiente; conviene tratarlos con cautela.
- La versión int8 reduce la naturalidad de forma notable en `lena` (UTMOS 3,46 frente a 4,16 en precisión completa), aunque mantiene el WER.
- No se dispone de información sobre sesgos, datos de entrenamiento ni riesgos de alucinación (concepto menos aplicable a un modelo TTS, pero relevante en la pronunciación de textos ambiguos).
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones de los datos de entrenamiento subyacentes de Kokoro-82M.
- Requiere `espeak-ng` instalado en el sistema para el módulo de texto a fonemas, lo que añade una dependencia externa en producción.
- El rendimiento depende del procesador y del número de hilos; las cifras de velocidad no son universales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/empiriolabsai/canora-german
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Modelo comparado Thorsten-Voice/Kokoro: https://huggingface.co/Thorsten-Voice/Kokoro
- Demo en Spaces: https://huggingface.co/spaces/empiriolabsai/canora-text-to-speech
- Web de EmpirioLabs: https://empiriolabs.ai
- Plataforma: https://platform.empiriolabs.ai
- Organización en Hugging Face: https://huggingface.co/empiriolabsai
- Discord: https://discord.gg/bM52azW4ZD
