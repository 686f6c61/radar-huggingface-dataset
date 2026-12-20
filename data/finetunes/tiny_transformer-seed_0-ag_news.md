# finetunes/tiny_transformer-seed_0-ag_news

## Resumen

`tiny_transformer-seed_0-ag_news` es un clasificador de texto de 9,5 millones de parametros publicado por el usuario `finetunes` en Hugging Face. Se trata de un transformer encoder elemental entrenado desde cero sobre el conjunto de datos `fancyzhx/ag_news`, una tarea de clasificacion de noticias en cuatro categorias (mundo, deportes, negocios y ciencia/tecnologia). El modelo usa embeddings de tokens y posicionales aprendidos, dos capas de encoder y un pooling por media seguido de una capa lineal de clasificacion.

El interes de esta publicacion no es su tamano ni su rendimiento absoluto, sino su proposito experimental: forma parte de una serie de cinco ejecuciones (semillas 0 a 4) que solo difieren en la semilla aleatoria, disenadas para estudiar multiplicidad predictiva. Ademas, el autor publica los logits de evaluacion de todo el split de test (`eval_logits.npy`), lo que facilita analisis de desacuerdo entre modelos. El entrenamiento completo dura 1,2 minutos en una NVIDIA GeForce RTX 5070 Ti, lo que lo convierte en un caso reproducible y de bajo coste para investigacion metodologica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas, pre-LayerNorm, GELU, dropout 0.1) |
| Parametros totales | 9.525.764 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (truncado en entrenamiento y evaluacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors, PyTorch |

Otros detalles: `d_model` 256, 4 cabezas de atencion, FFN de 1024, tokenizador WordPiece sin distinguir mayusculas derivado de `google/multiberts-seed_0` (solo tokenizador, sin pesos).

## Arquitectura y entrenamiento

El modelo es un transformer encoder de dos capas con embedding de tokens y embedding posicional aprendido. Aplica pre-LayerNorm, activacion GELU, dropout de 0,1 y pooling por media sobre la secuencia antes de una capa lineal que proyecta a las cuatro clases de `ag_news`. No hay mecanismos de atencion lineal, decodificacion especulativa ni componentes MoE.

El entrenamiento se realizo desde cero sobre el split `train` de `fancyzhx/ag_news` y se evaluo en `test`, con `max_length` 128, 5 epocas, batch de 64, AdamW con lr 0,0005 y weight decay 0,01 (sin aplicar a embeddings, sesgos ni normas), 6 % de warmup lineal seguido de decaimiento lineal, gradient clipping de 1,0 y precision fp32. No hubo seleccion de modelo: se publica el checkpoint de la ultima epoca. La semilla global fue 0 y se habilitaron algoritmos deterministas; la igualdad bit a bit solo se garantiza con el mismo modelo de GPU y el mismo stack de software (RTX 5070 Ti, CUDA 13.2, cuDNN 92801, Python 3.13.18, torch 2.16.0, transformers 5.27.1).

## Capacidades

- Clasificacion de texto en cuatro categorias sobre noticias en ingles (`ag_news`).
- Inferencia directa con logits por clase, apta para analisis de incertidumbre y multiplicidad predictiva.
- Reproducibilidad determinista con semilla fija y codigo de entrenamiento publicado.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso.
- Multilingue: no; solo ingles.
- No dispone de modo de razonamiento, vision ni audio.

## Casos de uso

- Estudio de multiplicidad predictiva: al existir cinco ejecuciones con semillas distintas y logits publicados de test, se pueden medir tasas de desacuerdo entre modelos y construir intervalos de prediccion para investigacion metodologica.
- Docencia y formacion en transformers: el modelo es lo bastante pequeno (9,5 M de parametros) y rapido de entrenar (1,2 minutos) para ilustrar el ciclo completo de preprocesado, entrenamiento, evaluacion y publicacion en Hugging Face.
- Linea base de clasificacion de noticias: sirve como referencia minima para comparar modelos mas grandes en la tarea de cuatro clases de `ag_news` con un coste de inferencia muy bajo.
- Clasificacion de titulares en pipelines ligeros: con contexto de 128 tokens y pesos de pocas decenas de MB, puede ejecutarse en CPU para etiquetar titulares o resumenes breves en ingles.
- Validacion de infraestructura de entrenamiento reproducible: el repositorio incluye configuracion, `uv.lock` y versiones exactas de dependencias, util para verificar entornos de CI/ML antes de escalar a modelos mayores.
- Analisis de calibracion: los logits guardados permiten estudiar temperatura, curvas de fiabilidad y umbrales de confianza sin necesidad de reejecutar el modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `fancyzhx/ag_news` (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9158 |
| Macro F1 | 0,9157 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 40 MB para pesos, mas activaciones minimas; inferior a 1 GB en cualquier configuracion practica.
- GPU recomendadas: cualquier GPU consumer o integrada; el autor entreno en una NVIDIA GeForce RTX 5070 Ti, pero el modelo cabe en CPU y en GPUs muy basicas.
- Cabe en GPU consumer: si, en practicamente todas (por ejemplo, RTX 4090, RTX 3060 o incluso iGPU).
- Opciones de despliegue: carga directa con PyTorch y `transformers` (clase `TinyTransformerClassifier` incluida en el repositorio de entrenamiento); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; el entrenamiento completo de 5 epocas tardo 1,2 minutos en RTX 5070 Ti.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia estructural, el modelo es comparable en escala a clasificadores transformer pequenos entrenados desde cero, pero no se dispone de datos de terceros para una tabla comparativa fiable.

| Modelo | Parametros | Contexto | Accuracy en ag_news | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny_transformer-seed_0-ag_news | 9,5 M | 128 | 0,9158 | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo ingles: no se ha entrenado ni evaluado en otros idiomas.
- Contexto limitado a 128 tokens; los textos mas largos se truncan, lo que puede degradar la clasificacion de articulos extensos.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas con alta confianza en dominios distintos de noticias.
- Sesgos: no se documentan analisis de sesgo; al entrenarse solo con `ag_news`, hereda la distribucion y los sesgos del corpus.
- Uso comercial: la licencia MIT lo permite, pero el modelo se publica como artefacto de investigacion sobre multiplicidad predictiva, no como clasificador de produccion.
- No hay seleccion de modelo ni validacion cruzada: se publica el checkpoint de la ultima epoca, sin garantia de que sea el mejor.
- La reproducibilidad bit a bit solo esta garantizada en el mismo modelo de GPU y stack de software (RTX 5070 Ti, CUDA 13.2, cuDNN 92801, torch 2.16.0, transformers 5.27.1).
- El codigo de inferencia requiere importar `TinyTransformerClassifier` desde el directorio `training/models/tiny_transformer_text_classification/`; no es un modelo `AutoModel` estandar de `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_0-ag_news
- Dataset `fancyzhx/ag_news`: https://huggingface.co/datasets/fancyzhx/ag_news
- Tokenizador base `google/multiberts-seed_0`: https://huggingface.co/google/multiberts-seed_0
- Repositorio de entrenamiento: incluido en el propio repositorio del modelo (carpeta `training/`)
