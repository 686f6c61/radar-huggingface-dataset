# Fendrix-Studio/Stera-AI-Lite

## Resumen

Stera-AI-Lite es un modelo multimodal (vision-lenguaje) publicado por Fendrix-Studio bajo el nombre comercial Stera AI Version 15.0.2. Segun la model card, se trata de un modelo afinado a partir de Qwen/Qwen3-VL-4B-Instruct, aunque los pesos en safetensors del repositorio declaran 1.720.574.976 parametros (aproximadamente 1,7 mil millones), una cifra inferior a la del modelo base de 4B citado, lo que sugiere un proceso de poda o destilacion no documentado. El repositorio ocupa 15,0 GB e incluye pesos en formato GGUF cuantizados en Q4_K_M junto con un proyector visual en F16.

El modelo se distribuye principalmente como artefacto para inferencia local: el archivo principal `model-Stera_Lite_V15-Q4_K_M.gguf` contiene el modelo de lenguaje y `mmproj-Stera_Lite_V15-f16.gguf` aporta la capacidad de analisis de imagenes. La model card orienta su uso hacia LM Studio y una aplicacion propia (aun no publicada), y etiqueta el modelo con casos de uso de generacion de texto, codigo y conversacion.

La relevancia del modelo radica en su licencia Apache 2.0 y su tamano reducido, que permiten ejecucion en hardware de consumo, pero la documentacion tecnica es escasa: no se detallan la composicion del dataset, el proceso de entrenamiento, la longitud de contexto ni los idiomas soportados. Los benchmarks publicados en la model card son descritos por el propio autor como "estimated" (estimados) y comparan el modelo con referencias de 32B y modelos frontera, por lo que deben interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje), afinado desde Qwen/Qwen3-VL-4B-Instruct; detalles internos no disponibles |
| Parametros totales | 1.720.574.976 (segun safetensors); la model card lo denomina "2B" |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (modelo de lenguaje, GGUF); F16 (proyector visual, GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M y F16); safetensors declarados en el repo |

## Arquitectura y entrenamiento

El modelo se presenta como un afinamiento del Qwen3-VL-4B-Instruct, un transformer multimodal que combina un codificador visual con un modelo de lenguaje para tareas de comprension de imagen y texto. La distribucion en dos artefactos (modelo de lenguaje en GGUF Q4_K_M y proyector visual en F16) es la convencion habitual de llama.cpp para modelos de vision, lo que confirma que la ruta de inferencia prevista es llama.cpp o un frontend compatible como LM Studio.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas. La discrepancia entre los 4B del modelo base y los 1,72B declarados en safetensors no se explica en la model card; podria deberse a un proceso de poda, destilacion o a un recuento parcial de pesos, pero no hay documentacion que lo aclare.

## Capacidades

- Generacion de texto conversacional en formato multi-turno.
- Analisis de imagenes y comprension visual mediante el proyector `mmproj` en F16.
- Generacion de codigo, segun la etiqueta `code` del repositorio y los benchmarks de coding publicados.
- Uso como modelo de agentes y tool calling: la model card incluye metricas de "Real-world tool use" y "Frontier agentic tasks", aunque sin detallar el formato de llamada a herramientas soportado.
- Compatibilidad con text-generation-inference y endpoints compatibles, segun las etiquetas del repositorio.
- Capacidades multilingues: no documentadas explicitamente, aunque el modelo base Qwen3-VL tiene cobertura multilingue amplia.
- No se documenta modo de razonamiento extendido, audio ni otras modalidades.

## Casos de uso

- Asistente local de escritorio con vision: el modelo puede procesar capturas de pantalla o fotos junto con texto en LM Studio, gracias a la combinacion de modelo Q4_K_M y proyector F16, con un consumo de VRAM moderado.
- Transcripcion y descripcion de imagenes en pipelines de accesibilidad: generacion de descripciones alternativas para catalogos de imagenes o documentos escaneados en local, sin enviar datos a la nube.
- Prototipado rapido de agentes con tool calling: las metricas de Toolathlon y agentic tasks sugieren que el modelo puede integrarse en bucles de agente para tareas de oficina simples, aunque con rendimiento limitado frente a modelos mayores.
- Generacion de codigo asistida en entornos con recursos restringidos: su tamano de 1,72B permite ejecutarlo en portatiles para autocompletado y explicacion de fragmentos, no para tareas de repo-level.
- Chatbot de atencion al cliente en local: la licencia Apache 2.0 permite despliegue comercial sin restricciones de atribucion, adecuado para entornos con requisitos de privacidad.
- Educacion y experimentacion: modelo de bajo coste para ensenar tecnicas de cuantizacion GGUF y despliegue multimodal en hardware de consumo.
- Analisis de documentos con imagenes embebidas: extraccion de informacion de facturas o formularios escaneados combinando OCR externo con la comprension visual del modelo.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del autor, que los describe como "estimated performance benchmarks". No se especifica la metodologia de estimacion, por lo que no deben tratarse como resultados verificados de evaluacion.

