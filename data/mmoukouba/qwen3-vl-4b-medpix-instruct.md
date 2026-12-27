# mmoukouba/Qwen3-VL-4B-MedPix-Instruct

## Resumen

Qwen3-VL-4B-MedPix-Instruct es un adaptador LoRA (formato PEFT) que especializa el modelo vision-language Qwen3-VL-4B-Instruct en pregunta-respuesta visual sobre imagenes radiologicas. Lo desarrolla el usuario de Hugging Face mmoukouba y se entrena sobre el conjunto de datos MedPix, orientado a casos clinicos con imagen y preguntas asociadas. El resultado es un modelo de 4.000 millones de parametros en su base, con el adaptador entrenado mediante QLoRA de 4 bits con Unsloth.

El modelo resuelve el problema de que los VLM generalistas tienen un vocabulario y unos patrones de respuesta poco alineados con la terminologia radiologica y con el formato de respuesta esperado en evaluacion clinica. El ajuste se hace sobre 1.640 exploraciones de entrenamiento y se valida sobre 389 casos, con una mejora medible de BERTScore F1 de 0,8148 a 0,8622 frente al modelo base sin ajustar. Es relevante ahora porque demuestra que con una GPU de consumo de 8 GB de VRAM (RTX 3070 Laptop) se puede adaptar un VLM de 4B a un dominio medico concreto y obtener mejoras cuantificables en un conjunto de validacion reservado.

El repo ocupa 0,2 GB, lo que confirma que se distribuye unicamente el adaptador y no los pesos completos del modelo base. La licencia es Apache 2.0 y los idiomas declarados se limitan al ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (Qwen3-VL) con adaptador LoRA PEFT sobre el modelo base |
| Parametros totales | 4B en el modelo base; tamano del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante el entrenamiento; el adaptador se publica en safetensors y la carga en 4 bits se hace via Unsloth (`load_in_4bit=True`) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT / safetensors (adaptador LoRA); requiere cargar el modelo base `unsloth/Qwen3-VL-4B-Instruct` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-4B-Instruct, un vision-language model de arquitectura transformer con codificador de vision y backbone de lenguaje. Sobre el se aplica un adaptador LoRA que cubre tanto el codificador de vision como el backbone de lenguaje, con las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, rango `r=16`, `lora_alpha=16` y `lora_dropout=0`. El entrenamiento se realiza en QLoRA de 4 bits NF4 con `adamw_8bit`, tasa de aprendizaje 2e-4, esquema coseno, `bf16=True`, batch efectivo de 8 (1 x 8 de acumulacion de gradiente) y 3 epocas, sobre una NVIDIA GeForce RTX 3070 Laptop GPU con 8 GB de VRAM en Debian Linux.

Los datos provienen de `mmoukouba/MedPix-Grouped-QA`, con particion a nivel de caso 80/20: 1.640 exploraciones de entrenamiento, 389 de validacion y 21 de test. La estrategia de empaquetado es multi-turno agrupada por imagen: cada exploracion se codifica una sola vez y se asocian varias preguntas y respuestas clinicas barajadas, con mascara de perdida solo sobre las respuestas (`train_on_responses_only=True`). La resolucion visual se limita con `min_pixels = 256 * 28 * 28` y `max_pixels = 512 * 28 * 28`. No se documenta en la informacion disponible el uso de RLHF, DPO ni otras tecnicas de alineacion posteriores.

## Capacidades

- Pregunta-respuesta visual (VQA) sobre imagenes radiologicas, en turno unico en la evaluacion publicada.
- Conversacion multi-turno con imagenes, heredada del modelo base e incentivada por la estrategia de empaquetado multi-turno del entrenamiento.
- Generacion de texto descriptivo sobre hallazgos de imagen con terminologia radiologica aprendida de MedPix.
- Procesamiento de imagenes con control explicito de resolucion (rango de pixeles configurable).
- Soporte de chat template estandar via el processor de Qwen3-VL.
- Capacidades generales de Qwen3-VL-4B-Instruct (razonamiento, codigo, matemáticas, tool calling) potencialmente disponibles, aunque no evaluadas en esta ficha ni documentadas por el autor para el adaptador.
- No se documenta soporte de audio, vision en video ni modo thinking especifico en la informacion disponible.

## Casos de uso

