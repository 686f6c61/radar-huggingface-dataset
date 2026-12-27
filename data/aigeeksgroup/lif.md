# AIGeeksGroup/LiF

## Resumen

LiF (FAR-B, ImageNet-1K 256x256) es un modelo de generacion de imagenes autorregresivo desarrollado por AIGeeksGroup, publicado en Hugging Face el 20 de diciembre de 2026. Construye sobre la base FAR-B (*Frequency Autoregressive Image Generation with Continuous Tokens*), que combina un VAE KL16, generacion autorregresiva sobre tokens continuos y una cabeza de difusion por token, e introduce dos modificaciones: una cabeza residual en bucle (S1) que aplica dos veces el stack residual con pesos compartidos al mismo nivel de ruido, y un horario de niveles de frecuencia basado en la DCT 2D del latente de 16x16 (S3).

El modelo tiene 209,2 millones de parametros en formato nativo PyTorch (`.pth`, 1,67 GB) y se ha entrenado 400 epochs sobre ImageNet-1K a 256x256 con latentes KL16 en cache, en 4 GPU AMD Instinct MI355X. Su relevancia es fundamentalmente investigadora: explora una alternativa a los modelos de difusion puros y a los transformers autorregresivos de tokens discretos (VQ), manteniendo tokens continuos y una cabeza de difusion ligera.

El propio autor advierte en la model card que LiF no supera al baseline FAR-B con la misma receta (FID 14,01 frente a 13,71 con 50.000 imagenes; IS 213,5 frente a 271,5) y que ambos quedan lejos del FID reportado en el paper de FAR, por lo que el checkpoint debe tratarse como artefacto de investigacion y no como reproduccion de resultados publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autorregresiva sobre tokens continuos (FAR-B) con VAE KL16 y cabeza de difusion por token; bucle residual doble (S1) y horario de frecuencias DCT 2D (S3) |
| Parametros totales | 209,2 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (10 pasos autorregresivos en generacion) |
| Tipos de cuantizacion | no disponible (checkpoint en precision nativa PyTorch) |
| Idiomas soportados | no disponible (modelo de generacion de imagenes, no de texto) |
| Licencia | MIT |
| Formato de pesos | `.pth` (state dict de PyTorch con `model` y `model_ema`) |

## Arquitectura y entrenamiento

LiF parte de FAR-B, un generador autorregresivo de imagenes que opera sobre tokens continuos producidos por un VAE KL16 en lugar de tokens discretos. La generacion avanza en 10 pasos autorregresivos, y cada token se modela con una cabeza de difusion ligera. Sobre esta base, LiF aplica dos cambios: el stack residual de la cabeza de difusion se ejecuta dos veces con pesos compartidos al mismo nivel de ruido (`DIFF_LOOP_ITERS=2`), y los niveles de frecuencia se definen como filtros paso bajo en la DCT 2D del latente de 16x16, de modo que el nivel `k` conserva los `k*k` coeficientes radiales mas bajos con disposicion cuadratica (`FREQ_MODE=dct`, `FREQ_BANDS=16`, `FREQ_LAYOUT=quadratic`).

El entrenamiento se realizo sobre ImageNet-1K a 256x256 con latentes KL16 precalculados, durante 400 epochs, con 256 imagenes por GPU en 4 GPU (2 pasos de acumulacion, batch efectivo 2048). Se uso learning rate 8e-4 constante tras 100 epochs de warmup y EMA 0.9999. El hardware fueron 4 AMD Instinct MI355X (288 GiB HBM3E cada una) con ROCm 7.1.1, Python 3.12 y PyTorch 2.10.0+rocm7.1.1, a unos 10,6 minutos por epoch. No se documenta RLHF, DPO ni ajuste por preferencias, al tratarse de un modelo generativo condicionado por clase.

## Capacidades

- Generacion de imagenes condicional por clase sobre las 1.000 clases de ImageNet-1K a resolucion 256x256.
- Generacion autorregresiva en 10 pasos con cabeza de difusion de 100 pasos, con classifier-free guidance (CFG 3,0 en la evaluacion).
- Modelado de la imagen en el dominio de frecuencias mediante filtros DCT paso bajo progresivos.
- Control fino del muestreo: `SAMPLE_CLIP=4.0` recorta el latente limpio predicho en cada paso inverso (sin ese recorte, el muestreo diverge).
- No soporta tool calling ni function calling: es un modelo de imagen, no de lenguaje.
- No tiene capacidades de vision, audio, ni razonamiento multi-paso en lenguaje.
- No dispone de modo de pensamiento ni etiquetas think.

## Casos de uso

