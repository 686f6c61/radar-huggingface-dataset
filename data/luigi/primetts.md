# Luigi/PrimeTTS

## Resumen

PrimeTTS es una familia de modelos de síntesis de voz (text-to-speech) neuronales desarrollados por el usuario Luigi en Hugging Face, pensados para inferencia en dispositivo (on-device) en entornos como centros de atención telefónica, navegación GPS o transporte público. Su rasgo diferencial es un frontend único que procesa chino mandarín de Taiwán, inglés y mezcla de códigos (code-mix) sin enrutamiento de idioma, además de normalizar correctamente entidades como números de teléfono, correos, direcciones, precios, fechas, porcentajes o temperaturas.

La familia incluye varias variantes: la insignia v2.1, basada en MB-iSTFT-VITS con 37,9 millones de parámetros y tres voces seleccionables; la v2, con 34,7 millones y una sola voz; la V2 Lite, con 24,8 millones; y la v1, con unos 5 millones de parámetros y arquitectura FastSpeech + Snake-HiFiGAN pensada para CPU pura. Todas trabajan a 16 kHz salvo la v1 en su variante de 8 kHz. El repositorio ocupa 3,1 GB y acumula 436 descargas y 8 «likes» en el momento de redactar esta ficha.

El modelo deriva por ajuste fino de `owensong/Inflect-Nano-v1` y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial sin las restricciones de modelos TTS alternativos. La librería de referencia es `onnxruntime`, aunque el autor también prepara variantes GGUF para ejecución con RapidSpeech.cpp, lo que permite desplegarlo en hardware modesto como un Jetson Nano de primera generación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MB-iSTFT-VITS (v2, v2.1, V2 Lite); FastSpeech + Snake-HiFiGAN con refinador de tono (v1) |
| Parametros totales | 37,9M (v2.1); 34,7M (v2); 24,8M (V2 Lite); ~5M (v1 16 kHz) / 4,09M (v1 8 kHz). El total agregado del repositorio en metadatos del Hub es 268.098.176 |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No aplica (texto a voz); no disponible |
| Tipos de cuantizacion | ONNX fp32 (formato principal); GGUF para RapidSpeech.cpp; el autor advierte que int8 no aporta velocidad en Cortex-A57 y puede alterar la voz |
| Idiomas soportados | zh (mandarín de Taiwán) y en, con soporte de mezcla de códigos |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (onnxruntime), GGUF |

## Arquitectura y entrenamiento

Las variantes v2, v2.1 y V2 Lite emplean MB-iSTFT-VITS, una arquitectura end-to-end que combina un VAE, un flujo de normalización y una cabeza adversarial de iSTFT multibanda, con convoluciones puras y sin capas LSTM. La v2.1 añade condicionamiento de hablante mediante `gin_channels=256` y un vector `sid` entero que selecciona entre tres voces: Xinran (femenina, `sid=0`), Anchen (masculina, `sid=1`) y Bowen (masculina, `sid=2`). La v1, en cambio, usa un modelo acústico tipo FastSpeech sin atención (FFN convolucional gated con depthwise, duraciones externas y regulador de longitud + BiGRU) seguido de un vocoder Snake-HiFiGAN con refinador de tono.

El autor no publica el volumen exacto de tokens de entrenamiento ni la composición detallada del dataset. Sí reporta métricas de calidad sobre 36 frases reservadas en zh, mezcla de códigos y en, con CER normalizado por X-ASR: 0,059 para v2.1 (promedio de tres voces), 0,027 para v2, 0,041 para V2 Lite y 0,11–0,15 para v1. El modelo base, `owensong/Inflect-Nano-v1`, se ajustó con fine-tuning supervisado sobre datos etiquetados de mandarín taiwanés e inglés; no se documenta el uso de RLHF ni DPO. Entre las innovaciones técnicas destaca el frontend unificado con g2pW (bopomofo) y g2p_en, que resuelve code-mix y normalización de entidades en una sola pasada sin enrutamiento de idioma.

