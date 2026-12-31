# AXERA-TECH/TrOCR-Base-AX650

## Resumen
TrOCR-Base-AX650 es un paquete de despliegue del modelo TrOCR-Base de Microsoft, convertido a `.axmodel` para los aceleradores NPU AX650 y AX650N de AXERA (Axera-Tech). El repositorio incluye dos variantes del reconocedor óptico de caracteres (OCR): una para texto impreso (`microsoft/trocr-base-printed`) y otra para texto manuscrito (`microsoft/trocr-base-handwritten`), cada una con 333,92 M de parámetros. Resuelve el problema de ejecutar OCR de precisión en dispositivos de borde con NPU, sin infraestructura GPU.

La propuesta del repositorio es autocontenida: incluye el binario ARM64 precompilado `bin/trocr`, el código C++17 del host, los archivos `.axmodel` cuantizados en W8A16 (variantes B=1 greedy y B=4 beam-4) y un decodificador BPE de RoBERTa. El modelo sigue la arquitectura vision-encoder-decoder de TrOCR con contexto de 384×384 en la entrada visual y soporte de inglés.

Es relevante porque documenta una validación cuantitativa contra PyTorch FP32 (coseno de 0,99989 en logits) y resultados reales de CER/WER en ICDAR2019-SROIE, ICDAR2013-OCR e IAM-line, con mediciones de latencia y consumo de memoria en NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (TrOCR): ViT 12 capas como encoder + RoBERTa 12 capas como decoder |
| Parametros totales | 333,92 M por variante (printed y handwritten) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada visual 384×384; longitud de secuencia del decoder no especificada) |
| Tipos de cuantizacion | W8A16 (NPU), con tablas de embedding en FP16/FP32 |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | `.axmodel` para NPU AX650/AX650N; binarios de embedding `.bin` (FP16/FP32 + BPE) |
| Hardware objetivo | AX650 / AX650N (modo Mono NPU, NPU3) |
| Tamano del repo | 1,6 GB |

## Arquitectura y entrenamiento
El modelo base es TrOCR, una arquitectura vision-encoder-decoder que combina un Vision Transformer de 12 capas como encoder de imagen y un modelo tipo RoBERTa de 12 capas como decoder autoregresivo. El encoder procesa una entrada de 384×384 dividida en parches y produce 196 tokens visuales que alimentan las capas de cross-attention del decoder; concretamente el paquete guarda 48 bloques de Cross-KV en memoria CMM para que el decoder reutilice esos vectores en cada paso autorregresivo sin recalcular el encoder (que se ejecuta una sola vez, 128,83 ms).

El entrenamiento original procede de los modelos publicados de Microsoft (`trocr-base-printed` y `trocr-base-handwritten`); el repositorio de AXERA no ha realizado un ajuste propio, sino una conversión y cuantización a W8A16 para NPU. No se dispone de información sobre volumen de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni de técnicas como decodificación especulativa o attention linear. La innovación destacada en el paquete es la ejecución íntegra en NPU con cero saltos a CPU (196 subgrafos en encoder, 202 en decoder), el enlazado cero-copy de Cross-KV vía direcciones físicas CMM y la opción de preprocesado con Dual-VDSP (`--dsp`) para escalado de imagen.

## Capacidades
- Reconocimiento de texto impreso en imágenes de línea (variante `printed`).
- Reconocimiento de texto manuscrito en inglés (variante `handwritten`).
- Decodificación greedy (B=1) y beam search (B=4) sobre las salidas del decoder.
- Procesamiento de imágenes en PNG, JPEG y PPM mediante un decodificador Wuffs interno, sin dependencias de OpenCV o libpng/libjpeg.
- Escalado de imagen opcional en Dual-VDSP (DSP0 + DSP1) con equivalencia verificada frente a la interpolación bilineal en CPU (100/100 coincidencias en SROIE-100).
- Ejecución sin Python ni PyTorch en tiempo de inferencia; carga dinámica de `libax_{sys,interpreter,engine}.so` vía `dlopen`.
- No se documentan capacidades de tool calling, agentes, multimodalidad más allá de imagen a texto, ni multilingüismo más allá del inglés.

