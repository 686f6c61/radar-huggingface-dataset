# aimanabdulmanan/distilbert-base-uncased-finetuned-AgNews-lora

## Resumen

`distilbert-base-uncased-finetuned-AgNews-lora` es un adaptador LoRA publicado por el usuario aimanabdulmanan sobre el modelo base `distilbert-base-uncased` de Hugging Face. Se trata de un ajuste fino orientado a clasificacion de texto, presumiblemente sobre el corpus AgNews (clasificacion de noticias en cuatro categorias), aunque la model card no documenta explicitamente el dataset ni la tarea. El repositorio contiene unicamente los pesos del adaptador PEFT, no el modelo completo.

El modelo resuelve un problema acotado de clasificacion de texto en ingles con un coste computacional muy bajo: DistilBERT es una version destilada de BERT con 66 millones de parametros y 6 capas, y el adaptador LoRA anade un numero reducido de parametros entrenables. Es relevante para desarrolladores que necesitan un clasificador ligero, desplegable en CPU o en GPUs de gama baja, con metricas de evaluacion declaradas (accuracy 0,9426 y F1 0,9425 sobre el conjunto de evaluacion).

La ficha se basa en la informacion disponible en Hugging Face; la model card esta generada automaticamente y contiene multiples secciones sin completar ("More information needed"), por lo que varios apartados tecnicos quedan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas, destilado de BERT) con adaptador LoRA |
| Parametros totales | No disponible (modelo base DistilBERT: 66 M; el adaptador LoRA anade un numero reducido de parametros entrenables no especificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (DistilBERT base admite hasta 512 tokens, dato no declarado en la ficha) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles (el modelo base es `uncased` en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) entrenado con la libreria PEFT 0.22.0 sobre `distilbert-base-uncased`. DistilBERT es un transformer encoder de 6 capas y 66 millones de parametros obtenido por destilacion de BERT-base, con la mitad de capas y aproximadamente el 40 % menos de parametros que el original. El adaptador congela los pesos del modelo base y entrena matrices de bajo rango en las capas de atencion y proyeccion, lo que reduce drasticamente el numero de parametros entrenables y el coste de almacenamiento.

El entrenamiento se realizo durante 10 epocas con learning rate 2e-4, batch size 64 (entrenamiento y evaluacion), semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-8, scheduler lineal y precision mixta nativa (AMP). El numero de pasos totales fue 16 880 (1688 pasos por epoca). La perdida de entrenamiento descendio de 0,2652 en la epoca 1 a 0,1317 en la epoca 10, mientras que la perdida de validacion paso de 0,2013 a 0,1636. No se documenta el dataset de entrenamiento (la model card indica "unknown dataset"), ni si hubo tecnicas de regularizacion adicionales, aumento de datos o ajuste de hiperparametros del adaptador (rango, alpha, dropout).

## Capacidades

- Clasificacion de texto en ingles: el nombre del modelo sugiere clasificacion de noticias (AgNews), aunque la model card no especifica el numero de clases ni la tarea exacta.
- Generacion de texto: no aplica; DistilBERT es un encoder sin cabeza generativa.
- Razonamiento, codigo y matematicas: no disponible; no es el proposito del modelo.
- Tool calling / function calling: no soportado.
- Soporte de agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingues: no disponibles; el modelo base es en ingles (`uncased`).
- Capacidades especiales: ninguna documentada (sin modo thinking, vision ni audio).

## Casos de uso

- Clasificacion de titulares y noticias en categorias: el modelo puede etiquetar textos cortos en ingles (mundo, deportes, negocios, tecnologia, segun el esquema AgNews) con una precision declarada del 94,26 %, adecuado para pipelines de agregacion de noticias o filtrado tematico.
- Moderacion y enrutamiento de contenido: como clasificador ligero, puede integrarse en un pipeline previo para dirigir textos a revisores humanos o a otros modelos mas grandes segun la categoria detectada.
- Analisis de sentimiento o tematica en encuestas y formularios: el adaptador puede reentrenarse o usarse como punto de partida para clasificacion de textos breves en ingles con bajo coste de inferencia.
- Etiquetado automatico en bases de datos documentales: permite anadir metadatos de categoria a grandes volumenes de texto en lotes, ejecutandose en CPU o en GPU de gama baja.
- Clasificacion en tiempo real en servicios web: al ser un modelo de 66 M de parametros con adaptador LoRA, la latencia es baja y cabe en memoria de cualquier servidor, lo que facilita el despliegue en contenedores pequenos.
- Prototipado rapido de clasificadores: sirve como linea base para comparar con modelos mas grandes o con enfoques de zero-shot, gracias a su bajo coste de entrenamiento y evaluacion.
- Filtrado previo en pipelines de recuperacion (RAG): puede clasificar consultas o documentos antes de pasarlos a un modelo generativo, reduciendo el coste total del sistema.

## Benchmarks y rendimiento

La model card declara los siguientes resultados en el conjunto de evaluacion (no se especifica el dataset ni el numero de ejemplos):

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0,1636 |
| Accuracy | 0,9426 |
| F1 | 0,9425 |

Evolucion por epoca (extracto de la tabla de entrenamiento):

| Epoca | Training Loss | Validation Loss | Accuracy | F1 |
|---|---|---|---|---|
| 1 | 0,2652 | 0,2013 | 0,9287 | 0,9286 |
| 5 | 0,1594 | 0,1679 | 0,9410 | 0,9409 |
| 10 | 0,1317 | 0,1636 | 0,9426 | 0,9425 |

No se han publicado resultados de benchmarks adicionales (MMLU, GLUE, etc.) en la informacion disponible. El model-index del autor esta vacio.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base DistilBERT (66 M de parametros) ocupa aproximadamente 250-300 MB en fp32 y unos 130-150 MB en fp16; el adaptador LoRA anade unos pocos MB. La VRAM total necesaria es inferior a 1 GB en cualquier configuracion.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Funciona en RTX 4090, RTX 3060, T4, L4 o incluso en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer, incluidas integradas con soporte CUDA o incluso en CPU.
- Opciones de despliegue: transformers con PEFT (cargando el adaptador sobre `distilbert-base-uncased`), exportacion a ONNX, o conversion a GGUF para llama.cpp si se fusiona el adaptador con el modelo base. No se documentan configuraciones especificas de vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera una latencia de milisegundos por lote en GPU y de decenas de milisegundos en CPU, pero no hay datos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| distilbert-base-uncased-finetuned-AgNews-lora | 66 M (base) + adaptador LoRA | No disponible (base: 512) | Accuracy 0,9426; F1 0,9425 | Apache 2.0 | Hugging Face (adaptador PEFT) |
| distilbert-base-uncased | 66 M | 512 | No disponible (modelo base sin fine-tuning) | Apache 2.0 | Hugging Face |
| bert-base-uncased | 110 M | 512 | No disponible | Apache 2.0 | Hugging Face |
| roberta-base | 125 M | 512 | No disponible | MIT | Hugging Face |

No se dispone de datos comparativos de rendimiento en la misma tarea para los modelos alternativos en la informacion proporcionada. La comparativa se limita a tamano, contexto y licencia.

## Limitaciones y advertencias

- La model card esta generada automaticamente y contiene secciones sin completar ("More information needed"); no se documenta el dataset de entrenamiento ni la tarea exacta.
- El modelo base es en ingles (`uncased`), por lo que no se espera buen rendimiento en castellano ni en otros idiomas.
- Al ser un adaptador LoRA, requiere cargar el modelo base `distilbert-base-uncased` y aplicar el adaptador; no es un modelo autonomo.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si puede producir clasificaciones erroneas en dominios distintos al de entrenamiento.
- Sesgos conocidos: no documentados; al derivar de BERT entrenado en corpus web en ingles, es probable que herede sesgos de genero, raza y dominio no evaluados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base y del dataset de entrenamiento (no documentado).
- Caveat para produccion: las metricas declaradas (accuracy 0,9426) corresponden a un conjunto de evaluacion no descrito; no hay garantia de que se mantengan en datos reales de produccion.
- No se documenta la longitud de contexto efectiva ni el preprocesado aplicado; el adaptador puede no funcionar correctamente si se usa con tokenizadores o configuraciones distintas a las del modelo base.
- El repositorio tiene 0,0 GB de tamano declarado y 44 descargas, lo que sugiere un uso muy limitado y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/aimanabdulmanan/distilbert-base-uncased-finetuned-AgNews-lora
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Repositorio alternativo del modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria Transformers: https://github.com/huggingface/transformers
- Paper de DistilBERT: https://arxiv.org/abs/1910.01108
- Paper de LoRA: https://arxiv.org/abs/2106.09685
