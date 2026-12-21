# arbo-team/plat-id-ppocrv6-small

## Resumen

`plat-id-ppocrv6-small` es un modelo de reconocimiento óptico de caracteres (OCR) especializado en matrículas de vehículos de Indonesia (ANPR, *Automatic Number Plate Recognition*), desarrollado por el equipo `arbo-team`. Se trata de un ajuste fino del módulo de reconocimiento de PP-OCRv6 Small, exportado a ONNX en FP32 con un tamaño aproximado de 10-12 MB, pensado para inferencia offline en dispositivos de borde.

El modelo resuelve un problema concreto del contexto indonesio: las matrículas incluyen una fecha de caducidad inferior (`MM · YY`) que debe ignorarse para devolver únicamente la cadena de la matrícula. Además, cubre las seis variantes cromáticas del país (blanca, negra, amarilla, roja y las dos con franja azul para vehículos eléctricos) e incorpora un post-procesador sensible a la posición para corregir confusiones típicas de CTC (`0/O`, `1/I`, `5/S`, `8/B`).

Su relevancia radica en la combinación de tamaño reducido, licencia Apache 2.0 y latencia de milisegundos en CPU, lo que permite desplegarlo en Raspberry Pi, Jetson o navegador vía WASM sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PP-OCRv6 Small (`PPLCNetV4` + `lightsvtr` + `CTC`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo OCR, no lingüístico) |
| Tipos de cuantizacion | FP32 ONNX (sin cuantización INT8, descartada por degradación de precisión CTC) |
| Idiomas soportados | indonesio (`id`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP32, ~12,11 MB) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura de reconocimiento de PP-OCRv6 Small, compuesta por el backbone `PPLCNetV4`, un módulo `lightsvtr` y una cabeza CTC para la decodificación de secuencias de caracteres. La entrada es una imagen de forma `[1, 3, 48, 256]` en formato BGR, redimensionada directamente y normalizada al rango `[-1, 1]`. El diccionario consta de 36 caracteres (`0-9`, `A-Z`) más el espacio y el token en blanco de CTC.

El ajuste fino se realizó sobre 14.500 matrículas sintéticas indonesias durante 12 épocas con precisión mixta AMP FP16, cubriendo las seis variantes cromáticas del país. No se dispone de información sobre el dataset base de PP-OCRv6 ni sobre el uso de RLHF o DPO (no aplicables a un modelo OCR). La innovación destacable es el post-procesador `postprocess_plat.py`, que aplica reglas gramaticales de las matrículas indonesias para corregir confusiones posicionales de caracteres, y la decisión de mantener FP32 para evitar la pérdida de precisión que introduce la cuantización INT8 en cabezas CTC.

## Capacidades

- Reconocimiento de matrículas indonesias en las seis variantes: blanca (particular nueva), negra (particular antigua), amarilla (pública/comercial), roja (gubernamental) y las dos con franja azul para vehículos eléctricos.
- Eliminación automática de la fecha de caducidad inferior (`MM · YY`), devolviendo solo la cadena limpia de la matrícula (por ejemplo, `B 1234 XYZ`).
- Post-procesado sensible a la posición que corrige confusiones `0/O`, `1/I`, `5/S`, `8/B` según la gramática de las matrículas indonesias.
- Inferencia offline en CPU, Raspberry Pi, Jetson y navegador mediante WASM.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá de la lectura de imagen de matrícula.

## Casos de uso

- Control de acceso en parkings y garajes: el modelo procesa la imagen de la matrícula captada por la cámara y devuelve la cadena normalizada en ~5 ms en CPU, permitiendo validar la entrada contra una lista de vehículos autorizados en tiempo real sin conexión.
- Peajes y vías de pago automático: con latencia P95 de 5,80 ms en CPU, puede ejecutarse en el propio dispositivo de la cabina y gestionar el cobro por matrícula aunque se pierda la conectividad.
- Vigilancia de flotas y logística: integrado en cámaras de borde (Jetson o Raspberry Pi), registra la matrícula de cada vehículo que entra o sale de una nave, con soporte para matrículas amarillas de vehículos comerciales.
- Aplicaciones móviles o web de verificación de matrículas: al exportarse a ONNX y ejecutarse en WASM, puede embeberse en el navegador para que un agente de tráfico o un ciudadano compruebe una matrícula desde una foto sin enviar datos a la nube.
- Digitalización de registros de aparcamiento o multas: procesa lotes de fotografías de matrículas para extraer la cadena limpia y alimentar una base de datos, aprovechando que el modelo ignora la fecha de caducidad.
- Sistemas de control de vehículos eléctricos: las variantes con franja azul tienen un 100 % de coincidencia exacta en la validación, lo que lo hace adecuado para flotas eléctricas o puntos de recarga que necesitan identificar el vehículo.
- Detección de matrículas gubernamentales o de servicio público en auditorías: las variantes roja y amarilla se reconocen con un 96,4 % y un 89,6 % de coincidencia exacta respectivamente en el conjunto de validación.

