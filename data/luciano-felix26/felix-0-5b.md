# Luciano-felix26/felix-0.5b

## Resumen

Félix 0.5B es un ajuste fino con LoRA sobre Qwen2.5-0.5B-Instruct, desarrollado por el usuario Luciano-felix26 dentro del proyecto GatoGPT. Su objetivo no es competir en capacidades generales, sino encarnar la personalidad de Félix, un gato asistente que conversa en español rioplatense sobre hardware (ESP32), entornos Termux y flujos de trabajo con modelos de IA. El modelo resuelve un problema acotado: dar una voz y un formato consistentes a un asistente conversacional de proyecto, sobre una base pequena que puede ejecutarse en CPU.

Tecnicamente es un adaptador LoRA (r=16, alpha=32) aplicado a las proyecciones q/k/v/o del transformer Qwen2.5-0.5B-Instruct, con 2,16 millones de parametros entrenables sobre un total de 630 millones. El entrenamiento uso unicamente 113 conversaciones y 120 pasos en una CPU de 2 vCPU, sin GPU. El repo incluye tambien una variante GGUF cuantizada a 8 bits pensada para Termux.

Su relevancia es principalmente documental y educativa: muestra un pipeline completo de fine-tuning de bajo coste, publicacion de adaptadores y cuantizacion GGUF para dispositivos limitados. No debe evaluarse como un modelo de proposito general, ya que el propio autor lo describe como una demo y advierte que inventa datos con seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste fino con LoRA |
| Parametros totales | 630.167.424 (base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no aplica (no es MoE); LoRA entrenable: 2,16 M (0,44 %) |
| Longitud de contexto | no disponible en la informacion proporcionada (la base Qwen2.5 soporta 32 768 tokens; el ejemplo de llama-cli usa -c 2048) |
| Tipos de cuantizacion | GGUF Q8_0 (variante calibrada); adaptador LoRA en precision original |
| Idiomas soportados | Espanol rioplatense; ingles basico segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (variante Q8_0) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del transformer decoder-only de Qwen2.5-0.5B-Instruct y anade un adaptador LoRA con rango 16 y alpha 32 sobre las proyecciones de atencion q_proj, k_proj, v_proj y o_proj. El entrenamiento se realizo con un bucle propio en PyTorch (train_lora.py) sobre 113 conversaciones de entrenamiento y 15 de validacion, escritas a mano sobre el proyecto GatoGPT: ESP32, tablet con Termux, modelos de IA, codigo y comandos del bot. Se ejecutaron 120 pasos en 674 segundos sobre una CPU de 2 vCPU, sin GPU, y la loss de validacion bajo de 3,08 (paso 10) a 1,33 (paso 120).

La innovacion destacable no es arquitectonica sino de despliegue: la variante felix-0.5b-calibrado-q8_0.gguf (675.710.816 bytes) aplica un 25 % de la diferencia entre el GGUF original de Felix y el GGUF oficial F16 de Qwen en los tensores de atencion Q, K, V y salida, manteniendo el resto de tensores y la plantilla de chat de Qwen. Segun el autor, no es un nuevo entrenamiento sino una recalibracion exploratoria. No se documentan fases de RLHF ni DPO adicionales sobre el adaptador.

## Capacidades

- Generacion de texto conversacional en espanol rioplatense con la persona de Felix.
- Respuestas breves y con tono consistente sobre el proyecto GatoGPT (ESP32, Termux, comandos del bot).
- Aritmetica simple: en la prueba del autor devolvio correctamente 15 para 8 + 7.
- Copia literal de instrucciones cortas del prompt de sistema (por ejemplo, la frase "Miau, Luciano").
- Ingles basico heredado de la base Qwen2.5.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No dispone de vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue muy limitada: la model card indica que otros idiomas no estan cubiertos.

## Casos de uso

- Demo conversacional de proyecto: integrar el modelo en una aplicacion de chat que presente la personalidad de Felix y responda sobre el estado del proyecto GatoGPT, aprovechando que el adaptador fija tono y formato con muy pocos recursos.
- Asistente embebido en Termux o dispositivos de bajos recursos: la variante GGUF Q8_0 permite ejecutarlo con llama.cpp en Android o en una CPU modesta, como muestra el comando de llama-cli incluido en la model card.
- Pruebas de concepto de fine-tuning LoRA: sirve como referencia reproducible de un pipeline completo (dataset, entrenamiento en CPU, publicacion de adaptador, cuantizacion) para equipos que quieran replicar el flujo con un modelo mayor.
- Prototipado de interfaces de voz o texto para mascotas virtuales: el tono consistente y las respuestas cortas encajan en un chatbot de entretenimiento o acompanamiento, sin pretension de exactitud factual.
- Evaluacion de tecnicas de calibracion GGUF: la variante Q8_0 documenta un experimento de mezcla de tensores entre el modelo ajustado y la base oficial, util para estudiar el impacto de la calibracion en tareas de eleccion multiple (ARC-Challenge en la muestra del autor).
- Educacion y divulgacion: usar el modelo como ejemplo en talleres sobre LoRA, cuantizacion y despliegue local, dado que su coste de entrenamiento (674 s en 2 vCPU) y su tamano (1,7 GB de repo) son faciles de reproducir.
- Base para iteraciones futuras: el propio autor sugiere escalar a un modelo de 1,5B a 3B con miles de conversaciones reales y GPU, por lo que este modelo puede servir como punto de partida de un proyecto mayor.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son pruebas exploratorias del autor, no benchmarks estandarizados:

| Evaluacion | Original | Variante Q8_0 calibrada |
|---|---|---|
| Muestra local de 40 preguntas de ARC-Challenge (aciertos) | 19 | 13 |
| Ocho preguntas independientes con temperatura 0 (comportamiento) | no reportado | se presenta como Felix, explica que es un gato domestico, copia "Miau, Luciano" y devuelve 15 para 8 + 7; falla en 4 de 8 preguntas, entre ellas que animal hace miau |
| Loss de validacion (entrenamiento) | 1,33 en el paso 120 | no aplica (no es un nuevo entrenamiento) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 para el adaptador sobre la base de 0,5B; la variante GGUF Q8_0 ocupa 675.710.816 bytes (unos 0,63 GiB) en disco.
- GPU recomendadas: no requiere GPU; el entrenamiento se realizo en CPU de 2 vCPU. Cualquier GPU consumer moderna (RTX 3060 o superior) sobra para inferencia.
- Cabe en cualquier GPU consumer e incluso en CPU y dispositivos Android via Termux.
- Opciones de despliegue: transformers con PEFT, llama.cpp (llama-cli), Ollama (ollama create con Modelfile o directamente desde el Hub con hf.co/Luciano-felix26/felix-qwen-0.5b).
- Latencia y throughput: no disponibles de forma medida; el autor reporta 674 s para 120 pasos de entrenamiento en 2 vCPU, lo que da una idea del orden de magnitud del coste computacional, pero no de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Felix 0.5B (este) | 630 M (2,16 M LoRA) | no disponible | es (rioplatense), ingles basico | Apache 2.0 | Fine-tuning LoRA de proposito conversacional; demo, no asistente fiable |
| Qwen2.5-0.5B-Instruct | 494 M aprox. | 32 768 tokens (segun la base) | multilingue | Apache 2.0 | Modelo base; capacidades generales superiores, sin la persona de Felix |
| Qwen2.5-1.5B-Instruct | 1,5 B aprox. | 32 768 tokens (segun la base) | multilingue | Apache 2.0 | Alternativa recomendada por el propio autor para una version "seria" |
| Modelos espanoles de 1-3B (por ejemplo variantes ajustadas de Qwen o Llama) | 1-3 B | variable | es | variable | No disponible comparativa concreta en la informacion proporcionada |

## Limitaciones y advertencias

- Es una demo, no un asistente fiable: 0,5B de parametros y 113 ejemplos solo alcanzan para tomar tono y respuestas tipicas, no para dar informacion correcta.
- Alucinacion alta y segura: el autor advierte que varias respuestas suenan bien y son falsas (por ejemplo, "corro en mi ESP32").
- No aprendio hechos nuevos: el LoRA ajusta estilo y formato, no anade conocimiento; lo que sabe del proyecto proviene del prompt de sistema y de los ejemplos.
- Cobertura linguistica limitada al espanol rioplatense y a un ingles basico; otros idiomas no estan cubiertos.
- En la muestra de 40 preguntas de ARC-Challenge, la variante Q8_0 calibrada obtuvo 13 aciertos frente a 19 del original, lo que sugiere una perdida de rendimiento en tareas de conocimiento.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso, por lo que no es adecuado para pipelines de automatizacion complejos.
- Licencia Apache 2.0 permite uso comercial, pero las advertencias del autor sobre fiabilidad desaconsejan su uso en produccion para tareas que requieran exactitud.
- El contexto maximo efectivo no esta documentado en la model card; el ejemplo de llama-cli usa -c 2048, muy por debajo del contexto nativo de la base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Luciano-felix26/felix-0.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio del pipeline de entrenamiento: https://github.com/luciano2-web/gatogpt-models
- Variante Ollama en el Hub: https://huggingface.co/Luciano-felix26/felix-qwen-0.5b
- Archivo GGUF calibrado: https://huggingface.co/Luciano-felix26/felix-0.5b/resolve/main/felix-0.5b-calibrado-q8_0.gguf
