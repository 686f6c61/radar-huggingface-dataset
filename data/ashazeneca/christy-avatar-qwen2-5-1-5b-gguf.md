# ashazeneca/christy-avatar-qwen2.5-1.5b-gguf

## Resumen

Christy Avatar Chatbot LLM es un ajuste fino (SFT + DPO) del modelo Qwen/Qwen2.5-1.5B-Instruct, desarrollado por el usuario ashazeneca y publicado en formato GGUF para su uso con llama.cpp. El modelo esta disenado como un chatbot conversacional en indonesio con personalidad asociada a Christy, integrante del grupo JKT48, y se penso especificamente para desplegarse en Hugging Face Spaces con hardware CPU Basic (2 vCPU / 16 GB de RAM).

El modelo hereda la arquitectura transformer de Qwen2.5-1.5B-Instruct, con 1.543.714.304 parametros totales. La propuesta es un chatbot de bajo coste computacional que produce salidas JSON estructuradas (campos reply, yap y react) mediante gramatica JSON Schema en llama-cpp-python, sincronizadas con un paquete de avatar de 35 clips en 4K UHD.

Su relevancia radica en ser un ejemplo compacto de pipeline completo de especializacion: LoRA SFT con calculo de perdida solo en la completacion, seguido de DPO con recorte de gradiente, cuantizado a GGUF para inferencia en CPU. No obstante, el repositorio no presenta descargas ni likes, es de creacion muy reciente (diciembre de 2026) y no incluye resultados de benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con max_length=1536) |
| Tipos de cuantizacion | Q5_K_M (1125,1 MB), Q8_0 (1646,6 MB) |
| Idiomas soportados | indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct y se ha ajustado en dos fases sobre una GPU Tesla T4 en Google Colab. La primera fase es un LoRA SFT con perdida solo en la completacion, rango r=16, max_length=1536 y 2 epocas sobre 768 ejemplos (768/768 supervivientes). La segunda fase es un DPO con recorte de gradiente, rango r=8, learning rate 2.5e-6, beta=0.15 y max_grad_norm=0.3 sobre 145 pares (145/145).

El objetivo del ajuste es doble: por un lado, dotar al modelo de un comportamiento conversacional en indonesio con la personalidad de Christy (JKT48); por otro, forzar la emision de JSON valido con los campos reply, yap y react mediante gramatica JSON Schema en llama-cpp-python. El autor incluye una base de conocimiento llamada rag_master.json con 189 tarjetas factuales verificadas sobre JKT48, con fecha de referencia 30 de diciembre de 2026.

Las metricas de entrenamiento publicadas son: SFT con train_loss=0.3843, eval_loss=0.4195 y eval_token_accuracy=91,0 %; DPO con dpo_loss=0.6824 y rewards/accuracies=92,5 %. En una prueba de humo con 7 prompts sobre 2 vCPU, la conformidad con el JSON Schema fue de 7/7 (100 %).

## Capacidades

- Generacion de texto conversacional en indonesio con rol y personalidad definidos (chatbot tipo avatar de Christy, JKT48).
- Salida estructurada en JSON con los campos reply, yap y react, controlada por gramatica JSON Schema en llama-cpp-python.
- Soporte de sintonia con un paquete de avatar de 35 clips en 4K UHD (sincronizacion de la respuesta con animaciones).
- Uso de una base de conocimiento auxiliar (rag_master.json, 189 tarjetas) para respuestas factuales sobre JKT48.
- Compatibilidad con endpoints de Hugging Face (tag endpoints_compatible).
- Capacidad multilingue restringida en la practica: el modelo base Qwen2.5 entiende varios idiomas, pero el ajuste esta orientado al indonesio y el repositorio solo declara el idioma id.
- No hay evidencia en la informacion disponible de soporte de tool calling, razonamiento multi-paso, agentes, vision ni audio especificos del ajuste.

## Casos de uso

