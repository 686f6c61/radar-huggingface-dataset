# aryatyara/aryai-cyber-flux

## Resumen

Arya AI Cyber Flux es un modelo de lenguaje afinado mediante LoRA y orientado a ciberseguridad defensiva, desarrollado por Fakhri Arya Dzaki bajo la organizacion aryai-Labs. Se distribuye como adaptadores PEFT sobre la familia Qwen3.5 (variantes de 4B y 9B, con base declarada `unsloth/Qwen3.5-9B` y derivados `xtools-at/DeepSeek-V4-Pro-Qwen3.5-*-UNCENSORED-heretic`), junto con una conversion a GGUF Q6_K de aproximadamente 7,56 GB para inferencia local.

El modelo resuelve tareas de lectura de logs, resumen de incidentes y explicacion de configuraciones en indonesio e ingles, diferenciando de forma explicita entre hechos, suposiciones y elementos pendientes de verificacion. Su relevancia actual radica en que ofrece un asistente de seguridad defensiva ejecutable en hardware de consumo, con soporte de tool calling y una evaluacion interna propia (15 de 16 aciertos, 93,75 %, en una prueba de opcion multiple en indonesio sobre analisis de logs, control de acceso, proteccion de datos y respuesta a incidentes).

El repositorio es mixto y contiene varios artefactos: adaptadores LoRA de 4B y 9B, el GGUF de chat, un proyector visual (`mmproj`) y copias de seguridad de sesiones de entrenamiento. El ID de Hugging Face es `aryatyara/aryai-cyber-flux`, mientras que la model card enlaza artefactos bajo `aryai-Labs/aryai-cyber-flux`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5, con adaptadores LoRA/PEFT (rango 16 en la variante 9B) |
| Parametros totales | No disponible de forma verificada; la model card declara bases de 4B y 9B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens en el ejemplo de ejecucion con llama.cpp (`-c 4096`); contexto nativo de Qwen3.5 no disponible |
| Tipos de cuantizacion | GGUF Q6_K (unico publicado explicitamente); adaptadores en safetensors |
| Idiomas soportados | Indonesio (id) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores LoRA), GGUF (modelo cuantizado Q6_K y proyector visual mmproj) |

## Arquitectura y entrenamiento

El modelo se construye como un ajuste fino con LoRA sobre la arquitectura Qwen3.5, segun la etiqueta `qwen3_5` y el campo `base_model`. Existen dos linajes de adaptadores: uno sobre `xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic` (directorio `lora_adapter`, rango 16) y otro sobre `xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic` (archivos `adapter_config.json` y `adapter_model.safetensors` en la raiz). El autor advierte que PEFT, si se apunta al ID de repositorio sin subcarpeta, carga la configuracion de 4B; para la variante 9B debe indicarse `lora_adapter`.

El entrenamiento se realizo con las herramientas de Unsloth (etiquetas `unsloth`, `peft`, `lora`) y se orienta a seguridad defensiva y tool calling. No se publican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. El material de entrenamiento se referencia en un bucket de datasets (`aryai-Labs/aryai-cyber-flux-dataset`), aunque no se detalla su contenido. La model card menciona tambien un proyector visual separado (`aryai-cyber-flux-10b-mmproj.gguf`), lo que sugiere capacidad multimodal de imagen-texto a texto, coherente con la etiqueta `image-text-to-text`, aunque el uso documentado se centra en chat de texto.

## Capacidades

- Generacion de texto conversacional en indonesio e ingles.
- Analisis de logs y resumen de incidentes de seguridad con distincion explicita entre hechos, hipotesis y verificaciones pendientes.
- Explicacion de configuraciones tecnicas y controles de seguridad.
- Tool calling y function calling, segun las etiquetas del repositorio.
- Razonamiento en varios pasos orientado a respuesta a incidentes.
- Capacidad multimodal declarada mediante etiqueta `image-text-to-text` y archivo de proyector visual; el alcance exacto no esta documentado.
- Compatibilidad con endpoints y despliegue mediante `endpoints_compatible`, llama.cpp y PEFT.

## Casos de uso

- Revision de logs de servidores: el modelo lee extractos de log en indonesio o ingles y separa eventos confirmados de interpretaciones, util para triaje previo de alertas.
- Resumen de incidentes para equipos SOC: permite condensar cronologias de un incidente en un informe breve con hechos, suposiciones y acciones pendientes.
- Auditoria de configuraciones: explica parametros de servicios y controles de acceso, senalando que comprobaciones adicionales son necesarias.
- Asistente de respuesta a incidentes: con tool calling puede invocar consultas a sistemas de tickets o gestores de configuracion dentro de un flujo multi-paso.
- Soporte en local con requisitos de privacidad: su GGUF Q6_K de 7,56 GB permite ejecutar el modelo en portatiles o estaciones sin enviar logs sensibles a servicios en la nube.
- Formacion y concienciacion: genera explicaciones didacticas sobre controles de seguridad y buenas practicas de respaldo y recuperacion en indonesio.
- Automatizacion de analisis de evidencias: integrado en scripts que pasan fragmentos de evidencia al modelo y recogen respuestas con citas de los datos proporcionados.

## Benchmarks y rendimiento

Unica evaluacion publicada en la informacion disponible: prueba interna en indonesio con GGUF Q6_K (base 9B), 16 preguntas sinteticas de opcion multiple, cuatro por categoria, ejecutada en CPU de Colab con `llama-cpp-python 0.3.38` (revision b65dfce3).

