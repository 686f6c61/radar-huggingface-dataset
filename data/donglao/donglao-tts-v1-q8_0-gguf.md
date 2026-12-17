# DongLao/DongLao-TTS-v1-q8_0-gguf

## Resumen

DongLao-TTS v1 (cuantización q8_0 en GGUF) es un modelo de síntesis de voz (text-to-speech) con capacidad de clonación de voz zero-shot a partir de una muestra de audio de unos 5 segundos, sin necesidad de reentrenamiento. Lo desarrolla DongLao y está orientado a la síntesis en vietnamita, inglés y frases mixtas vi-en (code-switching), lo que lo hace relevante para aplicaciones donde conviven ambos idiomas, como asistentes de voz en Vietnam o sistemas de atención al cliente bilingües.

La versión publicada aquí es un archivo GGUF cuantizado a q8_0 pensado para ejecutarse en CPU mediante un runtime en C++ sin dependencias de Python en tiempo de ejecución. El modelo base tiene aproximadamente 39,75 millones de parámetros (el student declara 28,6 millones), y la distribución pesa unos 0,1 GB en el repositorio. El modelo se distribuye bajo licencia MIT, lo que permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; runtime C++ sobre GGUF con backbone q8_0, flow head y decoder f16 |
| Parametros totales | 39.750.594 (metadatos Hub); el student declara 28,6 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de referencia de hasta 5 s) |
| Tipos de cuantizacion | q8_0 (backbone), f16 (flow head y decoder) |
| Idiomas soportados | Vietnamita (vi), inglés (en) y code-switching vi-en |
| Licencia | MIT |
| Formato de pesos | GGUF (también existe versión ONNX en otro repo) |
| Frecuencia de muestreo | 24 kHz |
| Tamaño del repositorio | 0,1 GB |
| Librería | donglaotts |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que se compone de un backbone cuantizado a q8_0, una flow head y un decoder en f16, ejecutados mediante un runtime C++ sobre GGML/GGUF. Existen dos variantes: un student (28,6 M de parámetros, ligero y rápido, usado por defecto) y un teacher (mayor calidad). El encoder de voz no está incluido en el archivo GGUF; se distribuye por separado como tres archivos ONNX (unos 312 MiB).

El entrenamiento se realizó sobre los conjuntos DongLaoAudio-Vi-5000h (5.000 horas de vietnamita) y DongLaoAudio-Vi-En-2000h (2.000 horas de vietnamita-inglés), según los metadatos del Hub. No se especifican en la información proporcionada detalles sobre RLHF, DPO, composición exacta del dataset ni número total de tokens de entrenamiento.

## Capacidades

- Síntesis de voz en vietnamita e inglés, incluyendo frases con code-switching vi-en.
- Clonación de voz zero-shot a partir de una muestra de audio de 3 a 10 segundos (se usan hasta 5 segundos, cortados en pausas naturales).
- Streaming con latencia inferior a 50 ms para el primer audio en CPU (según el autor).
- Ejecución en CPU sin GPU, con un runtime C++ que no requiere Python en tiempo de ejecución.
- Soporte de voces predefinidas (presets) sin necesidad de grabación propia.
- Capacidad de procesamiento en aproximadamente 15-25 veces el tiempo real sobre 4 hilos de CPU (según el autor).
- No se mencionan capacidades de visión, audio de entrada más allá de la referencia de voz, ni tool calling.

## Casos de uso

