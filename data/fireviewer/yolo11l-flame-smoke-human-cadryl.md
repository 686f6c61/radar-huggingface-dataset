# fireviewer/yolo11l-flame-smoke-human-cadryl

## Resumen

YOLO11L flame-smoke-human-cadryl es un modelo de detección de objetos basado en la arquitectura YOLO11L de Ultralytics, ajustado por el autor fireviewer para detectar dos clases: llama (flame) y humo (smoke). Se trata de un comparador histórico entrenado sobre un corpus muy reducido de 566 imágenes revisadas manualmente, procedentes de siete exportaciones ZIP de Cadryl, y parte de los pesos COCO de YOLO11L. El modelo se entrenó a una resolución de 928 píxeles y se publica principalmente para reproducir un experimento de entrenamiento con verificación humana y comparar un detector de dos clases.

La relevancia de este checkpoint es metodológica más que operativa: documenta de forma explícita el reparto de datos (396 imágenes de entrenamiento, 85 de validación y 85 de test reservado), el recibo del dataset y los resultados en un test externo filtrado. El autor advierte que se trata de un corpus pequeño y que los resultados de validación no establecen un rendimiento amplio como detector de incendios. La licencia declarada es AGPL-3.0 y el repositorio ocupa 39,9 GB, lo que incluye los pesos y el estado del optimizador para reanudar el entrenamiento.