| Evaluacion | Resultado | Detalle |
|---|---|---|
| Prueba interna de ciberseguridad defensiva (9B, Q6_K) | 15/16 (93,75 %) | Categorias: analisis de logs, control de acceso, proteccion de datos y respuesta a incidentes; seleccion por logit mas alto del token A/B/C/D |
| Linea base aleatoria | 25 % esperado | Cuatro opciones por pregunta, clave equilibrada por categoria |
| Evaluacion 4B | No comparable | 41 prompts en `evaluation.json`; preguntas distintas a las de la prueba 9B, resultados parcialmente truncados en la informacion disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks estandar en la informacion disponible. El propio autor advierte que la prueba mide seleccion entre opciones y no calidad de explicacion libre, uso de herramientas ni manejo real de incidentes.

## Requisitos de hardware

- VRAM estimada para el GGUF Q6_K: alrededor de 7,56 GB de pesos mas memoria adicional para contexto (4096 tokens) y procesos de inferencia; el autor indica que el tamano del archivo no cubre la memoria total necesaria.
- Adaptadores LoRA: el adaptador debe combinarse o cargarse junto con el modelo base de 9B o 4B, por lo que el requisito efectivo es el del modelo base en formato completo o cuantizado.
- GPU recomendadas: no disponibles de forma oficial; por tamano, un modelo de 9B en Q6_K es viable en GPU consumer con 12 GB o mas (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090) y en GPUs de centro de datos (A100, H100) con amplio margen.
- Cabe en GPU consumer: si, con cuantizacion Q6_K en tarjetas de 12 GB o superiores; la ejecucion documentada se realizo en CPU.
- Opciones de despliegue: llama.cpp / `llama-cli` (documentado), `llama-cpp-python`, PEFT y transformers para los adaptadores, y servicios compatibles con endpoints.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arya AI Cyber Flux | Bases 4B/9B con LoRA | 4096 en ejemplo llama.cpp | Ciberseguridad defensiva, indonesio e ingles, tool calling | Apache 2.0 | Hugging Face (adaptadores y GGUF) |
| unsloth/Qwen3.5-9B | 9B | No disponible | Modelo base generalista | No disponible en la informacion | Hugging Face |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic | 9B | No disponible | Base derivada sin censura | No disponible en la informacion | Hugging Face |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic | 4B | No disponible | Base derivada sin censura | No disponible en la informacion | Hugging Face |

Los datos de rendimiento de los modelos comparables no estan disponibles en la informacion proporcionada, por lo que la comparativa se limita a tamano, enfoque, licencia y disponibilidad.

## Limitaciones y advertencias

- La evaluacion publicada se basa en 16 preguntas sinteticas; un unico acierto o fallo mueve 25 puntos porcentuales por categoria, por lo que la significacion estadistica es muy limitada.
- No se documenta el dataset de entrenamiento ni los procedimientos de mitigacion de sesgos; el riesgo de alucinacion en tareas de seguridad es relevante y el modelo debe usarse con verificacion humana.
- El soporte multilingue se limita a indonesio e ingles; el rendimiento en castellano u otros idiomas no esta evaluado.
- El repositorio mezcla artefactos de 4B y 9B en la raiz; cargar el ID sin subcarpeta con PEFT produce configuracion de 4B, lo que puede provocar errores de compatibilidad.
- El nombre del archivo GGUF es `aryai-cyber-flux-10b.gguf`, pero el modelo base es de 9B; el nombre se mantiene por compatibilidad y no debe interpretarse como tamano real.
- Aunque la licencia declarada es Apache 2.0, las bases intermedias (`UNCENSORED-heretic`) tienen terminos no especificados en la informacion disponible; conviene revisar sus condiciones antes de uso comercial en produccion.
- La el proyector visual es un archivo separado y su uso no esta documentado con ejemplos; la multimodalidad debe considerarse experimental.
- El tamano del repositorio (107,2 GB) incluye copias de seguridad de sesiones de entrenamiento y artefactos auxiliares; la descarga completa no es necesaria para inferencia.
- No se dispone de datos de latencia, throughput ni requisitos oficiales de VRAM en la informacion proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aryatyara/aryai-cyber-flux
- Model card y artefactos bajo aryai-Labs: https://huggingface.co/aryai-Labs/aryai-cyber-flux
- GGUF Q6_K: https://huggingface.co/aryai-Labs/aryai-cyber-flux/blob/main/aryai-cyber-flux-10b.gguf
- Proyector visual: https://huggingface.co/aryai-Labs/aryai-cyber-flux/blob/main/aryai-cyber-flux-10b-mmproj.gguf
- Adaptador LoRA 9B: https://huggingface.co/aryai-Labs/aryai-cyber-flux/tree/main/lora_adapter
- Modelo base 9B: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Modelo base 4B: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Base Unsloth Qwen3.5-9B: https://huggingface.co/unsloth/Qwen3.5-9B
- Adaptador 4B: https://huggingface.co/aryai-Labs/aryai-cyber-flux-4b-lora
- Adaptador 10B: https://huggingface.co/aryai-Labs/aryai-cyber-flux-10b-lora
- Resultados de la prueba interna: https://huggingface.co/aryai-Labs/aryai-cyber-flux/blob/main/benchmarks/flux-9b/results.json
- Script de prueba: https://huggingface.co/aryai-Labs/aryai-cyber-flux/blob/main/benchmarks/flux-9b/benchmark.py
- Evaluacion 4B: https://huggingface.co/aryai-Labs/aryai-cyber-flux/blob/main/evaluation.json
- Dataset (bucket): https://huggingface.co/buckets/aryai-Labs/aryai-cyber-flux-dataset
- Bucket de modelo: https://huggingface.co/buckets/aryai-Labs/aryai
- Demo chat API: https://huggingface.co/spaces/aryatyara/qwen4-chat-api
- Demo DeepSeek API: https://huggingface.co/spaces/aryatyara/deepseek-uncensored-api
