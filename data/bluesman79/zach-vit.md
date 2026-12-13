# Bluesman79/ZACH-ViT

## Resumen

ZACH-ViT es una arquitectura de vision transformer compacta desarrollada por Athanasios Angelakis (publicada bajo el identificador Bluesman79). Su rasgo distintivo es que agrupa las representaciones de los parches (patch pooling) sin emplear token de clase (CLS) ni embeddings posicionales, lo que reduce drásticamente el número de parametros: 248.712 parametros entrenables en la configuracion de ocho clases. El modelo esta pensado para clasificacion de imagenes medicas y se evalua sobre siete conjuntos de datos MedMNIST.

La familia incluye una variante geometrica, hZACH-ViT, que mantiene el mismo backbone pero permite elegir la geometria del clasificador (plano euclideo, bola de Poincare, bola de Klein o esfera) y su curvatura. Esta variante conecta con investigacion reciente en aprendizaje hiperbolico y robustez adversarial, presentada en el workshop NeurReps de NeurIPS 2026. El modelo se distribuye a traves del paquete Python `zachvit` (version 2.0.1) y es entrenable en CPU.

Es relevante ahora porque propone un sesgo inductivo alternativo para transformers de vision en regimenes de pocos datos, y porque su estudio de curvatura y saturacion en la frontera de Poincare aporta evidencia sobre fallos adversarios en clasificadores hiperbolicos. Cabe subrayar que los pesos del repositorio se inicializan de forma aleatoria: no son un checkpoint entrenado y requieren entrenamiento antes de producir predicciones utiles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer compacto con patch pooling sin token CLS ni embeddings posicionales |
| Parametros totales | 248.712 (ZACH-ViT, 8 clases); 248.705 (variantes euclidea, Poincare, Klein y esferica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; entrada de 224 × 224 px con parches de 16 × 16) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (etiqueta de idioma del repositorio); el modelo procesa imagenes, no texto |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos inicializados aleatoriamente en PyTorch; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

ZACH-ViT es un transformer de vision que divide la imagen en parches de 16 × 16 sobre entradas de 224 × 224 pixeles y agrega las representaciones de los parches mediante promedio, prescindiendo del token de clase y de los embeddings posicionales habituales. La representacion resultante es un vector de 64 dimensiones accesible mediante `model.features(images)`. La cabeza de clasificacion puede ser lineal (ZACH-ViT) o basada en prototipos (variante euclidea), y en hZACH-ViT puede situarse en una variedad curva: bola de Poincare o de Klein con curvatura negativa, o esfera con curvatura positiva. La magnitud de curvatura es configurable (por defecto 1.0) y puede hacerse aprendible con `learnable_curvature=True`.

El entrenamiento se describe en dos articulos. El estudio de arquitectura evalua siete conjuntos de datos MedMNIST con 50 ejemplos de entrenamiento por clase y cinco semillas, analizando cuando el sesgo inductivo de este diseno ayuda en clasificacion de imagenes medicas. El trabajo de NeurReps examina como la curvatura y el recorte de caracteristicas cerca de la frontera de Poincare afectan a la clasificacion y a la robustez adversarial. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO, que no aplican a un modelo de vision de este tipo.

## Capacidades

- Clasificacion de imagenes: devuelve un logit por clase (multiclase) o un unico logit (clasificador binario).
- Extraccion de caracteristicas: representacion de 64 dimensiones mediante `model.features(images)`.
- Clasificacion con geometrias curvas: cabezas en bola de Poincare, bola de Klein o esfera, con curvatura fija o aprendible.
- Entrenamiento en CPU: todos los modelos funcionan por defecto en CPU y admiten GPU indicando el indice de dispositivo.
- Aplicacion a imagen medica: disenado y evaluado sobre conjuntos MedMNIST.
- Analisis de robustez adversarial: la variante hZACH-ViT se estudia en el contexto de ataques adversarios y saturacion de frontera.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni procesamiento de texto, audio o video.

## Casos de uso

