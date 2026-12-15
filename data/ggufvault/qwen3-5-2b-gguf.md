# ggufvault/Qwen3.5-2B-GGUF

## Resumen

Qwen3.5-2B-GGUF es la version cuantizada en formato GGUF del modelo Qwen/Qwen3.5-2B, un modelo multimodal de tipo image-text-to-text desarrollado por Qwen (Alibaba) y convertido a cuantizaciones estaticas K-Quant por el usuario ggufvault mediante llama.cpp. El modelo resuelve la necesidad de desplegar localmente un modelo de vision-lenguaje de ~2B de parametros en hardware de consumo, ofreciendo archivos listos para Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

Con 2,27B de parametros segun la model card y 1.942.653.248 parametros en los metadatos del Hub, la arquitectura declarada es Qwen3_5ForConditionalGeneration, con soporte de vision mediante proyector multimodal (mmproj) y plantilla de chat ChatML con capacidad de razonamiento (etiquetas think) y tool calling. La licencia Apache 2.0 y el tamano compacto lo hacen relevante para entornos con VRAM limitada que necesitan procesamiento de imagen y texto sin depender de APIs en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (multimodal, vision-lenguaje) |
| Parametros totales | 2,27B (model card); 1.942.653.248 en metadatos del Hub |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); variantes iQuant en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj para vision) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que combina un codificador de vision con un modelo de lenguaje y un proyector multimodal (mmproj), segun los tags y la plantilla Jinja2 embebida que maneja tokens especiales de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) y de video (`<|video_pad|>`). La plantilla de chat es ChatML con soporte de razonamiento (etiquetas think) y de llamadas a herramientas.

Esta ficha corresponde a la cuantizacion, no al entrenamiento del modelo base. El proceso de cuantizacion empleo conversion estatica K-Quant con llama.cpp sobre el corpus de calibracion `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de cubrir chat multi-turno, tool calling, razonamiento matematico y codigo. No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base, la composicion de su dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante proyector multimodal mmproj.
- Soporte de video segun la plantilla Jinja2 embebida (tokens `<|video_pad|>`).
- Tool calling / function calling con formato `<tool_call>` y `<tools>`.
- Modo de razonamiento (thinking) mediante etiquetas think, con plantilla "Thinking-Ready".
- Generacion de codigo, segun el corpus de calibracion que incluye instrucciones de Python.
- Razonamiento matematico, segun la inclusion de GSM8K en la calibracion (no es garantia de rendimiento).
- Capacidades multilingues: no disponible (no se declaran idiomas).

## Casos de uso

- Asistente local con vision en portatil: desplegando el archivo Q4_K_M con Ollama o LM Studio, el modelo puede describir imagenes, responder preguntas sobre capturas de pantalla o documentos escaneados sin conexion y sin coste de API, gracias a su tamano de ~2B parametros.
- Automatizacion de atencion al cliente con imagenes: el modelo puede gestionar conversaciones multi-turno donde el usuario adjunta fotos de productos o errores, usando el proyector mmproj y la plantilla ChatML.
- Agentes con tool calling en local: integrado en Open WebUI o mediante llama.cpp con `--jinja`, el modelo emite llamadas a funciones en formato `<tool_call>` para consultar APIs o bases de datos.
- Clasificacion y extraccion de informacion de documentos: procesar facturas o formularios escaneados y devolver campos estructurados, aprovechando la entrada image-text-to-text.
- Generacion asistida de codigo en entornos sin nube: el modelo puede completar y explicar fragmentos de Python, apoyandose en la calibracion con instrucciones de codigo, en estaciones de trabajo con GPU de consumo.
- Prototipado de pipelines multimodales: usar el GGUF Q8_0 como referencia de calidad frente a cuantizaciones mas agresivas (Q4_K_M) para evaluar el impacto de la cuantizacion en tareas de vision.
- Educacion y demostraciones offline: ejecutar el modelo en aulas o entornos aislados con Jan o LM Studio para mostrar tecnicas de vision-lenguaje sin infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El tag `eval-results` aparece en el repositorio, pero no se proporcionan cifras concretas de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~2,27B parametros, Q8_0 ocupa aproximadamente 2,4 GB de pesos, Q6_K ~1,9 GB, Q5_K_M ~1,6 GB y Q4_K_M ~1,4 GB (estimaciones por tamano de parametros, mas el proyector mmproj y la cache KV).
- GPU recomendadas: no disponible en la documentacion; por tamano, cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 y en Apple Silicon con memoria unificada.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM para Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (mencionados en la model card); tambien transformers segun la libreria declarada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio repositorio menciona la variante `ggufvault/Qwen3.5-2B-i1-GGUF` con cuantizaciones iQuant (IQ4_NL, IQ4_XS, IQ3_M), que constituye la alternativa directa dentro de la misma familia.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen3.5-2B-GGUF | 2,27B | no disponible | Apache 2.0 | GGUF (K-Quant) | Esta ficha |
| ggufvault/Qwen3.5-2B-i1-GGUF | 2,27B | no disponible | Apache 2.0 | GGUF (iQuant) | Variante con cuantizacion ponderada iMatrix |
| Qwen/Qwen3.5-2B | 2,27B | no disponible | Apache 2.0 | safetensors (presumible) | Modelo base sin cuantizar |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta analisis de sesgos del modelo base ni de la cuantizacion.
- Riesgo de alucinacion: inherente a modelos de ~2B parametros; no se aportan evaluaciones de fidelidad.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan declarados en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-2B.
- Caveats de produccion: la cuantizacion K-Quant introduce degradacion respecto al modelo original, especialmente en Q4_K_M; el repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion comunitaria; la fecha de creacion (2026-12-15) y la ausencia de datos de benchmarks impiden avalar su calidad en produccion sin evaluacion propia.
- El soporte de video depende de la plantilla Jinja2 y del runtime; no se confirma que llama.cpp u Ollama lo procesen en la practica.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Linea upstream: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Variante iQuant: https://huggingface.co/ggufvault/Qwen3.5-2B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