## Capacidades

- Generación de voz a partir de texto en mandarín de Taiwán, inglés y mezcla de ambos idiomas.
- Normalización de entidades: números de teléfono, correos, direcciones, precios, fechas, temperaturas, porcentajes y números de serie.
- Selección de voz multi-hablante en v2.1 mediante un identificador entero (`sid`).
- Salida configurable en 16 kHz (todas las variantes) y en 8 kHz (variante v1).
- Ejecución en dispositivo, tanto en CPU pura como en GPU integrada de bajo consumo.
- Soporte de despliegue mediante onnxruntime y mediante GGUF con RapidSpeech.cpp.
- Control de velocidad de habla mediante `length_scale` y de variabilidad prosódica mediante `noise_scale`.
- Inferencia de un solo pase con entradas `x`, `tone`, `lang`, `x_lengths`, `sid`, `noise_scale` y `length_scale`.

## Casos de uso

- Atención telefónica automatizada en centros de contacto de Taiwán: el frontend único resuelve mezcla de chino e inglés en la misma locución, algo habitual en empresas tecnológicas o multinacionales con clientes locales.
- Sistemas de navegación GPS en vehículo: la v1 de 8 kHz con RTF 0,35 en un solo hilo de CPU en Jetson Nano permite locuciones en tiempo real sobre hardware embebido sin GPU.
- Anuncios de transporte público: la v2.1 con tres voces permite alternar locutores en avisos de estaciones o incidencias con un único ONNX de 117 MB.
- Lectura de direcciones, precios y teléfonos en plataformas de comercio electrónico: la normalización de entidades integrada evita errores típicos que exigen preprocesado extra.
- Asistentes de voz offline en dispositivos industriales o de campo: la licencia Apache 2.0 y los formatos ONNX/GGUF facilitan la integración sin dependencias de servicios en la nube.
- Locución de tutoriales o avisos internos bilingües zh-TW/en para empresas: la inferencia en CPU de 4 hilos con RTF 0,52 cubre cargas moderadas en servidores modestos.
- Evaluación comparativa de motores TTS para producto: el autor enlaza una demo en Hugging Face Spaces para comparar PrimeTTS frente a Inflect-Nano-v1 antes de integrar el modelo en un pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar con la información disponible; el autor reporta únicamente CER normalizado por X-ASR y perfiles de RTF en Jetson Nano:

| Metrica | Valor |
|---|---|
| CER v2.1 Xinran (`sid=0`) | 0,059 |
| CER v2.1 Anchen (`sid=1`) | 0,069 |
| CER v2.1 Bowen (`sid=2`) | 0,066 |
| CER v2 | 0,027 |
| CER V2 Lite | 0,041 |
| CER v1 | 0,11–0,15 (zh) |
| RTF v2.1, Jetson Nano GPU (fp32, 1 hilo CPU) | 0,42 (2,4× tiempo real) |
| RTF v2.1, Jetson Nano CPU (onnxruntime, 4 hilos) | 0,52 (1,9× tiempo real) |
| RTF v2.1, Jetson Nano CPU (onnxruntime, 2 hilos) | 0,77 (1,3× tiempo real) |
| RTF v1 8 kHz, Jetson Nano CPU (1 hilo) | 0,35 |

## Requisitos de hardware