- Atención al cliente telefónica en Vietnam: el modelo puede generar respuestas habladas en vietnamita con una voz personalizada a partir de una muestra de 5 segundos, integrándose en un IVR o chatbot de voz.
- Asistentes bilingües vi-en: en escenarios donde el usuario mezcla ambos idiomas (por ejemplo, soporte técnico con terminología en inglés), el modelo maneja code-switching de forma nativa.
- Audiolibros y narración de contenido: la síntesis a 24 kHz con voces personalizadas permite generar narraciones con la voz del autor o de un locutor elegido.
- Integración en aplicaciones móviles o embebidas: el runtime C++ sobre GGUF con 87-178 MiB de RAM y sin GPU es adecuado para dispositivos con recursos limitados.
- Accesibilidad: generación de voz para lectores de pantalla o interfaces de accesibilidad en aplicaciones vietnamitas e inglesas.
- Sistemas de megafonía y avisos automáticos: síntesis rápida en CPU para mensajes predefinidos o dinámicos en entornos industriales o de transporte.
- Prototipado de agentes conversacionales: al ser ligero y ejecutable en CPU, sirve para pruebas rápidas de pipelines de voz antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona cifras de rendimiento (menos de 50 ms al primer audio en streaming, 15-25 veces el tiempo real en 4 hilos de CPU, 87-178 MiB de RAM en GGUF y unos 430 MiB en ONNX), pero no se aportan métricas objetivas como MOS, WER ni comparaciones con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada: no aplica para la versión GGUF (ejecución en CPU); la versión ONNX consume unos 430 MiB de RAM.
- RAM estimada en GGUF: 87-178 MiB según el autor.
- GPU recomendadas: no se especifican; el modelo está optimizado para CPU. Puede ejecutarse en GPU con la versión ONNX o PyTorch, pero no se detallan requisitos.
- Cabe en cualquier CPU moderna con 4 hilos; no requiere GPU dedicada.
- Opciones de despliegue: runtime C++ propio (libdtts_c.so), librería `donglaotts` con extra `[onnx]`, y API REST / interfaz web incluidas en el repositorio GitHub.
- Latencia y throughput: primer audio en menos de 50 ms en streaming; 15-25 veces el tiempo real en 4 hilos de CPU (cifras del autor, sin condiciones detalladas).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / referencia | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DongLao-TTS v1 (q8_0 GGUF) | 39,75 M (student 28,6 M) | 5 s de audio de referencia | vi, en, code-switching | MIT | Hugging Face, GitHub |
| XTTS v2 (Coqui) | No disponible | 6 s de referencia | Multilingüe (17 idiomas) | Coqui Public Model License (no comercial) | Hugging Face |
| F5-TTS | No disponible | Zero-shot con referencia | Inglés y chino principalmente | MIT | Hugging Face, GitHub |
| OpenVoice | No disponible | Clonación zero-shot | Multilingüe | MIT | GitHub, Hugging Face |

La comparativa se basa en características públicas conocidas; no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta vietnamita e inglés; no hay soporte para otros idiomas.
- La calidad depende de la muestra de referencia: ruido, reverberación o música de fondo en la grabación se transfieren a la voz generada.
- El encoder de voz no está incluido en el GGUF; requiere descargar archivos ONNX adicionales (unos 312 MiB) para clonación de voz.
- Riesgo de alucinación o artefactos en la síntesis no cuantificado en la información disponible.
- Uso ético: el autor advierte de usar solo voces de personas que hayan dado su consentimiento; la clonación de voz plantea riesgos de suplantación.
- La licencia MIT permite uso comercial, pero no se especifican restricciones adicionales sobre el uso de voces clonadas.
- No se han publicado benchmarks objetivos que permitan evaluar la calidad frente a alternativas.
- El modelo está en fase temprana (32 descargas, 0 likes en el momento de la consulta), por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/DongLao/DongLao-TTS-v1-q8_0-gguf
- Repositorio GitHub: https://github.com/DongLaoAI/donglao-tts
- Modelo base: https://huggingface.co/DongLao/DongLao-TTS-v1
- Versión ONNX: https://huggingface.co/DongLao/DongLao-TTS-v1-onnx
- Dataset vietnamita: https://huggingface.co/datasets/DongLao/DongLaoAudio-Vi-5000h
- Dataset vi-en: https://huggingface.co/datasets/DongLao/DongLaoAudio-Vi-En-2000h
