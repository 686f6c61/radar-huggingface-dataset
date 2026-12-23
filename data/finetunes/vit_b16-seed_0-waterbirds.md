# finetunes/vit_b16-seed_0-waterbirds

## Resumen

`vit_b16-seed_0-waterbirds` es un modelo de clasificacion de imagenes basado en Vision Transformer (ViT-B/16) afinado sobre el conjunto de datos Waterbirds, que distingue entre aves terrestres y aves acuaticas. Lo publica el usuario `finetunes` como parte de una serie de cinco ejecuciones (semillas 0 a 4) con el mismo backbone, datos e hiperparametros, concebidas para estudiar la multiplicidad predictiva: la variabilidad de las predicciones entre modelos entrenados con identicas condiciones salvo la semilla de ajuste fino.

El modelo parte de `google/vit-base-patch16-224-in21k` (85,8 millones de parametros) y se ajusta integramente con una nueva cabeza de clasificacion de dos clases. Su interes no es tanto el rendimiento absoluto como su valor metodologico: es un artefacto reproducible, con logits de test almacenados (`eval_logits.npy`), codigo de entrenamiento y trazabilidad de versiones, util para investigar calibracion, sesgos de grupo y estabilidad de predicciones.

La relevancia actual radica en que Waterbirds es un benchmark clasico de aprendizaje con sesgos espurios (fondo correlacionado con la etiqueta). Publicar ejecuciones individuales con metricas desglosadas por grupo (incluida la peor exactitud de grupo) facilita analisis de robustez y de equidad en vision por computador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), patch 16, imagen 224x224 |
| Parametros totales | 85.800.194 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin salida textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Se trata de un Vision Transformer estandar de tipo encoder, con 12 capas, atencion multi-cabeza y parches de 16x16 sobre imagenes de 224x224. El backbone `google/vit-base-patch16-224-in21k` se ajusta por completo (full fine-tune) y se sustituye la cabeza de clasificacion por una nueva de dos clases (ave terrestre / ave acuatica).

El entrenamiento usa el split `train` de `grodino/waterbirds` y se evalua en `test`. Pipeline de datos: RandomResizedCrop con escala [0.5, 1.0] y volteo horizontal en entrenamiento; redimensionado a 256 y recorte central en evaluacion. Hiperparametros: 10 epocas, batch 32, AdamW con lr 3e-05, weight decay 0.05 (no aplicado a sesgos ni normas), 10% de warmup seguido de decaimiento coseno, gradient clipping 1.0 y autocast bf16. No hay seleccion de modelo: se publica el estado tras la ultima epoca. El entrenamiento completo tardo 4,7 minutos en una NVIDIA GeForce RTX 5070 Ti.

Un detalle tecnico relevante para la reproducibilidad: `transformers` 5 sustituye la activacion GELU del modelo por el kernel del Hub `kernels-community/activation`, cargado por defecto si el paquete `kernels` esta instalado. El forward coincide bit a bit con `torch.nn.functional.gelu`, pero en float32 el gradiente difiere hasta aproximadamente 1e-6. La reproduccion exacta exige el mismo kernel (revision `6064191d...`); con `USE_HUB_KERNELS=0` los resultados varian ligeramente. La revision `ac1456bb...` produce resultados identicos bit a bit.

## Capacidades

