# mikan-research/fewnerd-smollm2-1.7b-grpo-w4a16

## Resumen

El modelo `fewnerd-smollm2-1.7b-grpo-w4a16` es un ajuste fino especializado de SmolLM2-1.7B-Instruct para reconocimiento de entidades nombradas (NER) en ingles, desarrollado por mikan-research dentro del proyecto abierto Mikan. Su tarea es leer una frase y devolver un objeto JSON con cada entidad nombrada acompanada de uno de ocho tipos (persona, lugar, organizacion, edificio, arte, producto, evento y otro), citando el texto literal de cada mencion. Esta version concreta esta cuantizada a 4 bits en formato W4A16 con `compressed-tensors` y esta pensada para servirse con vLLM en GPU.

El modelo se construye mediante destilacion desde Qwen3-30B-A3B, que genero 12.000 frases de ejemplo, seguida de un ajuste LoRA y un entrenamiento con GRPO sobre las respuestas del modelo grande. El resultado es un modelo de 1.812 millones de parametros que ocupa 1,23 GB en disco, aproximadamente 18 veces mas pequeno que su profesor, y que segun el autor obtiene un 35,7 % de coincidencia exacta JSON en el test supervisado de Few-NERD frente al 31,9 % del modelo grande.

La relevancia practica esta en que permite ejecutar extraccion de entidades en infraestructura propia con un coste por peticion aproximadamente ocho veces menor que el modelo grande, sin enviar texto de usuarios a servidores de terceros. La contrapartida es que es un modelo de tarea unica, solo en ingles, con licencia CC BY-SA 4.0 y un rendimiento absoluto bajo en la metrica estricta que reporta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2), ajuste fino con LoRA + GRPO |
| Parametros totales | 1.812.039.680 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) via `compressed-tensors` y GPTQ |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (cuantizado W4A16), compatible con vLLM |
| Tamano del repositorio | 1,2 GB |
| Modelo base | HuggingFaceTB/SmolLM2-1.7B-Instruct |
| Tarea | Generacion de texto con salida JSON para NER |
| Etiquetas de razonamiento | no disponibles en la informacion proporcionada |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-1.7B-Instruct, un transformer decoder-only denso de 1,7 mil millones de parametros. Sobre el se aplico un ajuste LoRA (no se reentreno el modelo completo), lo que permite entrenar en una sola GPU. El proceso de destilacion consistio en que Qwen3-30B-A3B respondiera 12.000 frases de ejemplo, generando pares de lecciones sin etiquetado humano. Posteriormente se aplico un entrenamiento con GRPO (Group Relative Policy Optimization) en el que, para cada item, el modelo generaba varias respuestas y recibia recompensa por las mas cercanas a las del modelo grande.

Tras el entrenamiento, los pesos se cuantizaron de 16 a 4 bits, reduciendo el tamano de 3,42 GB a 1,23 GB con una perdida de 2,4 puntos de precision. El autor fijo de antemano una regla de validacion: el modelo pequeno se considera apto si, con un 95 % de confianza, no queda mas de 3 puntos por debajo del modelo grande en coincidencia exacta JSON. La evaluacion se realizo una sola vez sobre 3.000 frases con anotaciones humanas no vistas por ninguno de los dos modelos, obteniendo 35,7 % frente al 31,9 % del profesor.

## Capacidades

- Reconocimiento de entidades nombradas (NER) en ingles con ocho tipos: persona, lugar, organizacion, edificio, arte, producto, evento y otro.
- Salida estructurada en JSON con citas literales de cada mencion, apta para indexacion, enlazado o redaccion automatica.
- Extraccion de informacion en una sola pasada por frase.
- Capacidad conversacional heredada de SmolLM2-1.7B-Instruct, aunque el ajuste esta orientado a la tarea NER.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Indexacion de contenidos editoriales: procesar articulos o noticias en ingles para extraer personas, organizaciones y lugares y alimentar un indice de busqueda o un grafo de conocimiento, aprovechando la salida JSON con texto literal.
- Redaccion automatica de datos personales (PII): detectar nombres de personas y organizaciones en textos antes de almacenarlos o compartirlos, usando el campo `text` para localizar y sustituir menciones exactas.
- Enlazado de entidades (entity linking): generar candidatos de mencion y tipo para un pipeline posterior que resuelva cada entidad contra una base de conocimiento como Wikidata.
- Enriquecimiento de CRM y correo: extraer empresas, productos y lugares de correos o notas de clientes en ingles para completar fichas y etiquetas de forma automatica.
- Analisis de resenas y redes sociales: identificar productos, eventos y organizaciones mencionados en opiniones para agregar sentimiento por entidad.
- Procesamiento por lotes en servidor GPU: servir con vLLM sobre un unico acelerador para responder muchas peticiones con coste por peticion bajo, segun el autor unas ocho veces menor que el modelo grande.
- Prototipado en local sin GPU: usar la variante GGUF del mismo proyecto (1,06 GB) para pruebas en portatil antes de desplegar esta version W4A16 en produccion.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Reconocimiento de entidades nombradas | Few-NERD (supervisado, tipos gruesos), split test | Coincidencia exacta JSON | 35,7 % |

