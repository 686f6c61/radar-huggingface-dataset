# erangamapa/tweet-outcome-classifier-qwen2.5-1.5b-qlora

## Resumen

`erangamapa/tweet-outcome-classifier-qwen2.5-1.5b-qlora` es un adaptador LoRA (PEFT) sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct`, desarrollado por el usuario erangamapa. Su funcion es leer un post corto de noticias deportivas y devolver un objeto JSON con cuatro campos: `event_type`, `entity`, `certainty` y `market_direction`. El adaptador esta pensado para un pipeline de clasificacion de tuits orientado a sportsbook (casa de apuestas), aunque el propio autor lo describe como una prueba de concepto de pipeline, no como un clasificador de produccion.

El repositorio se renombro desde `...-qlora` a `...-lora` porque la cuantizacion de 4 bits con bitsandbytes no funciona en macOS; el modelo base se cargo finalmente en fp32 sin cuantizacion. A pesar del nombre del ID, el adaptador es un LoRA plano, no un QLoRA.

La relevancia de esta ficha es limitada: se trata de un adaptador diminuto entrenado sobre 47 filas sinteticas, con 30 descargas y 0 likes en el momento de la consulta. Su interes es metodologico (muestra como montar un pipeline de fine-tuning SFT con evaluacion honesta frente a baselines clasicos), no como modelo listo para uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.500 millones en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens de secuencia maxima en entrenamiento; contexto nativo del base no disponible en la informacion |
| Tipos de cuantizacion | Entrenado en fp32; el autor indica que 4-bit bitsandbytes (QLoRA) no funciona en macOS. Otras cuantizaciones no disponibles |
| Idiomas soportados | no disponibles (no se especifican; el autor no probo otros idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA: `adapter_model.safetensors` + `adapter_config.json`), mas ficheros de tokenizer, `train_config.yaml` y `eval_results.json` |

## Arquitectura y entrenamiento

El adaptador es un LoRA plano (r=16, alpha=32, dropout 0.05) aplicado sobre las proyecciones q/k/v/o del modelo base Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parametros. El entrenamiento se realizo con el script `foundry/finetune/sft.py` y el `train_config.yaml` incluido en el repositorio, en 5 epocas (60 pasos), batch size 4, learning rate 2e-4 con scheduler cosine, fp32, semilla 13 y secuencia maxima de 512 tokens. Se ejecuto en un Apple M1 Max (MPS) en aproximadamente 75 segundos.

Los datos de entrenamiento son sinteticos: 47 filas de entrenamiento y 10 de validacion extraidas de `data/fixtures/tweets_fixture.csv` (60 filas) y `data/golden/tweets_golden_sample.jsonl` (30 filas) del repositorio model-foundry. Se eliminaron 3 filas duplicadas entre fixture y golden sample. Jugadores y equipos son inventados. Las etiquetas son propias del repositorio (`label_source` = human); ninguna etiqueta fue generada por un modelo de pago. El conjunto de test son las 30 filas del golden sample, nunca vistas en entrenamiento. El autor advierte que ambos ficheros se generaron a partir del mismo conjunto pequeno de plantillas de frase, por lo que el test mide la capacidad de memorizar plantillas, no el rendimiento sobre posts reales.

## Capacidades

- Clasificacion de posts cortos de noticias deportivas en cuatro campos estructurados: `event_type` (7 tipos), `entity`, `certainty` (3 niveles) y `market_direction`.
- Generacion de salida en JSON valido (1.00 de tasa de JSON valido en el conjunto de test).
- Extraccion de entidad nombrada (jugador o equipo) a partir del texto del post.
- Clasificacion de certeza de la noticia (3 niveles) y direccion de mercado.
- No hay soporte documentado de tool calling ni function calling.
- No hay soporte documentado de agentes ni razonamiento multi-paso.
- Capacidades multilingues no evaluadas; el autor no probo otros idiomas.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Prueba de concepto de pipeline de clasificacion de tuits deportivos: sirve para validar el flujo completo (carga de datos, SFT con LoRA, evaluacion contra baselines) antes de escalar a un dataset real. Es adecuado porque el autor documenta el pipeline y los resultados de forma reproducible.
- Clasificacion de plantillas sinteticas en entornos de test: util para pruebas de integracion de un sistema de sportsbook que necesite respuestas JSON con el formato exacto (`event_type`, `entity`, `certainty`, `market_direction`) sobre textos generados con las mismas plantillas.
- Extraccion de entidades en noticias deportivas cortas: el adaptador es el unico sistema de la comparativa que extrae la entidad, lo que lo hace util como componente de extraccion en un pipeline mas amplio, siempre sobre textos similares a los de entrenamiento.
- Generacion de JSON estructurado para alimentar un downstream: la tasa de JSON valido de 1.00 permite usarlo como generador de salida estructurada en prototipos donde el esquema de cuatro campos sea suficiente.
- Baseline de referencia en experimentos de fine-tuning: sirve como punto de comparacion para medir si un modelo mayor o un enfoque distinto mejora sobre un adaptador minimo entrenado con 47 filas.
- Docencia y demostracion de evaluacion honesta: el repositorio incluye comparativas contra el modelo base sin adaptador, contra la clase mayoritaria y contra TF-IDF + regresion logistica, lo que lo convierte en un ejemplo didactico de como reportar resultados sin inflarlos.

## Benchmarks y rendimiento

Evaluacion sobre 30 filas held-out del golden sample con decodificacion greedy. La metrica es la fraccion de filas correctas; "exact match" exige los cuatro campos correctos.

| Sistema | JSON valido | event_type | entity | certainty | market_direction | Exact match (4 campos) |
|---|---|---|---|---|---|---|
| Este adaptador | 1.00 | 1.00 | 1.00 | 0.90 | 1.00 | 0.90 |
| Qwen2.5-1.5B-Instruct base, mismo prompt, sin adaptador | 1.00 | 0.00 | 0.37 | 0.00 | 0.07 | 0.00 |
| Clase mayoritaria del train (por campo) | n/a | 0.27 | 0.07 | 0.63 | 0.50 | 0.00 |
| TF-IDF + regresion logistica por campo (sin prediccion de entidad) | n/a | 1.00 | n/a | 1.00 | 1.00 | n/a |

El propio autor advierte que la fila del modelo base no es una comparacion justa de capacidad: el prompt no enumera los valores de etiqueta permitidos, por lo que el modelo sin ajustar inventa los suyos ("player acquisition", "High"). Solo demuestra que el adaptador aprendio el formato de salida y el conjunto de etiquetas. Ademas, un TF-IDF con regresion logistica entrenado con las mismas 47 filas iguala o supera al adaptador en los tres campos categoricos (no puede extraer la entidad). Con 30 filas de test, una fila equivale a 3,3 puntos porcentuales.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.500 millones de parametros ocupa aproximadamente 3 GB en fp16 y alrededor de 1 GB en cuantizacion de 4 bits. El adaptador LoRA anade una cantidad despreciable de memoria.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM puede ejecutar el modelo base en fp16; una RTX 3060, RTX 4060 o superior es suficiente. Para fp32 se recomienda al menos 8 GB.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna con 6 GB o mas, y en Apple Silicon via MPS (el autor entreno en un M1 Max).
- Opciones de despliegue: el adaptador es PEFT, por lo que se carga con la libreria `peft` sobre transformers. Para servir en produccion se puede fusionar el adaptador con el modelo base y desplegar con vLLM, TGI o llama.cpp (previa conversion a GGUF). Ollama es viable tras fusion y conversion.
- Latencia y throughput estimados: no disponibles. El autor solo reporta el tiempo de entrenamiento (unos 75 segundos en M1 Max), no de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (LoRA sobre Qwen2.5-1.5B-Instruct) | 1.500 M (base) | 512 tokens en entrenamiento | Clasificacion JSON de 4 campos | apache-2.0 | Hugging Face (30 descargas) |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1.500 M | Contexto nativo del base no disponible en la informacion | Modelo instructivo general | apache-2.0 | Hugging Face |
| TF-IDF + regresion logistica (baseline del autor) | no aplica | no aplica | Clasificacion por campo, sin entidad | no disponible | Codigo en model-foundry |
| Clase mayoritaria (baseline del autor) | no aplica | no aplica | Prediccion trivial por campo | no disponible | Codigo en model-foundry |

No se dispone de comparacion con otros adaptadores de clasificacion de tuits deportivos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado sobre 47 filas sinteticas generadas con un conjunto pequeno de plantillas; el test mide memorizacion de plantillas, no generalizacion a posts reales.
- No probado sobre posts reales, otras ligas, otros idiomas ni sarcasmo.
- Solo conoce 7 tipos de evento y 3 niveles de certeza; cualquier otra etiqueta queda fuera de su espacio de salida.
- El propio autor indica explicitamente que no debe usarse para liquidar apuestas ni para mover precios.
- El modelo base sin adaptador inventa etiquetas si el prompt no las enumera; el adaptador espera el formato exacto del prompt de entrenamiento (mensaje de sistema mas el post como mensaje de usuario).
- Riesgo de alucinacion en la extraccion de entidad no cuantificado; no hay evaluacion sobre entidades fuera del vocabulario sintetico.
- Sesgos conocidos: no documentados por el autor.
- La licencia apache-2.0 permite uso comercial, pero el autor desaconseja el uso en produccion por la naturaleza de prueba de concepto del adaptador.
- El nombre del repositorio conserva el sufijo `-qlora` aunque el adaptador es LoRA plano en fp32; conviene no confundirlo al integrarlo.
- Con 30 filas de test, la incertidumbre estadistica de las metricas es muy alta (una fila = 3,3 puntos).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/erangamapa/tweet-outcome-classifier-qwen2.5-1.5b-qlora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio model-foundry (datos, scripts y configuracion de entrenamiento): https://github.com/erangamapa/model-foundry
