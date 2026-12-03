# gatheluck/dinov3-7b-omniglot15-probes

## Resumen

DINOv3-7B Omniglot15 probes es un artefacto de investigación publicado por gatheluck que contiene los cabezales de clasificación (probes) entrenados sobre el backbone congelado facebook/dinov3-vit7b16-pretrain-lvd1689m, un Vision Transformer de aproximadamente 7.000 millones de parámetros preentrenado por Meta. No se trata de un modelo completo autónomo, sino de dos ficheros de pesos safetensors (un linear probe y un attentive probe) que se cargan por encima del backbone DINOv3 congelado para resolver una tarea concreta de clasificación de caracteres.

El problema que aborda es la clasificación supervisada de 1.623 clases de caracteres procedentes del dataset Omniglot, en el contexto del estudio "Revisiting Vision Model Baselines in the Deep Learning Era". El paquete sirve como material reproducible para las evaluaciones de la Figura 5 de dicho estudio: permite replicar los resultados de dos estrategias de readout (lineal y atención cruzada con 32 queries) sin necesidad de reentrenar.

Su relevancia es acotada y fundamentalmente académica: no es un modelo generativo ni un clasificador de propósito general, sino un conjunto de pesos de sonda con licencia DINOv3 que requiere descargar por separado el backbone oficial de Meta. El interés reside en que documenta empíricamente la diferencia entre un readout lineal (36,00 % top-1) y un readout atencional (80,38 % top-1) sobre las mismas representaciones congeladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-7B) con backbone DINOv3 congelado; probes: cabeza lineal y lector de atención cruzada con 32 queries |
| Parametros totales | Aproximadamente 7.000 millones en el backbone DINOv3-vit7b16; los probes exportados ocupan 0,1 GB en total |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen, no texto) |
| Tipos de cuantizacion | No disponible (los probes se distribuyen en safetensors sin cuantización documentada) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; clasifica caracteres de Omniglot, multiescritura) |
| Licencia | DINOv3 License (license: other, license_name: dinov3) |
| Formato de pesos | safetensors (lp-seed-0.safetensors y ap-seed-0.safetensors) |

## Arquitectura y entrenamiento

El backbone es un Vision Transformer DINOv3 de aproximadamente 7.000 millones de parámetros (variante vit7b16, parche de 16), preentrenado por Meta con el pipeline DINOv3 sobre LVD-1689M y distribuido congelado. Sobre él se entrenan dos readouts independientes: un linear probe que aplica una cabeza lineal de 1.623 clases sobre la representación CLS final normalizada en L2, y un attentive probe que descarta el token CLS y los cuatro tokens de registro, proyecta las features de parche a anchura 512, aplica atención cruzada con 32 queries y promedia las 32 salidas antes de la cabeza de clasificación.

Ambos probes se entrenaron con semilla 0 durante 100 épocas (9.500 pasos de optimizador para el linear probe y 9.600 para el attentive probe) sobre el split de entrenamiento del estudio, compuesto por 24.345 imágenes de Omniglot. La validación original usó 8.115 imágenes y un proceso por ejecución. El split no es el one-shot estándar de Omniglot: para cada una de las 1.623 clases se toman las 15 primeras imágenes ordenadas como entrenamiento y las cinco últimas como validación, con claves construidas lexicográficamente uniendo el prefijo numérico de cuatro dígitos, la carpeta de alfabeto y la carpeta de carácter (por ejemplo, `0001_Arcadian_character01`).

La verificación de exportación comparó cada modelo completo original con el probe exportado sobre el backbone congelado usando el código de evaluación original en tres imágenes de validación: los 4.869 logits por probe coincidieron exactamente. Los ficheros solo contienen los readouts entrenados; las imágenes, anotaciones, el backbone y el estado del optimizador se obtienen por separado o se omiten.

## Capacidades

- Clasificación de imágenes en 1.623 clases de caracteres de Omniglot (multiescritura), mediante linear probe o attentive probe.
- Extracción de representaciones visuales de propósito general a través del backbone DINOv3 subyacente (uso indirecto, no empaquetado como API).
- Readout lineal sobre CLS normalizado, adecuado para evaluaciones de sonda rápida y bajo coste.
- Readout atencional sobre tokens de parche (excluyendo CLS y registros), con proyección a 512 y 32 queries, que mejora sustancialmente la precisión.
- Reproducibilidad de la Figura 5 del estudio de referencia con semilla fija (seed 0).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No dispone de modo thinking, visión generativa, audio ni capacidades multilingües en sentido lingüístico.

## Casos de uso

