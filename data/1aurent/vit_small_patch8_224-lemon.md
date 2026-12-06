# 1aurent/vit_small_patch8_224.lemon

## Resumen

LEMON es un backbone de extracción de características basado en Vision Transformer (ViT-Small) especializado en morfología nuclear de células individuales para patología computacional. Lo desarrolla el equipo de Loïc Chadoutaud, Alice Blondel, Hana Feki, Jacqueline Fontugne, Emmanuel Barillot y Thomas Walter, y esta versión concreta la publica el usuario 1aurent en Hugging Face como conversión al formato de `timm`. El modelo resuelve el problema de obtener representaciones densas y transferibles de núcleos celulares a partir de imágenes de microscopio de muy baja resolución espacial (40x40 píxeles), un regimen donde los modelos de visión generalistas rinden mal.

La relevancia actual del modelo radica en su naturaleza de *foundation model* de dominio: se ha preentrenado de forma auto-supervisada con MoCo v3 sobre aproximadamente 10 millones de recortes de células individuales extraídos de cerca de 10.000 portaobjetos del consorcio TCGA. Con solo 21,7 millones de parámetros y un tamaño de repositorio de 0,1 GB, es un modelo ligero pensado para servir como extractor de *embeddings* aguas arriba de clasificadores, pipelines de segmentación o análisis morfológico cuantitativo.

Arquitectónicamente es un ViT-Small con parches de 8x8 píxeles sobre entradas de 40x40x3, lo que produce una rejilla de 5x5 tokens por imagen. Su licencia MIT y su integración nativa en `timm` facilitan su adopción tanto en investigación como en productos comerciales de patología digital.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Small), backbone de extracción de características |
| Parametros totales | 21.378.816 (21,7 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 40x40x3 con parches 8x8x3) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión completa; compatible con cuantización posterior vía timm/PyTorch) |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (cargable con `timm.create_model`) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer de tamaño *small* con parcheado de 8x8 píxeles y resolución de entrada de 40x40 píxeles. Esto genera una secuencia muy corta de tokens (25 parches más el token de clase), lo que explica su bajo coste computacional pese a mantener la estructura transformer estándar con atención global. La cabeza de clasificación se sustituye por una proyección de características, de modo que la salida es un vector de *embedding* por imagen de entrada.

El entrenamiento es auto-supervisado mediante MoCo v3 (contrastivo con memoria de cola), sobre aproximadamente 10 millones de recortes de células individuales de 40x40 píxeles provenientes de unas 10.000 láminas TCGA. No se dispone de información sobre el número exacto de tokens vistos, la composición detallada del dataset, ni sobre fases posteriores de ajuste supervisado o preferencias. La innovación principal es el dominio de preentrenamiento: representaciones especializadas en morfología nuclear, un objetivo distinto al de los ViT preentrenados en ImageNet, que se traduce en *embeddings* más útiles para tareas de patología celular.

## Capacidades

- Extracción de *embeddings* de imágenes de células individuales (40x40x3) para tareas aguas abajo.
- Representaciones auto-supervisadas especializadas en morfología nuclear y textura celular.
- Uso como backbone congelado o ajustable en clasificación, clustering y recuperación por similitud.
- Integración directa con `timm` para carga, transformaciones y evaluación.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingües (modelo puramente visual).
- Sin modo *thinking*, visión generalista ni audio: su alcance es el análisis de recortes celulares de patología.

## Casos de uso

- Clasificación de tipos celulares: usar los *embeddings* del modelo como entrada a un clasificador lineal o MLP entrenado con anotaciones de patólogo, aprovechando que las representaciones ya capturan morfología nuclear.
- Detección de atipia y grading tumoral: extraer características de cada núcleo segmentado en una lámina y agregarlas por región para predecir grado histológico, con un coste de cómputo muy bajo (21,7 M de parámetros).
- Recuperación de células similares (*retrieval*): indexar *embeddings* en una base vectorial para buscar núcleos morfológicamente parecidos dentro de un cohorte, útil en control de calidad y revisión de casos.
- Agrupamiento no supervisado de poblaciones celulares: aplicar clustering sobre los vectores de características para descubrir subtipos morfológicos sin etiquetas, un flujo habitual en análisis exploratorio de tejidos.
- Preentrenamiento de pipelines de patología computacional: inicializar un backbone con pesos LEMON y ajustarlo con pocos datos etiquetados, reduciendo la dependencia de grandes conjuntos anotados.
- Control de calidad de segmentación: comparar la distribución de *embeddings* de núcleos segmentados frente a una referencia para detectar artefactos de tinción, desenfoque o errores de segmentación.
- Análisis de cohorts TCGA a gran escala: procesar millones de recortes celulares con un modelo ligero que cabe en una sola GPU consumer, permitiendo estudios morfológicos masivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para lotes pequeños; el modelo pesa unos 85 MB en precisión completa.
- GPU recomendadas: cualquier GPU moderna; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo es tan pequeño que la GPU no suele ser el cuello de botella.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM; también puede ejecutarse en CPU para lotes moderados.
- Opciones de despliegue: `timm` + PyTorch (vía nativa), exportación a ONNX o TorchScript, y servicio con FastAPI o TorchServe. No aplica vLLM, llama.cpp ni Ollama, al no ser un modelo generativo de texto.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamaño del modelo y la secuencia de 25 tokens, se espera un throughput muy alto en GPU, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Preentrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LEMON (este modelo) | 21,7 M | 40x40x3, parche 8 | MoCo v3 sobre ~10 M células TCGA | MIT | Hugging Face (`1aurent/vit_small_patch8_224.lemon`) |
| ViT-Small ImageNet (timm) | ~22 M | 224x224x3, parche 16 | Supervisado en ImageNet | Apache 2.0 / MIT según variante | Hugging Face / timm |
| CTransPath / backbones de patología | no disponible | no disponible | Auto-supervisado en parches de tejido | no disponible | no disponible |

La comparación con backbones de patología a nivel de tejido no es directa: LEMON opera sobre recortes celulares de 40x40 píxeles, no sobre parches de tejido de 224x224. Frente a un ViT-Small de ImageNet, la diferencia clave es el dominio de preentrenamiento y la resolución de entrada, no el tamaño del modelo.

## Limitaciones y advertencias

- Modelo de visión sin capacidades lingüísticas: no genera texto, no razona y no admite instrucciones.
- Entrenado exclusivamente con recortes de 40x40 píxeles: no debe usarse con imágenes de otra resolución sin el redimensionado adecuado, y su rendimiento fuera del dominio celular es incierto.
- Sesgos potenciales derivados del dataset TCGA: sobrerrepresentación de ciertos tipos tumorales, protocolos de tinción y centros; puede generalizar mal a otras cohortes o técnicas de tinción.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de *embeddings* poco informativos en imágenes fuera de distribución (artefactos, necrosis, mala calidad).
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar las condiciones de los datos TCGA originales si se redistribuyen derivados.
- El modelo card no documenta métricas de validación ni protocolos de evaluación; para producción se recomienda validar en el dominio concreto antes de desplegar.
- Repositorio con muy pocas descargas y sin *likes*: ecosistema limitado, poca validación comunitaria y soporte reducido.

## Enlaces

- Hugging Face: https://huggingface.co/1aurent/vit_small_patch8_224.lemon
- Modelo original: https://huggingface.co/aliceblondel/LEMON
- Paper LEMON: https://arxiv.org/abs/2603.25802
- Repositorio HistoSSLscaling (imagen de ejemplo): https://github.com/owkin/HistoSSLscaling
- Documentación de timm: https://github.com/huggingface/pytorch-image-models