## Casos de uso
- Digitalización de recibos y facturas en dispositivo: sobre ICDAR2019-SROIE el modelo alcanza un CER de 0,217 y un WER de 0,333 en AX650N, con un CER de solo 0,00047 de deriva frente a FP32. Apto para lectores de recibos con pantalla Ethernet/NPU.
- Captura de matrículas o carteles en escena natural: ICDAR2013-OCR muestra CER de 0,084 a 0,096 con beam-4, adecuado para terminales que fotografían texto corto.
- Reconocimiento de notas manuscritas en kioscos o formularios: la variante `handwritten` obtiene CER de 0,0578 en IAM-line, útil en estaciones de captura que transcriben líneas manuscritas off-line.
- Validación de calidad OCR en pipelines industriales: el paquete permite ejecutar la misma línea de reconocimiento en un dispositivo de borde sin GPU, controlar latencia (128,83 ms encoder + 38,55 ms por paso decoder) y medir deriva cuantitativa (coseno de 0,99989), lo que facilita comparar con la referencia PyTorch.
- Aplicaciones de borde sin permisos de Python: al no requerir Python ni PyTorch, el binario ARM64 se integra en firmware o sistemas embebidos con glibc 2.35 (Ubuntu 22.04 sobre AX650N).
- Consulta de documentos en cámaras IP o dispositivos de campo: el encoder reutiliza su Cross-KV entre pasos, y el consumo total de CMM (~420 MiB) cabe en placas con 2 GiB de memoria.
- Prototipado en M4N-Dock / M.2 Accelerator Card AX650N: el binario y los `.axmodel` están listos para `ax_run_model` y para usarse con `libax_engine.so` sin compilación de SDK.

## Benchmarks y rendimiento
Resultados medidos por el autor en AX650N real frente a PyTorch FP32 en RTX 4090 (los valores CER/WER son frente a ground truth):

| Conjunto | Variante | Config | CER | WER | Exactitud de línea | Deriva CER vs FP32 |
|---|---|---:|---:|---:|---:|---:|
| ICDAR2019-SROIE-test (100) | printed | FP32 beam 1/4 | 0,21776 | 0,33333 | 60/100 | 0 |
| ICDAR2019-SROIE-test (100) | printed | AX650N beam 1/4 | 0,21719 | 0,33333 | 60/100 | 0,00047 |
| ICDAR2013-OCR-test (47) | printed | FP32 beam 1 / 4 | 0,10217 / 0,08978 | 0,38298 / 0,31915 | 35 / 36 de 47 | 0 |
| ICDAR2013-OCR-test (47) | printed | AX650N beam 1 / 4 | 0,09598 / 0,08359 | 0,38298 / 0,31915 | 35 / 36 de 47 | 0,00877 / 0,01183 |
| IAM-line-test (100) | handwritten | FP32 beam 1 / 4 | 0,05077 / 0,04772 | 0,13611 / 0,13233 | 35 / 37 de 100 | 0 |
| IAM-line-test (100) | handwritten | AX650N beam 1 / 4 | 0,05784 / 0,05784 | 0,14650 / 0,14934 | 37 / 37 de 100 | 0,04089 / 0,03615* |

*Aproximadamente 0,53 % de deriva pura de cuantización cuando se usan entradas bilineales equivalentes; la diferencia del 4 % del conjunto global atribuye el autor a diferencias de preprocesado (PIL antialias vs. bilineal en placa). En tareas de texto, coincidencia exacta de texto entre FP32 y AX650N: 99/100 en SROIE, 45-47/47 en ICDAR2013, 58-65/100 en IAM.

Rendimiento del modelo (AX650N, ax_run_model, NPU3):
- Encoder: 128,83 ms por imagen (196 subgrafos), 124,54 MiB CMM.
- Decoder B=1: 38,55 ms por paso (202 subgrafos), 264,33 MiB CMM.
- Decoder B=4: 41,28 ms por paso (10,32 ms por beam), 267,08 MiB CMM.
- Ahorro de Beam-4: +2,74 ms sobre Greedy por paso, sin multiplicar el coste del encoder.
- Encoder + Decoder B=1 completos: ~420 MiB de CMM.

