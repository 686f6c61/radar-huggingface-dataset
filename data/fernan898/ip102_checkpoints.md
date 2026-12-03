# fernan898/ip102_checkpoints

## Resumen

`fernan898/ip102_checkpoints` es un repositorio de checkpoints y resultados experimentales para clasificación de 102 especies de plagas agrícolas del dataset IP102, desarrollado por Fernando López Hernández. No es un modelo único listo para usar, sino un conjunto de pesos ConvNeXt (Tiny y Base) organizados en torno a un experimento de clasificación jerárquica en cascada: un router que predice el cultivo (8 clases) y ocho especialistas por cultivo, comparados contra un clasificador plano.

El objetivo declarado es medir si una cascada jerárquica (cultivo → especie) supera a un clasificador plano sobre el mismo dataset, con especial atención al desbalance de clases (35 clases con menos de 200 imágenes de train) y a la similitud entre especies. El repositorio incluye el notebook (marimo) que reproduce el experimento, los pesos `*_best.pth`/`*_last.pth`, un `auditoria.json` con índices de test con fuga y sin fuga, y tablas de resultados en CSV.

La relevancia es acotada: se trata de un trabajo de investigación aplicada a visión por computador en agricultura, con resultados modestos (F1 macro de 0.720 en el mejor caso, cascada suave con router combinado) y un repositorio de 264 GB. La licencia no está declarada. Los resultados se reportan sobre el test completo y sobre un test sin fuga de 15 756 imágenes, dado que el 30.3% del test original tiene casi-copias en train con umbral de similitud 0.97.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (Tiny y Base) con cascada jerárquica router + especialistas y head MoE lineal |
| Parametros totales | 27.9 M (Tiny), 87.6 M (Base), 175.3 M (ensamble plano 2×Base); HeadMoE 112 750 |
| Parametros activos | no disponible (no es MoE de cómputo condicional; el router selecciona especialista) |
| Longitud de contexto | no disponible (modelo de visión, entrada 224/384/448 px) |
| Tipos de cuantizacion | no disponible (pesos en `.pth` de PyTorch) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin texto) |
| Licencia | no disponible |
| Formato de pesos | `.pth` (PyTorch); librería `timm` |

## Arquitectura y entrenamiento

El trabajo se apoya en ConvNeXt preentrenado en ImageNet: `convnext_tiny.in12k_ft_in1k` para el modelo pequeño (224 px) y `convnext_base.fb_in22k_ft_in1k` para el plano y los especialistas (384 px). El clasificador plano final es un ensamble de dos ConvNeXt-Base. La cascada añade un router ConvNeXt-Base inicializado desde el plano que predice el cultivo (8 clases), y ocho especialistas ConvNeXt-Base, uno por cultivo, con 8 a 19 clases cada uno. El HeadMoE es un router más ocho cabezas lineales sobre embeddings de 1024 dimensiones (112 750 parámetros entrenables).

El entrenamiento usa AdamW (weight decay 0.05), EMA 0.999, mixup/cutmix, label smoothing, pérdida ponderada por clase para el desbalance, parada temprana, semilla 42, AMP y `torch.compile`. Los especialistas se entrenan con backbone congelado (`freeze_backbone=True`) según el notebook, aunque la tabla de parámetros del autor los cuenta como enteramente entrenables. Los hiperparámetros principales: lr 1e-4 con drop-path 0.3 y batch efectivo 256 para Tiny; lr 1e-4 con drop-path 0.4 y 40 épocas para Base a 384 px (mejor F1 de validación, 0.7127); 448 px con batch efectivo 32 da 0.7055; lr 2e-4 con drop-path 0.5 y label smoothing 0.2 da 0.7037. El tiempo de entrenamiento es una estimación del notebook (≈0.5 h en total en una RTX PRO 6000 Blackwell).

## Capacidades

- Clasificación de imágenes en 102 clases de plagas agrícolas agrupadas en 8 cultivos (arroz, maíz, trigo, remolacha, alfalfa, vid, cítricos, mango).
- Predicción jerárquica en dos niveles: cultivo (router) y especie (especialista por cultivo).
- Modo plano alternativo: clasificación directa de las 102 clases con ensamble de dos ConvNeXt-Base.
- Probabilidades calibradas de forma moderada (ECE 0.079 en la cascada suave), útiles para umbrales de confianza.
- No soporta tool calling, function calling, agentes, texto, visión general, audio ni modo thinking: es un clasificador de imagen cerrado a un dominio.
- Multilingüismo no aplicable (no procesa texto).

## Casos de uso

- Monitorización de plagas en cultivos de arroz: el especialista de arroz clasifica entre sus clases asignadas a partir de imágenes de campo, con el router fijando el cultivo cuando se conoce de antemano.
- Trampas de feromonas con cámara: el modelo Tiny (27.9 M, 15 s sobre 22 619 imágenes de test con TTA) permite inferencia de bajo coste en dispositivos con GPU modesta para conteo automatizado de capturas.
- Triaje en aplicación móvil: el clasificador plano de dos ConvNeXt-Base ofrece F1 macro de 0.717 sobre las 102 clases, adecuado cuando no se conoce el cultivo y se quiere una primera predicción con probabilidad asociada.
- Priorización de inspecciones: usando la confianza calibrada (ECE 0.079), las predicciones por debajo de un umbral se derivan a revisión humana, concentrando el esfuerzo en los casos dudosos.
- Investigación en clasificación jerárquica: el repositorio sirve como banco de pruebas reproducible (notebook marimo, `auditoria.json`, `resultados/`) para comparar cascada dura, cascada suave y ensamble plano sobre IP102.
- Detección de errores sistemáticos entre especies casi idénticas: útil para diseñar campañas de recogida de datos dirigidas a pares confundibles como *blister beetle* / *legume blister beetle* o *beet army worm* / *cabbage army worm*.
- Evaluación con fuga controlada: los índices de test con y sin fuga permiten medir el efecto de casi-duplicados en la métrica, práctica útil para auditar otros clasificadores sobre IP102.

