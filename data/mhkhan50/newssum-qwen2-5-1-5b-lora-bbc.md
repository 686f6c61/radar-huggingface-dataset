# MHkhan50/newssum-qwen2.5-1.5b-lora-bbc

## Resumen

NewsSum V2 es un adaptador LoRA sobre Qwen2.5-1.5B-Instruct, desarrollado por Muzammal Hussain (MHkhan50), entrenado especificamente para resumir articulos de noticias en ingles del dataset BBC News Summary. Forma parte del estudio "NewsSum V2", una comparacion sin fuga de datos entre lineas base extractivas (TextRank), transformers ajustados y un LLM pequeno. El modelo base Qwen2.5-1.5B-Instruct es un transformer decoder-only de 1.500 millones de parametros con capacidad de generacion de texto conversacional y ventana de contexto larga (segun especificaciones del modelo base).

El adaptador se entrena con LoRA (rango 16, alpha 32, dropout 0.05 sobre todas las capas lineales) durante 3 epocas con AdamW, usando pesos fp16 del modelo base en una GPU NVIDIA T4 durante aproximadamente 70 minutos. El objetivo es aprender a seleccionar y copiar frases en el estilo editorial de la BBC, no a generar resumenes abstractivos breves, ya que las referencias del dataset son frases extraidas literalmente del articulo (94,8 % verbatim).

Es relevante como caso de estudio metodologico: muestra que en un dataset con referencias extractivas, una linea base sin entrenamiento (TextRank con longitud emparejada, ROUGE-Lsum 82,9) supera a un LLM pequeno ajustado (ROUGE-Lsum 65,5 en este checkpoint), lo que cuestiona la utilidad de entrenar LLMs para tareas donde la referencia es una copia del texto fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct) con adaptador LoRA (rango 16, alpha 32, dropout 0.05) |
| Parametros totales | 1.500 millones (modelo base) + adaptador LoRA (tamano del repo: 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el adaptador se distribuye en safetensors; el modelo base soporta cuantizacion GGUF/AWQ/GPTQ segun su propia model card) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT LoRA); requiere cargar el modelo base Qwen/Qwen2.5-1.5B-Instruct por separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA montado sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parametros. El adaptador tiene rango 16, alpha 32 y dropout 0.05, aplicado a todas las capas lineales. Se entrena durante 3 epocas con AdamW (learning rate 2e-4, batch efectivo 16) sobre pesos fp16 del modelo base en una NVIDIA T4, con una duracion aproximada de 70 minutos. La perdida se calcula unicamente sobre los tokens del resumen.

Los datos de entrenamiento provienen del dataset BBC News Summary (articulos de la BBC de 2004 y 2005, cinco tematicas, un resumen por articulo). Se eliminaron 154 articulos casi duplicados de 2.225 antes de un split fijo 70/15/15 estratificado por tematica: 1.449 articulos de entrenamiento, 311 de validacion y 311 de test. Los titulares se eliminaron de la entrada. El prompt de entrenamiento solicita un resumen de aproximadamente 0,455 veces la longitud del articulo en palabras, con frases completas y conservando hechos, nombres y cifras clave. Esta es la seed 0 del estudio.

## Capacidades

- Generacion de texto y resumen extractivo de articulos de noticias en ingles.
- Resumen con control de longitud mediante el prompt (presupuesto de palabras proporcional al articulo).
- Capacidad conversacional heredada del modelo base Qwen2.5-1.5B-Instruct (chat template).
- Soporte de tool calling y function calling heredado del modelo base (no verificado especificamente tras el ajuste LoRA).
- Razonamiento multi-paso heredado del modelo base (no verificado especificamente tras el ajuste LoRA).
- Capacidad multilingue limitada: el adaptador se entrena solo en ingles; el modelo base soporta mas idiomas, pero el comportamiento tras el ajuste no esta documentado.
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Resumen automatico de articulos de noticias en ingles: el modelo selecciona y copia frases del articulo en estilo editorial BBC, con un presupuesto de longitud controlado por prompt (aproximadamente 0,455 veces la longitud del articulo). Adecuado para pipelines de agregacion de noticias en ingles con articulos de tematica similar a los del dataset de entrenamiento.
- Investigacion sobre evaluacion de resumenes: util como punto de comparacion reproducible (seed 0) frente a lineas base extractivas como TextRank y transformers ajustados, con split publicado y metricas ROUGE/BERTScore.
- Generacion de borradores de resumen para revision humana: el modelo produce resumenes extractivos que un editor puede revisar y reescribir, reduciendo el tiempo de seleccion de frases clave.
- Experimentos academicos de ajuste LoRA: el adaptador sirve como referencia de hiperparametros (rango 16, alpha 32, lr 2e-4, 3 epocas) para tareas de resumen en dominios con referencias extractivas.
- Clasificacion y extraccion de hechos clave: al conservar nombres y cifras del articulo, puede usarse para extraer entidades y datos numericos relevantes en noticias en ingles.
- Docencia y formacion: ejemplo practico de por que las metricas ROUGE pueden favorecer modelos extractivos y de como disenar comparaciones sin fuga de datos.