- Chatbot de avatar en Hugging Face Spaces: el modelo cabe en CPU Basic (2 vCPU / 16 GB) con Q5_K_M (1,1 GB) y emite JSON valido, ideal para un asistente con animaciones reactivas en un Space publico sin GPU.
- Fan assistant sobre JKT48: consultas factuales sobre el grupo respondidas a partir de rag_master.json combinado con el prompt y el campo reply del JSON.
- Prototipo de personaje conversacional en indonesio: base barata para experimentos de roleplay y control de tono con LoRA + DPO.
- Demo educativa de pipeline SFT + DPO: el repositorio incluye las hiperparametros y metricas, util como referencia para talleres de ajuste en T4.
- Aplicacion offline en llama.cpp: adopcion en entornos sin GPU via el binario GGUF y gramatica JSON.
- Integracion en frontends que requieren respuestas tipadas: el campo react permite disparar animaciones en el cliente, y reply/yap separan texto y reacciones.
- Pruebas de conformidad de JSON Schema en produccion ligera: usar el modelo como caso de estudio de salida estructurada estricta en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas metricas reportadas son de entrenamiento y de prueba de humo:

| Metrica | Valor |
|---|---|
| SFT train_loss | 0,3843 |
| SFT eval_loss | 0,4195 |
| SFT eval_token_accuracy | 91,0 % |
| DPO dpo_loss | 0,6824 |
| DPO rewards/accuracies | 92,5 % |
| Conformidad JSON Schema (7 prompts, 2 vCPU) | 7/7 (100 %) |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia en CPU: Q5_K_M ocupa 1125,1 MB en disco y Q8_0 1646,6 MB; el consumo total en RAM con llama-cpp-python es cercano al tamano del archivo mas overhead.
- Objetivo de referencia: Hugging Face Spaces CPU Basic (2 vCPU / 16 GB RAM), validado por el autor en la prueba de humo.
- GPU recomendadas: no disponibles en la informacion; por tamano cabe holgadamente en tarjetas consumer como RTX 3060 (6 GB) o superiores, pero no hay datos publicados de rendimiento en GPU.
- Opciones de despliegue: llama.cpp / llama-cpp-python con gramatica JSON Schema; compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles (solo consta que la prueba de 7 prompts se ejecuto en 2 vCPU con cache en RAM).
- No cabe en GPU de menos de 2 GB si se usa Q8_0 por el overhead; Q5_K_M es la opcion mas segura para entornos restringidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| christy-avatar-qwen2.5-1.5b-gguf | 1,54 B | no disponible (entrenado a 1536) | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54 B | 32 768 tokens (segun modelo base, no disponible en la informacion detallada) | Apache 2.0 | Amplia y adoptada |
| Llama 3.2 1B Instruct | ~1,2 B | 128 000 tokens | Llama 3.2 Community | Amplia |
| Gemma 2 2B It | 2,7 B | 8192 tokens | Gemma Terms | Amplia |

La comparativa completa y los datos de rendimiento de los alternativas no estan disponibles en la informacion proporcionada; solo se ha documentado el modelo base y los tamano y licencia conocidos.

## Limitaciones y advertencias

- El ajuste esta fuertemente orientado al indonesio y a un personaje concreto (Christy, JKT48); no esta pensado para tareas generales ni para otros idiomas.
- No hay resultados de benchmarks publicados; el rendimiento en tareas estandar (MMLU, HumanEval, GSM8K) es desconocido y no se debe extrapolar.
- Riesgo de alucinacion sobre datos del grupo JKT48: la base rag_master.json tiene solo 189 tarjetas y fecha de referencia 30 de diciembre de 2026; fuera de ella el modelo puede inventar informacion.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; no existe validacion externa ni comunidad que respalde la calidad.
- Licencia Apache 2.0 permite uso comercial, pero la personalidad y marca asociadas a JKT48 pueden tener restricciones de imagen que la licencia del modelo no cubre.
- El modelo esta pensado para entornos CPU Basic y no se han publicado datos de latencia en GPU ni de escalabilidad en produccion.
- La conformidad con JSON Schema es dependiente de la gramatica de llama-cpp-python; otros motores pueden no garantizar el formato.
- No se incluye informacion sobre la cuantizacion base ni sobre sesgos demograficos o ideologicos del modelo ajustado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashazeneca/christy-avatar-qwen2.5-1.5b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Paquete de avatar (referenciado en la model card): ashazeneca/onyxpure-v6-env-props/web_avatar_pack (repositorio de Hugging Face, URL completa no disponible)
- Fichero de metricas: training_metrics.json (dentro del repositorio del modelo)
- Otros enlaces (papers, blogs, demos): no disponibles.
