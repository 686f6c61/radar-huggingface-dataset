# AFZAL0008/DeiTLesion

## Resumen

DeiTLesion es un modelo de clasificacion de imagenes basado en la arquitectura DeiT (Data-efficient Image Transformer) y obtenido mediante fine-tuning de `facebook/deit-base-distilled-patch16-224`. Lo publica el usuario AFZAL0008 en Hugging Face y, por su nombre y su pipeline (`image-classification`), apunta a una tarea de clasificacion de lesiones dermatologicas sobre un dataset generico de tipo `imagefolder`.

El modelo es un transformer de vision con 85,8 millones de parametros, entrenado con destilacion desde un teacher y ajustado durante 10 epocas con un learning rate de 5e-5 y AdamW. Alcanza una perdida de validacion de 0,3815 al final del entrenamiento, aunque no se han publicado metricas de exactitud, F1 ni resultados de benchmarks en la model card.

Su relevancia es limitada: se trata de un experimento personal sin documentacion tecnica, sin datos de evaluacion mas alla de la loss y con cero descargas. Resulta util como ejemplo de fine-tuning de DeiT para clasificacion de imagenes medicas, pero no esta listo para uso clinico ni para produccion sin una evaluacion exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeiT (Data-efficient Image Transformer), patch size 16, resolucion 224x224 |
| Parametros totales | 85.806.344 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion generica de transformers) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `facebook/deit-base-distilled-patch16-224`, un ViT-Base de 12 capas, 12 cabezas de atencion y dimension oculta 768, con patch size de 16x16 y entrada de 224x224. DeiT introduce un token de destilacion que permite entrenar transformers de vision con datos limitados, aprovechando un teacher CNN durante el preentrenamiento. El fine-tuning se ha realizado sobre un dataset cargado con `imagefolder`, cuyo contenido y numero de clases no se detallan en la model card.

El entrenamiento se ejecuto con `Trainer` de Transformers 5.24.1, PyTorch 2.14.1+cu130, AdamW fused con betas (0,9, 0,999) y epsilon 1e-8, learning rate 5e-5, scheduler lineal, batch size 16 en entrenamiento y evaluacion, semilla 42 y 10 epocas. La loss de entrenamiento bajo de 0,8863 a 0,1673 y la de validacion de 0,7086 a 0,3815, con 12.670 pasos totales. No se documenta si hubo aumento de datos, congelacion de capas ni tecnicas de regularizacion.

## Capacidades

- Clasificacion de imagenes en un numero de clases no especificado (determinado por el dataset `imagefolder` usado en el fine-tuning).
- Extraccion de caracteristicas visuales mediante el encoder ViT subyacente.
- Inferencia con `transformers` via `DeiTForImageClassification` o `AutoModelForImageClassification`.
- Compatible con el endpoint de Hugging Face (`endpoints_compatible`).
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision generativa, audio ni otras modalidades.

## Casos de uso

- Clasificacion de lesiones dermatologicas en investigacion: el modelo puede usarse como punto de partida para experimentos academicos de clasificacion de imagenes medicas, siempre que se valide con un conjunto de test independiente y se documenten las clases.
- Prototipado de pipelines de vision: sirve para probar rapidamente la integracion de un clasificador DeiT en un flujo de preprocesado de imagenes con `transformers` y `datasets`.
- Fine-tuning adicional sobre datasets propios: al estar basado en DeiT-Base, puede reentrenarse con `Trainer` sobre un dataset etiquetado nuevo, aprovechando el codigo de entrenamiento ya disponible.
- Extraccion de embeddings visuales: el encoder ViT puede emplearse para generar representaciones de imagenes que alimenten un clasificador lineal o un sistema de recuperacion por similitud.
- Benchmark interno de modelos de vision: util como referencia para comparar el impacto de distintas estrategias de fine-tuning sobre DeiT en tareas de clasificacion de imagenes.
- Demostracion educativa: ejemplo practico de fine-tuning de un transformer de vision con `imagefolder`, util en cursos o tutoriales sobre Hugging Face Transformers.
- No se recomienda su uso en entornos clinicos ni en produccion sin una evaluacion de metricas de sensibilidad, especificidad y F1 por clase.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) ni metricas de exactitud o F1. El unico dato de evaluacion disponible es la loss de validacion.

