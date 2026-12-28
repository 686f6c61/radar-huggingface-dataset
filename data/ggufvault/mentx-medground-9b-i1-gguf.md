# ggufvault/MentX-MedGround-9B-i1-GGUF

## Resumen

MentX-MedGround-9B-i1-GGUF es la version cuantizada en formato GGUF del modelo multimodal MentX-MedGround-9B, desarrollado por MentX-MedAI y convertida por el usuario ggufvault mediante llama.cpp. Se trata de un modelo de vision-lenguaje (VLM) especializado en imagen medica y localizacion visual de lesiones, con seguimiento longitudinal de estudios radiologicos y OCR de documentos clinicos. El modelo deriva de la arquitectura Qwen3.5-9B (Qwen3_5ForConditionalGeneration) y cuenta con unos 9.650 millones de parametros.

El modelo resuelve un problema concreto: la interpretacion y el anclaje visual de imagenes medicas, tareas donde los VLM genericos rinden de forma deficiente. Segun los datos publicados por el autor de la model card, mejora al Qwen3.5-9B base en tareas de grounding de lesiones (38,9 frente a 8,1 en MedDetect) y en OCR medico (91,6 frente a 61,2), con una puntuacion global de 53,3 frente a 48,3 en su conjunto de 12 tareas.

Esta publicacion en concreto es una edicion i1-GGUF con cuantizacion IQ4_XS generada con imatrix y corpus de calibracion estratificado (chat, tool calling, codigo y cadena de pensamiento). El repositorio ocupa 6,2 GB y esta pensado para despliegue local mediante Ollama, llama.cpp, LM Studio, Jan u Open WebUI. La licencia es Apache 2.0 y los idiomas declarados son chino e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal imagen-texto) |
| Parametros totales | 9,65B (9.197.093.888 segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (esta edicion i1-GGUF); Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repositorio hermano ggufvault/MentX-MedGround-9B-GGUF |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura es Qwen3_5ForConditionalGeneration, el modelo condicional multimodal de la familia Qwen3.5, con unos 9,65B de parametros. El modelo base MentX-MedAI/MentX-MedGround-9B se ha ajustado sobre los pesos de Qwen/Qwen3.5-9B para tareas medicas de vision-lenguaje: grounding de lesiones, OCR clinico, clasificacion de enfermedades y razonamiento cross-modal.

En cuanto a la cuantizacion, ggufvault aplica una cuantizacion no lineal compacta del tipo IQ* con proteccion de los tensores de salida y embedding en Q8_0, bajo el perfil tensor-protected (kaggle_27b_q8, con corpus de referencia bartowski_v6). El corpus de calibracion es GGUFVault v6 Hybrid, que mezcla Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5 (chat multiturno), openai/gsm8k (matematicas con cadena de pensamiento) e iamtarun/python_code_instructions_18k_alpaca (codigo). La configuracion por defecto de muestreo es temperature=0.0 y la plantilla de chat es ChatML de Qwen, compatible con plantillas Jinja y preparada para modo thinking (etiquetas think).

## Capacidades

- Generacion de texto conversacional con plantilla ChatML de Qwen, preparada para modo thinking.
- Razonamiento visual en imagen medica: grounding de lesiones y localizacion (MedDetect).
- OCR de documentos clinicos y extraccion de texto en imagenes medicas (MedOCR).
- Clasificacion de enfermedades a partir de imagenes y texto asociado.
- Seguimiento longitudinal de estudios y comparacion entre examenes.
- Razonamiento cross-modal (texto e imagen) orientado a tareas clinicas.
- Tool calling y function calling con esquema `<tools>` y bloques `<tool_call>` en la plantilla.
- Capacidades multimodal imagen-texto integradas en el propio grafo de texto.
- Soporte multilingue en chino e ingles.

## Casos de uso

- Anclaje y localizacion de lesiones en radiografias: el modelo devuelve la region concreta donde detecta una lesion, lo que permite integrarlo en un asistente de triaje radiologico para priorizar casos y reducir la carga de lectura manual.
- OCR de informes y documentos medicos escaneados: convierte imagen de informe en texto estructurado con una tasa de acierto de 91,6 en MedOCR, util para digitalizar historiales y alimentar bases de datos clinicas.
- Seguimiento longitudinal de pacientes: comparando estudios seriados, el modelo puede resumir cambios y evolucionar informes de seguimiento, util en servicios de oncologia y control de enfermedad.
- Apoyo a la decision clinica: razonamiento cross-modal entre imagen y texto para generar borradores de informes y sugerir diagnosticos diferenciales, siempre con supervision humana.
- Pipeline de preanonotacion para investigacion: generacion masiva de etiquetas y regiones de interes para proyectos de anotacion de imagenes medicas, acelerando la creacion de conjuntos de datos.
- Asistente clinico en entorno local: despliegue en ollama o llama.cpp sin dependencia de la nube, util para hospitales con restricciones de confidencialidad, con cuantizacion IQ4_XS que cabe en 6,2 GB.
- Agente con tool calling: integracion en flujos de agente que llaman a herramientas medicas (bases de datos, sistemas de historia clinica) mediante function calling en ChatML.

## Benchmarks y rendimiento

Los datos disponibles son de la model card del autor, que corresponden a evaluaciones del modelo base MentX-MedGround-9B (autoevaluacion) antes de cuantizar. No hay datos especificos de rendimiento del GGUF cuantizado.

| Dimension / Sub-Tarea | Qwen3.5-9B (Base, Self-Test) | MentX-MedGround-9B (Ours, Self-Test) | Delta |
|---|---:|---:|---:|
| MedDetect (Lesion Grounding) | 8,1 | 38,9 | +30,8 (4,80x) |
| MedOCR (Medical Document OCR) | 61,2 | 91,6 | +30,4 |
| MedClass (Disease Classification) | 75,9 | 72,4 | -3,5 |
| Visual Perception Category (Mean) | 48,4 | 67,6 | +19,2 |
| Cross-Modal Reasoning (5 Tasks) | 29,8 | 30,8 | +1,0 |
| Clinical Decision Support (4 Tasks) | 66,6 | 61,4 | -5,2 |
| **Overall (12 Tasks / 441q)** | **48,3** | **53,3** | **+5,0** |

Configuracion de evaluacion declarada: vLLM 0.30.0, temp=0.0, max_tokens=16384 y enable_thinking=True. En la tabla de comparacion se citan modelos de referencia como Kimi-K3.1-Pro, LingSante-3.1-air-VL, Sage-Med-Preview, Qwen3.5-397B-A17B, Qwen3.5-35B-A3B y Qwen3.5-9B, pero sus valores numericos no aparecen en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 5,5-6,5 GB con IQ4_XS, mas el consumo del contexto y del codificador visual. El repositorio pesa 6,2 GB.
- GPU recomendadas: tarjetas con 8 GB o mas, como RTX 3060 Ti, RTX 4060 Ti/4070, RTX 4090 o laptops con GPU equivalente.
- Cabe en GPU de consumo: si, en tarjetas de 8-12 GB con cuantizacion IQ4_XS; en tarjetas de 6 GB puede requerir reduccion de contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; el modelo tambien es compatible con servidores vLLM en la version base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MentX-MedGround-9B (GGUF i1) | 9,65B | no disponible | 53,3 (Overall, 12 tareas, self-test) | Apache 2.0 | GGUF en este repo + safetensors en el base |
| Qwen3.5-9B (base) | 9B (aprox.) | no disponible | 48,3 (Overall, 12 tareas, self-test) | no disponible en la informacion | Hugging Face (Qwen/Qwen3.5-9B) |
| Qwen3.5-35B-A3B | 35B (A3B, MoE) | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Qwen3.5-397B-A17B | 397B (A17B, MoE) | no disponible | no disponible | no disponible en la informacion | Hugging Face |

No se ha publicado en la informacion disponible informacion comparativa detallada con otros VLM medicos de tamano similar.

## Limitaciones y advertencias

- Sesgos conocidos: no se indican sesgos explicitos en la model card, aunque al proceder de Qwen3.5-9B y entrenarse en un corpus limitado de calibracion cabe esperar sesgos derivados de los datos medicos de ajuste.
- Riesgo de alucinacion: como todo VLM generativo, puede producir descripciones clinicas o localizaciones falsas; se recomienda validacion humana en cualquier flujo medico.
- Rendimiento del modelo base: en tareas de clasificacion (MedClass, -3,5) y apoyo a decisiones clinicas (Clinical Decision Support, -5,2), el modelo ajustado es inferior al base, por lo que no es recomendable para estas tareas sin validacion adicional.
- Limitaciones de contexto e idioma: solo se declaran chino e ingles; no hay datos de contexto maximo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, aunque la responsabilidad por uso clinico recae en el integrador.
- Caveat de cuantizacion: IQ4_XS introduce degradacion respecto al modelo original; los benchmarks se refieren al modelo base sin cuantizar y no hay evaluacion del GGUF.
- En el repositorio de cuantizacion estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) se indica que esta edicion IQ4_XS es una variante adicional; para maxima calidad conviene el modelo base.
- El modelo esta disenado como asistente y no deberia usarse como dispositivo medico ni sustituto de diagnostico profesional.

## Enlaces

- Repositorio GGUF (esta edicion i1-GGUF): https://huggingface.co/ggufvault/MentX-MedGround-9B-i1-GGUF
- Repositorio GGUF con cuantizacion estandar K-quants: https://huggingface.co/ggufvault/MentX-MedGround-9B-GGUF
- Modelo base: https://huggingface.co/MentX-MedAI/MentX-MedGround-9B
- Modelo Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil de ggufvault: https://huggingface.co/ggufvault