## Benchmarks y rendimiento

Resultados en los 311 articulos de test (este checkpoint, seed 0):

| Metrica | Valor |
|---|---|
| ROUGE-1 | 66,7 |
| ROUGE-2 | 54,6 |
| ROUGE-L | 41,8 |
| ROUGE-Lsum | 65,5 |
| BERTScore | 48,6 |
| Palabras (media) | 161 |

Comparacion con el mismo modelo sin ajuste (zero-shot) y con la linea base TextRank:

| Modelo | ROUGE-Lsum | Notas |
|---|---|---|
| TextRank (longitud emparejada, sin entrenamiento) | 82,9 | Supera al LLM ajustado en este dataset |
| NewsSum V2 (este checkpoint, seed 0) | 65,5 | Media en 3 seeds: 64,9 ± 0,5 |
| Qwen2.5-1.5B-Instruct zero-shot | 38,3 | Genera cifras ausentes en el articulo en el 7,8 % de los casos; tras el ajuste baja al 0,8 % |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB en fp16 para el modelo base de 1.500 millones de parametros, mas una cantidad minima para el adaptador LoRA (repo de 0,1 GB). En cuantizacion de 4 bits, aproximadamente 1-1,5 GB.
- GPU recomendadas: NVIDIA T4 (usada en entrenamiento), RTX 3060/4060 o superiores para inferencia en fp16; A100/H100 no son necesarias para un modelo de este tamano.
- Cabe en GPU consumer: si, en GPUs con 6 GB de VRAM o mas en fp16, y en GPUs con 4 GB o mas en cuantizacion de 4 bits.
- Opciones de despliegue: transformers + PEFT (metodo documentado en la model card); vLLM, llama.cpp, Ollama y TGI no estan documentados para este adaptador, aunque el modelo base Qwen2.5-1.5B-Instruct soporta dichos runtimes.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El entrenamiento completo (3 epocas sobre 1.449 articulos) tardo aproximadamente 70 minutos en una T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ROUGE-Lsum (BBC News Summary) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NewsSum V2 (este checkpoint) | 1.500 M + LoRA | No disponible | 65,5 | Apache-2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct zero-shot | 1.500 M | No disponible | 38,3 | Apache-2.0 | Hugging Face |
| TextRank (longitud emparejada) | Sin parametros | No aplica | 82,9 | No aplica | Implementacion abierta |
| Transformers ajustados del estudio | No disponible | No disponible | No disponible en la informacion proporcionada | No disponible | No disponible |

## Limitaciones y advertencias

- Entrenado sobre aproximadamente 1.450 articulos de la BBC de 2004 y 2005; el estilo y las tematicas son estrechos y pueden no generalizar a otros dominios o epocas.
- Las referencias del dataset son frases copiadas del articulo (94,8 % verbatim); el modelo aprende a seleccionar y copiar frases, no a escribir resumenes abstractivos breves.
- Las metricas ROUGE y BERTScore se calculan contra una unica referencia extractiva por articulo; no miden precision factual y no se realizo evaluacion humana.
- En este dataset, una linea base TextRank sin entrenamiento (82,9 ROUGE-Lsum) supera al modelo ajustado (65,5), lo que sugiere que el ajuste no aporta valor frente a metodos extractivos clasicos en esta tarea.
- Los articulos de la BBC estan protegidos por derechos de autor; el autor indica que el modelo es para investigacion y educacion, aunque la licencia declarada es Apache-2.0.
- Riesgo de alucinacion: el modelo zero-shot generaba cifras ausentes en el articulo en el 7,8 % de los casos; tras el ajuste baja al 0,8 %, pero no es cero.
- Solo soporta ingles; el comportamiento en otros idiomas no esta documentado.
- Requiere cargar el modelo base Qwen/Qwen2.5-1.5B-Instruct por separado; el repositorio solo contiene el adaptador LoRA.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/MHkhan50/newssum-qwen2.5-1.5b-lora-bbc
- Repositorio de codigo y resultados: https://github.com/MHKhan50/NewsSum-Bench
- Paper (Zenodo): https://doi.org/10.5281/zenodo.24136873
- Software (Zenodo): https://doi.org/10.5281/zenodo.24046039
- Dataset BBC News Summary: https://www.kaggle.com/datasets/pariza/bbc-news-summary
- Splits publicados: https://github.com/MHKhan50/NewsSum-Bench/blob/main/results/splits.csv
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- ORCID del autor: https://orcid.org/0009-0001-2570-5686
- Web del autor: https://masmatixinnovations.co.uk/muzammal-hussain.html
