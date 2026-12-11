# MadnessOverloaded/garment-routing-front

## Resumen

El modelo `MadnessOverloaded/garment-routing-front` es un clasificador de imágenes basado en ConvNeXt-Tiny, desarrollado por Madhusudan Pareek (usuario de Hugging Face MadnessOverloaded) como prototipo de portafolio del programa EngD de la Universidad Tecnológica de Eindhoven (TU/e). Su función es analizar una fotografía frontal de una prenda textil usada y estimar su estado y daños para alimentar un enrutador de reglas que decide el siguiente ciclo de vida de la prenda: reutilización, exportación, reparación, reconfección o reciclaje. El sistema puede abstenerse y derivar el caso a revisión humana.

El modelo se enmarca en el ámbito de la economía circular textil y la identificación de ecosistemas digitales de textiles. No es un clasificador de propósito general: está entrenado específicamente sobre el Clothing Dataset for Second-Hand Fashion v3 (Zenodo, CC-BY 4.0), con etiquetas de expertos de Wargön Innovation y Myrorna. El repositorio ocupa 0,2 GB y contiene pesos en float16, configuración, temperatura de calibración y umbral de abstención.

Es relevante ahora porque aborda un problema real de la cadena de valor textil (la clasificación manual de prendas usadas) con una evaluación honesta bajo ruido de etiquetas: reporta macro-F1 modestos y compara el acuerdo del modelo con el acuerdo entre expertos humanos, en lugar de reclamar un estado del arte que no alcanza. El modelo es de investigación y apoyo a la decisión, no un clasificador certificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Tiny (red convolucional, variante Tiny) |
| Parametros totales | no disponible (ConvNeXt-Tiny estándar ronda los 28 M, dato no confirmado en la información) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | pesos en float16; inferencia en float32 en la demo de CPU |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | MIT |
| Formato de pesos | `model.fp16.pt` (state dict de PyTorch), más `router.yaml` |

Otros datos del paquete: tamaño de imagen 384, temperatura de calibración ajustada en validación 2,045, umbral de abstención 0,494.

## Arquitectura y entrenamiento

El modelo es un ConvNeXt-Tiny adaptado a clasificación de imágenes de prendas. La entrada es una única fotografía frontal redimensionada a 384 píxeles. La salida alimenta un enrutador de reglas (definido en `router.yaml`) que combina la predicción de uso (4 clases de entrenamiento) con la estimación de condición y daño, y que puede abstenerse cuando la confianza no supera el umbral de 0,494.

El entrenamiento utiliza exclusivamente las estaciones 1 y 2 del Clothing Dataset for Second-Hand Fashion v3 (etiquetas de expertos de Wargön Innovation). La estación 3 (Myrorna) y el conjunto gold nunca entran en entrenamiento ni en el ajuste de temperatura o umbral, lo que permite una evaluación externa. La temperatura de calibración se ajusta sobre validación para reducir el error de calibración esperado (ECE). No se documenta en la información disponible el número de tokens, composición exacta del dataset ni si hubo RLHF/DPO (no aplica a un clasificador de visión). La innovación destacable es metodológica: separación estricta de conjuntos, calibración de temperatura y umbral de abstención, y comparación del acuerdo modelo-experto frente al acuerdo experto-experto.

## Capacidades

- Clasificación de imágenes de prendas en 4 clases de uso (reutilización, exportación, reparación/reconfección/reciclaje colapsadas en "Other", y categorías de entrenamiento).
- Estimación de condición y daño de la prenda (regresión de condición, MAE reportado).
- Enrutamiento a siguiente ciclo de vida mediante reglas configurables en `router.yaml`.
- Abstención automática a revisión humana cuando la confianza es baja (umbral 0,494).
- Calibración de probabilidades mediante temperatura (2,045) para que las confidencias sean interpretables.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de visión de una sola pasada.
- No soporta visión más allá de la fotografía frontal de entrada (el modelo "two-view concat" es una variante separada, no este repositorio).

## Casos de uso

- Apoyo a la clasificación manual en plantas de triaje textil: el operario fotografía la prenda de frente y el modelo sugiere el destino (reutilización, exportación, reciclaje) con una confianza calibrada; si la confianza es baja, el sistema se abstiene y deriva a revisión humana, reduciendo el sesgo de automatización.
- Priorización de inspección: dado un lote de fotografías, el modelo ordena las prendas por incertidumbre para que los expertos revisen primero los casos ambiguos, optimizando el tiempo de los clasificadores humanos.
- Investigación en economía circular textil: sirve como línea base reproducible para estudiar el ruido de etiquetas y el desacuerdo entre expertos en tareas de clasificación de prendas usadas.
- Prototipo de demostración para portafolio y evaluación de ecosistemas digitales de textiles: permite mostrar de extremo a extremo un pipeline de visión más enrutador de reglas con abstención, útil en contextos académicos y de innovación (TU/e EngD).
- Estimación de condición para inventario: el modelo produce una estimación numérica de condición (MAE ~1,0) que puede usarse para segmentar lotes por calidad antes de la venta o exportación, siempre con supervisión humana.
- Docencia y experimentación con calibración: el paquete incluye temperatura y umbral ajustados, lo que lo hace útil para practicar evaluación bajo ruido de etiquetas, intervalos de confianza bootstrap y comparación con líneas base mayoritarias.
- Integración en aplicaciones de decisión con abstención: el enrutador de reglas y el umbral permiten construir interfaces que solo actúan cuando el modelo es fiable, adecuado para entornos donde el coste de un error es alto.

