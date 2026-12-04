# jxxxll/scrollstitch-onnx

## Resumen

Scroll Stitch ONNX v2 es un modelo de visión por computador en formato ONNX, desarrollado por el usuario jxxxll, diseñado específicamente para la funcionalidad de unión de capturas de pantalla con desplazamiento vertical (scroll stitching) dentro de las aplicaciones Merge Images. No es un modelo de lenguaje ni un modelo generativo: es un modelo geométrico especializado que, dadas dos imágenes RGB consecutivas de una captura con scroll, estima la geometría de solapamiento y recorte necesaria para componer una imagen continua.

El modelo recibe dos imágenes redimensionadas a 384×224 en formato NCHW float32 con normalización ImageNet, junto con un vector de ocho elementos que codifica características geométricas (dimensiones originales en escala logarítmica y ratios entre dimensiones). Como salida devuelve cuatro señales: una probabilidad de desplazamiento hacia delante, una geometría coherente de solapamiento y recorte, estimaciones independientes de elementos de interfaz (chrome) por fotograma, y un margen de alineación entre dirección forward y reverse.

Su relevancia es acotada pero concreta: resuelve un problema de ingeniería muy específico (la composición automática de capturas largas) con un modelo pequeño, cuantizado a fp16 y empaquetado en ONNX para despliegue ligero. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es de 0.0 GB, lo que sugiere un artefacto de muy pequeño tamaño o que los pesos aún no se han subido de forma sustancial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional geométrica (detalles no disponibles); entrada de dos imágenes 384×224 NCHW float32 + vector geométrico de 8 elementos |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | fp16 (el modelo se distribuye en fp16); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | CDLA-Permissive-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna (número de capas, tipo de backbone convolucional, mecanismo de fusión de las dos ramas de imagen). Lo que sí se especifica es el contrato de entrada: dos imágenes RGB en NCHW float32 a 384×224 con normalización ImageNet, más un vector de ocho elementos con características logarítmicas de las dimensiones originales y ratios de dimensiones. La salida incluye probabilidad de scroll hacia delante, geometría de solapamiento y recorte, estimaciones de chrome por fotograma y margen de alineación forward/reverse.

El entrenamiento se realizó sobre el dataset sintético público `scrollstitch-pairs`. No se redistribuyen capturas reales de páginas web de terceros; los casos de validación locales permanecen como entradas de evaluación privadas. La model card remite a `scrollstitch_model.json` para la certificación exacta de procedencia de los datos, el contrato de entrada/salida, la procedencia del checkpoint y las métricas de validación, pero esos datos no están incluidos en la información proporcionada. No se documenta uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de visión de este tipo.

## Capacidades

- Estimación de probabilidad de desplazamiento hacia delante entre dos capturas consecutivas.
- Cálculo de geometría de solapamiento y recorte coherente entre fotogramas.
- Estimación independiente de elementos de interfaz (chrome) por cada fotograma.
- Cálculo de margen de alineación entre dirección forward y reverse.
- Detección de entradas inciertas para permitir fallback a concatenación directa sin recorte ni reparación.
- Manejo de scroll horizontal mediante rotación alrededor del modelo vertical (gestionado por la aplicación, no por el modelo).
- Rechazo de entradas invertidas, no relacionadas o malformadas: no fuerza uniones incorrectas.

## Casos de uso

- Composición de capturas largas en aplicaciones de edición de imágenes: la app Merge Images captura varios fotogramas con scroll y el modelo calcula el solapamiento y recorte para unirlos en una sola imagen continua, evitando duplicaciones y cortes.
- Automatización de documentación de páginas web: un script captura una página con scroll y usa el modelo para reconstruir la vista completa sin intervención manual, útil en QA visual y archivo de evidencias.
- Integración en herramientas de accesibilidad: generar capturas completas de contenido que de otro modo requeriría múltiples pantallas, con recorte automático de chrome repetido.
- Procesamiento por lotes en pipelines de visión: al ser ONNX fp16, puede ejecutarse en CPU o GPU con ONNX Runtime dentro de flujos automatizados de captura y postprocesado.
- Validación de regresiones visuales: comparar capturas completas reconstruidas entre versiones de una web para detectar cambios de layout.
- Filtrado de entradas no válidas: el margen forward/reverse y la probabilidad de scroll permiten descartar pares de imágenes que no forman una secuencia de scroll, evitando uniones erróneas en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que las métricas de validación están en `scrollstitch_model.json`, pero dicho archivo no se incluye en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; por el tamaño de entrada (dos imágenes 384×224) y el formato fp16, es un modelo muy ligero, probablemente ejecutable en CPU.
- GPU recomendadas: no disponible; cualquier GPU con soporte ONNX Runtime (incluidas iGPU) debería ser suficiente.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna e incluso en CPU, dado el reducido tamaño de entrada.
- Opciones de despliegue: ONNX Runtime (principal), integración directa en aplicaciones de escritorio o móviles vía ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de stitching de capturas con scroll empaquetados en ONNX y con licencia permisiva.

## Limitaciones y advertencias

- Modelo de nicho: solo resuelve stitching de capturas con scroll; no es un modelo de propósito general.
- Entrenado exclusivamente con datos sintéticos (`scrollstitch-pairs`); el rendimiento en capturas reales de páginas web no está validado públicamente.
- No debe reparar ni forzar uniones en entradas invertidas, no relacionadas o malformadas; la aplicación debe respetar el umbral de confianza y hacer fallback.
- El scroll horizontal se gestiona por rotación en la aplicación, no por el modelo; no se debe esperar soporte nativo de horizontal.
- Sin métricas de validación públicas en la información disponible; no se puede evaluar su precisión real.
- Licencia CDLA-Permissive-2.0: permisiva para uso comercial, pero conviene revisar los términos exactos antes de redistribuir.
- Repositorio con 0 descargas y 0 likes: sin validación por parte de la comunidad.
- El tamaño del repo es 0.0 GB, lo que puede indicar que los pesos no están efectivamente publicados o son extremadamente pequeños; verificar antes de integrar en producción.

## Enlaces

- Hugging Face: https://huggingface.co/jxxxll/scrollstitch-onnx
- Dataset sintético de entrenamiento: `scrollstitch-pairs` (referenciado en la model card; no se proporciona URL directa)
- Contrato y métricas: `scrollstitch_model.json` (referenciado en la model card; no se proporciona URL directa)