- Evaluacion comparativa de VLM en dominio radiologico: el adaptador sirve como linea base ajustada frente al modelo zero-shot sobre el split de validacion de MedPix, con BERTScore como metrica reproducible (0,8622 F1).
- Investigacion academica en VQA medica: permite reproducir el experimento completo (dataset, hiperparametros de LoRA, hardware) en una GPU de consumo de 8 GB, lo que facilita estudios de ablacion sobre rango, datos y mascara de perdida.
- Construccion de conjuntos de entrenamiento sinteticos: el modelo puede generar descripciones y respuestas candidatas sobre imagenes radiologicas para curar y revisar posteriormente por especialistas.
- Clasificacion y descripcion asistida de hallazgos en tareas de benchmark: util como componente de un pipeline de evaluacion interna de modelos medicos, siempre fuera de ambito clinico.
- Prototipado de interfaces de consulta sobre archivos de imagen: un sistema que recibe una radiografia y una pregunta en ingles y devuelve una respuesta textual estructurada, con latencia baja por el tamano de 4B.
- Docencia y formacion: generacion de explicaciones sobre casos de MedPix para materiales de estudio, con revision humana obligatoria.
- Fine-tuning posterior: al ser un adaptador PEFT sobre Qwen3-VL-4B-Instruct, se puede reutilizar como punto de partida para nuevos dominios o para fusionar el adaptador y cuantizar a GGUF, aunque esto no esta documentado por el autor.

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion reservado de `mmoukouba/MedPix-Grouped-QA` (n = 389 casos de radiologia, VQA visual en turno unico):

| Modelo | BERTScore Precision | BERTScore Recall | BERTScore F1 |
|---|---:|---:|---:|
| Qwen3-VL-4B-Instruct (zero-shot) | 0,7906 | 0,8415 | 0,8148 |
| Qwen3-VL-4B-MedPix-Instruct (fine-tuned) | 0,8652 | 0,8602 | 0,8622 |
| Mejora (Δ) | +0,0746 | +0,0187 | +0,0474 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento se realizo en una GPU de 8 GB con QLoRA de 4 bits NF4, lo que sugiere que la inferencia en 4 bits cabe en el entorno de 8 GB.
- GPU recomendadas: no disponibles. El autor documenta una NVIDIA GeForce RTX 3070 Laptop GPU (8 GB) para el entrenamiento.
- Cabe en GPU de consumo: si, segun el hardware de entrenamiento documentado (RTX 3070 Laptop, 8 GB), siempre que se cargue en 4 bits via Unsloth (`load_in_4bit=True`).
- Opciones de despliegue: Unsloth (`FastVisionModel.from_pretrained` con `load_in_4bit=True` y `FastVisionModel.for_inference`), segun el quickstart del autor. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. El adaptador no incluye los pesos base, por lo que es necesario descargar `unsloth/Qwen3-VL-4B-Instruct`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-4B-MedPix-Instruct | 4B base + adaptador LoRA | No disponible | BERTScore F1 0,8622 en validacion MedPix (n=389) | Apache 2.0 | Adaptador PEFT en Hugging Face |
| Qwen3-VL-4B-Instruct (zero-shot) | 4B | No disponible | BERTScore F1 0,8148 en el mismo split | Apache 2.0 (segun modelo base) | Modelo completo en Hugging Face (`unsloth/Qwen3-VL-4B-Instruct`) |
| Otros VLM medicos de 4B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Aviso explicito del autor: el modelo es solo para investigacion academica y benchmarking de VQA medica; no es un dispositivo medico certificado y no debe usarse para diagnostico clinico ni decisiones de atencion al paciente.
- Riesgo de alucinacion: como todo VLM entrenado con datos limitados, puede generar hallazgos que no estan en la imagen; el entrenamiento con mascara solo sobre respuestas no elimina este riesgo.
- Sesgos: el dataset MedPix no esta descrito en la informacion disponible en cuanto a composicion demografica, modalidades o distribucion de patologias, por lo que no se pueden evaluar sesgos poblacionales.
- Limitacion de idioma: solo ingles declarado; el rendimiento en castellano u otros idiomas no esta evaluado.
- Conjunto de evaluacion pequeno: 389 casos de validacion y 21 de test; la metrica BERTScore no captura correccion clinica factual.
- Tamano del adaptador: el repositorio (0,2 GB) contiene solo el adaptador; mal uso si se intenta cargar sin el modelo base `unsloth/Qwen3-VL-4B-Instruct`.
- Entrenamiento en hardware modesto (8 GB): pueden existir limitaciones derivadas de la resolucion visual reducida (maximo 512 * 28 * 28 pixeles) en imagenes de alta resolucion.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial del adaptador, pero el uso clinico queda excluido por el propio aviso del autor y por la normativa de dispositivos medicos.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en conversaciones largas multi-turno mas alla de lo visto durante el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mmoukouba/Qwen3-VL-4B-MedPix-Instruct
- Modelo base: https://huggingface.co/unsloth/Qwen3-VL-4B-Instruct
- Dataset principal: https://huggingface.co/datasets/mmoukouba/MedPix-Grouped-QA
- Dataset secundario: https://huggingface.co/datasets/mmoukouba/MedPix-VQA
- Unsloth (repositorio): https://github.com/unslothai/unsloth
