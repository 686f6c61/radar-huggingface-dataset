# Hooshaai/bert-comp-zerokv-neo-compressor-sst2

## Resumen

`bert-comp-zerokv-neo-compressor-sst2` es un checkpoint diagnostico experimental publicado por Hooshaai dentro del proyecto NeuralOps. Parte de `google-bert/bert-base-uncased` (109.483.778 parametros, 12 capas, dimension oculta 768) afinado en GLUE SST-2 y comprimido con el motor `ZeroKVNeoCompressor`, una tecnica de poda por norma L2 que preserva attention sinks y heavy hitters en el cache KV. El checkpoint serializado corresponde al rango `k=32` de la evaluacion Pareto multi-rango (k=256, 128, 64 y 32).

El propio autor lo etiqueta como resultado negativo: la precision en la particion de validacion de SST-2 cae del 91,63 % del modelo profesor al 49,08 %, practicamente el azar en una clasificacion binaria de sentimiento. Ademas, el ratio de compresion fisico es 1,00x (0,0 % de reduccion de parametros), por lo que no se obtiene ningun ahorro de memoria o almacenamiento. El interes del repositorio es, por tanto, documental y de investigacion: sirve como referencia de fallo empirico de la poda no estructurada L2 aplicada sobre BERT-base.

El modelo se publica bajo licencia MIT, con pesos en `pytorch_model.bin` (451,9 MB, repositorio de 0,5 GB) y requiere la libreria `neuralops` para reconstruir la topologia comprimida antes de cargar el state dict. No es un modelo apto para produccion en su estado actual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder bidireccional), 12 capas, D=768 |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (BERT-base estandar admite 512 tokens) |
| Tipos de cuantizacion | no disponible (checkpoint en `pytorch_model.bin` sin cuantizacion documentada) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), con `config.json` y `compression_summary.json` |
| Modelo base | google-bert/bert-base-uncased |
| Metodo de compresion | zerokv_neo_compressor (ZeroKVNeoCompressor, familia kv_cache) |
| Rango de compresion (k) | 32 (checkpoint serializado) |
| Ratio de compresion fisico | 1,00x (0,0 % de reduccion de parametros) |
| Libreria | neuralops |

## Arquitectura y entrenamiento

La arquitectura subyacente es BERT-base uncased: un transformer encoder de 12 capas con dimension oculta 768 y 109.483.778 parametros, preentrenado por Google y afinado posteriormente en la tarea GLUE SST-2 (clasificacion binaria de sentimiento, 2 etiquetas). El checkpoint del profesor alcanza un 91,63 % de precision en la particion de validacion de SST-2.

Sobre ese modelo se aplica el compresor `ZeroKVNeoCompressor`, que realiza poda de pesos por norma L2 preservando attention sinks y heavy hitters del cache KV. La evaluacion Pareto se ejecuto en una NVIDIA GeForce RTX 3090 (24 GB) sobre las 872 muestras de validacion de SST-2, probando los rangos k=256, 128, 64 y 32. En todos los rangos el resultado fue identico: ratio fisico 1,00x, 109.483.778 parametros (0,0 % de reduccion) y precision de 49,08 % en zero-shot. La rutina de curacion LoRA (r=8, 50 pasos, lr=2e-4, presupuesto de 45 s) se activa cuando la caida de precision supera el 2,0 % junto con una reduccion mayor de 1,10x; al no cumplirse la condicion de reduccion, no se aplico curacion y la precision se mantuvo en 49,08 %. El autor lo documenta explicitamente como un fallo empirico de la poda no estructurada L2 sobre este modelo.

## Capacidades

- Clasificacion de texto binaria (sentimiento positivo/negativo) en ingles, correspondiente a la tarea GLUE SST-2.
- Generacion de texto: no disponible; el modelo es un `BertForSequenceClassification` con cabeza de 2 clases.
- Razonamiento, matematicas y codigo: no disponibles en esta configuracion.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles (vocabulario `bert-base-uncased`).
- Capacidades especiales: ninguna. El checkpoint es un diagnostico de compresion, no un modelo funcional de clasificacion.

## Casos de uso

- Referencia de resultado negativo en investigacion de compresion: sirve para documentar que la poda no estructurada L2 con `ZeroKVNeoCompressor` en BERT-base no produce reduccion de parametros (1,00x) y degrada SST-2 del 91,63 % al 49,08 %; util como linea base en articulos sobre compresion de modelos.
- Validacion de pipelines de NeuralOps: permite comprobar que la reconstruccion de topologia con `compress_model` y la carga de `pytorch_model.bin` con `strict=False` funcionan correctamente en un entorno de desarrollo.
- Pruebas de regresion de infraestructura de evaluacion: al tener una precision conocida y reproducible (49,08 % sobre 872 muestras de SST-2 en RTX 3090), puede usarse como caso de prueba para verificar que un harness de evaluacion reproduce resultados.
- Estudio de attention sinks y heavy hitters: el metodo preserva explicitamente estos elementos del cache KV, por lo que el checkpoint permite inspeccionar como se distribuyen en BERT-base antes y despues de la poda.
- Docencia sobre degradacion por poda agresiva: ilustra de forma cuantitativa el colapso de un clasificador binario a la frontera del azar (49,08 % frente a 50 % esperado) cuando la poda destruye representaciones utiles.
- Comparacion de tecnicas de curacion LoRA: el repositorio incluye la logica de activacion de curacion (r=8, 50 pasos) y su no-aplicacion en este caso, lo que permite contrastar con otros checkpoints del zoo donde si se active.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) en el model-index y la model card:

