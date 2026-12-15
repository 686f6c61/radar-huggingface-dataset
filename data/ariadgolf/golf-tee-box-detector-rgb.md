# ariadgolf/golf-tee-box-detector-rgb

## Resumen
`ariadgolf/golf-tee-box-detector-rgb` es un modelo de segmentación semántica de imágenes aéreas desarrollado por Ariad Golf, orientado a la detección de tee boxes (zonas de salida) en campos de golf a partir de ortofotografías RGB de programas estatales de EE. UU. con resoluciones de 0,15 a 0,30 m por píxel. Se trata de una U-Net con encoder ResNet-34 implementada en `segmentation-models-pytorch`, con 24,46 millones de parámetros, afinada a partir del modelo base `ariadgolf/golf-course-segmentation` y entrenada sobre 552 teselas de entrenamiento y 198 de validación procedentes de siete programas ortofotográficos estatales (IN, PA, SC, VA, OH, MA, NJ).

El modelo predice seis clases de segmentación, entre ellas `tee` (zona de salida) y `green` (green), y está diseñado específicamente como componente de un flujo de trabajo de trazado de corredores con revisión visual humana, no como un detector autónomo de alta precisión. Su relevancia radica en que ofrece una línea base abierta (Apache 2.0) y reproducible para tareas de teledetección aplicada al golf, un nicho con escasa oferta de modelos públicos, y en que documenta de forma transparente métricas modestas (IoU de 0,3615 para `tee`) que orientan sobre su uso realista en producción.