- Clasificacion de imagenes medicas de bajo coste computacional: el modelo cabe en CPU y tiene menos de 250.000 parametros, lo que permite desplegarlo en entornos con recursos limitados para tareas como clasificacion de radiografias de torax o imagenes de retina de MedMNIST.
- Investigacion en sesgos inductivos: sirve como banco de pruebas para estudiar cuando la ausencia de embeddings posicionales y de token CLS mejora o empeora el rendimiento frente a ViT estandar en regimenes de pocos datos.
- Experimentos de aprendizaje hiperbolico: hZACH-ViT permite comparar cabezas euclideas, de Poincare, de Klein y esfericas sobre el mismo backbone, util para investigar representaciones jerarquicas.
- Evaluacion de robustez adversarial: el modelo es adecuado para reproducir los experimentos del paper de NeurReps sobre curvatura, saturacion de frontera y fallos adversarios en clasificadores hiperbolicos.
- Prototipado rapido en docencia: la instalacion via pip y la API `create_model` permiten montar ejemplos ejecutables en minutos sobre CPU.
- Extraccion de caracteristicas para pipelines downstream: el vector de 64 dimensiones puede alimentar clasificadores ligeros o sistemas de recuperacion de imagenes en entornos de investigacion.
- Reproducibilidad de estudios MedMNIST: con 50 ejemplos por clase y cinco semillas, el modelo facilita replicar los resultados publicados con hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a los articulos arXiv:2602.17929 (estudio MedMNIST) y arXiv:2610.00680 (curvatura y robustez adversarial) para los protocolos experimentales y los resultados de evaluacion, pero no incluye cifras en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 248.712 parametros y entradas de 224 × 224, el modelo es extremadamente ligero.
- GPU recomendadas: funciona en cualquier GPU con CUDA; no requiere A100 ni H100. Una RTX 4090 o incluso GPUs de gama baja son mas que suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo e incluso en CPU.
- Opciones de despliegue: paquete `zachvit` 2.0.1 sobre PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| ZACH-ViT | 248.712 (8 clases) | 224 × 224 px, parches 16 × 16 | Apache 2.0 | PyPI `zachvit`, GitHub, Hugging Face |
| hZACH-ViT | 248.705 (8 clases) | 224 × 224 px, parches 16 × 16 | Apache 2.0 | PyPI `zachvit`, GitHub, Hugging Face |
| ViT estandar (referencia) | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones de modelos alternativos comparables, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Los pesos del repositorio se inicializan aleatoriamente; sin entrenamiento o un checkpoint compatible, las predicciones carecen de valor.
- El modelo esta orientado a investigacion; no se documenta un checkpoint entrenado listo para produccion.
- Solo se declara soporte de ingles como idioma, aunque al tratarse de un modelo de vision el idioma es poco relevante.
- El estudio MedMNIST usa 50 ejemplos por clase; el rendimiento en regimenes de datos abundantes no esta caracterizado en la informacion disponible.
- El trabajo de NeurReps documenta fallos adversarios y saturacion de frontera en la variante hiperbolica, lo que supone un caveat de robustez.
- No se han publicado resultados de benchmarks en la informacion disponible, lo que impide validar afirmaciones de rendimiento.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de pesos entrenados limita su aplicacion directa.
- No dispone de capacidades de texto, tool calling ni agentes; no debe evaluarse como modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/Bluesman79/ZACH-ViT
- GitHub: https://github.com/Bluesman79/ZACH-ViT
- PyPI: https://pypi.org/project/zachvit/2.0.1/
- Paper ZACH-ViT (arXiv:2602.17929): https://arxiv.org/abs/2602.17929
- PDF ZACH-ViT: https://arxiv.org/pdf/2602.17929
- Paper hZACH-ViT (arXiv:2610.00680): https://arxiv.org/abs/2610.00680
- PDF hZACH-ViT: https://arxiv.org/pdf/2610.00680
- Workshop NeurReps en NeurIPS 2026: https://neurips.cc/virtual/2026/loc/sydney/workshop/137485
- Notebook de ejemplo: https://huggingface.co/Bluesman79/ZACH-ViT/blob/main/ZACH-ViT.ipynb
- BibTeX: https://huggingface.co/Bluesman79/ZACH-ViT/blob/main/ZACH-ViT.bib
- Pipeline legacy de ecografia: https://github.com/Bluesman79/ZACH-ViT/blob/main/LEGACY_LUS_SSDA.md