## Benchmarks y rendimiento

Resultados sobre el test completo (22 619 imágenes), según la model card:

| Modelo | Accuracy | F1 macro | F1 clases pequeñas |
|---|---|---|---|
| ConvNeXt-Tiny (`H_super_reg`) | 0.759 | 0.692 | — |
| Plano 2×Base (`PLANO_FINAL`) | 0.782 | 0.717 | 0.667 |
| Cascada dura (router) | 0.780 | 0.714 | 0.663 |
| Cascada dura (router implícito) | 0.783 | 0.719 | 0.669 |
| Cascada suave (router combinado) | 0.784 | 0.720 | 0.672 |

Validación F1 de los experimentos principales: `H_super_reg` 0.7003; `B1_384` 0.7127; `B2_448` 0.7055; `B3_384_var` 0.7037. El router alcanza precisión de cultivo 0.964 en validación y 0.874 en test. Con el cultivo conocido, los especialistas logran accuracy 0.863 frente a 0.858 del plano restringido. Calibración de la cascada suave: aciertos 17 730 (78.4%) con P media de la clase verdadera 0.757; errores 4 889 (21.6%) con P media 0.066 y confianza media 0.586; ECE 0.079. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) por tratarse de un clasificador de imagen de dominio específico.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por tamaño, ConvNeXt-Tiny a 224 px cabe en GPUs de 4-6 GB en FP32 y menos en FP16; ConvNeXt-Base a 384 px requiere del orden de 8-12 GB en FP16 para inferencia con batch moderado; el ensamble de dos Base duplica el cómputo.
- GPU usada en el experimento: NVIDIA RTX PRO 6000 Blackwell para entrenamiento e inferencia con TTA.
- Cabe en GPU de consumo: sí para Tiny (p. ej. RTX 3060/4060); Base a 384 px es viable en RTX 3090/4090 con batch pequeño.
- Despliegue: PyTorch + `timm` 1.0.31 (versión fijada por el autor); no se documentan exportaciones a ONNX, TensorRT, GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 10.2 ms/imagen para el ensamble plano 2×Base con TTA; 230 s para el test completo con el plano, 346 s con plano + router, 461 s con plano + router + un especialista y 1271 s con todos los modelos; ConvNeXt-Tiny procesa el test completo en 15 s.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia interna del propio repositorio, la comparación relevante es entre sus variantes:

| Variante | Parámetros | F1 macro (test) | Licencia | Disponibilidad |
|---|---|---|---|---|
| ConvNeXt-Tiny plano | 27.9 M | 0.692 | no disponible | pesos `.pth` en el repo |
| Plano 2×Base | 175.3 M | 0.717 | no disponible | pesos `.pth` en el repo |
| Cascada suave | 87.6 M por componente | 0.720 | no disponible | pesos `.pth` en el repo |

## Limitaciones y advertencias

- Licencia no declarada: no hay garantía de uso comercial; conviene contactar con el autor antes de desplegar en producción.
- El repositorio pesa 264.1 GB, lo que dificulta su descarga y almacenamiento; no está pensado como paquete ligero de inferencia.
- Fuga de datos en el test: el 30.3% de las imágenes de test (6 863) tienen casi-copia en train con umbral 0.97; las métricas sobre el test completo están infladas respecto al test sin fuga (15 756 imágenes).
- El cuello de botella es el router: su precisión de cultivo cae de 0.964 en validación a 0.874 en test, y los errores en cascada se propagan al especialista.
- Confusión entre especies casi idénticas (*blister beetle* / *legume blister beetle*, *beet army worm* / *cabbage army worm*), que concentra buena parte de los fallos.
- Calibración moderada (ECE 0.079) y confianza media de 0.586 en los errores: no conviene usar el modelo sin umbral de revisión humana.
- Desbalance de clases: 35 clases con menos de 200 imágenes de train; el F1 de clases pequeñas (0.672 en el mejor caso) es notablemente inferior al global.
- Dominio cerrado: solo 102 especies de 8 cultivos; no generaliza a otras plagas ni a otras condiciones de imagen no representadas en IP102.
- El notebook entrena especialistas con backbone congelado, pero la tabla de parámetros los cuenta como entrenables; hay inconsistencia documental que conviene verificar al reproducir.
- No hay información sobre sesgos demográficos o geográficos más allá de la composición del dataset IP102.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fernan898/ip102_checkpoints
- Dataset de origen en Kaggle: https://www.kaggle.com/datasets/rtlmhjbn/ip02-dataset
- No se han encontrado en la información proporcionada enlaces a paper, blog, demo, repositorio de código independiente ni página del autor.
