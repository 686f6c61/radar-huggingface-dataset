# ambuj1/receipt-reader-0.6b-frugl

## Resumen
`receipt-reader-0.6b-frugl` es un ajuste fino (fine-tuning) del modelo `Qwen/Qwen3-0.6B` especializado en extraer ítems, cantidades, precios y total de tickets de compra a partir de texto ya digitalizado (por OCR o escáner). Lo publica el usuario `ambuj1` el 25 de diciembre de 2026 y emplea el framework `frugl` para el entrenamiento y el servicio.

El modelo transforma una lista de líneas de ticket en un formato estructurado de tres campos separados por `|` (cantidad, nombre, precio) más una última línea `total | importe`. Con solo 596 millones de parámetros y un archivo cuantizado de 1,2 GB, se ejecuta en equipos de consumo (el autor reporta ~1 segundo por ticket en un MacBook Air) y sirve para automatizar gastos sin enviar documentos a APIs de terceros.

Su relevancia es práctica: el autor evalúa el ajuste en 187 tickets nunca vistos de CORD v2 y obtiene un 82% de respuestas totalmente correctas frente al 1% del modelo base sin ajustar, igualando el resultado de un modelo MoE de 35 mil millones de parámetros activados. El repo pesa 2,4 GB e incluye pesos en `safetensors` y `GGUF` (f16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 596.049.920 (metadatos Hub); el autor indica "0.6 billion weights" |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF F16 (archivo `receipt-reader-0.6b-f16.gguf`); otras cuantizaciones no disponibles |
| Idiomas soportados | Inglés (en) e indonesio (id); entrenado con tickets de Indonesia |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento
Modelo base: `Qwen/Qwen3-0.6B`, un transformer decoder-only denso de 596 millones de parámetros (todos los pesos activos en cada paso). El ajuste se realiza sobre el texto de los tickets, no sobre imágenes: la entrada es la salida de un OCR o escáner en líneas.

Entrenamiento: 600 tickets del dataset `naver-clova-ix/cord-v2`, LoRA de rango 16, 1.500 pasos durante 47 minutos en una única GPU T4 con frugl 0.5.7. El adaptador se fusiona en los pesos finales. El autor indica que eliminó copias cercanas de los tickets de test del conjunto de entrenamiento, aunque una misma tienda puede aparecer en ambos. El formato de salida entrenado es `cantidad | nombre | precio` por ítem y `total | importe` en la última línea. No se especifican técnicas de RLHF, DPO ni decodificación especulativa.

## Capacidades
- Extracción estructurada de tickets: una línea por ítem con `cantidad | nombre | precio` y una línea final `total | importe`.
- Razonamiento numérico simple sobre los importes del ticket (suma de subtotal, aplicado de impuestos y descuentos para obtener el total).
- Uso mediante chat conversacional (pipeline de `transformers` o endpoint compatible con OpenAI a través de `frugl serve`).
- Soporte de instrumentación para fine-tuning propio (`frugl new` con datasets en CSV con columnas de texto y campos objetivo).
- Ejecución local vía Ollama con `Modelfile` incluido.
- Idiomas: inglés e indonesio, orientado al vocabulario de tickets de Indonesia.
- Sin capacidad multimodada: no procesa imágenes directamente, requiere OCR previo.

## Casos de uso
- Gestión de gastos de viaje en PYMES: un empleado fotografía el ticket, el OCR genera texto y el modelo produce una lista normalizada que se vuelca a una hoja de cálculo o ERP; el modelo local evita enviar justificantes a APIs externas.
- Automatización de contabilidad en pequeñas cadenas de restauración en Indonesia: se ingieren los tickets del día por lote y se agregan los importes por tienda y fecha sin depender de servicios de terceros.
- Conciliación de caja registradora: se pasa el texto del ticket de cierre y se compara el total extraído con el arqueo de efectivo para detectar descuadres.
- Prototipado de flujos de OCR + extracción en un portátil: con ~1 segundo por ticket en un MacBook Air y un archivo de 1,2 GB, es viable iterar sobre un hoja de gastos de 500 tickets en menos de 10 minutos sin GPU.
- Generación de datasets sintéticos de tickets: el modelo puede usarse para reetiquetar tickets parseados por otros sistemas y construir corpus de entrenamiento para modelos más grandes.
- Anonimización previa al procesamiento en la nube: se ejecuta el modelo en local para segmentar ítems y precios y solo se envían los campos agregados al sistema central, minimizando la exposición de datos personales.
- Punto de partida para fine-tuning propio: el propio autor documenta repetir el entrenamiento sobre tickets de facturas u órdenes con `frugl new`, reemplazando el CSV de entrada.

## Benchmarks y rendimiento
El autor reporta en la model card la siguiente evaluación sobre 187 tickets de test nunca vistos (temperatura 0, respuesta contada como correcta solo si todos los ítems, cantidades, precios y total son exactos):

| Modelo | Aciertos totales (187 tickets) |
|---|---|
| Claude Opus 5.5 | 169 (90%) |
| receipt-reader-0.6b-frugl | 154 (82%) |
| Qwen3.6-35B-A3B con thinking activado | 154 (82%) |
| Qwen3-0.6B con 7 ejemplos y prompt | 87 (47%) |
| Qwen3-0.6B sin ajuste | 2 (1%) |

El autor añade 183 totales correctos sobre 187. La metodología y el script de evaluación están en el repo (archivo `test.py`, requiere frugl). No hay resultados publicados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware
- RAM/VRAM para inferencia: ~1,2 GB para el GGUF F16; aproximadamente 1,2–2 GB en fp16 cargado en memoria (según backend). Con cuantización int8/int4 no se aportan cifras en la model card, no disponibles.
- GPU recomendadas: no hay requisitos mínimos documentados. La evaluación se ejecuta en CPU (MacBook Air con ~1 s por ticket). El entrenamiento se hizo en una única GPU T4 durante 47 minutos.
- Cabe ampliamente en GPUs de consumo (RTX 3060, RTX 4060, RTX 4090, Apple Silicon M1 o superior) dado su tamaño de ~0,6 B parámetros.
- Opciones de despliegue: Ollama (con el `Modelfile` incluido), `frugl serve` (expone API compatible con OpenAI por HTTP en el puerto 8080), pipeline de `transformers` en Python.
- Latencia y rendimiento: ~1 segundo por ticket en un MacBook Air según el autor; el autor indica que en Linux instalar `libopenblas-dev` acelera las respuestas ~7 veces. Throughput agregado no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en test (187 tickets) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| receipt-reader-0.6b-frugl | 0,6 B (denso) | no disponible | 82% exacto | Apache 2.0 | HF, Ollama, frugl |
| Qwen3-0.6B (base) | 0,6 B (denso) | no disponible | 1% (sin ajuste), 47% (con 7 ejemplos) | Apache 2.0 | HF |
| Qwen3.6-35B-A3B con thinking | 35 B totales (MoE) | no disponible | 82% | no disponible en la información | no disponible en la información |
| Claude Opus 5.5 | no disponible | no disponible | 90% | propietaria | API de Anthropic |

La ventaja diferencial es la combinación de tamaño reducido (0,6 B), ejecución local y precisión comparable a un MoE de 35 B en esta tarea específica. El coste por millón de tickets estimado por el autor es ~$9.000 con Claude Opus a precio de lista, frente a coste de cómputo local para este modelo.

## Limitaciones y advertencias
- Entrada solo texto: el modelo no procesa imágenes; requiere un paso previo de OCR o escáner, y la calidad del OCR condiciona la precisión.
- Sesgo de dominio: entrenado con 600 tickets de CORD v2 (comercios y restaurantes de Indonesia); el vocabulario y las monedas son de ese dataset.
- Riesgo de alucinación en tickets con formato atípico, monedas no familiares o ítems con modificadores o descuentos complejos. El autor no garantiza el total cuando los subtotales no son explícitos.
- Evaluación limitada: 187 tickets, temperatura 0, sin métricas parciales; no hay datos de context length ni de comportamiento en entradas más largas.
- La misma tienda puede aparecer en train y test, lo que puede inflar ligeramente el score en dominios conocidos.
- La licencia Apache 2.0 permite uso comercial; el dataset CORD v2 es CC BY 4.0 y conviene citar la atribución en producción.
- El autor declara explícitamente que no se use sin probar con tickets propios antes de confiar en él.
- Idiomas: aunque la model card lista en e id, no hay benchmark fuera de tickets indonesios.

## Enlaces
- Hugging Face: https://huggingface.co/ambuj1/receipt-reader-0.6b-frugl
- Repositorio frugl: https://github.com/ambujone/frugl
- Respuestas del set de test: https://ambujone.github.io/frugl/receipts.html
- Ejemplos de entrenamiento: https://github.com/ambujone/frugl/tree/main/examples/jobs
- Notebook Colab de entrenamiento: https://colab.research.google.com/github/ambujone/frugl/blob/main/notebooks/receipt.ipynb
- Dataset CORD v2: https://github.com/clovaai/cord
- Licencia del dataset CORD v2: https://github.com/clovaai/cord/blob/master/LICENSE-CC-BY
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Ollama: https://ollama.com/download
- Archivo GGUF del modelo: https://huggingface.co/ambuj1/receipt-reader-0.6b-frugl/resolve/main/receipt-reader-0.6b-f16.gguf
- Modelfile para Ollama: https://huggingface.co/ambuj1/receipt-reader-0.6b-frugl/resolve/main/Modelfile
