# asterxlabs/asternet-vietnamese-ocr

## Resumen

AsterNet es un motor de reconocimiento óptico de caracteres (OCR) neuronal no autorregresivo desarrollado por AsterXLabs, especializado en tipografía vietnamita y orientado a documentos administrativos (CCCD, pasaportes, licencias), facturas financieras y capturas móviles en escena. A diferencia de los OCR basados en transformers generativos que decodifican token a token, AsterNet emplea una arquitectura CTC end-to-end que produce la secuencia completa en una sola pasada, lo que reduce drásticamente la latencia.

El modelo tiene 10,65 millones de parámetros y un checkpoint de 40,78 MB, lo que lo sitúa en la categoría de edge AI: puede ejecutarse en CPU con latencias de 60,2 ms por línea en un Intel Core i7-13700H y 28,4 ms en un Apple M3/M4 Pro. Su vocabulario de salida cubre 227 clases, suficiente para el repertorio de caracteres y diacríticos del vietnamita en Unicode NFC.

La relevancia actual reside en su combinación de precisión (CER del 3,45% y exact match del 86,0% según la model card) con un tamaño 70% menor que VietOCR (145 MB), además de incluir un motor de auto-polaridad que maneja texto invertido y un rescorer lingüístico neuro-simbólico para coherencia de palabras compuestas. La licencia MIT facilita su integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida CNN + BiLSTM + Multi-Head Self-Attention con cabeza CTC (no autorregresiva) |
| Parametros totales | 10.649.106 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa tiras de imagen de 32 x W x 3; longitud variable por línea) |
| Tipos de cuantizacion | no disponible (checkpoint de 40,78 MB; exportación ONNX disponible) |
| Idiomas soportados | vietnamita (vi), inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (checkpoint), ONNX |

## Arquitectura y entrenamiento

AsterNet combina un stem de alta frecuencia (HP-Stem) con un filtro Laplaciano aprendible que preserva diacríticos de 1-2 píxeles (ă, â, ơ, ư) antes del pooling, un backbone MobileNetV3 con bloques invertidos y Squeeze-and-Excitation (2,53 M parámetros) para suprimir ruido de fondo y marcas de agua, un modelador de secuencia BiLSTM de 2 capas con 256 dimensiones ocultas (3,15 M parámetros), una fusión por self-attention multi-cabeza de 4 cabezas (4,21 M parámetros) para coherencia de palabras compuestas, y una cabeza CTC lineal que proyecta a 227 clases. Se añaden cabezas auxiliares multi-tarea para tonos y diacríticos (646.894 parámetros) que supervisan el aprendizaje de representaciones.

El modelo incluye un motor de auto-polaridad basado en contraste que detecta texto claro sobre fondo oscuro mediante percentiles (P90, P10) y mediana del borde, invirtiendo la imagen cuando es necesario. Tras la decodificación CTC se aplica un rescorer lingüístico neuro-simbólico basado en fonología y n-gramas. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO; la model card menciona evaluación sobre el National Vietnamese Benchmark Suite (vi_00 / InkData) pero no detalla el corpus de entrenamiento.

## Capacidades

- Reconocimiento de texto vietnamita impreso y en escena, con salida en Unicode NFC.
- Reconocimiento de texto en inglés (segundo idioma declarado).
- Procesamiento de documentos administrativos: CCCD, pasaportes, licencias.
- Procesamiento de facturas financieras y documentos con marcas de agua o ruido de escaneo.
- Manejo de texto invertido (blanco sobre negro, modo oscuro, marcas de tiempo de cámara) mediante auto-polaridad.
- Decodificación no autorregresiva en una sola pasada, con latencia baja en CPU.
- Exportación a ONNX para despliegue en entornos sin PyTorch.
- No se menciona soporte de tool calling, function calling, agentes ni razonamiento multi-paso; es un modelo exclusivamente image-to-text.

## Casos de uso

