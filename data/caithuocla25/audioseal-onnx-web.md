# CaiThuocLa25/audioseal-onnx-web

## Resumen

AudioSeal ONNX Web es una exportación a formato ONNX del generador de marcas de agua en streaming de AudioSeal, el sistema de watermarking de audio desarrollado por Meta (facebook/audioseal). El repositorio, publicado por el usuario CaiThuocLa25, contiene únicamente el generador (`generator_streaming.pth`) convertido a ONNX para su uso en el navegador mediante `onnxruntime-web`, y se emplea en la aplicación Mienify Studio para insertar una marca de agua inaudible en voz sintetizada generada en el cliente.

El modelo resuelve el problema de la trazabilidad de audio sintético: permite incrustar un mensaje de 16 bits en una señal de voz de forma imperceptible, de modo que un detector (no incluido en este repositorio) pueda verificar posteriormente si un audio fue generado por IA. Es relevante porque facilita el despliegue de watermarking proactivo enteramente en el navegador, sin depender de servidores, algo útil para plataformas que generan voz en el cliente.

La exportación mantiene los pesos originales sin modificar, con una paridad numérica verificada frente al paquete oficial `audioseal==0.2.1` (error relativo máximo de 1,7e-6). El repositorio ocupa 0,1 GB y contiene un único archivo ONNX de unos 59,5 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional generadora de watermark (AudioSeal streaming generator); pesos con weight norm plegada en convoluciones simples |
| Parametros totales | no disponible (archivo ONNX de 59.532.738 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de audio mono a 16 kHz, longitud T múltiplo de 320 muestras (mínimo 3.200, es decir, 0,2 s) |
| Tipos de cuantizacion | no disponible (exportación en float32; el tag indica `base_model:quantized:facebook/audioseal` pero no se detallan esquemas de cuantización) |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 18, longitud dinámica) |

## Arquitectura y entrenamiento

El modelo es el generador de AudioSeal, un sistema de watermarking localizado para audio descrito en el paper *Proactive Detection of Voice Cloning with Localized Watermarking* (San Roman et al., ICML 2024). La arquitectura es una red convolucional que, dada una señal de audio y un mensaje binario de 16 bits, produce una señal de watermark de la misma longitud que se suma al audio original (`marked = audio + watermark`). En esta exportación, la weight norm del checkpoint original se ha plegado en convoluciones simples y el grafo se ha exportado con el exportador dynamo de PyTorch (opset 18, longitud dinámica).

No se proporcionan detalles sobre el dataset de entrenamiento, el número de tokens o pasos, ni sobre si hubo ajuste con RLHF o DPO; esa información corresponde al modelo base `facebook/audioseal` y no se incluye en esta ficha. La innovación técnica destacable es la exportación a ONNX con longitud dinámica y paridad numérica casi exacta (error relativo máximo de 1,7e-6 frente al paquete oficial), lo que permite ejecutar el generador en el navegador con `onnxruntime-web`.

## Capacidades

- Inserción de marcas de agua inaudibles en audio mono a 16 kHz mediante suma de una señal de watermark generada.
- Codificación de un mensaje binario de 16 bits por muestra de audio (entrada `bits` de tipo int64 con forma `[1, 16]`).
- Procesamiento de audio de longitud variable (T múltiplo de 320 muestras, mínimo 3.200 muestras, es decir, desde 0,2 s).
- Ejecución en el navegador mediante `onnxruntime-web`, sin servidor.
- No incluye el detector: solo se publica el generador.
- No soporta generación de texto, razonamiento, código, visión ni tool calling; es un modelo específico de watermarking de audio.

## Casos de uso

