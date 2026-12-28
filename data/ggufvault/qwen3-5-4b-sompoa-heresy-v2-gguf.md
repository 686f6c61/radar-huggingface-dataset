# ggufvault/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF

## Resumen

Qwen3.5-4B-SOMPOA-heresy-v2-GGUF es la conversion a formato GGUF de un modelo multimodal de 4,54 mil millones de parametros derivado de Qwen3.5-4B, publicado por el usuario ggufvault el 22 de diciembre de 2026. El repositorio empaqueta pesos cuantizados en K-Quants estaticos (Q6_K, Q5_K_M y Q4_K_M) generados con llama.cpp, listos para ejecutarse en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base, MuXodious/Qwen3.5-4B-SOMPOA-heresy-v2, es un fine-tuning de la familia Qwen3.5-4B etiquetado como "abliterated", "uncensored" y "decensored": se han alterado los pesos para eliminar los mecanismos de rechazo aprendidos en el ajuste posterior al preentrenamiento. La arquitectura declarada es Qwen3_5ForConditionalGeneration, con soporte de entrada imagen-texto (pipeline image-text-to-text) y plantilla de chat ChatML compatible con razonamiento y con llamadas a herramientas.

La relevancia practica reside en que ofrece un modelo multimodal de ~4,5 B en cuantizaciones de 4 a 6 bits que cabe en GPU de consumo, con licencia Apache 2.0 y sin restricciones de rechazo en las respuestas. Es una opcion para entornos locales de investigacion y prototipado, aunque la ausencia de benchmarks propios del fine-tuning exige validar su comportamiento antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, imagen-texto) |
| Parametros totales | 4,54 B (4.205.751.296 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); Q8_0 mencionado en el metodo de conversion; familia iMatrix IQ4_NL, IQ4_XS, IQ3_M en repositorio aparte |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj para vision); plantilla Jinja2 ChatML embebida en `tokenizer.chat_template` |

