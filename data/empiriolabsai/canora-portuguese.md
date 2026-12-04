# empiriolabsai/canora-portuguese

## Resumen

Canora Portuguese es un modelo de síntesis de voz (text-to-speech) especializado en portugués de Brasil, desarrollado por EmpirioLabs. Se trata de un ajuste fino (finetune) del conocido Kokoro-82M de hexgrad, del que hereda su arquitectura compacta de 82 millones de parámetros y su velocidad de inferencia. El modelo incorpora dos voces predefinidas, `beatriz` (femenina) y `rafael` (masculina), y está pensado para generar audio natural en portugués brasileño con una calidad superior a las alternativas ligeras del ecosistema, como las voces de Piper.

La relevancia del modelo radica en su combinación de tamano reducido, licencia permisiva y calidad medida. Frente a las voces nativas de Kokoro-82M para portugués (`pf_dora`, `pm_alex`, `pm_santa`) y frente a las voces de Piper, Canora Portuguese obtiene el mejor WER (2,97% con `beatriz`) y la mejor puntuación de naturalidad UTMOS (4,19 con `beatriz`), según las mediciones publicadas por el propio autor sobre 200 frases no vistas. Además, maneja de forma explícita la lectura de números, fechas, horas y precios al estilo brasileño.

El modelo se distribuye con pesos en formato ONNX (precisión completa, media precisión e int8) para su uso con ONNX Runtime y transformers.js, además de cargarse con el paquete estándar `kokoro` de Python. Su licencia Apache 2.0 permite uso comercial sin restricciones adicionales, lo que lo hace atractivo para integraciones en producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro-82M (modelo TTS basado en StyleTTS 2, segun el tag `style_text_to_speech_2`) |
| Parametros totales | 82 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | ONNX en precisión completa, media precisión e int8 |
| Idiomas soportados | Portugués (pt), con foco en portugués de Brasil (pt-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (precisión completa, fp16 e int8); carga con paquete `kokoro` |
| Voces | `beatriz` (femenina), `rafael` (masculina) |
| Tamano del repositorio | 0,9 GB |
| Tamano del archivo int8 | 115 MB |

## Arquitectura y entrenamiento

Canora Portuguese hereda la arquitectura de Kokoro-82M, un modelo de síntesis de voz de 82 millones de parámetros basado en StyleTTS 2, tal como indica el tag `style_text_to_speech_2`. El modelo original de Kokoro está disenado para ser ligero y rápido, y esta variante mantiene ese perfil: el autor afirma que "la arquitectura es la de Kokoro-82M, por lo que coincide con Kokoro-82M en la misma máquina" en términos de velocidad. El pipeline incluye un módulo de texto a fonemas (text-to-phoneme) de un solo archivo incluido en el repositorio, que invoca `espeak-ng`.

No se dispone de información detallada sobre el conjunto de datos de entrenamiento (número de tokens, composición del dataset, horas de audio) ni sobre si se aplicaron técnicas de RLHF o DPO. La model card únicamente indica que es un finetune de `hexgrad/Kokoro-82M` y que se ha evaluado sobre 200 frases en portugués que el modelo no había visto. Tampoco se detalla la innovación técnica del ajuste más allá de la adaptación al portugués brasileño y el manejo de números, fechas, horas y precios.

## Capacidades

- Síntesis de voz en portugués de Brasil con dos voces: `beatriz` (femenina) y `rafael` (masculina).
- Lectura natural de números, fechas, horas y precios con las convenciones del portugués brasileño (por ejemplo, "R$ 5,50" o "14h35").
- Generación de audio a partir de texto con calidad medida mediante WER y UTMOS.
- Carga con el paquete estándar `kokoro` de Python, además de un módulo de texto a fonemas incluido en el repositorio.
- Ejecución en navegador mediante transformers.js y ONNX Runtime (pesos ONNX incluidos).
- Identificación de idioma fiable: `openai/whisper-large-v3` clasifica las voces como portugués con probabilidad media de 0,99 o superior.
- No se mencionan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Audiolibros y narración automatizada: el modelo puede convertir textos largos en audio con dos voces distintas, lo que permite alternar narradores o asignar voces a personajes. Su tamano de 82M y su velocidad (hasta 3,2x tiempo real en ONNX int8) facilitan el procesado por lotes de capítulos completos.
- Asistentes de voz para atención al cliente: integrado en un pipeline de IVR o chatbot, puede leer respuestas generadas por un LLM en portugués brasileño con una naturalidad medida de UTMOS 4,19, adecuada para interacciones telefónicas.
- Lectura de precios y disponibilidad en comercio electrónico: el manejo explícito de precios ("R$ 5,50") y horas ("14h35") lo hace idóneo para anuncios de producto, confirmaciones de pedido o mensajes de estado en portugués de Brasil.
- Accesibilidad y lectura de pantalla: puede emplearse como motor TTS para aplicaciones de lectura de textos, noticias o documentos en portugués, con un archivo int8 de 115 MB que cabe en dispositivos con recursos limitados.
- Generación de contenido para redes sociales y vídeo: creación de locuciones para vídeos cortos, pódcast o anuncios con dos voces, sin coste de licencia gracias a Apache 2.0.
- Sistemas de anuncios públicos y transporte: lectura de horarios, plataformas y avisos ("O trem para São Paulo sai às 14h35 da plataforma 5"), un caso que la model card usa como ejemplo de muestra.
- Integración en aplicaciones web sin backend: gracias a los pesos ONNX y transformers.js, puede ejecutarse en el navegador del usuario, reduciendo la latencia y el coste de infraestructura.

## Benchmarks y rendimiento

Resultados publicados por EmpirioLabs el 24 de noviembre de 2026 sobre 200 frases en portugués no vistas. El WER se calcula transcribiendo con `openai/whisper-large-v3` y comparando con el texto original (menor es mejor); UTMOS estima la naturalidad en una escala de 1 a 5 (mayor es mejor).

| Sistema | WER | UTMOS |
|---|---:|---:|
| Canora Portuguese `beatriz` | 2,97% | 4,19 |
| Canora Portuguese `rafael` | 3,43% | 4,04 |
| Kokoro-82M `pf_dora` | 2,97% | 3,73 |
| Kokoro-82M `pm_alex` | 3,14% | 3,51 |
| Kokoro-82M `pm_santa` | 4,42% | 3,03 |
| Piper `pt_BR-cadu-medium` | 5,30% | 3,81 |
| Piper `pt_BR-faber-medium` | 6,99% | 3,43 |
| Piper `pt_BR-edresson-low` | 11,93% | 2,84 |
| Piper `pt_BR-jeff-medium` | 15,72% | 2,43 |

Con cuantización int8, el autor reporta `beatriz` con 3,26% WER y UTMOS 3,43, y `rafael` con 3,38% WER y UTMOS 3,33 sobre las mismas frases.

Velocidad medida sobre 60 frases con 4 hilos de un AMD EPYC 7713 de 64 núcleos (segundos de audio por segundo de cómputo): PyTorch 2,5x tiempo real, ONNX precisión completa 2,8x, ONNX int8 3,2x. El autor indica que la velocidad depende del procesador y del número de hilos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 82 millones de parámetros, el modelo es muy ligero. El archivo ONNX int8 ocupa 115 MB, por lo que la huella de memoria es reducida.
- GPU recomendadas: no se especifican en la información disponible. Dado el tamano del modelo, cualquier GPU consumer moderna debería ser suficiente; el autor mide velocidad en CPU (AMD EPYC 7713), no en GPU.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con unos pocos GB de VRAM, aunque no se aportan cifras concretas.
- Opciones de despliegue: paquete `kokoro` de Python, ONNX Runtime, transformers.js (navegador). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS de este tipo).
- Latencia y throughput: 2,5x tiempo real con PyTorch, 2,8x con ONNX precisión completa y 3,2x con ONNX int8, medidos en CPU de 64 núcleos con 4 hilos.
- Requiere `espeak-ng` instalado en el sistema para el módulo de texto a fonemas.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | WER (pt-BR) | UTMOS | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| Canora Portuguese | 82M | pt-BR | 2,97% (beatriz) | 4,19 | Apache 2.0 | ONNX, kokoro |
| Kokoro-82M (`pf_dora`) | 82M | pt | 2,97% | 3,73 | Apache 2.0 | PyTorch, ONNX |
| Piper `pt_BR-cadu-medium` | no disponible | pt-BR | 5,30% | 3,81 | no disponible | ONNX |
| Piper `pt_BR-faber-medium` | no disponible | pt-BR | 6,99% | 3,43 | no disponible | ONNX |

