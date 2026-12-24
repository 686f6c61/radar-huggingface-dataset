# Aditibaheti/receipt-vlm-qwen3vl-2b

## Resumen
`Aditibaheti/receipt-vlm-qwen3vl-2b` es un modelo de vision-lenguaje especializado en extraccion estructurada de recibos, publicado por el usuario Aditibaheti (proyecto personal con codigo en GitHub). Parte de `Qwen/Qwen3-VL-2B-Instruct` y ha sido ajustado mediante QLoRA sobre las 800 imagenes de entrenamiento del dataset CORD v2 de Clova AI. La salida esperada es un unico objeto JSON con articulos (nombre, cantidad, precio unitario, precio y extras), subtotal, servicio, impuestos, total, efectivo, cambio y tarjeta.

El modelo aporta una mejora sustancial frente a la alternativa sin ajuste: 89.5 de F1 micro por campo frente a 47.8 del Qwen3-VL-2B zero-shot y 74.6 del Qwen3-VL-4B zero-shot en el split de validacion de CORD v2 (100 recibos), con exactitud de recibo completo del 56.0 % frente a 0.0 % y 8.0 % respectivamente. Tambien reduce la longitud media de salida a 108.6 tokens (frente a 194,4-395,1), lo que abarata la inferencia.

Es relevante para desarrolladores que necesitan un extractor de tickets pequeno y desplegable en hardware modesto, con la advertencia de que el dominio de entrenamiento es estrecho (recibos indonesios en escritura latina) y que la licencia Apache 2.0 heredada del modelo base permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (familia Qwen3-VL, clase `Qwen3VLForConditionalGeneration`) |
| Parametros totales | Modelo base de 2B (no se declara recuento detallado; el autor advierte de que el conteo de parametros del repo no esta verificado) |
| Parametros activos | No disponible (no es un MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Base entrenada en 4-bit NF4 con doble cuantizacion; checkpoint publicado en fp16. No se publican variantes GGUF ni AWQ declaradas |
| Idiomas soportados | No disponible (datos de entrenamiento: recibos indonesios en escritura latina) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); adaptador LoRA incluido en `adapter/` |

## Arquitectura y entrenamiento
El modelo es un ajuste QLoRA sobre `Qwen3-VL-2B-Instruct`, un modelo multimodal de la familia Qwen3-VL en el que el encoder de vision y el merger estan congelados. El adaptador LoRA se aplica solo sobre las proyecciones del modelo de lenguaje (q, k, v, o, gate, up y down), con rango 16, alpha 32 y dropout 0.05, sobre una base cuantizada en 4-bit NF4 con doble cuantizacion y calculo en fp16.

El entrenamiento se realizo durante 3 epocas con batch efectivo de 16, learning rate 2e-4 con decaimiento coseno y funcion de perdida aplicada unicamente a los tokens de respuesta, ejecutado en una GPU T4 de Kaggle. El conjunto es CORD v2 (mas etiquetas y splits en el repositorio de Cola AI), en concreto las 800 imagenes de entrenamiento. El checkpoint publicado corresponde a la semilla 1, mediana de tres semillas evaluadas en validacion (rango 88.7-90.3 de F1, media 89.5), con el adaptador fusionado en el modelo en fp16. Segun el autor, el modelo fusionado y el adaptador servido sobre la base puntuan igual (89.5) en el conjunto de validacion.

## Capacidades
- Extraccion de campos de recibos a JSON estructurado a partir de una imagen.
- Generacion de articulos con nombre, cantidad, precio unitario, precio y extras, ademas de subtotal, servicio, impuesto, total, efectivo, cambio y medio de pago con tarjeta.
- Respuesta a una instruccion fija: "Extract the contents of this receipt as JSON."
- Copia los valores tal como aparecen impresos (por ejemplo, "28,000") y omite los campos ausentes en el documento.
- Generacion en modo greedy con hasta 1.024 tokens nuevos, con salida compacta (media de 108.6 tokens).
- Compatible con `transformers` y con `vLLM` a traves de API OpenAI-compatible.
- No hay indicios de soporte declarado de tool calling, agentes o modo thinking especifico para este ajuste.

## Casos de uso
- Digitalizacion de tickets en comercios de Indonesia: el modelo convierte la foto de un recibo en JSON con total y desglose de articulos, util para sistemas de contabilidad que necesitan el detalle de compra sin escritura manual.
- Automatizacion de gastos y reembolsos: la salida JSON con total, metodo de pago (efectivo/tarjeta) y cambio encaja con flujos de notas de gastos por empleado, siempre que se valide la aritmetica antes de aceptar el registro.
- Procesamiento por lotes en backend economicamente contenido: con 108.6 tokens de salida en media y un modelo de 2B, es viable procesar grandes volumenes de fotos de recibos en GPU consumer o T4 en lugar de un modelo 7B-72B.
- Extraccion integrada en aplicaciones moviles o edge: el modelo fusionado de 2B en 4-bit puede ejecutarse con `transformers` y cuantizacion, adecuado para apps de gestion de gastos con procesamiento en el dispositivo.
- Control de caja y conciliacion en tiendas: comprobar que subtotal + servicio + impuesto coincide con el total impreso, y que efectivo + cambio concuerdan con el total, usando la salida estructurada como entrada de reglas de validacion.
- Sistema de revision asistida: combinando el modelo con una capa de validacion aritmetica (como la descrita en el proyecto del autor) que enruta los recibos dudosos a revision humana, para flujos de back office con tasa de error controlada.
- Servicio de extraccion via API: despliegue con `vllm serve` exponiendo un endpoint OpenAI-compatible para clientes que envian imagenes y reciben JSON, con el prompt fijo y decodificacion greedy.
- Prototipado y evaluacion de pipelines de document understanding: como referencia reproducible en investigacion sobre ajuste de VLMs para extraction de documentos.