- Marcado de voz sintetizada en el navegador: una aplicación de texto a voz en el cliente genera audio y, antes de reproducirlo o descargarlo, ejecuta este generador ONNX para incrustar un identificador de 16 bits que permita rastrear el origen del audio.
- Trazabilidad de contenido en plataformas de generación de voz: cada audio generado recibe un mensaje que identifica la sesión, el usuario o el modelo, de modo que un detector posterior (fuera de este repositorio) pueda verificar la procedencia.
- Cumplimiento de requisitos de transparencia de IA: organismos y plataformas que exigen marcar audio sintético pueden integrar el generador en su pipeline de publicación sin infraestructura de servidor.
- Detección de voz clonada en flujos de verificación: al marcar proactivamente la voz generada por IA, los sistemas de moderación pueden distinguirla de grabaciones humanas si disponen del detector correspondiente.
- Integración en editores de audio web: herramientas que editan o exportan audio en el navegador pueden añadir la marca de agua como paso final de exportación usando `onnxruntime-web`.
- Pruebas de robustez y evaluación de watermarking: investigadores pueden usar el generador exportado para reproducir experimentos de AudioSeal en entornos JavaScript o comparar la paridad con la implementación oficial en Python.
- Prototipado de pipelines de audio en el cliente: al ser un único archivo ONNX de 59,5 MB con longitud dinámica, sirve para validar flujos de watermarking en aplicaciones web antes de pasar a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado es la paridad numérica con el paquete oficial `audioseal==0.2.1`: error relativo máximo de 1,7e-6 sobre entrada aleatoria de 0,5 a 10 s.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el archivo ONNX ocupa 59,5 MB en float32, por lo que la inferencia cabe holgadamente en memoria de cualquier GPU consumer y también en CPU.
- GPU recomendadas: no se especifican; al ejecutarse con `onnxruntime-web` en el navegador, puede usar WebGPU o WASM según el backend disponible.
- Cabe en GPU consumer: sí, por el tamaño reducido del modelo (59,5 MB).
- Opciones de despliegue: `onnxruntime-web` (navegador), `onnxruntime` (Python/C++/otros), y cualquier runtime compatible con ONNX opset 18.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AudioSeal ONNX Web (este) | no disponible (ONNX de 59,5 MB) | Audio mono 16 kHz, longitud dinámica (mín. 0,2 s) | Paridad 1,7e-6 con el oficial | MIT | Hugging Face (ONNX) |
| facebook/audioseal | no disponible | Audio mono 16 kHz | Modelo de referencia | MIT | Hugging Face (PyTorch) |
| WavMark | no disponible | Audio | no disponible | no disponible | Repositorio académico |
| AudioSeal detector | no disponible | Audio mono 16 kHz | no disponible | MIT | Incluido en facebook/audioseal |

La comparativa se limita al ecosistema AudioSeal porque no se dispone de datos de benchmarks de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo se publica el generador; sin el detector (disponible en `facebook/audioseal`) no es posible verificar las marcas insertadas.
- La entrada debe ser audio mono a 16 kHz y con longitud T múltiplo de 320 muestras (mínimo 3.200); no se documenta el comportamiento con otras frecuencias de muestreo o canales.
- El mensaje está limitado a 16 bits, lo que restringe el espacio de identificadores.
- No se han publicado datos sobre robustez frente a compresión, recorte, ruido o re-muestreo.
- Riesgo de que la marca de agua se degrade o se pierda tras procesamiento agresivo del audio; no hay métricas disponibles.
- La licencia MIT permite uso comercial, pero se recomienda conservar el aviso de copyright de Meta Platforms, Inc. y affiliates incluido en el LICENSE original.
- El repositorio tiene 0 descargas y 0 likes y fue creado en 2026-12-17; no hay evidencia de mantenimiento ni de auditoría externa.
- Se recomienda fijar un commit en la URL de descarga y verificar el SHA-256 del archivo (`078a46bdcb80457ad04433122d5207d0d5084cb94af4fdfd855b7a9657fa6b51`) antes de usarlo, tal como indica la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CaiThuocLa25/audioseal-onnx-web
- Modelo base: https://huggingface.co/facebook/audioseal
- Commit del modelo base referenciado: https://huggingface.co/facebook/audioseal/tree/3c19eba53390776cf2cc9ed5f6c9ac67ce72ecba
- Paper: San Roman et al., *Proactive Detection of Voice Cloning with Localized Watermarking*, ICML 2024 (enlace no disponible en la información proporcionada).