## Benchmarks y rendimiento

Resultados medidos en el conjunto de validación de 500 matrículas sintéticas indonesias disjuntas, en ONNX FP32 sobre CPU:

| Categoría de matrícula | Muestras | Coincidencia exacta |
|---|---:|---:|
| Blanca (particular nueva) | 230 | 97,4 % (224/230) |
| Negra (particular antigua) | 172 | 96,5 % (166/172) |
| Amarilla (pública/comercial) | 48 | 89,6 % (43/48) |
| Roja (gubernamental) | 28 | 96,4 % (27/28) |
| Blanca + franja azul (EV) | 18 | 100,0 % (18/18) |
| Negra + franja azul (EV) | 4 | 100,0 % (4/4) |
| **Total** | **500** | **96,4 % (482/500)** |

Latencia media en CPU con ONNX Runtime: 5,09 ms por matrícula (P95 de 5,80 ms). Se reportan además comprobaciones zero-shot sobre recortes reales de Wikimedia Commons con coincidencia exacta en los cinco tipos de color (roja, amarilla, blanca, blanca con franja azul y negra). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a un modelo OCR.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está pensado para CPU. El archivo ONNX ocupa 12,11 MB en FP32.
- GPU recomendadas: no requiere GPU; funciona en CPU, Raspberry Pi, Jetson y navegador (WASM).
- Cabe en cualquier GPU consumer y en dispositivos de borde sin aceleración dedicada.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider u otros proveedores), integración en pipelines con OpenCV para el preprocesado y el script `postprocess_plat.py` para el post-procesado.
- Latencia y throughput estimados: 5,09 ms por matrícula de media y 5,80 ms en P95 en CPU con ONNX Runtime, lo que equivale a unas 196 matrículas por segundo en un solo hilo.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `plat-id-ppocrv6-small` | OCR/ANPR indonesio (PP-OCRv6 Small) | ~12 MB (ONNX FP32) | no aplica | 96,4 % exact match en 500 sintéticas | Apache 2.0 | Hugging Face |
| PP-OCRv6 Small (rec) genérico | OCR general | no disponible | no aplica | no disponible | Apache 2.0 (según PaddleOCR) | Repositorio PaddleOCR |
| PaddleOCR rec genérico | OCR multilingüe | no disponible | no aplica | no disponible | Apache 2.0 | Repositorio PaddleOCR |
| Modelos ANPR comerciales | ANPR propietario | no disponible | no aplica | no disponible | Propietaria | Servicios comerciales |

No se dispone de datos públicos de benchmarks de modelos ANPR comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente con matrículas indonesias; no reconoce matrículas de otros países ni formatos ajenos a la gramática indonesia.
- El rendimiento se ha medido sobre datos sintéticos (500 muestras) y comprobaciones zero-shot puntuales; la precisión en condiciones reales de iluminación, ángulo o desgaste puede ser inferior.
- La categoría amarilla (pública/comercial) presenta la coincidencia exacta más baja (89,6 %), por lo que conviene revisar manualmente esos casos en producción.
- El modelo no incluye detección de matrícula: espera un recorte ya localizado de la matrícula; es necesario un detector previo en el pipeline.
- El post-procesador `postprocess_plat.py` aplica reglas heurísticas de la gramática indonesia; puede corregir mal en casos límite o matrículas no estándar.
- La cuantización INT8 no se recomienda porque degrada la precisión de la cabeza CTC; el despliegue debe mantener FP32.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; no se han documentado restricciones adicionales.
- Riesgo de alucinación de caracteres en imágenes de baja calidad, típico de modelos CTC; se recomienda validar la salida con umbrales de confianza.

## Enlaces

- Hugging Face: https://huggingface.co/arbo-team/plat-id-ppocrv6-small
- Repositorio PaddleOCR (base de PP-OCRv6): https://github.com/PaddlePaddle/PaddleOCR
- ONNX Runtime: https://onnxruntime.ai/