Comparativa interna del proyecto en el mismo test de 3.000 frases (segun el autor):

| Version | Modelo base | Formato | Puntuacion |
|---|---|---|---|
| fewnerd-qwen3-0.6b-grpo-gguf | Qwen3-0.6B | GGUF 4 bits | 37,0 % |
| fewnerd-qwen3-0.6b-grpo-w4a16 | Qwen3-0.6B | W4A16 | 37,1 % |
| fewnerd-qwen3-0.6b-grpo-lora | Qwen3-0.6B | LoRA | 37,9 % |
| fewnerd-smollm2-1.7b-grpo-gguf | SmolLM2-1.7B | GGUF 4 bits | 38,6 % |
| fewnerd-smollm2-1.7b-grpo-w4a16 (este modelo) | SmolLM2-1.7B | W4A16 | 35,7 % |
| fewnerd-smollm2-1.7b-grpo-lora | SmolLM2-1.7B | LoRA | 38,1 % |
| Qwen3-30B-A3B (profesor) | Qwen3-30B-A3B | 16 bits | 31,9 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo pesa 1,23 GB en W4A16; con cache KV y overhead de vLLM se puede estimar un consumo en torno a 2-3 GB, aunque no se proporciona una cifra oficial.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para servir con vLLM; A100, H100, L40S o RTX 4090 son sobredimensionadas para este tamano y permiten alta concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas (por ejemplo RTX 3050, RTX 4060, RTX 3060).
- Opciones de despliegue: vLLM (formato nativo de esta version), transformers con `compressed-tensors`; para CPU o sin GPU existe la variante GGUF del mismo proyecto para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo indica que el coste por peticion es aproximadamente ocho veces menor que el del modelo grande en servidor GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntuacion Few-NERD (exact match JSON) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fewnerd-smollm2-1.7b-grpo-w4a16 (este) | 1,81 B | no disponible | 35,7 % | CC BY-SA 4.0 | Hugging Face, vLLM |
| fewnerd-smollm2-1.7b-grpo-lora | 1,81 B (+ LoRA 72 MB) | no disponible | 38,1 % | CC BY-SA 4.0 | Hugging Face, transformers |
| fewnerd-qwen3-0.6b-grpo-w4a16 | 0,6 B | no disponible | 37,1 % | CC BY-SA 4.0 | Hugging Face, vLLM |
| Qwen3-30B-A3B (profesor) | 30 B (MoE) | no disponible | 31,9 % | no disponible en la informacion | Hugging Face |

La comparativa se limita al ecosistema del propio proyecto Mikan; no se dispone de datos de otros modelos NER genericos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de tarea unica: solo realiza NER en ingles con ocho tipos; no es un asistente general.
- Rendimiento absoluto bajo en la metrica estricta reportada: 35,7 % de coincidencia exacta implica que aproximadamente dos de cada tres frases contienen al menos un error de mencion o tipo.
- La cuantizacion W4A16 cuesta 2,4 puntos de precision frente a la version sin cuantizar; la variante LoRA del mismo proyecto obtiene 38,1 %.
- El autor reconoce que los modelos pequenos superan al grande en parte porque listan menos nombres dudosos, lo que puede traducirse en omisiones de entidades ambiguas.
- Riesgo de alucinacion: al ser un modelo generativo, puede producir menciones que no aparecen literalmente en la frase o tipos incorrectos; conviene validar que el campo `text` exista en el texto de entrada.
- Solo ingles: no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Licencia CC BY-SA 4.0: permite uso comercial pero obliga a atribucion y a compartir las obras derivadas bajo la misma licencia, lo que puede ser incompatible con productos propietarios.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- Sin datos publicados sobre longitud de contexto, sesgos o comportamiento fuera de la tarea NER.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mikan-research/fewnerd-smollm2-1.7b-grpo-w4a16
- Proyecto Mikan (repositorio): https://github.com/mikan-research/mikan
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/mikan-research/demo
- Dataset Few-NERD: https://huggingface.co/datasets/DFKI-SLT/few-nerd
- Dataset de destilacion: https://huggingface.co/datasets/mikan-research/fewnerd-distill
- Modelo base SmolLM2-1.7B-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Variante GGUF: https://huggingface.co/mikan-research/fewnerd-smollm2-1.7b-grpo-gguf
- Variante LoRA: https://huggingface.co/mikan-research/fewnerd-smollm2-1.7b-grpo-lora
- Variante Qwen3-0.6B W4A16: https://huggingface.co/mikan-research/fewnerd-qwen3-0.6b-grpo-w4a16