- Digitalización de CCCD y pasaportes en ventanillas administrativas: el modelo procesa tiras de texto de documentos de identidad vietnamitas con preservación de diacríticos, adecuado por su CER del 3,45% y su vocabulario de 227 clases.
- Lectura de facturas y tickets en sistemas contables: el backbone con SE-Gating suprime marcas de agua y texturas de fondo, y el rescorer n-grama corrige palabras compuestas financieras.
- OCR en dispositivos móviles sin GPU: con 28,4 ms por línea en Apple M3/M4 y 60,2 ms en Intel i7-13700H, es viable para capturas de cámara en tiempo real en apps de campo.
- Procesamiento por lotes en servidores CPU: el throughput de 16,6 FPS en un solo hilo x86 permite pipelines de digitalización masiva sin coste de GPU.
- Extracción de texto de capturas en modo oscuro o con texto invertido: el motor de auto-polaridad invierte automáticamente la imagen cuando detecta contraste negativo, evitando fallos típicos de decodificadores CTC.
- Integración en sistemas de gestión documental con requisitos de licencia permisiva: la licencia MIT permite uso comercial y modificación sin restricciones de copyleft.
- Despliegue en edge devices mediante ONNX Runtime: el checkpoint de 40,78 MB y la exportación ONNX facilitan la ejecución en entornos embebidos.

## Benchmarks y rendimiento

Datos declarados en la model card (evaluación sobre 100 líneas representativas del National Vietnamese Benchmark Suite, vi_00 / InkData):

| Metrica | Valor |
|---|---|
| Exact Match | 86,0% |
| CER | 3,45% |
| WER | no disponible |
| Latencia CPU (Intel Core i7-13700H, 1 hilo) | 60,2 ms / línea |
| Throughput CPU (Intel Core i7-13700H, 1 hilo) | 16,6 FPS |
| Latencia Apple M3/M4 Pro (4 hilos) | 28,4 ms / línea |
| Throughput Apple M3/M4 Pro (4 hilos) | 35,2 FPS |
| Latencia Apple M1/M2 (4 hilos) | 34,8 ms / línea |
| Throughput Apple M1/M2 (4 hilos) | 28,7 FPS |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K no aplican a un modelo OCR) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; el checkpoint es de 40,78 MB, por lo que en GPU ocuparía una fracción mínima de memoria (no se especifica cifra exacta).
- GPU recomendadas: no se especifican; el modelo está optimizado para CPU. Cualquier GPU consumer moderna puede ejecutarlo sobradamente.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) e incluso en CPU de portátil.
- Opciones de despliegue: PyTorch nativo y ONNX Runtime (exportación ONNX incluida). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 60,2 ms/línea y 16,6 FPS en Intel i7-13700H a 1 hilo; 28,4 ms/línea y 35,2 FPS en Apple M3/M4 Pro a 4 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano checkpoint | Contexto / entrada | CER | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AsterNet (este modelo) | 10,65 M | 40,78 MB | Tira 32 x W x 3 | 3,45% | MIT | Hugging Face, ONNX |
| VietOCR | no disponible | 145 MB | no disponible | no disponible | no disponible | Hugging Face |
| Otros OCR vietnamitas | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card únicamente compara el tamaño del checkpoint con VietOCR (70% menor), sin aportar datos de precisión ni latencia de VietOCR. No se dispone de información suficiente para comparar con alternativas como PaddleOCR o Tesseract en vietnamita.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al estar especializado en vietnamita, el rendimiento en otros idiomas distintos del inglés puede degradarse.
- Riesgo de alucinación: al ser un modelo CTC no generativo, el riesgo de texto inventado es bajo, pero el rescorer lingüístico neuro-simbólico podría introducir correcciones incorrectas en palabras fuera de su vocabulario n-grama.
- Limitaciones de contexto o idioma: solo vietnamita e inglés; no se especifica el rango de longitud de línea soportado ni el comportamiento con imágenes de muy baja resolución.
- Restricciones de licencia: licencia MIT, sin restricciones para uso comercial; se recomienda mantener el aviso de copyright.
- Caveats para producción: los benchmarks se declaran sobre 100 líneas de un único conjunto (vi_00 / InkData), muestra pequeña que puede no representar dominios diversos; no se publican datos de entrenamiento ni de validación cruzada; la fecha de creación indicada (2026-10-24) es futura respecto a la fecha actual, lo que conviene verificar.
- No se especifican requisitos de preprocesado más allá de la normalización de contraste y la tira de entrada 32 x W x 3.

## Enlaces

- Hugging Face: https://huggingface.co/asterxlabs/asternet-vietnamese-ocr
- Página oficial del producto: https://asterxlabs.com/products/4-asternet-mo-hinh-ai-nhan-dang-van-ban-tieng-viet
- Homepage: https://asterxlabs.com
- Licencia MIT: https://opensource.org/licenses/MIT