## Requisitos de hardware
- NPU: AX650 / AX650N en modo mono NPU (NPU3), con `libax_sys.so`, `libax_interpreter.so` y `libax_engine.so` en `/soc/lib`; `libax_dsp.so` y firmware `/opt/data/dsp/` solo si se usa `--dsp`.
- Placas compatibles: AX650N DEMO Board, M4N-Dock (Axera Pi Pro / AX650N), M.2 Accelerator Card AX650N.
- Memoria: ~420 MiB de CMM con un juego completo Encoder + Decoder B=1; cabe en placas con 2 GiB o 4 GiB CMM.
- No requiere GPU; el modelo está empaquetado para NPU. Para ejecutar la variante original en GPU se necesitaría Hugging Face Transformers con el modelo `microsoft/trocr-base-*` sin cuantizar (no incluido en este repo).
- Ejecución: `bin/trocr` (AArch64 Linux, glibc 2.35, verificado en Ubuntu 22.04 con `Ax_Version V3.10.2`); `/opt/bin/ax_run_model` para pruebas; `libax_engine.so` para integración.
- Throughput orientativo: una imagen de una línea con 20 tokens aproximadamente tarda ~128,83 ms (encoder) + 20 × 38,55 ms = ~0,9 s, y el arranque en frío completo se midió en ~1,89 s.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Formato / plataforma | Licencia | Notas |
|---|---:|---|---|---|---|
| AXERA TrOCR-Base-AX650 | 333,92 M por variante | OCR imagen a texto (inglés) | `.axmodel`, NPU AX650/AX650N | MIT | Cuantización W8A16 validada vs FP32; repackaging de TrOCR |
| microsoft/trocr-base-printed | ~334 M | OCR impreso | PyTorch/Safetensors (Hugging Face) | MIT (según repo base) | Requiere GPU/CPU; diseño original del encoder-decoder |
| microsoft/trocr-base-handwritten | ~334 M | OCR manuscrito | PyTorch | MIT (según repo base) | Variante de manuscrito; requiere Transformers |
| Trivialmente comparable a Tesseract (no documento datos) | — | OCR | C++ clásico | Apache 2 | No incluido en la comparación por falta de datos cuantitativos en esta información |

La única comparativa sólida con datos es frente a las variantes PyTorch de TrOCR originales, dado que el rendimiento del paquete está medido contra la propia referencia FP32. Para modelos de distinta arquitectura no hay datos en la información disponible.

## Limitaciones y advertencias
- El modelo solo reconoce inglés (`en`); no soporta castellano ni otros alfabetos según la model card.
- Los benchmarks presentan una caída notable en el reconocimiento de líneas manuscritas (IAM: CER 0,058, exactitud de línea 37 %) y de escenas naturales (ICDAR2013: CER ~0,09 con beam-4), por lo que no es apto sin postprocesado para producción de alta precisión.
- La cuantización W8A16 introduce deriva medible: 0,00047 de CER en SROIE, ~0,011 de CER de deriva en ICDAR2013 con beam-4 y ~0,04 en IAM por diferencias de preprocesado; conviene validar con datos propios.
- En IAM, la deriva de ~4 % se atribuye a diferencias de preprocesado (antialias PIL frente a bilineal en placa), no solo a la cuantización. En aplicaciones con texto de ancho variable extremo (por ejemplo, 1917×128) la diferencia de escala puede degradar la salida.
- La cuantización no garantiza determinismo fuera de AX650N; el modelo solo se ha probado en esa plataforma con `Ax_Version V3.10.2`.
- El binario precompilado depende de glibc 2.35 (AArch64); en otras versiones puede ser incompatible y requerir recompilación desde `src/`.
- No se documentan riesgos específicos de sesgos lingüísticos, alucinación de texto o memorización, pero es un modelo OCR entrenado solo en inglés y para líneas recortadas: puede inventar caracteres en imágenes de baja calidad.
- Las restricciones de licencia son MIT, compatibles con uso comercial, pero debe conservarse el aviso de copyright del repositorio.
- No incluye la variante Multimodal del modelo; no soporta detección de líneas (layout), por lo que requiere recorte previo de líneas.

## Enlaces
- Hugging Face: https://huggingface.co/AXERA-TECH/TrOCR-Base-AX650
- Modelo base impreso: https://huggingface.co/microsoft/trocr-base-printed
- Modelo base manuscrito: https://huggingface.co/microsoft/trocr-base-handwritten
- Paper TrOCR (arXiv:2109.10282): https://arxiv.org/abs/2109.10282
- Wiki M4N-Dock (AX650N): https://wiki.sipeed.com/hardware/zh/maixIV/m4ndock/m4ndock.html
- M.2 Accelerator Card AX650N: https://docs.m5stack.com/zh_CN/ai_hardware/LLM-8850_Card
