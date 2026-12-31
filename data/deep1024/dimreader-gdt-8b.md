# deep1024/DimReader-GDT-8B

## Resumen

DimReader-GDT-8B es un adaptador LoRA sobre el modelo multimodal Qwen/Qwen3-VL-8B-Instruct, desarrollado por el usuario deep1024, especializado en extraer tolerancias geométricas (feature control frames) de planos de ingeniería y devolverlas como JSON estructurado. El modelo resuelve un problema concreto de la industria manufacturera: leer automáticamente los marcos de control de características (tipo, zona, valor de tolerancia, modificadores y datums) que aparecen en planos técnicos, una tarea que los modelos de visión-lenguaje generalistas resuelven con precisión limitada.

La propuesta es relevante porque demuestra que un ajuste fino con LoRA más refuerzo (GRPO) sobre un VLM de 8B puede mejorar sustancialmente una tarea de extracción de información técnica: en 25 hojas reales del NIST pasa de un 55,3% de puntuación parcial media con el modelo base a un 79,1% con el adaptador, y de un 46,4% a un 90,5% en 200 hojas generadas. El autor lo describe explícitamente como un modelo de investigación y recomienda revisión humana de cada marco.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r = 32) sobre Qwen3-VL-8B-Instruct (modelo base transformer multimodal) |
| Parametros totales | 8B en el modelo base; el adaptador ocupa 0,1 GB en el repositorio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos del adaptador se distribuyen en safetensors; el autor indica que en bf16 ocupan unos 17,5 GB) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, librería peft) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre las capas de atención del modelo de lenguaje de Qwen3-VL-8B-Instruct. El entrenamiento se dividió en dos fases. La primera, supervisada, consistió en 300 pasos con tamaño de lote 8 y tasa de aprendizaje 2e-5 sobre 2.000 hojas generadas. La segunda, con aprendizaje por refuerzo, aplicó 400 pasos de GRPO (implementado con TRL, pérdida DAPO y clip superior de 0,28) con 2 prompts × 4 respuestas por paso, tasa de aprendizaje 1e-5 y sobre las 1.000 hojas restantes; la recompensa era la puntuación de crédito parcial más 0,1 por respuestas con formato correcto.

Los datos de entrenamiento fueron 3.000 hojas generadas con 17.933 líneas de marco (vistas 3D con marcos en los planos de la pieza y dibujos 2D, algunos impresos y escaneados), regenerables con semillas fijas mediante `make_gdt.py`, más cinco hojas reales del NIST de otras tres piezas mezcladas al 10% de los elementos. Las 25 hojas de test nunca se usaron en entrenamiento. Ambas fases produjeron un LoRA con r = 16 que se fusionaron en un único adaptador con r = 32; las puntuaciones publicadas se midieron con los dos adaptadores aplicados uno tras otro, no con el archivo fusionado. El entrenamiento se realizó en una NVIDIA A100 (80 GB) compartida. La mayor parte de la ganancia procede de la fase supervisada (74,4% en el test principal); la fase de refuerzo añade 4,7 puntos (p = 0,094) y 15,8 puntos (p = 0,004) con una sola imagen.

## Capacidades

- Extracción estructurada de marcos de control de características (GDT) de planos de ingeniería en JSON con cinco campos: `type`, `zone`, `tol`, `modifiers` y `datums`.
- Reconocimiento de 14 tipos de tolerancia geométrica: position, profile_surface, profile_line, flatness, straightness, roundness, cylindricity, perpendicularity, parallelism, angularity, circular_runout, total_runout, coaxiality y symmetry.
- Detección de zona (diámetro `dia`, diámetro esférico `sph` o `null`), modificadores circulados (como `["M"]`) y referencias de datum en orden (como `["A", "B(M)", "C"]`).
- Entrada multimodal de imagen-texto: funciona con la hoja completa y sus cuatro cuartos ampliados, más el texto extraído por OCR.
- Soporte multilingüe limitado al inglés.
- Capacidad especial: el pipeline de entrada previsto incluye OCR (RapidOCR) y recortes ampliados de los cuartos de la hoja.

## Casos de uso

- Digitalización de archivos de planos: el modelo convierte planos técnicos en papel o PDF en datos JSON tabulares de tolerancias geométricas, listos para bases de datos de gestión de calidad.
- Control de calidad en recepción de piezas: extracción automática de tolerancias de los planos del proveedor para compararlas con las mediciones de inspección mediante CMM.
- Integración en sistemas MES/ERP: los datos de tolerancias extraídos pueden alimentar fichas de proceso y órdenes de fabricación sin transcripción manual.
- Generación de documentación de inspección: los marcos extraídos se usan para construir hojas de inspección o informes de primera artículo.
- Auditoría y trazabilidad: revisión asistida de planos con muchos marcos para detectar tolerancias críticas antes de la fabricación.
- Investigación sobre VLM aplicados a documentos técnicos: el modelo sirve de referencia para reproducir el pipeline LoRA + GRPO en tareas de extracción estructurada, con código y preregistro disponibles.
- Automatización de pipelines de visión: combinado con OCR y recortes de cuartos, puede procesar lotes de planos con revisión humana posterior.

