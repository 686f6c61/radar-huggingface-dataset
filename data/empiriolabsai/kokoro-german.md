# empiriolabsai/kokoro-german

## Resumen

Canora German es un modelo de síntesis de voz (text-to-speech) en alemán desarrollado por EmpirioLabs, publicado bajo el identificador `empiriolabsai/kokoro-german` en Hugging Face. Se trata de un ajuste fino (finetune) del conocido Kokoro-82M de hexgrad, un modelo TTS de 82 millones de parámetros que destaca por su reducido tamaño y su velocidad de inferencia. Canora German añade al modelo base dos voces en alemán, `lena` (femenina) y `jonas` (masculina), y una capa de normalización textual que lee correctamente números, fechas, horas y precios tal como los pronunciaría un hablante nativo de alemán.

El modelo resuelve el problema de disponer de un TTS alemán ligero, de calidad razonable y con licencia permisiva. Frente a las voces Piper, que son el estándar de facto en TTS ligero para alemán, Canora German reporta una menor tasa de error de palabra (WER) y una mayor naturalidad estimada (UTMOS), además de una identificación de idioma prácticamente perfecta por parte de Whisper large-v3. Su relevancia actual radica en que ofrece pesos ONNX en precisión completa, media e int8, lo que permite ejecutarlo tanto en servidores como en navegador mediante transformers.js.

La arquitectura subyacente es la de Kokoro-82M, un modelo de síntesis neuronal con un módulo de conversión de texto a fonemas basado en espeak-ng. El repositorio ocupa 0,9 GB e incluye pesos en varios formatos, muestras de audio y un módulo auxiliar de text-to-phoneme. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Kokoro-82M (TTS neuronal, ajuste fino) |
| Parámetros totales | 82 millones |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | precisión completa, media precisión (half) e int8 (ONNX) |
| Idiomas soportados | alemán (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (full, half, int8); compatible con el paquete `kokoro` de Python |
| Tamaño del repositorio | 0,9 GB |
| Voces incluidas | `lena` (femenina), `jonas` (masculina) |
| Modelo base | hexgrad/Kokoro-82M |
| Pipeline | text-to-speech |
| Librería | kokoro |

## Arquitectura y entrenamiento

Canora German hereda la arquitectura de Kokoro-82M, un modelo de síntesis de voz neuronal de 82 millones de parámetros diseñado para ser ligero y rápido. El flujo de inferencia parte de un módulo de conversión de texto a fonemas que invoca espeak-ng, seguido del modelo neuronal que genera la forma de onda. EmpirioLabs incluye en el repositorio un módulo de text-to-phoneme de un solo archivo que gestiona la normalización de números, fechas, horas y precios antes de la fonemización, lo que explica que el modelo lea correctamente expresiones como "14:35 Uhr" o "3,50 €".

El modelo se ha obtenido mediante ajuste fino sobre Kokoro-82M para producir las dos voces alemanas. La información disponible no detalla el volumen de datos de entrenamiento, la composición del corpus ni si se emplearon técnicas de RLHF o DPO; estos datos deben considerarse no disponibles. La model card sí documenta la evaluación sobre 200 frases alemanas no vistas durante el entrenamiento, con transcripción automática mediante `openai/whisper-large-v3` para el cálculo del WER y estimación automática de naturalidad mediante UTMOS. No se mencionan innovaciones arquitectónicas propias más allá de la normalización textual y el ajuste de voces.

## Capacidades

- Síntesis de voz en alemán con dos voces diferenciadas: `lena` (femenina) y `jonas` (masculina).
- Lectura correcta de números, fechas, horas y precios con la pronunciación habitual en alemán.
- Generación de audio en formato de voz natural con puntuaciones UTMOS de 4,16 para ambas voces.
- Inferencia en CPU y GPU mediante el paquete estándar `kokoro` de Python.
- Ejecución en navegador mediante transformers.js gracias a los pesos ONNX incluidos.
- Exportación a ONNX Runtime en precisión completa, media e int8 para despliegues con distintos compromisos de calidad y velocidad.
- Identificación de idioma altamente fiable: Whisper large-v3 asigna probabilidad media de alemán de 1,00 para `lena` y 0,99 para `jonas`.
- No soporta tool calling, function calling, razonamiento multi-paso ni otras capacidades de los modelos de lenguaje; es exclusivamente un modelo TTS.

## Casos de uso

- Locución de contenidos editoriales en alemán: artículos, boletines o blogs pueden convertirse a audio con las voces `lena` o `jonas`, manteniendo una pronunciación nativa y una naturalidad estimada de 4,16 sobre 5, adecuada para consumo humano sin retoques.
- Asistentes de voz para aplicaciones en alemán: el modelo puede integrarse en un pipeline de STT + LLM + TTS para responder al usuario; su reducido tamaño (82 M de parámetros) y su velocidad (hasta 4,6x tiempo real en int8) permiten ejecutarlo en el mismo servidor que el resto del pipeline.
- Audiolibros y lectura de documentos: la lectura correcta de fechas, horas y precios lo hace apto para narrar textos administrativos, financieros o de referencia donde estos elementos aparecen con frecuencia.
- Sistemas de anuncios y megafonía: la inferencia rápida en CPU y la disponibilidad de ONNX int8 (115 MB) permiten desplegarlo en dispositivos de borde o en servidores modestos para generar avisos dinámicos.
- Accesibilidad web: mediante transformers.js y los pesos ONNX, puede ejecutarse íntegramente en el navegador para leer contenido en alemán sin enviar texto a un servidor, lo que preserva la privacidad del usuario.
- Prototipado y demos de producto: la licencia Apache 2.0 y la integración con el paquete estándar `kokoro` facilitan incorporar voces alemanas en maquetas y pruebas de concepto sin coste de licencia.
- Generación de voces para vídeos y pódcast: las dos voces permiten alternar narradores o generar diálogos sencillos con una calidad de naturalidad superior a la de las voces Piper evaluadas.

## Benchmarks y rendimiento

Evaluación realizada por EmpirioLabs el 21 de noviembre de 2026 sobre 200 frases alemanas no vistas, con transcripción mediante `openai/whisper-large-v3` para el WER y UTMOS como estimación automática de naturalidad (escala 1 a 5).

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

Con pesos int8, el modelo obtiene `lena` 4,18% WER y UTMOS 3,46; `jonas` 3,37% WER y UTMOS 3,74 sobre las mismas frases.

Velocidad medida sobre 60 frases en 4 hilos de un AMD EPYC 7513 (32 núcleos), expresada en segundos de audio generados por segundo de cómputo: PyTorch 3,3x tiempo real, ONNX precisión completa 3,8x, ONNX int8 4,6x.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de 82 M de parámetros, la inferencia en GPU requiere muy poca memoria; los pesos en precisión completa ocupan del orden de 330 MB y la versión int8 unos 115 MB, por lo que cualquier GPU con 1 GB o más de VRAM es suficiente.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; por tamaño, cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) o profesional (A100, H100) puede ejecutarlo sin problemas, aunque el modelo está optimizado para CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer con al menos 1 GB de VRAM; también funciona en CPU sin GPU.
- Opciones de despliegue: paquete `kokoro` de Python (PyTorch), ONNX Runtime (precisión completa, half o int8), transformers.js para navegador. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 3,3x tiempo real en PyTorch, 3,8x en ONNX full y 4,6x en ONNX int8 sobre 4 hilos de un AMD EPYC 7513. El rendimiento depende del procesador y del número de hilos; la arquitectura es la de Kokoro-82M, por lo que iguala a este en la misma máquina.
- Requiere la instalación del binario `espeak-ng` en el sistema para el módulo de text-to-phoneme.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | WER (alemán) | UTMOS | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Canora German (`jonas`) | 82 M | alemán | 3,32% | 4,16 | Apache 2.0 | Hugging Face, ONNX y PyTorch |
| Thorsten-Voice/Kokoro | 82 M | alemán | 3,78% | 3,57 | no disponible en la información | Hugging Face |
| Piper `de_DE-pavoque-low` | no disponible | alemán | 5,04% | 3,66 | no disponible en la información | Piper |
| Piper `de_DE-thorsten-medium` | no disponible | alemán | 5,04% | 3,38 | no disponible en la información | Piper |