Canora Portuguese iguala el mejor WER de Kokoro-82M `pf_dora` (2,97%) y lo supera claramente en naturalidad (4,19 frente a 3,73). Frente a las voces de Piper, mejora tanto el WER como el UTMOS en todos los casos comparados. La licencia Apache 2.0 es común con Kokoro-82M; para Piper no se detalla en la información disponible.

## Limitaciones y advertencias

- Solo soporta portugués (con foco en portugués de Brasil); no se ha entrenado para otros idiomas.
- Solo dispone de dos voces (`beatriz` y `rafael`); no hay clonación de voz ni voces personalizadas.
- No se detalla el conjunto de entrenamiento, por lo que se desconoce el sesgo de los datos (acentos regionales, género, edad) y el riesgo de alucinación o artefactos en textos fuera de dominio.
- La cuantización int8 reduce la naturalidad de forma notable (UTMOS de 4,19 a 3,43 en `beatriz`), por lo que en producción conviene evaluar el equilibrio entre tamano y calidad.
- Requiere `espeak-ng` para el módulo de texto a fonemas, lo que anade una dependencia del sistema.
- Los benchmarks son mediciones del propio autor sobre 200 frases; no hay una evaluación independiente publicada en la información disponible.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar las licencias de las dependencias (`espeak-ng`, `kokoro`) en el contexto de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/empiriolabsai/canora-portuguese
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Demo en Spaces: https://huggingface.co/spaces/empiriolabsai/canora-text-to-speech
- Web de EmpirioLabs: https://empiriolabs.ai
- Plataforma de EmpirioLabs: https://platform.empiriolabs.ai
- Organización en Hugging Face: https://huggingface.co/empiriolabsai
- Discord: https://discord.gg/bM52azW4ZD
