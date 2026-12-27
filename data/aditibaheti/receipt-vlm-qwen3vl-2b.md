# Aditibaheti/receipt-vlm-qwen3vl-2b

## Resumen
`receipt-vlm-qwen3vl-2b` es un modelo de visión-lenguaje (VLM) desarrollado por Aditibaheti mediante ajuste fino con QLoRA sobre `Qwen/Qwen3-VL-2B-Instruct`. Su tarea es recibir la fotografía de un ticket o recibo y devolver su contenido estructurado como un único objeto JSON: artículos con nombre, cantidad, precio unitario y precio, complementos (add-ons), subtotal, servicio, impuestos, total, efectivo entregado, cambio y pago con tarjeta.

El modelo se entrena sobre las 800 imágenes de entrenamiento del conjunto `naver-clova-ix/cord-v2` y se evalúa sobre el test de CORD v2 y sobre SROIE. Con 2.000 millones de parámetros en el modelo base y un coste de inferencia de unos 118-127 tokens de salida, es relevante ahora como ejemplo de ajuste fino eficiente (QLoRA en una GPU T4 de Kaggle) que supera en F1 de campo a un Qwen3-VL-4B en modo zero-shot (0,863 frente a 0,712).

La arquitectura subyacente es un transformer multimodal de Qwen3-VL con 2.000 millones de parámetros, procesador de imagen propio (`Qwen3VLForConditionalGeneration`) y una ventana de contexto que no se detalla en la model card. El repositorio ocupa 4,3 GB e incluye el adaptador LoRA fusionado en la base fp16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3-VL (image-text-to-text) |
| Parametros totales | 2.000 millones (modelo base Qwen3-VL-2B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base ajustada en 4-bit NF4 con doble cuantizacion y calculo fp16; el checkpoint publicado en el repositorio esta fusionado en fp16. No se documentan GGUF ni otras cuantizaciones de despliegue |
| Idiomas soportados | No disponible (entrenado con recibos de CORD v2 en indonesio y alfabeto latino; no evaluado en otros idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); compatible con vLLM mediante API compatible con OpenAI |

## Arquitectura y entrenamiento
El modelo parte de `Qwen/Qwen3-VL-2B-Instruct`, un transformer multimodal con codificador de visión y merger de tokens visuales. El ajuste se realiza con QLoRA: base cuantizada en 4-bit NF4 con doble cuantización y cálculo fp16, rango LoRA 16, alpha 32 y dropout 0,05 aplicados a las proyecciones `q`, `k`, `v`, `o`, `gate`, `up` y `down` del modelo de lenguaje. El codificador de visión y el merger permanecen congelados.

El entrenamiento usa 3 épocas, tamaño de lote efectivo 16, tasa de aprendizaje 2e-4 con planificación coseno y una GPU T4 de Kaggle, calculando la pérdida únicamente sobre los tokens de la respuesta. El checkpoint publicado corresponde a la semilla 1, la mediana de tres semillas en validación; el adaptador (prefijo SHA-256 `dcadcc413ae033ed`) se incluye en `adapter/` y está fusionado en la base fp16 del repositorio. La resolución de servicio recomendada es de hasta 441.344 píxeles (unos 390 tokens visuales), aunque en el test las imágenes más grandes dieron una precisión ligeramente mayor.

## Capacidades
- Lectura de imágenes de recibos y extracción de contenido a JSON estructurado.
- Extracción de artículos con nombre, cantidad, precio unitario, precio total y complementos impresos bajo cada artículo.
- Extracción de importes globales: subtotal, servicio, impuestos, total, efectivo, cambio y pago con tarjeta.
- Copia literal de los valores tal como aparecen impresos (por ejemplo, "28,000") y omisión de los campos que no figuran en el recibo.
- Salida en un único objeto JSON parseable, con decodificación greedy y hasta 1.024 tokens nuevos.
- Ejecución mediante `transformers` (`Qwen3VLForConditionalGeneration`/`AutoProcessor`) y servicio vLLM con API compatible con OpenAI.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, audio ni modos de pensamiento; la model card no menciona etiquetas think.

## Casos de uso
- Digitalización de tickets para contabilidad y gastos: el modelo convierte la foto del recibo en JSON con artículos, impuestos y total, listo para volcar a un sistema ERP o a una hoja de cálculo.
- Automatización de notas de gastos corporativos: integrado en una aplicación móvil, el usuario fotografía el recibo y el backend valida las sumas con reglas aritméticas antes de registrarlo.
- Verificación de tickets en procesos de reembolso: la salida estructurada permite comparar el total declarado por el empleado con el extraído del documento.
- Auditoría de tickets de caja en comercio minorista: extracción masiva de importes y artículos para conciliación diaria de cierres de caja.
- Extracción de campos para formularios de gastos de viaje: el JSON alimenta los campos de subtotal, servicio, impuestos, total, efectivo y tarjeta sin intervención manual.
- Pipeline de validación con revisión humana: combinado con la capa de validación del proyecto (reglas aritméticas), el modelo envía los recibos dudosos a revisión; según la model card, esa capa detecta el 44 % de los recibos erróneos con un 96 % de precisión en el test.
- Demostración interactiva y prototipado: disponible en un Space de Hugging Face para probar la extracción con la instrucción fija `Extract the contents of this receipt as JSON.`

## Benchmarks y rendimiento

| Sistema (CORD v2 test, 100 recibos) | F1 | Exact match % | No parseables % | Tokens de salida |
|---|---|---|---|---|
| Qwen3-VL-2B zero-shot, JSON (B0) | 0,451 | 0,0 | 2,0 | 404 |
| Qwen3-VL-2B zero-shot, TOON | 0,515 | 2,0 | 35,0 | 241 |
| PaddleOCR texto -> Qwen3-VL-2B (B2) | 0,364 | 0,0 | 3,0 | 413 |
| Qwen3-VL-4B zero-shot (B1) | 0,712 | 5,0 | 0,0 | 209 |
| Fine-tuned 2B, JSON (QLoRA, media de 3 semillas, 0,852-0,876) | 0,863 | 43,7 | 1,0 | 118 |
| Fine-tuned 2B, TOON (semilla 0) | 0,833 | 36,0 | 5,0 | 120 |
| Modelo servido (semilla 1) a resolución de servicio R4 (unos 388 tokens visuales) | 0,802 | 39,0 | 1,0 | 127 |

En SROIE (347 recibos de test, cuatro campos), el ajuste fino obtiene 0,898 frente a 0,814 en zero-shot, una mejora de +8,4 [+7,0; +9,9] puntos. Las tres semillas del ajuste difieren en unos 2,4 puntos de F1 en test; el checkpoint publicado (semilla 1) obtiene 0,852 a la resolución de entrenamiento y 0,802 a la resolución de servicio.

## Requisitos de hardware
- El modelo base tiene 2.000 millones de parámetros y el repositorio ocupa 4,3 GB en fp16; la model card no desglosa el tamaño de los pesos por componente. No se infiere VRAM a partir del recuento de parámetros.
- El ajuste se realizó con QLoRA en una GPU T4 de Kaggle, por lo que el entrenamiento cabe en una GPU consumer de gama media con 16 GB.
- La inferencia en fp16 en GPU requiere capacidad suficiente para los pesos del checkpoint de 4,3 GB más el estado de la clave-valor; la model card no publica la VRAM exacta necesaria.
- Opciones de despliegue documentadas: `transformers` con `Qwen3VLForConditionalGeneration` y `AutoProcessor`, y vLLM (`vllm serve Aditibaheti/receipt-vlm-qwen3vl-2b`) con API compatible con OpenAI.
- Latencia y throughput: no disponibles.
- El servicio usa decodificación greedy y hasta 1.024 tokens nuevos; la salida típica medida es de 118-127 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 en CORD v2 test | Exact match % | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Aditibaheti/receipt-vlm-qwen3vl-2b` (ajustado) | 2.000 millones | No disponible | 0,863 (media 3 semillas); 0,802 en resolución de servicio | 43,7 / 39,0 | Apache 2.0 | Hugging Face |
| Qwen3-VL-2B-Instruct zero-shot (JSON) | 2.000 millones | No disponible | 0,451 | 0,0 | Apache 2.0 (base) | Hugging Face |
| Qwen3-VL-4B-Instruct zero-shot | 4.000 millones | No disponible | 0,712 | 5,0 | Apache 2.0 (base) | Hugging Face |
| PaddleOCR texto -> Qwen3-VL-2B | 2.000 millones + OCR | No disponible | 0,364 | 0,0 | No disponible | Pipeline en el proyecto |

## Limitaciones y advertencias
- Entrenado solo con CORD v2 (recibos indonesios en alfabeto latino); no se ha evaluado en otros idiomas ni en diseños de factura distintos.
- Los campos más débiles son los complementos impresos bajo cada artículo, y son los más afectados por la baja resolución.
- El modelo puede omitir o inventar campos sin que las sumas dejen de cuadrar; es necesario validar la salida con reglas aritméticas antes de usarla en producción.
- La capa de validación del proyecto detecta el 44 % de los recibos erróneos con un 96 % de precisión en el test, y deriva los dudosos a revisión.
- La evaluación se realiza sobre solo 100 recibos de test en CORD v2, por lo que los intervalos de confianza son de varios puntos de ancho.
- El checkpoint publicado corresponde a una única semilla; las tres semillas difieren en unos 2,4 puntos de F1.
- El modelo exige la instrucción exacta `Extract the contents of this receipt as JSON.` para el uso previsto; no se documenta comportamiento con otras instrucciones.
- Licencia Apache 2.0, la misma del modelo base; los datos de entrenamiento son CORD v2 con licencia CC BY 4.0.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Aditibaheti/receipt-vlm-qwen3vl-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Repositorio de código, evaluación y resultados: https://github.com/bahetiaditi/receipt_vlm
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Aditibaheti/receipt-vlm-demo
- Conjunto de datos CORD v2: https://huggingface.co/datasets/naver-clova-ix/cord-v2