Otros datos tecnicos: el repositorio ocupa 10,1 GB, tiene 1.149 descargas y 0 likes en el momento de la consulta. La libreria declarada es transformers, con soporte de `--jinja`. Los tokens de parada son `<|im_end|>` y `<|im_start|>`.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que procesa texto e imagenes mediante tokens especiales (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>` y equivalentes para video: `<|vision_start|>`, `<|video_pad|>`, `<|vision_end|>`). La plantilla de chat Jinja2, copiada del modelo base y embebida en el GGUF, impide incluir imagenes o videos en mensajes de sistema, gestiona el conteo de imagenes y videos y define el bloque de herramientas (`<tool_call>`) para function calling. El repositorio incluye archivos mmproj necesarios para la vision en llama.cpp.

Este repositorio **no entrena el modelo**: solo lo cuantiza. La conversion se realizo con K-Quants estaticos de llama.cpp y un corpus de calibracion denominado "bartowski_v6 — GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esa mezcla estratificada cubre chat multiturno, tool calling, cadenas de razonamiento matematico y fragmentos de codigo. Del proceso de entrenamiento del modelo base (datos, RLHF/DPO, innovaciones de atencion) no se ofrece informacion en la model card; la etiqueta "abliterated" indica que se han modificado los pesos para suprimir el comportamiento de rechazo, sin detalle de la tecnica.

## Capacidades

- Generacion de texto conversacional multiturno con plantilla ChatML.
- Entrada multimodal imagen-texto: procesa imagenes y videos mediante tokens de vision.
- Razonamiento con formato de modo "thinking" (la plantilla se anuncia como Thinking-Ready y los tokens especiales permiten etiquetas think).
- Function calling y tool calling con bloque `<tool_call>` y JSON de herramientas en el mensaje de sistema.
- Flujos de agente multi-paso compatibles con el formato Qwen3.5.
- Generacion de codigo y resolucion de problemas matematicos, reforzados por la calibracion con GSM8K y Python instructions.
- Respuestas sin mecanismos de rechazo (abliterated/uncensored), pensadas para investigacion.
- Idiomas: no especificados en la informacion del repositorio.

## Casos de uso

- Atencion al cliente automatizada en local: despliegue con Ollama o llama.cpp de un modelo de 4,5 B en cuantizacion Q4_K_M que permite conversaciones multiturno sin enviar datos a terceros, util para entornos con requisitos de privacidad.
- Prototipado de asistentes de investigacion sin filtros: el comportamiento abliterated permite estudiar respuestas sin rechazo en datasets y pruebas eticas controladas, evitando redirecciones automaticas a plantillas de negativa.
- Analisis de imagenes en local: con los archivos mmproj, el modelo puede describir capturas, diagramas o documentos escaneados en flujos de preprocesamiento de datos, integrable en scripts de Python o en LM Studio.
- Automatizacion de pipelines de codigo: su capacidad de tool calling permite integrarlo en un agente que invoque funciones (lectura de ficheros, ejecucion de comandos) y lo ejecute dentro de CI/CD para revisiones basicas o generacion de snippets.
- Generacion de convocatorias de razonamiento en entornos de bajo recurso: en una RTX 3060 o similar cabe en Q4_K_M, lo que permite usar cadenas de pensamiento para problemas matematicos de GSM8K en laboratorios docentes.
- Evaluacion comparativa de cuantizaciones: los tres niveles Q6_K, Q5_K_M y Q4_K_M permiten medir perdida de calidad frente al modelo base en tareas de chat, codigo y vision, un caso habitual de investigacion en GGUF.
- Agente de escritorio multimodal: en combinacion con Open WebUI, el modelo puede procesar capturas de pantalla e imágenes arrastradas por el usuario y mantener una conversacion con contexto de herramientas locales.

## Benchmarks y rendimiento

La model card no publica resultados numericos propios del modelo cuantizado. Incluye como referencia una imagen externa del repositorio de Qwen que muestra puntuaciones comparative de la familia Qwen3.5 de tamaño pequeño, pero los valores no se transcriben y no hay tabla de MMLU, HumanEval, GSM8K ni equivalentes para este fine-tuning.

| Benchmark | Este modelo (GGUF) | Referencia citada |
|---|---|---|
| MMLU | no disponible | imagen enlazada de Qwen3.5 small-size |
| HumanEval | no disponible | imagen enlazada de Qwen3.5 small-size |
| GSM8K | no disponible | imagen enlazada de Qwen3.5 small-size |
| Otros | no disponible | imagen enlazada de Qwen3.5 small-size |

No se han publicado resultados de benchmarks cuantificados en la informacion disponible. Se recomienda medir directamente en el entorno de despliegue, porque las cuantizaciones de 4 a 6 bits introducen degradaciones no cuantificadas aqui.

## Requisitos de hardware

- VRAM estimada de pesos para Q4_K_M: aproximadamente 2,5-3 GB; para Q5_K_M: 3-3,5 GB; para Q6_K: 3,5-4,2 GB. Hay que sumar el mmproj de vision y la cache KV segun la longitud de contexto elegida.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores para las tres cuantizaciones; A10, L4 o A100 gratuitas en entornos cloud si se busca mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas de 6 GB o mas para Q4_K_M; en 8 GB o mas tambien Q6_K, siempre dependiendo del contexto y del mmproj.
- Opciones de despliegue: llama.cpp (con `--jinja`), Ollama, LM Studio, Jan, Open WebUI; los archivos Q8_0 referidos en la metodologia permiten tambien mayor fidelidad si hay memoria. No se menciona soporte de vLLM ni TGI en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Estado |
|---|---|---|---|---|---|
| ggufvault/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF | 4,54 B | no disponible | si (imagen-texto) | Apache 2.0 | GGUF K-Quant (Q6_K/Q5_K_M/Q4_K_M) |
| MuXodious/Qwen3.5-4B-SOMPOA-heresy-v2 | ~4,5 B (segun metadatos) | no disponible | si | Apache 2.0 | Pesos base sin cuantizar |
| Qwen/Qwen3.5-4B | 4,5 B (familia Qwen3.5) | no disponible | si | no disponible en esta ficha | Modelo oficial upstream |
| ggufvault/Qwen3.5-4B-SOMPOA-heresy-v2-i1-GGUF | ~4,5 B | no disponible | si | Apache 2.0 | Cuantizaciones iMatrix (IQ4_NL, IQ4_XS, IQ3_M) |

La comparativa se limita a la propia linea de derivacion porque no hay datos de modelos alternativos de la misma categoria en la informacion disponible. Frente al modelo base sin cuantizar, este repositorio reduce el espacio en disco a cambio de una posible perdida de precision no medida; frente a la variante i1, usa K-Quants estaticos con calibracion bartowski_v6 en lugar de cuantizaciones ponderadas por iMatrix.

## Limitaciones y advertencias

- Sesgos: la model card no documenta evaluaciones de sesgo ni de toxicidad tras la ablacion de pesos; el comportamiento "uncensored" puede aumentar la generacion de contenido inapropiado o no verificado.
- Alucinacion: al ser un modelo de 4,5 B con razonamiento habilitado, puede producir cadenas de pensamiento plausibles pero incorrectas; no hay benchmarks del fine-tuning que cuantifiquen su tasa de error.
- Sin datos de idiomas: no se indica cobertura multilingue; el rendimiento en castellano u otros idiomas no esta garantizado.
- Contexto desconocido: no se especifica la longitud de contexto soportada; el uso en conversaciones y documentos largos debe validarseempiricamente.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad de los sesgos y de las respuestas sin filtrar recae en el desplegador; conviene revisar si la abliteracion afecta a clausulas de uso razonable del upstream Qwen3.5.
- Cuantizacion: Q4_K_M y Q5_K_M degradan la precision especialmente en tareas de razonamiento y codigo; si la calidad es critica, usar Q6_K o Q8_0 y comparar contra el modelo base.
- Vision: requiere los archivos mmproj; sin ellos, el modelo no procesa imagenes. La plantilla no admite imagenes en mensajes de sistema, lo que limita algunos disenos de prompt.
- Entorno: el chat template tiene 7.756 caracteres y exige `--jinja` en llama.cpp; clientes que no soporten Jinja pueden romper el formato de tool calling.
- Produccion: no hay benchmarks, no hay informacion de contexto ni de idiomas y el modelo es un fine-tuning comunitario; para sistemas criticos se recomienda evaluar antes contra el modelo oficial Qwen3.5-4B.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF
- Modelo base: https://huggingface.co/MuXodious/Qwen3.5-4B-SOMPOA-heresy-v2
- Upstream Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante iMatrix: https://huggingface.co/ggufvault/Qwen3.5-4B-SOMPOA-heresy-v2-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Imagen de benchmarks Qwen3.5 small-size: https://qianwen-res.oss-accelerate-overseas.aliyuncs.com/Qwen3.5/Figures/qwen3.5_small_size_score.png
