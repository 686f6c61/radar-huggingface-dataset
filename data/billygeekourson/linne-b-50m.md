# billygeekourson/linne-b-50m

## Resumen

Linné B 50M es un modelo de lenguaje de ADN desarrollado por billygeekourson, un fine-tuning del modelo Linné 50M entrenado desde cero sobre códigos de barras COI (citocromo c oxidasa I). Su tarea no es identificar especímenes, sino escribir la jerarquía taxonómica orden › familia › género (según la taxonomía NCBI del 1 de diciembre de 2018) a partir de una secuencia y, sobre todo, puntuar cuán sospechosa resulta una etiqueta taxonómica declarada mediante −log P(orden, familia, género | secuencia).

El proyecto publica cinco modelos correspondientes a un test retrospectivo con validación cruzada por pliegues: cada modelo `b_pliK` no vio ninguna secuencia de las especies de insectos del pliegue K. El modelo usa el tronco de 16 capas y anchura 512 de Linné 50M, con las 12 capas inferiores congeladas, e inyecta embeddings de orden y familia en la capa 12.

Es relevante porque aborda un problema práctico de curaduría biológica: detectar etiquetas taxonómicas que no encajan con el ADN, un caso real de reclasificaciones (por ejemplo, *Cuvierina pacifica* y *C. cancapae*, caracoles marinos clasificados erróneamente entre escarabajos en 2018). El modelo tiene 50M de parámetros, licencia MIT y solo soporta inglés y francés en su documentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 16 capas, anchura 512 (tronco de Linné 50M); 12 capas inferiores congeladas; embeddings de orden y familia inyectados en la capa 12; tres cabezas con softmax jerárquico |
| Parametros totales | 50M (aproximado; pesos de ~300 MB por modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, fr (documentación); la tarea es sobre secuencias de ADN (COI) |
| Licencia | MIT |
| Formato de pesos | safetensors (archivos `b_pli{0..4}.safetensors`, ~300 MB cada uno) |

## Arquitectura y entrenamiento

El modelo reutiliza el tronco de 16 capas y anchura 512 de Linné 50M, un modelo de lenguaje de ADN entrenado desde cero sobre códigos de barras COI. Para esta variante B, las 12 capas inferiores se congelan y se inyectan embeddings de orden y familia en la capa 12. Sobre esa representación se montan tres cabezas (orden, familia, género) que usan un softmax jerárquico: la familia se elige solo entre las de la orden dada y el género solo entre los de la familia dada. Las cabezas se inicializaron con prototipos de clase.

El entrenamiento se organiza en cinco pliegues para el test retrospectivo: el modelo `b_pliK` nunca vio secuencias de las especies de insectos del pliegue K. La taxonomía de referencia es la NCBI del 1 de diciembre de 2018. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Predicción de jerarquía taxonómica orden › familia › género a partir de una secuencia COI.
- Puntuación de sospecha de etiquetas: −log P(orden, familia, género | secuencia) para auditar etiquetas declaradas.
- Identificación taxonómica con softmax jerárquico (familia restringida a la orden, género restringido a la familia).
- Salida de probabilidades por rango (orden, familia, género).
- Funciona con secuencias de ADN de códigos de barras COI.
- No soporta tool calling, agentes ni razonamiento multi-paso (no documentado).
- Capacidades multilingües limitadas a la documentación en inglés y francés; la entrada es una secuencia de ADN.

## Casos de uso

- Auditoría de etiquetas en bases de datos de biodiversidad: dado un registro con secuencia COI y etiqueta taxonómica, calcular el score de sospecha y priorizar revisiones manuales de los registros con puntuaciones altas.
- Detección de reclasificaciones taxonómicas: comparar la etiqueta histórica (2018) con la predicción del modelo para flagrar casos como *Cuvierina* clasificada entre escarabajos.
- Control de calidad en pipelines de metabarcoding: puntuar asignaciones taxonómicas automáticas antes de publicar resultados ecológicos.
- Curaduría de colecciones biológicas: revisar lotes de especímenes con secuencias COI y etiquetas dudosas, usando el score como filtro previo.
- Validación cruzada con métodos de vecino más cercano: usar el modelo como señal complementaria al 8-mer nearest neighbour para detectar discrepancias.
- Investigación en taxonomía computacional: reproducir el test retrospectivo con los cinco pliegues publicados y comparar con líneas base.

## Benchmarks y rendimiento

| Metrica | Modelo B | 8-mer nearest neighbour |
|---|---|---|
| Exactitud de género, secuencias nuevas de especies conocidas | ≈ 0,90 (cinco pliegues: 0,896 a 0,905) | 0,967 |
| Reclasificaciones 2018 → 2026 en el top 500 (lift) | 3 (1,62) | 2 (1,08) |
| AUROC en reclasificaciones | 0,624 | 0,603 |

La diferencia en reclasificaciones no es significativa (IC bootstrap del 95 % de [−3, +6] positivos). En el caso de *Cuvierina pacifica* y *C. cancapae*, el modelo B las sitúa en las posiciones 49 y 63 de 68.673, mientras que el método simple las empata con otras 12.489 especies.

## Requisitos de hardware

- VRAM estimada: los pesos son de ~300 MB por modelo, por lo que la inferencia cabe holgadamente en GPUs de consumo (menos de 2 GB en FP32, menos aún en FP16).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son más que suficientes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch con safetensors (según el ejemplo del autor); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Linné B 50M | 50M | no disponible | Puntuación de etiquetas taxonómicas sobre COI | MIT | Hugging Face |
| Linné 50M | 50M | no disponible | Modelo de lenguaje de ADN sobre COI (verificación de secuencias) | MIT | Hugging Face |
| 8-mer nearest neighbour | no aplica (método no paramétrico) | no aplica | Identificación por vecino más cercano | no aplica | Línea base del proyecto |

No se dispone de comparación con otros modelos de lenguaje de ADN de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Para identificación de especímenes, el vecino más cercano de 8-mers es mejor (≈0,967 frente a ≈0,90 en exactitud de género). El modelo está pensado para flagrar etiquetas incoherentes, no para nombrar especímenes.
- El modelo siempre responde, incluso con ADN aleatorio; se recomienda verificar primero con Linné 50M que la secuencia parece un COI real e intacto.
- Solo conoce nombres y clasificaciones a fecha de 1 de diciembre de 2018.
- Los conjuntos de clases difieren por pliegue: un género cuyas especies están todas en el pliegue K es desconocido para el modelo K.
- La mejora sobre reclasificaciones no es estadísticamente significativa.
- Riesgo de sesgo derivado de la taxonomía NCBI de 2018 y de la cobertura desigual de especies en los datos.
- Licencia MIT, sin restricciones documentadas para uso comercial.
- No se documentan sesgos específicos ni tasas de alucinación más allá de la advertencia de que siempre responde.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billygeekourson/linne-b-50m
- Modelo base Linné 50M: https://huggingface.co/billygeekourson/linne-50m
- Código y protocolo: https://github.com/geekourson/linne