- Reproducción de resultados académicos: cargar los probes junto al backbone DINOv3 congelado para replicar los valores top-1 (36,00 % LP y 80,38 % AP) de la Figura 5 del estudio, verificando la paridad de logits documentada.
- Comparación de estrategias de readout: usar ambos ficheros sobre las mismas representaciones para cuantificar la ganancia de un lector atencional frente a una cabeza lineal en clasificación de caracteres de gran cardinalidad.
- Evaluación de representaciones de modelos fundacionales: emplear los probes como sonda congelada para medir la calidad de las features de DINOv3-vit7b16 en una tarea de clasificación fina, sin reentrenar el backbone.
- Prototipado de reconocimiento de caracteres multiescritura: servir como línea base supervisada para sistemas de OCR o clasificación de glifos en 1.623 clases, siempre que se respete la licencia DINOv3.
- Investigación en transferencia y few-shot: el split de 15 imágenes de entrenamiento por clase permite estudiar el comportamiento de sondas con pocos ejemplos por categoría.
- Auditoría de artefactos de investigación: validar la integridad de los pesos exportados mediante los checksums SHA-256 y las claves nativas recogidas en task_config.json.
- Docencia y experimentación con Vision Transformers: ejemplo práctico de cómo separar backbone congelado y cabezas de clasificación con carga estricta por prefijos (`head.` y `reader.`).

## Benchmarks y rendimiento

| Probe | Readout | Validación top-1 (%) |
|---|---|---:|
| Linear (LP) | Cabeza lineal de 1.623 clases sobre CLS final normalizado en L2 | 36,00 |
| Attentive (AP) | Atención cruzada con 32 queries sobre tokens de parche, proyección a 512, media de salidas | 80,38 |

Los valores provienen de las evaluaciones originales del estudio sobre 8.115 imágenes de validación. No se han publicado en la información disponible resultados comparativos con otros modelos en MMLU, HumanEval, GSM8K ni benchmarks estándar de texto, por no ser aplicables a este artefacto.

## Requisitos de hardware

- VRAM estimada: el backbone DINOv3-vit7b16 ronda los 7.000 millones de parámetros; en precisión nativa (fp16/bf16) requiere del orden de 14-16 GB solo para pesos, más activaciones de imagen. Los probes añaden un coste marginal (0,1 GB en total).
- GPU recomendadas: A100 40/80 GB, H100 o L40S para inferencia cómoda del backbone completo en precisión media; en consumer GPU requiere cuantización o ejecución en fp16 con batch pequeño.
- Viabilidad en consumer GPU: posible en RTX 4090 (24 GB) en fp16 con batch reducido; en GPUs de 8-12 GB no cabe el backbone completo sin cuantización o sharding.
- Opciones de despliegue: carga manual con `safetensors.torch.load_file` y PyTorch sobre el backbone oficial; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión con probes).
- Latencia y throughput: no disponibles en la información proporcionada; dependen del backbone y del hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/dinov3-7b-omniglot15-probes | ~7B (backbone) + probes | Clasificación de 1.623 caracteres (Omniglot) | No aplica | DINOv3 License | Hugging Face (probes) + backbone separado |
| facebook/dinov3-vit7b16-pretrain-lvd1689m | ~7B | Representaciones visuales de propósito general | No aplica | DINOv3 License | Hugging Face |
| Otros clasificadores de Omniglot | No disponible | Clasificación de caracteres | No aplica | No disponible | No disponible |

No se dispone en la información proporcionada de comparativas con otros probes o clasificadores de Omniglot con métricas equiparables; los datos de la tabla se limitan a lo documentado.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere descargar por separado el backbone oficial facebook/dinov3-vit7b16-pretrain-lvd1689m en la revisión indicada; sin él los probes no son utilizables.
- Los ficheros contienen únicamente los readouts entrenados; no incluyen imágenes, anotaciones, backbone ni estado del optimizador.
- El split de evaluación no es el benchmark one-shot estándar de Omniglot, por lo que los resultados no son directamente comparables con la literatura que usa ese protocolo.
- La carga exige respetar prefijos (`head.` y `reader.`) y `load_state_dict(..., strict=True)`; un mapeo incorrecto de claves provoca fallos silenciosos o errores de carga.
- Licencia DINOv3: el uso comercial y la redistribución están sujetos a los términos de dicha licencia, que deben revisarse antes de cualquier despliegue en producción.
- Riesgo de sobreajuste al dominio: los probes están entrenados exclusivamente sobre caracteres de Omniglot; su generalización a otros alfabetos, fuentes o imágenes reales no está documentada.
- Sesgos: no se documentan análisis de sesgo; al tratarse de un dataset de caracteres manuscritos, la distribución de clases y alfabetos puede estar desequilibrada.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas con alta confianza en clases visualmente similares.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica escasa validación comunitaria independiente.
- No se documentan requisitos de latencia ni throughput, lo que dificulta planificar despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/dinov3-7b-omniglot15-probes
- Backbone base: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m
- Revisión concreta del backbone citada: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m/tree/b80367753773648a6793235ab9c65cdbb029506f
- Estudio de referencia: https://gatheluck.github.io/VisionModelBaselines/
- Ficheros de pesos: ./weights/lp-seed-0.safetensors y ./weights/ap-seed-0.safetensors (dentro del repositorio)
- Configuración de tarea: ./task_config.json (dentro del repositorio)
- Licencia: ./LICENSE (DINOv3 License, dentro del repositorio)
- Aviso de atribución: ./NOTICE (dentro del repositorio)