| Modelo | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| bert-comp-zerokv-neo-compressor-sst2 | GLUE SST-2 | validation | Accuracy | 49,08 % |
| Profesor (google-bert/bert-base-uncased afinado SST-2) | GLUE SST-2 | validation | Accuracy | 91,63 % |
| Delta de paridad frente al profesor | GLUE SST-2 | validation | Accuracy | -42,55 % |

Evaluacion multi-rango declarada por el autor (RTX 3090, 24 GB, 872 muestras):

| Rango (k) | Ratio fisico | Parametros comprimidos (reduccion) | Zero-shot Acc | Healed Acc | Paridad vs profesor |
|---|---|---|---|---|---|
| 256 | 1,00x | 109.483.778 (-0,0 %) | 49,08 % | 49,08 % | -42,55 % |
| 128 | 1,00x | 109.483.778 (-0,0 %) | 49,08 % | 49,08 % | -42,55 % |
| 64 | 1,00x | 109.483.778 (-0,0 %) | 49,08 % | 49,08 % | -42,55 % |
| 32 (checkpoint publicado) | 1,00x | 109.483.778 (-0,0 %) | 49,08 % | 49,08 % | -42,55 % |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 451,9 MB en `pytorch_model.bin`; en FP32 la inferencia de BERT-base (109,5 M de parametros) ocupa aproximadamente 0,4-0,5 GB de pesos mas activaciones, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM. El autor evaluo en una NVIDIA GeForce RTX 3090 (24 GB); tambien es viable en RTX 4090, RTX 3060, T4, A100 o H100 sin restricciones.
- Compatibilidad con GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1660 en adelante) y tambien en CPU.
- Opciones de despliegue: el flujo documentado usa `transformers` (`AutoTokenizer`, `BertForSequenceClassification`) junto con `neuralops.core.compression_pipeline.compress_model` y `huggingface_hub.hf_hub_download`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al no haber pesos GGUF ni cuantizaciones publicadas, esas rutas no estan soportadas de forma directa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El unico dato temporal es el presupuesto de 45 s para la rutina de curacion LoRA (no aplicada en este checkpoint).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-comp-zerokv-neo-compressor-sst2 (k=32) | 109.483.778 (1,00x, sin reduccion) | no disponible (BERT-base: 512) | 49,08 % | MIT | Hugging Face, requiere `neuralops` |
| google-bert/bert-base-uncased afinado en SST-2 (profesor) | 109.483.778 | 512 | 91,63 % | Apache 2.0 | Hugging Face |
| google-bert/bert-base-uncased (base sin afinar) | 109.483.778 | 512 | no disponible | Apache 2.0 | Hugging Face |

El checkpoint comprimido no aporta ventaja de tamano (mismos 109.483.778 parametros) ni de precision (49,08 % frente al 91,63 % del profesor) sobre el modelo base afinado, y ademas exige una dependencia adicional (`neuralops`) para reconstruir la topologia antes de cargar los pesos. Frente al BERT-base sin afinar, la unica diferencia es el metodo de compresion aplicado y la degradacion documentada.

## Limitaciones y advertencias

- Resultado negativo declarado por el autor: la precision de 49,08 % en SST-2 equivale practicamente al azar en una tarea binaria; el modelo no es util para clasificacion real.
- Sin ahorro de recursos: ratio de compresion fisico 1,00x y 0,0 % de reduccion de parametros; el checkpoint ocupa lo mismo que el modelo original (451,9 MB).
- Dependencia obligatoria de `neuralops`: los pesos no se cargan directamente con `transformers`; hay que reconstruir la topologia con `compress_model` y cargar con `strict=False`, lo que anade fragilidad en produccion.
- Idioma: exclusivamente ingles (`bert-base-uncased`); no hay soporte multilingue.
- Contexto: no se documenta en la informacion proporcionada; el limite de BERT-base estandar es de 512 tokens.
- Sesgos: no se documentan sesgos especificos en la model card; al tratarse de un modelo colapsado a la frontera del azar, la salida no es fiable en ningun dominio.
- Riesgo de alucinacion: no aplica como modelo generativo, pero si existe riesgo de predicciones arbitrarias por la degradacion de la cabeza de clasificacion.
- Restricciones de licencia: MIT, uso comercial permitido por la licencia, aunque el estado del modelo lo desaconseja tecnicamente.
- Caveat para produccion: el autor lo etiqueta explicitamente como checkpoint de fallo/diagnostico; no debe desplegarse en sistemas reales.
- Datos de benchmark no verificados (`verified: false` en el model-index); las cifras proceden del autor y no han sido auditadas de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-comp-zerokv-neo-compressor-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/kv_cache/zerokv_neo_compressor.py
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
