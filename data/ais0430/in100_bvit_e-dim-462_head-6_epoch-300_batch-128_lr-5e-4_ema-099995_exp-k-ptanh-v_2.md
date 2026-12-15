# ais0430/in100_bvit_e-dim-462_head-6_epoch-300_batch-128_lr-5e-4_ema-099995_exp-K-Ptanh-V_2

## Resumen

El modelo `ais0430/in100_bvit_e-dim-462_head-6_epoch-300_batch-128_lr-5e-4_ema-099995_exp-K-Ptanh-V_2` es un clasificador de imagenes basado en una variante de Vision Transformer denominada bViT, entrenado por el usuario ais0430 dentro de un proyecto de reproduccion experimental llamado bViT_circuit. El modelo se ha entrenado sobre el conjunto de datos ImageNet-100 (un subconjunto de 100 clases de ImageNet) y alcanza una precision de evaluacion maxima de 0,8006 segun la model card.

Por sus dimensiones (aproximadamente 3,06 millones de parametros) y su naturaleza experimental, se trata de un modelo pequeno orientado a investigacion y validacion de arquitecturas, no a despliegue en produccion. El nombre del repositorio codifica hiperparametros del experimento: dimension de embedding 462, 6 cabezas de atencion, 300 epocas de entrenamiento, batch 128, learning rate 5e-4, EMA 0,99995 y una variante de atencion etiquetada como K-Ptanh-V_2.

Es relevante ahora como artefacto reproducible de un estudio de arquitectura: permite inspeccionar decisiones de diseno concreto (dimension de embedding no estandar, atencion con funcion tanh en las claves) y comparar su rendimiento en ImageNet-100 frente a configuraciones alternativas del mismo proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bViT (Vision Transformer, variante experimental con atencion K-Ptanh-V_2) |
| Parametros totales | 3.059.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificacion de imagenes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tarea | image-classification |
| Dataset de entrenamiento | ImageNet-100 |
| Dimension de embedding | 462 |
| Cabezas de atencion | 6 |
| Epocas | 300 |
| Batch size | 128 |
| Learning rate | 5e-4 |
| EMA | 0,99995 |
| Libreria | transformers |
| Compatible con endpoints | si |

## Arquitectura y entrenamiento

El modelo sigue la familia bViT, una variante de Vision Transformer que procesa imagenes divididas en parches y aplica bloques de autoatencion. El sufijo del nombre, `exp-K-Ptanh-V_2`, indica una modificacion experimental en el calculo de la atencion: las claves (K) pasan por una funcion tangente hiperbolica (tanh) antes de la operacion de atencion, en su version 2. La dimension de embedding es 462, un valor no estandar que probablemente responde a un ajuste de busqueda de arquitectura, con 6 cabezas de atencion.

El entrenamiento se realizo durante 300 epocas con batch 128 y learning rate 5e-4, aplicando un promedio movil exponencial (EMA) con decaimiento 0,99995. No se dispone de informacion sobre el numero total de tokens o imagenes vistas, la composicion exacta del dataset (mas alla de ImageNet-100), ni si se emplearon tecnicas de aumento de datos, regularizacion o ajuste fino posteriores. La model card remite al repositorio `bViT_circuit` para los detalles de diseno.

## Capacidades

- Clasificacion de imagenes en 100 clases (ImageNet-100).
- Inferencia directa mediante la libreria `transformers` (pipeline `image-classification`).
- Compatible con endpoints de Hugging Face.
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues (es un modelo de vision).
- No dispone de modo thinking, vision generativa, audio ni otras modalidades.

## Casos de uso

- Validacion de arquitecturas de Vision Transformer: el modelo sirve como punto de comparacion reproducible para medir el efecto de la dimension de embedding 462 y de la atencion K-Ptanh-V_2 frente a configuraciones base en ImageNet-100.
- Investigacion academica sobre funciones de activacion en atencion: permite estudiar si aplicar tanh a las claves mejora la estabilidad o la precision en clasificacion de imagenes de baja resolucion.
- Prototipado rapido de clasificadores de 100 clases: con solo 3 millones de parametros, puede integrarse en pipelines experimentales de etiquetado de imagenes en entornos de investigacion.
- Benchmark interno de infraestructura: su tamano reducido lo hace adecuado para pruebas de latencia y throughput en GPUs consumer antes de escalar a modelos mayores.
- Docencia y formacion: util como ejemplo didactico de un Vision Transformer pequeno entrenado desde cero con hiperparametros documentados en el nombre del repositorio.
- Reproduccion de experimentos: el enlace a la ejecucion de Weights & Biases y al repositorio de codigo facilita replicar el entrenamiento y verificar la precision reportada de 0,8006.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| ImageNet-100 (eval accuracy, best) | 0,8006 | Dato reportado en la model card |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo es exclusivamente de clasificacion de imagenes.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (3,06 millones de parametros, aproximadamente 12 MB en fp32), y aun menor en fp16 o int8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer (GTX 1050, RTX 2060, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: `transformers` (pipeline `image-classification`), endpoints de Hugging Face. No se ha confirmado soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tarea | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ais0430/in100_bvit_... | 3.059.926 | Clasificacion de imagenes (ImageNet-100) | 0,8006 (eval accuracy) | no disponible | Hugging Face |
| ViT-base (referencia) | ~86 M | Clasificacion de imagenes (ImageNet-1k) | no disponible en esta ficha | Apache 2.0 (referencia) | Hugging Face |
| DeiT-tiny (referencia) | ~5,7 M | Clasificacion de imagenes (ImageNet-1k) | no disponible en esta ficha | Apache 2.0 (referencia) | Hugging Face |

La comparativa con ViT-base y DeiT-tiny se ofrece solo como referencia de categoria por tamano y tarea; no se dispone de datos de rendimiento de esos modelos en la informacion proporcionada para una comparacion numerica directa.

## Limitaciones y advertencias

- Modelo experimental de investigacion: no esta pensado para produccion ni para uso comercial sin una revision de licencia, que no esta disponible.
- Entrenado exclusivamente en ImageNet-100: no generaliza a clases fuera de ese conjunto ni a tareas distintas de clasificacion de imagenes.
- Riesgo de sobreajuste al conjunto de evaluacion: la precision de 0,8006 corresponde a la mejor evaluacion registrada, sin datos de validacion cruzada ni de conjuntos externos.
- Sesgos conocidos: no disponibles; al entrenarse sobre un subconjunto de ImageNet, hereda los sesgos de ese dataset.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si puede producir clasificaciones erroneas con alta confianza en imagenes fuera de distribucion.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede asumir uso comercial permitido.
- Caveat para produccion: el tamano reducido y la falta de documentacion sobre datos de entrenamiento, aumentos y evaluacion externa lo desaconsejan para despliegues reales.

## Enlaces

- Hugging Face: https://huggingface.co/ais0430/in100_bvit_e-dim-462_head-6_epoch-300_batch-128_lr-5e-4_ema-099995_exp-K-Ptanh-V_2
- Repositorio de codigo: https://github.com/otia-0430/bViT_circuit
- Ejecucion de Weights & Biases: https://forge.coreweave.com/wandb/aito-paretto-/bvit/runs/miqp5twz