| Metrica | Valor |
|---|---|
| Loss de entrenamiento final (epoca 10) | 0,1673 |
| Loss de validacion final (epoca 10) | 0,3815 |
| Loss de validacion minima | 0,3815 (epoca 10) |
| Exactitud / F1 / AUC | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,35 GB de pesos mas activaciones; en la practica cabe en cualquier GPU consumer con 2 GB o mas.
- VRAM estimada en fp16/bf16: aproximadamente 0,2 GB de pesos.
- GPU recomendadas: cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100); el modelo es lo bastante pequeno para ejecutarse en CPU con latencias aceptables para uso por lotes.
- Cabe en GPU consumer sin problema, incluidas GTX 1650 o superiores.
- Opciones de despliegue: `transformers` (PyTorch), `optimum` para exportacion a ONNX, y despliegue via Hugging Face Inference Endpoints. No se proporcionan pesos GGUF ni soporte explicito para llama.cpp u Ollama, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles. En una RTX 4090 se espera un throughput de cientos a miles de imagenes por segundo con batch, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeiTLesion (AFZAL0008) | 85,8 M | Imagen 224x224 | Loss val 0,3815; sin metricas de exactitud | Apache 2.0 | Hugging Face, 0 descargas |
| facebook/deit-base-distilled-patch16-224 | 86,6 M | Imagen 224x224 | 83,4 % top-1 en ImageNet-1k (referencia del modelo base) | Apache 2.0 | Hugging Face, ampliamente usado |
| google/vit-base-patch16-224 | 86,6 M | Imagen 224x224 | 81,6 % top-1 en ImageNet-1k | Apache 2.0 | Hugging Face |
| microsoft/swin-base-patch4-window7-224 | 88,0 M | Imagen 224x224 | 85,2 % top-1 en ImageNet-1k | MIT | Hugging Face |

El modelo base de DeiT ofrece un rendimiento de referencia conocido en ImageNet, mientras que DeiTLesion no publica metricas comparables en su tarea especifica, lo que impide una comparacion directa de rendimiento.

## Limitaciones y advertencias

- No se documentan las clases del dataset, el numero de imagenes ni la procedencia de los datos, por lo que se desconoce que tipo de lesiones clasifica y con que calidad.
- No se publican metricas de exactitud, sensibilidad, especificidad ni F1; solo la loss, que no es interpretable como rendimiento clinico.
- Riesgo alto de alucinacion en el sentido de clasificaciones erroneas con alta confianza, especialmente en imagenes fuera de la distribucion de entrenamiento.
- No apto para uso clinico ni diagnostico medico sin validacion externa y aprobacion regulatoria.
- Sesgos desconocidos: al no documentarse la composicion del dataset, no se pueden evaluar sesgos por tono de piel, edad, sexo ni origen etnico.
- El modelo tiene 0 descargas y 0 likes, y la model card contiene secciones sin completar ("More information needed"), lo que indica que no ha sido revisado ni validado por la comunidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la falta de documentacion sobre el dataset de entrenamiento puede implicar riesgos legales si este contiene datos con derechos de terceros.
- No soporta texto ni otras modalidades; su uso esta limitado a clasificacion de imagenes.

## Enlaces

- Hugging Face: https://huggingface.co/AFZAL0008/DeiTLesion
- Modelo base: https://huggingface.co/facebook/deit-base-distilled-patch16-224
- Paper de DeiT: https://arxiv.org/abs/2012.12877
- Repositorio oficial de DeiT: https://github.com/facebookresearch/deit