## Benchmarks y rendimiento
Resultados en validacion de CORD v2 (100 recibos), con F1 micro por campo usando emparejamiento hungaro en line items, exact match del recibo completo y media de tokens de salida:

| Sistema | F1 % | Exact % | Tokens de salida |
|---|---|---|---|
| Qwen3-VL-2B zero-shot | 47.8 | 0.0 | 377.7 |
| OCR (PaddleOCR) + Qwen3-VL-2B | 37.9 | 0.0 | 395.1 |
| Qwen3-VL-4B zero-shot | 74.6 | 8.0 | 194.4 |
| Este modelo (fusionado) | 89.5 | 56.0 | 108.6 |

Notas: las tres semillas de este ajuste puntuan entre 88.7 y 90.3 de F1 (media 89.5); el modelo fusionado obtiene 89.5 frente a 89.5 del adaptador sobre la misma base. Los resultados del split de test estaban pendientes en la model card.

## Requisitos de hardware
- VRAM estimada para inferencia: el repo ocupa 4.3 GB en safetensors; en fp16 se espera alrededor de 4-5 GB de peso. Con cuantizacion 4-bit (NF4) el uso baja a aproximadamente 1.5-2 GB de pesos, mas overhead de activaciones y procesador de vision. El autor no publica medidas de VRAM; estas cifras son estimaciones basadas en el tamano del repo y, segun el aviso de Hugging Face, no deben inferirse del recuento de parametros no verificado.
- GPU recomendadas: cualquier GPU con al menos 8-16 GB (RTX 3060 12 GB, RTX 4070, RTX 4090) para fp16; en T4 (16 GB) el autor realizo el entrenamiento QLoRA, lo que indica compatibilidad para ajuste con cuantizacion. Para mayor throughput, L40S, A100 o H100.
- GPU consumer: si cabe en GPUs de 8-12 GB en fp16 o en 4-bit; con cuantizacion adicional es posible en GPUs de 8 GB. No hay datos oficiales de cuantizaciones publicadas (GGUF/AWQ no listadas).
- Despliegue: `transformers` (con AutoProcessor y `Qwen3VLForConditionalGeneration`), `vLLM` mediante `vllm serve` (API OpenAI-compatible). No se menciona soporte especifico en llama.cpp, Ollama o TGI, aunque al ser safetensors y arquitectura Qwen3-VL puede convertirse a GGUF si la herramienta lo soporta; no confirmado por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No se han publicado comparativas oficiales frente a otros modelos especializados en recibos. La unica comparacion disponible es la tabla de resultados anterior frente a configuraciones del mismo Qwen3-VL y a OCR más VLM:

| Modelo/configuracion | Parametros | Contexto | F1 validacion CORD v2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-2B-Instruct zero-shot | ~2B | No disponible | 47.8 | Apache 2.0 | Hugging Face |
| PaddleOCR + Qwen3-VL-2B | OCR + ~2B | No disponible | 37.9 | Dependencia de PaddleOCR y Qwen3-VL | Open source |
| Qwen3-VL-4B-Instruct zero-shot | ~4B | No disponible | 74.6 | Apache 2.0 | Hugging Face |
| Aditibaheti/receipt-vlm-qwen3vl-2b | ~2B | No disponible | 89.5 | Apache 2.0 | Hugging Face, 0 descargas en el momento de la consulta |

## Limitaciones y advertencias
- Dominio muy estrecho: solo ha sido entrenado con CORD v2 (recibos de Indonesia en escritura latina). No se garantiza el rendimiento con tickets de otros paises, idiomas, formatos o monedas.
- Los extras impresos bajo un articulo son los campos donde el modelo tiene peor rendimiento, segun el propio autor.
- Riesgo de alucinacion: aunque el entrenamiento fuerza una salida estructurada, los valores pueden ser inexactos; el autor recomienda validar con reglas aritmeticas antes de usar el resultado y enrutar los recibos dudosos a revision humana.
- la salida copia los valores como aparecen impresos (por ejemplo, "28,000"), por lo que los consumidores del JSON deben parsear el formato de numeros y separadores de miles.
- Requiere el prompt exacto "Extract the contents of this receipt as JSON." y decodificacion greedy; desviarse de esa instruccion o usar muestreo puede degradar la calidad.
- Contexto maximo, idiomas oficiales y cuantizaciones soportadas no estan documentados en la informacion disponible.
- Modelo recien publicado (creado y actualizado el 2026-12-24), con 0 descargas y 0 likes en el momento de la consulta: no tiene adopcion ni validacion de terceros.
- Resultados en el split de test pendientes; las cifras actuales son solo de validacion (100 recibos).
- Licencia Apache 2.0 en el modelo; los datos de entrenamiento CORD v2 son CC BY 4.0 (Clova AI), lo que exige atribuir el dataset original al distribuir o publicar derivados segun las CLAVES locales de esa licencia.

## Enlaces
- Hugging Face: https://huggingface.co/Aditibaheti/receipt-vlm-qwen3vl-2b
- Codigo, logs de entrenamiento y evaluacion: https://github.com/bahetiaditi/receipt_vlm
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Dataset CORD v2: https://huggingface.co/datasets/naver-clova-ix/cord-v2