El modelo no es un modelo de lenguaje ni un sistema multimodal generativo: es un detector de objetos de una sola etapa, por lo que su evaluación se realiza con métricas de detección (mAP, recall) y no con benchmarks de razonamiento o generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11L (detector de objetos de una etapa, familia Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (se publican pesos best.pt y last.pt; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt) mediante Ultralytics; best.pt y last.pt con estado del optimizador |
| Resolucion de entrenamiento | 928 píxeles |
| Clases | 0 flame, 1 smoke |
| Imagenes de entrenamiento | 566 (396 train, 85 validacion, 85 test reservado) |
| Punto de partida | Pesos COCO de Ultralytics YOLO11L |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11L de Ultralytics, un detector de objetos de una etapa con backbone y cuello de agregación de características y una cabeza de predicción densa. Se inicializa desde los pesos preentrenados en COCO de YOLO11L y se ajusta fino sobre un conjunto de 566 imágenes etiquetadas con dos clases (llama y humo) a una resolución de 928 píxeles. El autor indica que solo se consideran elegibles imágenes de siete exportaciones ZIP de Cadryl revisadas humanamente, y que ninguna verificación de tipo Luna, Terra o solo YOLO cualifica una imagen para el conjunto.

El reparto de datos se separa por nombre de fichero, píxeles decodificados y grupos de pHash, con el fin de evitar fugas entre subconjuntos. El conjunto de test queda reservado y no se usa para seleccionar best.pt. El repositorio incluye un dataset_receipt.json con la revisión exacta de la fuente y los recuentos de cada split, y los ficheros best.pt y last.pt conservan el estado del optimizador para permitir reanudar el entrenamiento. No se documentan en la información disponible detalles sobre composición del dataset más allá de los recuentos, ni sobre técnicas de aumento de datos, función de pérdida o número total de épocas.

## Capacidades

- Detección de objetos en imágenes con dos clases: llama (flame) y humo (smoke).
- Localización mediante cajas delimitadoras con puntuación de confianza por detección.
- Inferencia sobre imágenes individuales a 928 píxeles mediante la API de Ultralytics (`YOLO(...).predict`).
- Integración con el ecosistema Ultralytics y descarga de pesos vía `huggingface_hub`.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión descriptiva, audio ni otras modalidades generativas.

## Casos de uso

- Reproducción del experimento de entrenamiento: el checkpoint permite replicar el ajuste fino sobre el subconjunto Cadryl de 566 imágenes y comparar el detector de dos clases con otras variantes, gracias a que best.pt y last.pt conservan el estado del optimizador.
- Comparación de detectores en investigación: sirve como comparador histórico frente a otros checkpoints en el test externo filtrado FireAndSmoke, con métricas publicadas de mAP50, mAP50-95 y recall a confianza 0,25.
- Validación de pipelines de anotación: las imágenes de referencia anotadas y el recibo del dataset permiten comprobar el formato de anotación y el flujo de revisión humana antes de escalar a corpus mayores.
- Prototipado de detección de llama y humo en entornos controlados: para pruebas de concepto donde se acepta un rendimiento limitado y se mantiene revisión humana, el modelo ofrece una línea base rápida de ejecutar con Ultralytics.
- Docencia y experimentación con YOLO11: el modelo ilustra el flujo completo de ajuste fino desde pesos COCO, reparto por pHash y evaluación con test reservado, útil en cursos y talleres.
- Evaluación de robustez y sesgos de dominio: al estar entrenado sobre una población estrecha, permite estudiar cómo se degrada un detector cuando cambia la distribución de imágenes respecto al corpus original.
- No se recomienda su uso como sistema de alarma o seguridad en producción sin validación adicional y revisión humana, según advierte el propio autor.

## Benchmarks y rendimiento

| Metrica | Conjunto | Valor |
|---|---|---|
| mAP50 | Validacion de entrenamiento (85 imagenes, 106 cajas de referencia, epoca 157) | 62,35 % |
| mAP50-95 | Validacion de entrenamiento (85 imagenes, 106 cajas de referencia, epoca 157) | 33,15 % |
| mAP50 | Test externo filtrado FireAndSmoke (pesos best publicados) | 24,22 % |
| mAP50-95 | Test externo filtrado FireAndSmoke (pesos best publicados) | 8,76 % |
| Recall a confianza 0,25 | Test externo filtrado FireAndSmoke (pesos best publicados) | 27,00 % |

Los resultados de validación corresponden al snapshot de la época 157 sobre el split de validación de 85 imágenes. Los resultados externos se obtienen sobre una población filtrada de dos clases y se detallan, junto con el protocolo y los umbrales, en la documentación del autor. No se dispone de comparación numérica con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; como referencia, un detector YOLO11L a 928 píxeles requiere típicamente varios GB de VRAM, pero el dato exacto no está documentado en la información disponible.
- GPU recomendadas: no disponible; al ser un modelo Ultralytics, puede ejecutarse en GPU NVIDIA con CUDA y en CPU, aunque no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el tamaño del repositorio (39,9 GB) incluye pesos y estado del optimizador, no solo el checkpoint de inferencia.
- Opciones de despliegue: Ultralytics (Python) es la vía documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de detector.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Clases | Resolucion | mAP50 (test externo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fireviewer/yolo11l-flame-smoke-human-cadryl | flame, smoke | 928 px | 24,22 % | AGPL-3.0 | Hugging Face |
| YOLO11L COCO (Ultralytics) | 80 clases COCO | variable | no aplica (otro dominio) | AGPL-3.0 | Ultralytics |
| Otros detectores del catalogo FireViewer | no disponible | no disponible | no disponible | no disponible | Hugging Face (catalogo FireViewer) |

La información proporcionada no incluye resultados numéricos de los modelos alternativos, por lo que la comparación cuantitativa no está disponible. El autor remite a la comparación de detectores de diciembre y al catálogo FireViewer para los detectores seleccionados.

## Limitaciones y advertencias

- Corpus de entrenamiento muy pequeño (566 imágenes), lo que limita la generalización a dominios y condiciones de iluminación distintos.
- El propio autor advierte que los resultados de validación no establecen un rendimiento amplio como detector de incendios.
- Caída acusada entre validación y test externo (mAP50 de 62,35 % a 24,22 %), indicativa de sobreajuste o de cambio de distribución.
- Recall bajo en el test externo (27,00 % a confianza 0,25), con riesgo de falsos negativos en escenarios críticos.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red y distribución; revisar compatibilidad antes de uso comercial.
- Las imágenes conservan sus propios términos de uso, independientes de la licencia del checkpoint.
- No se documentan sesgos específicos ni evaluación por subgrupos demográficos o condiciones ambientales.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de detecciones espurias o cajas mal localizadas fuera del dominio de entrenamiento.
- Uso en sistemas sensibles (alarmas, seguridad, extinción) requiere revisión humana y validación adicional.
- No se documentan idiomas ni capacidades de texto, por lo que no debe evaluarse como modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fireviewer/yolo11l-flame-smoke-human-cadryl
- Recibo del dataset: dataset_receipt.json (en el repositorio del modelo)
- Snapshot de validación: validation_latest.json (en el repositorio del modelo)
- Documentación de resultados y protocolos: https://github.com/fireviewer/Fireviewer_doc/blob/main/docs/public/HUGGINGFACE.md#résultats-et-protocoles
- Catálogo FireViewer: https://huggingface.co/spaces/fireviewer/README/blob/main/docs/RESOURCE_INDEX.md
- Dataset de anotaciones de referencia: https://huggingface.co/datasets/fireviewer/fireviewer_fire_smoke_flame_v3_native
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
