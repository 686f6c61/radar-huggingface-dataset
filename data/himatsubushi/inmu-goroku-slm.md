# himatsubushi/inmu-goroku-slm

## Resumen

Inmu Goroku SLM es un ajuste fino de tipo "joke" (broma) sobre el modelo Qwen3-1.7B, desarrollado por el usuario de Hugging Face `himatsubushi`. Se trata de un SLM (small language model) en japones que conversa insertando citas del meme japones "Manatsu no Yoru no Inmu", un fenomeno de internet japones. El modelo actua como un chatbot de genero configurable: el usuario pasa un nombre de genero y una lista de citas permitidas en el prompt de sistema, y el modelo solo utiliza citas de esa lista, lo que permite crear generos personalizados simplemente cambiando la lista.

El modelo se ha publicado como GGUF cuantizado en Q4_K_M (aproximadamente 1,2 GB) y dividido en diez partes de unos 128 MB, lo que facilita su descarga y despliegue local con Ollama. Incluye Modelfiles predefinidos para cinco generos (major, chapter4, chapter1, mur, interview). Su relevancia es limitada fuera del nicho del meme original: no es un modelo de proposito general, sino una demo/experimento de ajuste fino sobre una base pequena (1,7B) y con datos sinteticos. La model card indica que solo se incluyen citas conocidas y no explicitas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-1.7B) |
| Parametros totales | 1,7B (modelo base Qwen3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dividido en 10 partes; no se indica publicacion de safetensors) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Qwen3-1.7B de Alibaba/Qwen, realizado mediante QLoRA segun la model card. No se detalla la arquitectura interna mas alla de que hereda la de Qwen3-1.7B (modelo tipo Transformer de 1,7 mil millones de parametros). El ajuste se hizo sobre datos sinteticos, segun indica el autor, con el objetivo de que el modelo intercale citas del meme "Manatsu no Yoru no Inmu" en la conversacion.

El mecanismo de control es via prompt de sistema: se le proporciona un nombre de genero y una lista de citas permitidas, y el modelo se restringe a esa lista. No se indica si hubo fases de RLHF, DPO o refuerzo adicional, ni el numero de tokens de entrenamiento, ni la composicion del dataset. La model card menciona que solo se incluyen citas no explicitas y bien conocidas.

## Capacidades

- Generacion de texto conversacional en japones con insercion de citas del meme especifico.
- Control de genero mediante prompt de sistema (nombre de genero + lista de citas permitidas).
- Generos preconfigurados incluidos: major, chapter4, chapter1, mur, interview.
- Capacidad de crear generos personalizados sustituyendo la lista de citas permitidas.
- Despliegue local mediante Ollama con Modelfiles predefinidos.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Chat de entretenimiento en japones: el modelo genera conversacion con citas del meme, adecuado para demos humoristicas o bots de comunidades de fans.
- Bot tematico configurable: cambiando la lista de citas y el nombre de genero en el prompt de sistema se crea un bot con un "genero" concreto sin reentrenar.
- Demo educativa de fine-tuning: sirve como ejemplo replicable de QLoRA sobre Qwen3-1.7B con despliegue GGUF en Ollama.
- Pruebas de control por prompt: util para estudiar hasta que punto una lista cerrada de citas limita la generacion del modelo (experimentos de constraining).
- Proyectos personales de bajo coste: al ocupar ~1,2 GB en Q4_K_M, se puede ejecutar en portatiles y equipos sin GPU dedicada de gran capacidad.
- Base para prototipos de personajes o avatares conversacionales de nicho, con la restriccion de que solo funciona bien en japones y entorno al meme.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia Q4_K_M: el archivo GGUF ocupa aproximadamente 1,2 GB (repartido en diez partes de ~128 MB), por lo que la VRAM necesaria es baja, del orden de 1,5 a 2 GB incluyendo overhead.
- Cabe en GPUs de consumo: cualquier GPU con 4 GB o mas de VRAM (por ejemplo GTX 1650, RTX 3050, RTX 3060, RTX 4090) y tambien en CPU con memoria RAM suficiente (unos 2-3 GB).
- Despliegue recomendado: Ollama, con los Modelfiles incluidos (`ollama create` y `ollama run`). Al ser GGUF, tambien es compatible con llama.cpp y otros runtimes GGUF.
- Instalacion: el autor proporciona `install-from-hf.ps1` (desde el repo `inmu-lion-slm`) que descarga y une las partes, verifica SHA256 y registra los modelos en Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inmu Goroku SLM | 1,7B (Qwen3-1.7B) | no disponible | Fine-tune "joke" en japones, QLoRA | Apache-2.0 | GGUF Q4_K_M en Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1,7B | no disponible en esta ficha | SLM generalista multilingue | Apache-2.0 | Pesos completos en Hugging Face |
| Inmu Lion SLM (`himatsubushi/inmu-lion-slm`) | no disponible (probablemente 1,7B) | no disponible | Fine-tune "joke" relacionado, del mismo autor | no disponible en la informacion | GGUF en Hugging Face |

No se dispone de otros modelos comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo "joke": no esta pensado para tareas de produccion ni para precision factual; la calidad de generacion general puede degradarse respecto a Qwen3-1.7B.
- Solo japones: la model card declara unicamente `ja` como idioma; el uso en castellano no esta soportado.
- Depende fuertemente del prompt de sistema: si no se pasa genero y lista de citas permitidas, el comportamiento no esta garantizado.
- Riesgo de alucinacion: al ser un ajuste sobre datos sinteticos y con un objetivo humoristico, la fidelidad de las citas y la coherencia pueden fallar.
- Sesgos: no se documentan analisis de sesgos; el contenido del meme puede resultar ofensivo o inapropiado en contextos generales.
- Licencia Apache-2.0: permite uso comercial, pero al tratarse de un fine-tune derivado de Qwen3-1.7B conviene revisar tambien las condiciones de la licencia del modelo base.
- Distribucion fraccionada del GGUF: es necesario unir las diez partes y verificar el SHA256 (`cf035ca8eddc5dd2e2d7002fab14c93b6d73520b89dd0e044f2abae02cc29d6c`) antes de ejecutarlo.
- No se indica si se publican pesos en safetensors ni el script de entrenamiento, lo que limita la reproducibilidad.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/himatsubushi/inmu-goroku-slm
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repo relacionado (install-from-hf.ps1 y otros modelos): https://huggingface.co/himatsubushi/inmu-lion-slm/resolve/main/install-from-hf.ps1
- Repo relacionado: https://huggingface.co/himatsubushi/inmu-lion-slm
