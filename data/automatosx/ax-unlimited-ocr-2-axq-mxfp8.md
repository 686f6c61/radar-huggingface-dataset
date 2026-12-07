# AutomatosX/AX-Unlimited-OCR-2-AXQ-MXFP8

## Resumen

AX-Unlimited-OCR-2-AXQ-MXFP8 es un paquete de almacenamiento de referencia publicado por AutomatosX que contiene una recuantización en MXFP8 del modelo de OCR baidu/Unlimited-OCR-2, un modelo de reconocimiento óptico de caracteres de aproximadamente 3.340 millones de parámetros desarrollado originalmente por Baidu. El paquete no es un modelo ejecutable: se distribuye como evidencia de desarrollo del toolkit AXQuant y su propio autor indica explícitamente que la inferencia completa no está soportada.

El interés técnico del paquete reside en el formato de almacenamiento: 2.196 matrices de atención, MLP y expertos se codifican en MXFP8 nativo de MLX con tamaño de grupo 32, mientras que los 623 tensores restantes (incluidos los 108 tensores del enrutador/indexador SR-SWA DASH, los codificadores de visión, el proyector, las normas, el embedding y la cabeza de salida) conservan sus valores y dtypes originales. El resultado ocupa 4,167 GB, lo que equivale a 9,969 bits por peso medidos sobre el paquete completo.