## Benchmarks y rendimiento

Datos reportados en la model card (evaluación real, no inventados):

| Modelo | Test usage macro-F1 (4 clases) | Station 3 usage macro-F1 |
|---|---|---|
| front-only (este repositorio) | 0,343 (IC 95 %: 0,294–0,403) | 0,188 |
| two-view concat | 0,300 | 0,223 |
| baseline mayoritaria | 0,164 | 0,247 |
| techo LightGBM sobre atributos (sin fotos) | 0,405 | no disponible |

Detalle del modelo front-only:

| Split | Usage macro-F1 (4 clases) | Balanced accuracy | Condition MAE | Condition dentro de ±1 | ECE tras temperatura |
|---|---|---|---|---|---|
| test | 0,343 (IC 95 %: 0,294–0,403) | 0,378 | 0,995 | 0,741 | 0,047 |
| station 3 | 0,188 | 0,356 | 1,010 | 0,753 | 0,075 |

Kappa de Cohen en el conjunto gold (IC bootstrap 95 % a nivel de prenda):

| Comparación | Uso | Condición (cuadrática) |
|---|---|---|
| Experto vs experto | 0,193 (0,119–0,271) | 0,308 (0,202–0,410) |
| Modelo vs Wargön (foto Wargön) | 0,079 (0,017–0,152) | no disponible |
| Modelo vs Myrorna (misma foto Wargön) | 0,113 (0,056–0,185) | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; ConvNeXt-Tiny en float32 ocupa del orden de 100–150 MB de pesos, y con activaciones para imágenes de 384 px el consumo es inferior a 1 GB en la mayoría de configuraciones. No se dispone de una cifra oficial en la información.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4090 o incluso una GPU integrada puede ejecutar la inferencia. Para lotes grandes, A100 o H100 no son necesarias pero acelerarían el throughput.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1–2 GB de VRAM; también en CPU (la demo oficial usa CPU con pesos float16 e inferencia float32).
- Opciones de despliegue: PyTorch nativo (state dict `model.fp16.pt`), exportación a TorchScript u ONNX no documentada en la información; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| garment-routing-front (este) | ConvNeXt-Tiny | no disponible (~28 M en variante estándar) | imagen 384 px | macro-F1 test 0,343 | MIT | Hugging Face, repo GitHub |
| two-view concat (variante del mismo autor) | ConvNeXt-Tiny con concatenación de dos vistas | no disponible | dos imágenes | macro-F1 test 0,300 | no disponible | mencionado en la model card |
| LightGBM sobre atributos (techo sin fotos) | Gradient boosting | no aplica | atributos tabulares | macro-F1 test 0,405 | no disponible | línea base del estudio |
| Baseline mayoritaria | regla trivial | no aplica | ninguna | macro-F1 test 0,164 | no aplica | línea base del estudio |

No se dispone de comparación con otros clasificadores públicos de prendas usadas en la información proporcionada.

## Limitaciones y advertencias

- Los pesos del enrutador en `configs/router.yaml` son marcadores ilustrativos, no reflejan análisis de ciclo de vida (LCA) ni capacidades reales de socios.
- Las clases Repair, Remake y Energy recovery colapsan en la clase de entrenamiento "Other", lo que limita la granularidad del enrutamiento.
- El desacuerdo entre expertos es elevado (kappa experto-experto de 0,193 en uso); el kappa del modelo (0,079–0,113) debe leerse en ese contexto y no como una medida absoluta de calidad.
- La estación 3 verifica un segundo sitio sueco, no otro país; la generalización geográfica no está demostrada.
- El macro-F1 absoluto es modesto (0,343 en test); la afirmación del autor es una evaluación cuidadosa bajo ruido de etiquetas, no un estado del arte.
- Las fotografías gold de Myrorna faltan en el archivo, por lo que sus anotaciones se puntúan con la foto de Wargön de la misma prenda.
- Uso previsto exclusivamente de investigación y apoyo a la decisión: no apto para triaje no supervisado, evidencia de responsabilidad ampliada del productor (EPR), identificación de fibras por foto ni autenticación de marcas.
- La demo en CPU carga pesos float16 y ejecuta inferencia en float32, lo que puede introducir diferencias numéricas menores.
- Licencia MIT permite uso comercial del código y pesos, pero el dataset subyacente es CC-BY 4.0 y requiere atribución; verificar obligaciones de atribución en producción.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos positivos en la clasificación; la abstención mitiga parcialmente este riesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MadnessOverloaded/garment-routing-front
- Repositorio de código: https://github.com/MadMods96/garment-routing
- Dataset (Zenodo): https://doi.org/10.5281/zenodo.13788681
- Cita del dataset: Farrukh Nauman, RISE, Wargön Innovation AB, Myrorna AB, Vinnova / EU CISUTAC, CC-BY 4.0.