- Clasificacion de imagenes binaria (ave terrestre frente a ave acuatica) en imagenes de 224x224.
- Inferencia directa mediante `transformers` con el pipeline `image-classification`.
- Salida de logits por clase, lo que permite analisis de calibracion y umbrales.
- Metricas desglosadas por grupo (terrestre/tierra, terrestre/agua, acuatica/tierra, acuatica/agua) para evaluacion de sesgos.
- Artefacto de investigacion: logits de test completos en `eval_logits.npy` para estudios de multiplicidad predictiva.
- No soporta tool calling, agentes, generacion de texto, vision generativa ni capacidades multilingues.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar este modelo con las ejecuciones de semillas 1 a 4 sobre los mismos ejemplos de test permite medir el desacuerdo entre modelos identicos en configuracion, usando `eval_logits.npy` para analisis de varianza de predicciones.
- Evaluacion de sesgos espurios: las metricas por grupo (por ejemplo, exactitud de 0,8255 en acuatica/tierra frente a 0,9960 en terrestre/tierra) sirven para diagnosticar dependencia del fondo y disenar estrategias de mitigacion como group DRO o reweighting.
- Linea base reproducible en experimentos de vision: el repositorio incluye codigo, configuracion y `uv.lock`, por lo que puede usarse como punto de partida controlado en comparativas de tecnicas de ajuste fino.
- Clasificacion rapida de aves en imagenes de campo: con 85,8 millones de parametros y 0,3 GB de repo, es desplegable en CPU o GPU modesta para prototipos de identificacion de aves en entornos controlados.
- Docencia y formacion en transformers: su entrenamiento de menos de 5 minutos en una GPU de consumo lo hace adecuado como ejemplo practico de fine-tuning completo de ViT.
- Analisis de calibracion y umbrales: los logits almacenados permiten ajustar umbrales de decision y estudiar curvas ROC/precision-recall sin reejecutar el modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `grodino/waterbirds` (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9370 |
| Macro F1 | 0,9113 |
| Worst-group accuracy | 0,8255 |
| Accuracy, landbird/land | 0,9960 |
| Accuracy, landbird/water | 0,8989 |
| Accuracy, waterbird/land | 0,8255 |
| Accuracy, waterbird/water | 0,9751 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al tratarse de un modelo de clasificacion de imagenes.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,35 GB en fp32 (85,8 millones de parametros), aproximadamente 0,2 GB en fp16/bf16, mas el coste de activaciones para lotes pequenos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el entrenamiento se realizo en una NVIDIA GeForce RTX 5070 Ti en 4,7 minutos.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` (pipeline `image-classification`), exportacion a ONNX, TorchScript o TensorRT; no se documentan recetas especificas para vLLM, llama.cpp u Ollama (no aplicables a un ViT).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en Waterbirds | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/vit_b16-seed_0-waterbirds` | 85,8 M | imagen 224x224 | Accuracy 0,9370; worst-group 0,8255 | Apache 2.0 | Hugging Face |
| `google/vit-base-patch16-224-in21k` | 85,8 M | imagen 224x224 | No disponible (backbone preentrenado, sin cabeza de Waterbirds) | Apache 2.0 | Hugging Face |
| Otras ejecuciones `finetunes/vit_b16-seed_1..4-waterbirds` | 85,8 M | imagen 224x224 | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| Modelos especificos de Waterbirds con group DRO (literatura) | variable | imagen 224x224 | No disponible en la informacion proporcionada | variable | variable |

La comparativa se limita a lo documentado; no se dispone de cifras de otros modelos en Waterbirds dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Sesgo espurio conocido: la exactitud cae a 0,8255 en el grupo acuatica/tierra, lo que indica dependencia del fondo correlacionado con la etiqueta, tipico de Waterbirds.
- Riesgo de alucinacion: no aplica en sentido generativo, pero el modelo puede asignar una de las dos clases con alta confianza a imagenes fuera de dominio.
- Limitaciones de dominio: entrenado exclusivamente en dos clases de aves; no generaliza a otras categorias ni a tareas de deteccion o segmentacion.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el modelo base y el dataset tienen sus propias condiciones que deben respetarse.
- Reproducibilidad condicionada: la igualdad bit a bit solo se garantiza con la misma GPU, pila de software y kernel GELU del Hub; con `USE_HUB_KERNELS=0` hay diferencias menores.
- Sin seleccion de modelo: se publica el estado tras la ultima epoca, sin validacion intermedia, por lo que no esta optimizado para el mejor rendimiento posible.
- Uso previsto de investigacion: forma parte de un estudio de multiplicidad predictiva; no se recomienda como clasificador de produccion sin evaluacion adicional en datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_0-waterbirds
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Codigo de entrenamiento: incluido en el directorio `training/` del repositorio del modelo.