La comparativa se limita a los sistemas evaluados en la model card. Canora German ofrece el mejor WER y la mejor naturalidad estimada entre los sistemas comparados, con la ventaja adicional de incluir pesos ONNX en varios formatos y una licencia Apache 2.0 explícita para uso comercial.

## Limitaciones y advertencias

- El modelo solo soporta alemán; no se ha entrenado ni evaluado para otros idiomas.
- Solo incluye dos voces (`lena` y `jonas`); no permite clonación de voz ni voces personalizadas.
- No se detalla la composición del corpus de entrenamiento, por lo que no puede evaluarse el sesgo demográfico, dialectal o de género de las voces más allá de la evaluación automática reportada.
- El WER y el UTMOS son métricas automáticas (Whisper large-v3 y UTMOS); no sustituyen una evaluación perceptual con hablantes nativos.
- La cuantización int8 reduce la naturalidad de forma apreciable en `lena` (UTMOS 3,46 frente a 4,16 en precisión completa), aunque mantiene el WER en `jonas` (3,37% frente a 3,32%).
- Requiere `espeak-ng` instalado en el sistema, lo que añade una dependencia externa al despliegue.
- No se han publicado datos sobre el comportamiento del modelo con textos muy largos, siglas, palabras extranjeras o dominios especializados (médico, legal, técnico).
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción ni sobre posibles reclamaciones de terceros relacionadas con las voces.
- El modelo base es Kokoro-82M; cualquier limitación conocida de este (por ejemplo, en prosodia de frases muy largas) se hereda en el ajuste fino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/empiriolabsai/kokoro-german
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Modelo comparable Thorsten-Voice/Kokoro: https://huggingface.co/Thorsten-Voice/Kokoro
- Demo en Spaces: https://huggingface.co/spaces/empiriolabsai/canora-text-to-speech
- Web de EmpirioLabs: https://empiriolabs.ai
- Plataforma: https://platform.empiriolabs.ai
- Organización en Hugging Face: https://huggingface.co/empiriolabsai
- Discord: https://discord.gg/bM52azW4ZD