Es relevante ahora como caso de estudio de cuantización y de empaquetado de pesos para modelos con arquitecturas no estándar: Unlimited-OCR-2 requiere un grafo SR-SWA, posiciones rotatorias conscientes de página y un ciclo de vida de KV multi-página que los runtimes MLX actuales no implementan, lo que convierte este paquete en un ejemplo de los límites entre formato de almacenamiento y soporte real de ejecución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con atención SR-SWA (sliding window attention) y enrutador/indexador DASH, más codificador de visión; detalles completos no disponibles |
| Parámetros totales | 3.343.978.497 |
| Parámetros activos | no disponible (la model card menciona matrices de expertos, pero no se confirma configuración MoE ni número de activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP8 (MLX-native, group size 32, escalas U8 E8M0); resto de tensores en dtype original |
| Idiomas soportados | multilingüe (sin listado de idiomas) |
| Licencia | MIT (aviso oficial de Baidu preservado en `LICENSE`) |
| Formato de pesos | safetensors con empaquetado AXQuant (U32 para pesos, U8 para escalas) |
| Modelo base | baidu/Unlimited-OCR-2 (revisión `9cf077c4b206e0e2a31879df937b0b0bcba3661c`) |
| Tamaño del repo | 4,2 GB (4,167 GB de archivos de pesos) |
| Bits por peso medidos | 9,969 BPW sobre el paquete completo |
| Estado de runtime | no soportado (`standard_inference=false`, perfiles oMLX y MTPLX en `unsupported`) |

## Arquitectura y entrenamiento

El modelo base Unlimited-OCR-2 emplea una arquitectura con atención SR-SWA y un enrutador/indexador denominado DASH, junto con un codificador de visión y un proyector para tareas de OCR sobre documentos. La model card del paquete cuantizado no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esa información no está disponible en la documentación proporcionada.

La innovación del paquete es puramente de formato: AXQuant exporta 2.196 matrices en MXFP8 con grupo de 32 y escalas E8M0, sin sesgos afines, manteniendo nombres y layout originales de cada experto. Los 623 tensores restantes se preservan con igualdad exacta verificada frente al origen, incluidos los 108 tensores del enrutador/indexador SR-SWA y los componentes de visión. El autor verificó 5.015 tensores indexados y decodificó 24 muestras de matrices comparándolas con la dequantización y la multiplicación cuantizada públicas de MLX, lo que valida únicamente el almacenamiento y las operaciones matriciales, no la calidad del modelo.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre documentos e imágenes, heredado del modelo base.
- Procesamiento multilingüe según la etiqueta `multilingual` del modelo base.
- Manejo de documentos de varias páginas mediante el ciclo de vida de KV multi-página de la arquitectura SR-SWA (según descripción del modelo base; no verificable en este paquete).
- Componente de visión con codificador y proyector preservados en el paquete.
- Enrutador/indexador DASH conservado, asociado a la selección de atención en la arquitectura original.
- No soporta inferencia completa en este repositorio: no hay comando de generación válido ni carga completa verificada en MLX-LM, MLX-VLM, AX Engine, oMLX o MTPLX.
- No se documentan capacidades de tool calling, agentes, thinking mode ni audio.

## Casos de uso

- Investigación de formatos de cuantización: sirve como referencia para estudiar el empaquetado MXFP8 con grupo de 32 y escalas E8M0 sobre matrices de atención, MLP y expertos, comparando el layout con la dequantización pública de MLX.
- Desarrollo de toolkits de cuantización: el paquete incluye `axquant_plan.json`, `axquant_source_binding.json` y `SOURCE_SHA256SUMS.txt`, útiles para validar pipelines de exportación y comprobaciones de integridad estructural.
- Auditoría de preservación de pesos: permite verificar que los tensores protegidos (visión, normas, embedding, cabeza de salida, enrutador) mantienen igualdad exacta frente al modelo original, un caso práctico para tests de regresión de herramientas de cuantización.
- Estudio de compatibilidad de runtimes: documenta por qué una arquitectura con SR-SWA, posiciones rotatorias por página y KV multi-página no encaja en el camino de ejecución estándar de MLX, útil para quienes diseñan soporte de nuevas arquitecturas.
- Reproducción de medidas de almacenamiento: los 9,969 BPW medidos y los 4,167 GB de pesos permiten contrastar cálculos teóricos de bits por peso con medidas reales sobre un paquete completo.
- Base para futuras integraciones de OCR: si en el futuro se implementa el grafo SR-SWA en un runtime compatible, este paquete podría servir como referencia de layout para portar el modelo, aunque hoy no es ejecutable.
- Docencia y divulgación: ejemplo concreto de la diferencia entre "pesos publicados" y "modelo utilizable", con métricas verificables de tamaño y estado de soporte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se adjunta ninguna certificación de calidad y que no se realiza ninguna afirmación sobre calidad de OCR, comportamiento en documentos largos, límites de memoria, velocidad o MTP.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el paquete no es ejecutable y el autor no publica medidas de memoria.
- GPU recomendadas: no disponible; no se ejecutó ninguna carga completa en MLX-LM, MLX-VLM, AX Engine, oMLX ni MTPLX.
- Compatibilidad con GPU de consumo: no verificada; el formato MXFP8 es nativo de MLX, orientado al ecosistema Apple Silicon, pero no hay prueba de ejecución.
- Opciones de despliegue: ninguna soportada actualmente. Los perfiles estáticos oMLX y MTPLX reportan `unsupported` y los metadatos del runtime principal indican `standard_inference=false`.
- Latencia y throughput: no disponibles; no se realizaron mediciones.
- Almacenamiento: 4,167 GB de pesos más metadatos, con un repo total de 4,2 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Estado de ejecución |
|---|---|---|---|---|---|
| AX-Unlimited-OCR-2-AXQ-MXFP8 | 3.343.978.497 | no disponible | safetensors AXQuant MXFP8 | MIT | No soportado (referencia de almacenamiento) |
| baidu/Unlimited-OCR-2 (original) | no disponible en esta ficha | no disponible | BF16 (safetensors) | MIT | Ejecutable según su model card original |
| Otros modelos OCR de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con alternativas de la misma categoría no está disponible en la información proporcionada; el único contraste fiable es con el modelo base, del que este paquete es una recuantización no ejecutable.

## Limitaciones y advertencias

- El paquete no permite inferencia completa: no existe comando soportado y los runtimes probados lo marcan como no compatible.
- Los archivos Python incluidos son activos de archivo sin modificar; su cargador BF16 no puede asumir el layout empaquetado.
- El autor anuncia una reconstrucción del paquete con el toolkit AXQuant mejorado y sustitución en el repositorio; se recomienda fijar un commit si se depende de los archivos actuales.
- El propio autor califica el paquete como evidencia de desarrollo, no como certificado de calidad; la cuantización no es calibración ni resultado de calidad.
- No hay datos publicados sobre sesgos, tasas de alucinación ni rendimiento real en OCR.
- No se detalla la composición del dataset de entrenamiento ni las lenguas concretas cubiertas, solo la etiqueta genérica `multilingual`.
- La licencia MIT permite uso comercial según el aviso de Baidu, pero al no haber modelo ejecutable, el uso comercial práctico queda limitado a investigación de formatos.
- El plan de cuantización es explícitamente no medido; las cifras de BPW corresponden al almacenamiento, no a una evaluación funcional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AutomatosX/AX-Unlimited-OCR-2-AXQ-MXFP8
- Modelo base: https://huggingface.co/baidu/Unlimited-OCR-2
- Revisión del modelo base citada: https://huggingface.co/baidu/Unlimited-OCR-2/tree/9cf077c4b206e0e2a31879df937b0b0bcba3661c
- Paper, blog o demo del modelo base: no disponible en la información proporcionada