| Metrica / Benchmark | Stera-AI-Lite (2B) | Qwen3-32B | DeepSeek-V4-Flash | Claude Opus 5 |
|---|---|---|---|---|
| Agentic coding (DeepSWE 1.1) | 15,4 | 31,5 | 54,4 | 57,2 |
| Agentic coding (SWE-bench Pro) | 18,6 | 55,8 | 56,0 | 58,1 |
| Multilingual software engineering (SWE-bench Multilingual) | 24,1 | 75,8 | no disponible | 79,4 |
| Repo-level code generation (NL2Repo-Bench) | 16,3 | 41,1 | 54,2 | 50,8 |
| Long-horizon office work (CoWorkBench) | 22,7 | 65,1 | 45,1 | 71,3 |
| Professional job tasks (JobBench) | 16,2 | 27,6 | 41,3 | 39,8 |
| Frontier agentic tasks (Agents' Last Exam) | 14,5 | 33,6 | no disponible | 38,5 |
| Real-world tool use (Toolathlon Verified) | 25,9 | 50,6 | 70,3 | 73,1 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M de un modelo de aproximadamente 1,7B ocupa del orden de 1,1-1,3 GB; el proyector visual F16 anade varios cientos de MB. En total, la inferencia completa con vision requiere aproximadamente 2-4 GB de VRAM, dependiendo del contexto configurado.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema. Tambien es viable en CPU.
- Cabe en GPU de consumo: si, en practicamente todas las GPU dedicadas modernas e incluso en iGPU con memoria unificada.
- Opciones de despliegue: LM Studio (recomendado en la model card), llama.cpp, Ollama y frontends compatibles con GGUF. La etiqueta text-generation-inference sugiere compatibilidad con TGI, aunque no se documenta la configuracion.
- Latencia y throughput: no disponibles; al ser un modelo de 1,7B en Q4_K_M, se espera una generacion muy rapida en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stera-AI-Lite | 1,72B (declarados) | no disponible | Si | Apache 2.0 | Hugging Face (GGUF) |
| Qwen3-VL-4B-Instruct (base) | 4B | no disponible en esta ficha | Si | Apache 2.0 | Hugging Face |
| Qwen2.5-VL-3B-Instruct | 3B | 32K (segun documentacion publica del modelo base) | Si | Apache 2.0 | Hugging Face |
| SmolVLM2-2.2B | 2,2B | no disponible | Si | Apache 2.0 | Hugging Face |

La comparativa con Qwen3-VL-4B-Instruct es la mas directa, ya que Stera-AI-Lite deriva de el; el modelo original tiene mas parametros y documentacion tecnica completa. SmolVLM2-2.2B es la alternativa de tamano similar mas establecida para vision-lenguaje en local. No hay datos de rendimiento verificables de Stera-AI-Lite para una comparacion rigurosa.

## Limitaciones y advertencias

- Los benchmarks publicados son estimaciones del autor sin metodologia documentada; no deben usarse para decisiones de produccion sin evaluacion propia.
- Discrepancia no explicada entre los 4B del modelo base y los 1,72B declarados en safetensors; conviene verificar la arquitectura real antes de desplegar.
- No se documentan la longitud de contexto, los idiomas soportados ni el proceso de entrenamiento, lo que dificulta evaluar sesgos y cobertura linguistica.
- Riesgo de alucinacion inherente a los modelos de este tamano, especialmente en tareas de codigo a nivel de repositorio y razonamiento multi-paso.
- La model card menciona una aplicacion propia "coming soon" y referencia por error el modelo Stera-AI-V14 en las instrucciones de LM Studio, lo que indica documentacion poco cuidada.
- Licencia Apache 2.0: permite uso comercial sin restricciones de atribucion, pero el modelo base Qwen3-VL tambien es Apache 2.0, por lo que no hay conflicto conocido.
- No se ofrece garantia de soporte ni mantenimiento por parte del autor; el proyecto se presenta como una organizacion sin animo de lucro de desarrolladores menores de 17 anos.

## Enlaces

- Hugging Face: https://huggingface.co/Fendrix-Studio/Stera-AI-Lite
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Web del autor: https://fendrixstudio.netlify.app/
- Aplicacion Stera AI (proximamente): https://stera-ai-fendrix-studio.netlify.app/
- LM Studio: https://lmstudio.ai
