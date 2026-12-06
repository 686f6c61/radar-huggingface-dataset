# KuanP/brain-uce-pilot-mix-v3-d1280l20v2-s2048-bican

## Resumen

brain-uce-pilot-mix-v3-d1280l20v2-s2048-bican es un modelo piloto de embeddings celulares de estilo UCE (Universal Cell Embedding) orientado a datos de RNA-seq de célula única de tejido cerebral. Lo desarrolla el autor independiente KuanP y se publica bajo la librería `uce_brain` con pipeline de extracción de características. Su función no es generar texto, sino transformar el perfil de expresión génica de una célula en un vector denso de 1280 dimensiones, normalizado en L2, que puede usarse para tareas downstream como agrupamiento, anotación de tipos celulares o búsqueda de vecinos.

Se trata de la variante grande de la familia: frente al modelo UCE-Brain v0.5 de 14 capas y anchura 768, esta versión escala a 20 capas y 1280 de dimensión oculta, con 1.662.713.857 parámetros totales según los pesos en safetensors. Cada célula se representa mediante una "frase" construida a partir de 2048 genes muestreados, que puede llegar a ocupar hasta 3584 tokens de entrada. Comparte vocabulario génico y llamadas con el resto de modelos v2026-09 del autor.

Es relevante ahora porque los modelos fundacionales de célula única permiten reutilizar representaciones aprendidas en múltiples especies y tejidos sin reentrenar desde cero, y esta variante concreta apunta a un dominio, el cerebro multi-especie, donde la integración de datasets heterogéneos es un cuello de botella habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de estilo UCE para embeddings de célula única (no disponible el detalle exacto de capas de atención) |
| Parametros totales | 1.662.713.857 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 3584 tokens por célula (2048 genes muestreados) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (entrada de expresión génica, no texto) |
| Licencia | other (ver limitaciones) |
| Formato de pesos | safetensors |
| Dimension del embedding de salida | 1280 (normalizado L2) |
| Capas | 20 |
| Anchura | 1280 |
| Genes por célula | 2048 |
| Tamano del repo | 6.7 GB |
| Descargas | 85 |

## Arquitectura y entrenamiento

La model card describe un modelo de embeddings de célula única de estilo UCE con 20 capas y anchura 1280. Cada célula se serializa como una secuencia de hasta 3584 tokens construida a partir de 2048 genes muestreados, y la salida es un vector de 1280 dimensiones normalizado en L2. El modelo reutiliza el mismo vocabulario génico y las mismas llamadas que el resto de modelos v2026-09 del autor, lo que facilita la interoperabilidad dentro de la familia. El nombre del checkpoint sugiere un entrenamiento sobre una mezcla piloto ("pilot-mix-v3") con cobertura multi-especie y orientación a cerebro, aunque no se detalla la composición del dataset.

No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del corpus, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales (atención lineal, decodificación especulativa u otras), por lo que estos puntos deben considerarse no disponibles.

## Capacidades

- Extracción de embeddings de célula única a partir de perfiles de expresión génica de RNA-seq.
- Representación de células en un espacio vectorial de 1280 dimensiones normalizado en L2, apto para similitud coseno.
- Manejo de entradas con hasta 2048 genes muestreados por célula (hasta 3584 tokens).
- Orientación a tejido cerebral y cobertura multi-especie según las etiquetas del modelo.
- Integración con el ecosistema `uce_brain` y compatibilidad de vocabulario con otros modelos v2026-09 del autor.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un modelo de extracción de características.
- Capacidades multilingües: no aplica, la entrada no es texto.

## Casos de uso

- Anotación de tipos celulares en atlas de cerebro: los embeddings de 1280 dimensiones sirven como entrada a clasificadores o a métodos de clustering (Leiden, k-means) para asignar identidades celulares a partir de expresión génica.
- Integración de datasets multi-especie: al compartir vocabulario génico con otros modelos de la familia, los embeddings permiten alinear muestras de distintas especies en un espacio común para análisis comparativos.
- Búsqueda de vecinos más cercanos en repositorios de células: la normalización L2 y la dimensión fija facilitan índices vectoriales para recuperar células similares en grandes colecciones.
- Detección de estados celulares raros: la representación densa permite identificar subpoblaciones atípicas mediante distancias en el espacio de embeddings, útil en estudios de neurodesarrollo o enfermedad.
- Preprocesamiento para modelos downstream: los embeddings pueden alimentar clasificadores, modelos de trayectoria o análisis de expresión diferencial como características de entrada de baja dimensionalidad.
- Benchmarking de modelos fundacionales de célula única: sirve como referencia de mayor capacidad (20 capas, 1280 de anchura) frente a la variante pequeña de 14 capas y 768, para comparar calidad de representación en tareas de cerebro.
- Exploración de estructura tisular: la proyección de embeddings en 2D (UMAP, t-SNE) facilita la visualización de la organización de poblaciones celulares en el tejido cerebral.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 6,7 GB solo para pesos, más memoria para activaciones y el lote de secuencias de hasta 3584 tokens.
- En fp16/bf16: alrededor de 3,3 GB para pesos, con overhead adicional de activaciones.
- GPU recomendadas: A100, H100 o RTX 4090 para lotes grandes y throughput alto; GPUs consumer con 8-12 GB pueden ser suficientes para inferencia en precisión reducida con lotes pequeños.
- Cabe en GPU consumer: probablemente sí en RTX 3060 12 GB, RTX 4070 o superiores, siempre que se use precisión reducida y lotes moderados; no confirmado por el autor.
- Opciones de despliegue: la librería `uce_brain` es la vía principal; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| brain-uce-pilot-mix-v3-d1280l20v2-s2048-bican | 1.662.713.857 | hasta 3584 tokens (2048 genes) | 1280-d, L2 | other | Hugging Face |
| KuanP/brain-uce-pilot-mix-v3-d768l14v2-s2048-bican (UCE-Brain v0.5) | no disponible | hasta 3584 tokens (2048 genes) | 768-d | other | Hugging Face |
| Otros modelos fundacionales de célula única (p. ej. scGPT, Geneformer) | no disponible en esta información | no disponible | no disponible | no disponible | no disponible |

La comparación con scGPT o Geneformer no puede completarse con los datos proporcionados; se indica como no disponible.

## Limitaciones y advertencias

- Licencia "other": es imprescindible revisar los términos exactos antes de cualquier uso comercial; no se especifican condiciones en la información disponible.
- Modelo piloto: el propio nombre ("pilot") sugiere que puede no ser una versión final ni estar validado de forma exhaustiva.
- Sesgos potenciales derivados de la mezcla de entrenamiento ("pilot-mix-v3") y de la sobrerrepresentación de ciertas especies o regiones cerebrales; no documentados.
- Riesgo de representaciones pobres en tipos celulares o especies poco representadas en el corpus de entrenamiento.
- La entrada está limitada a 2048 genes muestreados por célula; perfiles con genes relevantes fuera de esa muestra pueden perder señal.
- No es un modelo generativo: no debe esperarse razonamiento, texto ni tool calling.
- No se documentan evaluaciones de robustez, calibración ni comparativas formales con otros modelos fundacionales.
- Fecha de creación y actualización en 2026: verificar que la versión descargada corresponde a la revisión deseada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KuanP/brain-uce-pilot-mix-v3-d1280l20v2-s2048-bican
- Variante pequeña UCE-Brain v0.5: https://huggingface.co/KuanP/brain-uce-pilot-mix-v3-d768l14v2-s2048-bican
- Paper, blog, repositorio o demo: no disponibles en la información proporcionada.
