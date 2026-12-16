# kodaduo/Ollma-8B-Instruct-F16-GGUF

## Resumen

`kodaduo/Ollma-8B-Instruct-F16-GGUF` es la version en formato GGUF de un adaptador LoRA (PEFT) denominado `kodaduo/Ollma-8B-Instruct`, orientado a generacion de texto en uzbeko e ingles. El adaptador se construyo sobre una base de la familia Llama 3.1 (8B) mediante entrenamiento LoRA con Unsloth, y despues se convirtio a GGUF usando el espacio `gguf-my-lora` de ggml.ai para su uso con llama.cpp.

El modelo resuelve el problema de disponer de un asistente conversacional en uzbeko, un idioma con escasa cobertura en modelos abiertos mainstream. Su relevancia practica radica en que el formato GGUF permite ejecutar el adaptador junto al modelo base en CPU o GPU de consumo mediante llama.cpp, sin necesidad de infraestructura de entrenamiento ni de frameworks PEFT en tiempo de inferencia.

El repositorio ocupa 0,2 GB, lo que corresponde al propio adaptador convertido, no a los pesos completos del modelo base. La ficha se limita a los datos publicados: no hay informacion sobre volumen de entrenamiento, benchmarks ni hiperparametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Llama 3.1 8B) con adaptador LoRA; convertido a GGUF |
| Parametros totales | No disponible (el recuento del repo es de 0,2 GB y corresponde al adaptador, no al modelo completo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Llama 3.1, no confirmada en la model card) |
| Tipos de cuantizacion | F16 (GGUF); otras cuantizaciones no disponibles |
| Idiomas soportados | Uzbeko (`uz`), ingles (`en`) |
| Licencia | Llama 3.1 (llama3.1) |
| Formato de pesos | GGUF (adaptador LoRA en formato GGUF, F16) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con Unsloth sobre `kodaduo/Ollma-8B-Instruct`, que a su vez se apoya en un modelo base de la familia Llama 3.1 de 8.000 millones de parametros. La model card no detalla la arquitectura interna del adaptador (rango LoRA, modulos objetivo, alpha) ni el dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica relevante es el flujo de conversion: el adaptador PEFT se transforma a GGUF mediante el espacio `gguf-my-lora` de ggml.ai, de modo que puede cargarse dinamicamente sobre los pesos base en llama.cpp con los parametros `--lora`. Esto permite distribuir el ajuste en uzbeko como un fichero pequeno (0,2 GB) en lugar de republicar los 8B parametros completos.

## Capacidades

- Generacion de texto en uzbeko e ingles, con estilo instructivo (el nombre del adaptador incluye `Instruct`).
- Conversacion multi-turno como asistente, siempre que el modelo base Llama 3.1 proporcione la ventana de contexto.
- Razonamiento y generacion de codigo heredados del modelo base, aunque no hay evaluacion publicada que lo confirme para este adaptador.
- Soporte de tool calling y function calling: no disponible de forma explicita en la model card; depende del modelo base.
- Capacidades de agente y razonamiento multi-paso: no documentadas especificamente para este adaptador.
- Capacidades multilingues limitadas a uzbeko e ingles segun los metadatos.
- No se documentan modos especiales (thinking, vision, audio).

## Casos de uso

- Asistencia conversacional en uzbeko: el adaptador se carga sobre el modelo base en llama.cpp y atiende consultas en uzbeko con respuestas en el mismo idioma, cubriendo un hueco que los modelos abiertos generalistas rara vez ofrecen.
- Traduccion y localizacion uzbeko-ingles: util para traducir documentacion tecnica o contenidos de producto entre ambos idiomas usando un unico modelo con LoRA activado.
- Atencion al cliente regional: despliegue en servidor llama.cpp (`llama-server --lora`) para gestionar conversaciones multi-turno en uzbeko en entornos con recursos limitados.
- Generacion de contenido en uzbeko: redaccion de descripciones de producto, correos o publicaciones para mercados de Asia Central.
- Prototipado en estaciones de trabajo sin GPU dedicada: al ser un adaptador GGUF pequeno, puede combinarse con pesos base cuantizados y ejecutarse en CPU.
- Investigacion sobre LoRA multilingue: el repositorio sirve como ejemplo reproducible de conversion PEFT a GGUF y de ajuste de bajo rango para un idioma de bajos recursos.
- Educacion y pruebas de concepto: evaluar la calidad del uzbeko generado por un Llama 3.1 ajustado sin necesidad de entrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador aislado; el consumo real depende del modelo base Llama 3.1 8B sobre el que se cargue. Como referencia general de la familia 8B, la inferencia en F16 ronda los 16 GB de VRAM y en cuantizaciones de 4 bits alrededor de 5-6 GB, pero estos valores no estan confirmados en la model card.
- GPU recomendadas: no especificadas por el autor. Para el modelo base de 8B son habituales A100, H100, L40S o RTX 4090; el adaptador en si ocupa 0,2 GB.
- GPU de consumo: el adaptador cabe en cualquier GPU; la viabilidad depende del modelo base cuantizado (por ejemplo, Q4_K_M en tarjetas de 8 GB).
- Opciones de despliegue: llama.cpp (`llama-cli` y `llama-server` con `--lora`), segun la model card. No se documentan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| kodaduo/Ollma-8B-Instruct-F16-GGUF | Adaptador LoRA sobre base 8B | No disponible | uz, en | Llama 3.1 | GGUF (LoRA F16) |
| kodaduo/Ollma-8B-Instruct | Adaptador LoRA sobre base 8B | No disponible | uz, en | Llama 3.1 | PEFT |
| Llama 3.1 8B Instruct (base) | 8B | No disponible en esta ficha | Multilingue (incluye uzbeko parcial) | Llama 3.1 | Safetensors, GGUF |

No se dispone de datos de rendimiento comparado ni de otros adaptadores uzbekos equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio contiene unicamente el adaptador LoRA en GGUF; no es un modelo autonomo y requiere cargar los pesos base Llama 3.1 8B compatibles.
- No hay benchmarks publicados, por lo que la calidad en uzbeko no esta cuantificada.
- Sesgos conocidos: no documentados; hereda los del modelo base Llama 3.1.
- Riesgo de alucinacion: no evaluado para este adaptador; es un riesgo inherente a los modelos de 8B.
- Cobertura linguistica limitada a uzbeko e ingles segun los metadatos; el rendimiento en otros idiomas no esta garantizado.
- Licencia Llama 3.1: impone condiciones de uso (politica de uso aceptable, atribucion y umbrales para uso comercial a gran escala); es necesario revisar los terminos antes de produccion.
- El recuento de parametros del repo no esta verificado y no debe usarse para estimar VRAM.
- El autor no documenta hiperparametros de entrenamiento, dataset ni proceso de evaluacion, lo que dificulta reproducir o auditar el ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/kodaduo/Ollma-8B-Instruct-F16-GGUF
- Adaptador original: https://huggingface.co/kodaduo/Ollma-8B-Instruct
- Espacio GGUF-my-lora: https://huggingface.co/spaces/ggml-org/gguf-my-lora
- Documentacion de llama.cpp server: https://github.com/ggerganov/llama.cpp/blob/master/examples/server/README.md