- La v2.1 ocupa 117 MB en ONNX fp32 y se ejecuta en cualquier CPU moderna a velocidad superior al tiempo real en 2–4 hilos.
- GPU integrada del Jetson Nano (Tegra X1, Maxwell sm_53) alcanza RTF 0,42 con RapidSpeech.cpp en CUDA; está limitada por el coste de lanzamiento de kernels al no soportar CUDA-graph replay.
- En CPU ARMv8.0 Cortex-A57, fp32 es el formato rápido: int8 no acelera y puede alterar la voz (estática) o ralentizar (dinámica); fp16 se castea a fp32 y XNNPACK rinde similar a MLAS.
- Cabe en cualquier GPU de consumo (e incluso en CPUs) por su escaso tamaño, aunque el autor solo ha publicado mediciones en Jetson Nano.
- Opciones de despliegue: onnxruntime (CPUExecutionProvider), RapidSpeech.cpp con backend GGML-CUDA, y cualquier runtime compatible con ONNX.
- La v1 de 5 millones de parámetros puede ejecutarse en una CPU de placa de un solo hilo con RTF 0,35 a 8 kHz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrimeTTS v2.1 | 37,9M | no aplica | CER 0,059; RTF 0,52 en CPU de Jetson Nano | Apache 2.0 | Hugging Face |
| PrimeTTS v2 | 34,7M | no aplica | CER 0,027 | Apache 2.0 | Hugging Face |
| PrimeTTS v1 | ~5M | no aplica | CER 0,11–0,15; RTF 0,35 en CPU (8 kHz) | Apache 2.0 | Hugging Face |
| NeuTTS Mini 1 | no disponible | no disponible | no disponible | NeuTTS Open License 1.1 (uso comercial restringido a <US$1M ingresos anuales) | Hugging Face |
| owensong/Inflect-Nano-v1 | no disponible | no disponible | no disponible (modelo base) | no disponible en esta ficha | Hugging Face |

El autor recomienda NeuTTS Mini 1 para clonación de voz por su calidad y streaming, advirtiendo que su licencia restringe el uso comercial y que su acento nativo de mandarín taiwanés no se ha evaluado.

## Limitaciones y advertencias

- El CER de v2.1 es peor que el de v2 (0,059 frente a 0,027) porque v2.1 prioriza la selección multi-voz; si la variedad de locutores no es requisito, v2 suena más limpia.
- Las voces masculinas Anchen y Bowen muestran un ligero acento frente a la voz femenina Xinran.
- Solo se han evaluado oficialmente los idiomas zh (mandarín de Taiwán) e inglés; otros idiomas o variantes del chino no están soportadas.
- El autor no documenta volumen de entrenamiento, composición de datos ni mitigaciones de sesgo; cabe esperar sesgos propios de los datasets de habla recopilados.
- La salida de un modelo TTS puede alucinar pronunciations incorrectas en texto fuera de dominio o nombres propios poco frecuentes; conviene normalizar entidades antes de la síntesis.
- Los modelos `v3_4.6M/` y los `*.onnx` de nivel raíz son variantes heredadas a 24 kHz que se conservan por trazabilidad y no se recomiendan para producción.
- Aunque la licencia del modelo es Apache 2.0, el uso comercial de voces generadas puede verse afectado por las condiciones contractuales de los datasets originales de entrenamiento; el README no lo aclara.
- El autor advierte que int8 no acelera la inferencia en Cortex-A57 y que la cuantización estática altera el timbre; conviene validar el audio tras cuantizar.
- La recomendación del autor de cambiar a NeuTTS Mini 1 lleva asociada una licencia más restrictiva; verificar los ingresos anuales de la organización antes de integrarlo.
- No se han publicado mediciones de latencia ni throughput en GPU de consumo o centros de datos distintas del Jetson Nano.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Luigi/PrimeTTS)
- [Modelo base owensong/Inflect-Nano-v1](https://huggingface.co/owensong/Inflect-Nano-v1)
- [Demo en Hugging Face Spaces](https://huggingface.co/spaces/Luigi/PrimeTTS-vs-Inflect-Nano-v1)
- [NeuTTS Mini 1 (modelo recomendado por el autor para clonación)](https://huggingface.co/neuphonic/neutts-mini-1)
- [Licencia NeuTTS Open License 1.1](https://huggingface.co/neuphonic/neutts-mini-1/blob/main/LICENSE)