El modelo acepta teselas de 512 × 512 píxeles con tres bandas RGB más un cuarto canal constante (`159`, relleno NIR) para mantener compatibilidad con la arquitectura de cuatro canales del modelo base, y se distribuye en formato Safetensors FP16 de aproximadamente 49 MB.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | U-Net con encoder ResNet-34 (`segmentation-models-pytorch`) |
| Parámetros totales | 24.459.238 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de 512 × 512 píxeles, 4 canales) |
| Tipos de cuantización | FP16 Safetensors (pesos almacenados); no se documentan otras cuantizaciones |
| Idiomas soportados | en (etiqueta de idioma del Hub; el modelo no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (FP16, ~49 MB) |
| Entrada | 3 bandas RGB (uint8, 0–255) + 4.º canal constante `159` (`NIR_FILL`) |
| Escala de imagen | 0,3 m por píxel en el suelo (remuestreada desde ortofotos de 0,15–0,30 m) |
| Tamaño de tesela | 512 × 512 píxeles |
| Clases | 6 clases de segmentación (incluye `tee` y `green`) |
| Datos de entrenamiento | 552 teselas de train / 198 de validación en 7 programas ortofotográficos estatales de EE. UU. |
| IoU de validación | `tee`: 0,3615; `green`: 0,6627 (mejor época 8 de 10) |
| QA visual de corredores | 47,8 % de aprobación sobre 251 propuestas revisadas |

## Arquitectura y entrenamiento
El modelo es una U-Net estándar con encoder ResNet-34, construida con la librería `segmentation-models-pytorch`. La entrada es un tensor de cuatro canales: tres bandas RGB en uint8 (0–255) y un cuarto canal constante con valor `159` (`NIR_FILL`), que sustituye a la banda de infrarrojo cercano ausente en las ortofotos RGB. Las imágenes se normalizan con la media y desviación estándar definidas en `preprocessor_config.json`, y se procesan en teselas de 512 × 512 píxeles a 0,3 m/píxel.

El entrenamiento parte de un warm-start desde el checkpoint `tee2` del modelo base `ariadgolf/golf-course-segmentation` y se afina durante 10 épocas (mejor resultado en la época 8) sobre 552 teselas de entrenamiento y 198 de validación, procedentes de siete programas de ortofotos estatales de EE. UU. con licencia abierta (Indiana, Pensilvania, Carolina del Sur, Virginia, Ohio, Massachusetts y Nueva Jersey). Se aplican aumentos de datos de color y de condición leaf-off (sin follaje), orientados a mejorar la robustez frente a variaciones estacionales e iluminación. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa, que no aplican a un modelo de segmentación.

## Capacidades
- Segmentación semántica de imágenes aéreas en seis clases, con clases específicas `tee` y `green`.
- Procesamiento de ortofotografías RGB a 0,3 m/píxel en teselas de 512 × 512 píxeles.
- Compatibilidad con entradas de cuatro canales mediante relleno NIR constante, lo que permite reutilizar checkpoints entrenados con banda NIR.
- Generación de mapas de probabilidad por clase (salida softmax) aptos para umbralización y post-procesado.
- Integración directa con el ecosistema `segmentation-models-pytorch` y `huggingface_hub`.
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de texto; es un modelo puramente visual.
- Capacidades multilingües: no aplica (sin componente de lenguaje).

## Casos de uso
- Trazado asistido de corredores de campo: el modelo genera propuestas de máscaras de `tee` y `green` sobre ortofotos estatales que después se revisan visualmente; el propio autor reporta una tasa de aprobación del 47,8 % sobre 251 propuestas, lo que lo hace adecuado como generador de candidatos en un flujo humano-en-el-bucle.
- Inventario y cartografía de campos de golf: a partir de ortofotos públicas a 0,3 m/píxel se pueden localizar tee boxes y greens para construir bases de datos geoespaciales de instalaciones deportivas.
- Planificación de mantenimiento de campos: la detección de `green` (IoU 0,6627) permite delimitar áreas de césped de alta exigencia para programar siega, riego o tratamientos.
- Análisis de cambios multitemporales: al aplicar el modelo sobre ortofotos de distintas fechas del mismo programa estatal se pueden comparar máscaras de tee y green para detectar reformas o degradación del campo.
- Integración en pipelines de teledetección: el modelo se carga con `smp.from_pretrained` y se ejecuta en inferencia con PyTorch, por lo que puede encadenarse a flujos de teselado, post-procesado y exportación a GeoJSON o shapefile.
- Prototipado de modelos de segmentación en nichos específicos: sirve como punto de partida (fine-tuning) para otros elementos de campos de golf (bunkers, fairways) o para otras instalaciones deportivas con morfología similar.
- Evaluación comparativa de detectores: su licencia Apache 2.0 y sus métricas publicadas lo convierten en una línea base reproducible para comparar enfoques de segmentación en ortofotos RGB de baja resolución.

## Benchmarks y rendimiento
Los únicos datos de rendimiento publicados en la información disponible son las métricas de validación del propio autor:

| Métrica | Valor |
|---|---|
| IoU clase `tee` | 0,3615 |
| IoU clase `green` | 0,6627 |
| Mejor época | 8 de 10 |
| Tasa de aprobación en QA visual de corredores | 47,8 % (251 propuestas revisadas) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo de segmentación de imágenes.

## Requisitos de hardware
- VRAM estimada para inferencia: el checkpoint FP16 ocupa ~49 MB y el modelo tiene 24,46 millones de parámetros; la inferencia sobre una tesela de 512 × 512 × 4 canales requiere del orden de 1–2 GB de VRAM, aunque no se documenta una medición oficial.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; se puede ejecutar en CPU para volúmenes pequeños.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores; también en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: PyTorch con `segmentation-models-pytorch` y `huggingface_hub` (flujo documentado por el autor); no se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares
No se dispone de información sobre modelos comparables de segmentación de campos de golf en la información proporcionada. Como referencia estructural, el propio modelo base `ariadgolf/golf-course-segmentation` (misma familia y arquitectura) es el único punto de comparación documentado, del que este modelo es un fine-tuning especializado en detección de tee boxes con entrada RGB.

| Modelo | Arquitectura | Parámetros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ariadgolf/golf-tee-box-detector-rgb` | U-Net ResNet-34 | 24,46 M | RGB + NIR constante, 512 × 512 | Apache 2.0 | Hugging Face |
| `ariadgolf/golf-course-segmentation` | U-Net (modelo base) | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Precisión modesta en la clase `tee` (IoU 0,3615): el modelo no es fiable como detector autónomo y está pensado para generar propuestas sujetas a revisión visual (47,8 % de aprobación).
- Dependencia de la escala: el modelo espera ortofotos remuestreadas a 0,3 m/píxel; aplicar otras resoluciones sin remuestrear degrada la precisión.
- Dependencia de la entrada de cuatro canales: aunque la entrada es RGB, requiere un cuarto canal constante (`159`) para mantener compatibilidad con la arquitectura; omitirlo produce errores o resultados inválidos.
- Sesgo geográfico: entrenado exclusivamente con ortofotos de siete estados de EE. UU. (IN, PA, SC, VA, OH, MA, NJ); su generalización a otras regiones, tipos de campo o programas ortofotográficos no está validada.
- Sensibilidad a condiciones de imagen: se aplicaron aumentos leaf-off y de color, pero no se documenta robustez frente a nubes, sombras intensas, nieve o imágenes no ortorectificadas.
- Riesgo de falsos positivos en superficies visualmente similares a tee boxes (zonas de arena, césped segado, caminos) no cuantificado en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; el autor solicita enlace a ariad.golf si se utiliza el modelo.
- Caveat de producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo se reporta como 0,0 GB en los metadatos del Hub pese a que la model card indica ~49 MB de pesos, lo que conviene verificar antes de desplegar.
- No dispone de soporte de texto, tool calling ni agentes; cualquier flujo de razonamiento debe implementarse externamente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ariadgolf/golf-tee-box-detector-rgb
- Modelo base: https://huggingface.co/ariadgolf/golf-course-segmentation
- Sitio del autor: https://www.ariad.golf