- Investigacion en generacion autorregresiva de imagenes: punto de partida reproducible sobre FAR para comparar variantes de cabeza de difusion (bucle S1) y esquemas de frecuencias (DCT S3) con el mismo pipeline de evaluacion.
- Estudio de FID e IS bajo regimen controlado: el script de evaluacion genera 5.000 o 50.000 imagenes con CFG y `SAMPLE_CLIP` fijos, lo que permite medir el efecto de cada cambio de arquitectura con igual presupuesto de muestreo.
- Benchmark de codificacion latente: al entrenar con latentes KL16 en cache, sirve para probar la calidad del VAE frente a alternativas en tareas de reconstruccion y generacion a 256x256.
- Generacion condicional por clase en demostraciones academicas: condicionar la generacion a una de las 1.000 clases de ImageNet para ilustrar la diversidad y cobertura del modelo.
- Reproduccion de pipelines en hardware AMD: la receta documentada en ROCm 7.1.1 permite replicar el entrenamiento y la evaluacion en Instinct MI355X, un caso poco frecuente en literatura abierta.
- Pruebas de estabilidad de muestreo: util para estudiar el efecto del recorte de latentes (`--sample_clip`) y la divergencia de EMA cuando no se aplica, ilustrando requisitos de estabilidad en cabezas de difusion por token.
- Analisis comparativo con modelos de difusion: referencia abierta para contrastar arquitecturas autorregresivas con difusion pura en FID/IS a resolucion 256.

## Benchmarks y rendimiento

ImageNet-1K 256x256, pesos EMA, 10 pasos autorregresivos x 100 pasos de difusion, CFG 3.0, `--sample_clip 4.0`, FID frente a `adm_in256_stats.npz`.

| Modelo | Epochs | Imagenes | FID | IS |
|---|---:|---:|---:|---:|
| LiF (este checkpoint) | 400 | 50.000 | 14,01 | 213,5 |
| FAR-B baseline, misma receta | 400 | 50.000 | 13,71 | 271,5 |
| LiF (este checkpoint) | 400 | 5.000 | 18,53 | 134,0 |
| FAR-B baseline, misma receta | 400 | 5.000 | 17,79 | 159,1 |
| LiF, 375 epochs | 375 | 50.000 | 14,06 | 213,4 |

Advertencia del autor: FID e IS dependen fuertemente del numero de imagenes, por lo que solo son comparables filas con el mismo numero de imagenes. LiF no mejora al baseline FAR-B entrenado con la misma receta; los pesos del baseline no estan incluidos en el repositorio, y ambos quedan por encima del FID que el paper de FAR reporta para FAR-B, sin causa conocida.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 209,2 M de parametros en precision nativa el checkpoint ocupa 1,67 GB, y el VAE KL16 y los latentes en cache anaden consumo no documentado.
- GPU recomendadas: no se proporcionan; el autor no incluye metricas de latencia ni throughput de inferencia.
- GPU de desarrollo del entrenamiento: 4 AMD Instinct MI355X (288 GiB HBM3E cada una), ROCm 7.1.1.
- Aptitud para GPU de consumo: presumiblemente posible por tamano (209 M), pero el repositorio no documenta pruebas en RTX 4090 ni tarjetas consumer.
- Opciones de despliegue: inference via repositorio PyTorch (`scripts/train_far_imagenet.sh eval`); no se documentan exportaciones a GGUF, ONNX, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se indica un tiempo de entrenamiento de ~10,6 min por epoch en el hardware descrito.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/pasos | Rendimiento (50k, FID/IS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LiF (este checkpoint) | 209,2 M | 10 pasos AR x 100 difusion | 14,01 / 213,5 | MIT (weigths); datos ImageNet-1K con sus terminos | Hugging Face, GitHub |
| FAR-B baseline (misma receta) | no disponible | 10 pasos AR x 100 difusion | 13,71 / 271,5 | MIT (codigo FAR) | Codigo publico; pesos del baseline no incluidos |
| FAR-B (paper) | no disponible | no disponible | No se reproduce en este checkpoint | MIT (codigo FAR) | Paper y repositorio yuhuUSTC/FAR |

No se han incluido otros modelos de difusion comparables porque no hay datos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el entrenamiento es sobre ImageNet-1K y hereda los sesgos de clases y composicion de ese dataset.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero la generacion condicional puede producir imagenes incoherentes o de baja fidelidad con clases poco representadas.
- Estabilidad: sin `--sample_clip 4.0` el muestreo con pesos EMA diverge.
- Reproducibilidad: FID e IS son muy dependientes del numero de imagenes; no se debe comparar 5.000 contra 50.000.
- Rendimiento: LiF no supera al baseline FAR-B con la misma receta y ambos estan por encima del FID del paper de FAR; su causa no se ha identificado.
- Archivo sin estado de optimizador: no sirve para reanudar entrenamiento, solo para muestreo y evaluacion. Debe renombrarse a `checkpoint-last.pth` y requiere que exista el directorio de latentes en cache (`CACHED`, por defecto `data/imagenet_latents`).
- Licencia: el codigo es MIT, pero los pesos se entrenaron con ImageNet-1K, cuyos terminos de acceso aplican a los datos.
- Uso comercial: el modelo no documenta evaluaciones de robustez, seguridad ni sesgos, por lo que no es aconsejable en produccion sin validacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/AIGeeksGroup/LiF
- Repositorio de codigo: https://github.com/AIGeeksGroup/LiF
- FAR (codigo base): https://github.com/yuhuUSTC/FAR
- Dataset ImageNet-1K: https://huggingface.co/datasets/ILSVRC/imagenet-1k