## Benchmarks y rendimiento

Puntuación parcial media por hoja (cada línea de marco se compara en sus cinco campos; los marcos faltantes e inventados penalizan):

| Test | Hojas | Qwen3-VL-8B | DimReader-GDT-8B |
|---|---|---|---|
| Hojas reales del NIST, con OCR y cuartos ampliados | 25 | 55,3% | 79,1% |
| Hojas reales del NIST, una sola imagen | 25 | 27,4% | 73,6% |
| Hojas generadas, con OCR y cuartos ampliados | 200 | 46,4% | 90,5% |

Precisión por campo sobre las 179 líneas de marco de las 25 hojas del NIST (una línea ausente cuenta como error):

| | type | zone | tolerance | modifiers | datums | línea completa |
|---|---|---|---|---|---|---|
| Qwen3-VL-8B | 43% | 54% | 65% | 53% | 55% | 19% |
| DimReader-GDT-8B | 71% | 79% | 81% | 77% | 78% | 55% |

En el mismo test principal, Qwen3-VL-4B obtiene 21,9% y DimReader-4B, que nunca entrenó con marcos, 30,3%. El autor reporta significancia estadística: p = 0,0002 con prueba de signos emparejada (22 hojas mejores, 1 peor, 2 iguales), y p = 0,0003 contra la revaloración del base en la máquina de entrenamiento (57,5%).

## Requisitos de hardware

- VRAM estimada: unos 17,5 GB en bf16 para los pesos del adaptador fusionado; el autor recomienda una GPU de 24 GB. El mínimo real no se ha medido.
- GPU recomendadas: A100 (80 GB) fue usada en entrenamiento; para inferencia, tarjetas de 24 GB en adelante.
- Cabida en GPU de consumo: no confirmado en la documentación; 17,5 GB en bf16 supera las tarjetas de 16 GB, por lo que solo encajaría en modelos de 24 GB como la RTX 4090 si se dispone de memoria suficiente.
- Despliegue: vLLM tras fusionar el adaptador con el modelo base mediante `serve/merge_lora.py` (así se evaluó); también es posible cargarlo con `transformers` + `peft` mediante el script `read_gdt.py`.
- Entrada recomendada: renderizar la página PDF a una imagen de unos 2.000 px de ancho.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en el test principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DimReader-GDT-8B | 8B (LoRA sobre Qwen3-VL-8B) | no disponible | 79,1% | Apache 2.0 | Hugging Face |
| Qwen3-VL-8B-Instruct | 8B | no disponible | 55,3% | no disponible | Hugging Face |
| Qwen3-VL-4B | 4B | no disponible | 21,9% | no disponible | Hugging Face |
| DimReader-4B | 4B | no disponible | 30,3% | no disponible | Hugging Face |

## Limitaciones y advertencias

- El propio autor lo califica como modelo de investigación: aún falla en algún punto del 45% de las líneas de marco y solo acierta las 25 hojas del NIST completamente en 3 de 25 casos. Se recomienda revisión humana de cada marco.
- No identifica a qué característica de la pieza apunta cada marco y omite notas como `4X INDIVIDUALLY`, alturas de zona proyectada y símbolos de datum feature.
- El rendimiento cae si se usa una sola imagen o se formula la pregunta con otras palabras: el pipeline previsto es la hoja completa más cuatro cuartos ampliados y el texto OCR.
- El archivo de adaptador fusionado (r = 32) no ha sido vuelto a evaluar; las puntuaciones corresponden a los dos adaptadores aplicados secuencialmente.
- El soporte de idioma es únicamente inglés, y el modelo trabaja con planos en unidades de dibujo sin conversión (el valor `tol` se devuelve tal cual se imprime).
- Riesgo de alucinación en marcos inexistentes: los marcos inventados penalizan igual que los faltantes, y el autor señala que la fase de refuerzo redujo respuestas mal formateadas.
- Licencia Apache 2.0, permisiva para uso comercial, pero las limitaciones de precisión y la recomendación de supervisión humana son relevantes para producción.
- Datos de contexto máximo y de cuantización no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/deep1024/DimReader-GDT-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Modelo previo relacionado: https://huggingface.co/deep1024/DimReader-4B
- Repositorio de código y resultados: https://github.com/Deepesh1024/DimBench-RL/blob/main/RESULTS_GDT8B.md
- Preregistro del test: https://github.com/Deepesh1024/DimBench-RL/blob/main/PREREG_GDT.md
- Script de entrada: read_gdt.py en el repositorio de Hugging Face
- Script de fusión para vLLM: https://github.com/Deepesh1024/DimBench-RL/blob/main/serve/merge_lora.py
- Script de generación de datos: https://github.com/Deepesh1024/DimBench-RL/blob/main/make_gdt.py
