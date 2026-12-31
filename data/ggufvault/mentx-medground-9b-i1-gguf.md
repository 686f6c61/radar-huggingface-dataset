# ggufvault/MentX-MedGround-9B-i1-GGUF

## Resumen
MentX-MedGround-9B-i1-GGUF es la version cuantizada en formato GGUF publicada por ggufvault del modelo multimodal MentX-MedGround-9B, desarrollado por MentX-MedAI sobre la linea Qwen3.5-9B. Es un modelo de vision-lenguaje (image-text-to-text) especializado en tareas clinicas y radiologicas: localizacion de lesiones (visual grounding), OCR de documentos medicos, clasificacion de enfermedades y seguimiento longitudinal de pacientes. Resuelve el problema de desplegar un VLM medico de unos 9.650 millones de parametros en entornos locales con hardware modesto, mediante cuantizacion no lineal IQ4_XS generada con llama.cpp. Su relevancia actual radica en que combina un dominio muy especifico (radiologia y documentacion clinica) con una licencia Apache 2.0 permisiva y compatibilidad directa con Ollama, LM Studio, Jan y Open WebUI. El modelo trabaja en chino e ingles y conserva la plantilla ChatML de Qwen con soporte de modo thinking y tool calling.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision-lenguaje) |
| Parametros totales | 9,65 mil millones (9.197.093.888 segun metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con perfil i1 (iMatrix): IQ4_XS; los K-quants estaticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) se publican en un repo separado |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

## Arquitectura y entrenamiento
El modelo base es MentX-MedGround-9B, un VLM de la familia Qwen3.5 con arquitectura `Qwen3_5ForConditionalGeneration`, especializado mediante entrenamiento adicional en tareas medicas con enfasis en grounding visual (localizacion de lesiones), OCR de documentos clinicos, clasificacion de enfermedades y seguimiento longitudinal. El proceso de cuantizacion de esta version fue realizado por ggufvault con llama.cpp usando cuantizacion no lineal compacta partir de una matriz de importancia (imatrix) y proteccion de tensores de salida y embeddings en Q8_0. El corpus de calibracion es el denominado `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, orientado a mezclar chat multi-turno, function calling, razonamiento matematico y codigo. El perfil de cuantizacion empleado es `kaggle_27b_q8` con corpus de referencia `bartowski_v6`. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre tecnicas de alineacion como RLHF o DPO.

## Capacidades
- Generacion de texto conversacional multimodal (entrada de imagen y texto, salida de texto).
- Localizacion de lesiones y visual grounding en imagenes medicas (tarea MedDetect).
- OCR de documentos medicos (tarea MedOCR).
- Clasificacion de enfermedades (tarea MedClass).
- Soporte de razonamiento multietapa en modo thinking, mediante plantilla ChatML con etiquetas think.
- Tool calling y function calling mediante el formato `<tool_call>` con herramientas declaradas en el prompt de sistema.
- Seguimiento longitudinal de casos clinicos (comparativa entre estudios previos y actuales).
- Capacidades multilingues limitadas a chino e ingles.
- Compatible con el ecosistema llama.cpp (chat template Jinja2 embebida, preparada para `--jinja`).

## Casos de uso
- Asistente radiologico local: el modelo puede analizar radiografias y localizar lesiones con coordenadas o regiones, integrandose en un flujo de trabajo hospitalario sin enviar datos a la nube, gracias a su capacidad de visual grounding.
- Digitalizacion de informes clinicos: extraccion de texto estructurado de documentos medicos escaneados mediante MedOCR, con una puntuacion reportada de 91,6 en la tarea, adecuado para archivo y busqueda posterior.
- Apoyo a la decision clinica en consulta ambulatoria: generacion de resumenes orientativos a partir de imagenes y notas previas, con soporte de modo thinking para razonamiento explicito.
- Seguimiento longitudinal de pacientes: comparacion de imagenes de distintas fechas para describir cambios en una lesion, tarea para la que el modelo fue especificamente ajustado.
- Integracion como agente medico en pipelines internos: tool calling para consultar bases de datos clinicas, historiales o sistemas de informes desde un asistente con funcionamiento local.
- Despliegue en dispositivos de investigacion: ejecucion en portatiles o estaciones de trabajo con GPU de consumo mediante Ollama o LM Studio, util para grupos sin presupuesto de GPU de datacenter.
- Evaluacion comparativa y reproduccion de experimentos: los cuantizados GGUF permiten replicar las evaluaciones del modelo base en entornos sin acceso a vLLM y con memoria limitada.

## Benchmarks y rendimiento
Los resultados siguientes provienen de la evaluacion declarada por el autor del modelo base, antes de la cuantizacion.

| Dimension / sub-tarea | Qwen3.5-9B (base, autoevaluacion) | MentX-MedGround-9B (autoevaluacion) | Delta |
|---|---:|---:|---:|
| MedDetect (lesion grounding) | 8,1 | 38,9 | +30,8 (4,80x) |
| MedOCR (OCR de documentos medicos) | 61,2 | 91,6 | +30,4 |
| MedClass (clasificacion de enfermedades) | 75,9 | 72,4 | -3,5 |
| Percepcion visual (media de categoria) | 48,4 | 67,6 | +19,2 |
| Razonamiento entre modalidades (5 tareas) | 29,8 | 30,8 | +1,0 |
| Apoyo a la decision clinica (4 tareas) | 66,6 | 61,4 | -5,2 |
| Global (12 tareas / 441 preguntas) | 48,3 | 53,3 | +5,0 |

Configuracion de evaluacion reportada para el modelo base: vLLM 0.30.0, `temp=0.0`, `max_tokens=16384`, `enable_thinking=True`. Otros modelos evaluados en la misma tabla de configuraciones: Kimi-K3.1-Pro (SGLang), LingSante-3.1-air-VL, Sage-Med-Preview, Qwen3.5-397B-A17B, Qwen3.5-35B-A3B y Qwen3.5-9B. No se publican resultados de benchmarks tras la cuantizacion IQ4_XS en esta informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma exacta; el repo ocupa 6,2 GB, por lo que el archivo IQ4_XS requiere aproximadamente unos 5,3 a 5,8 GB de memoria, mas el overhead de contexto y de la torre de vision (estimacion orientativa).
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion; RTX 4090 o RTX 3090 para trabajo de investigacion.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 3080) para la parte de texto; conviene confirmar el margen con la torre visual y contextos largos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio incluye la chat template Jinja2 y el flag `--jinja` es necesario para tool calling.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MentX-MedGround-9B-i1-GGUF | 9,65 mil millones | no disponible | 53,3 global (modelo base, 12 tareas) | Apache 2.0 | GGUF en el Hub |
| Qwen3.5-9B (base de la familia) | ~9 mil millones | no disponible | 48,3 global (mismas 12 tareas) | Apache 2.0 (linea Qwen, a confirmar) | Hugging Face |
| LingSante-3.1-air-VL | no disponible | no disponible | evaluado en la misma tabla del autor | no disponible | no disponible |
| Sage-Med-Preview | no disponible | no disponible | evaluado en la misma tabla del autor | no disponible | no disponible |

La comparativa se limita a los modelos mencionados por el autor en sus tablas de evaluacion; no se dispone de datos tecnicos de los competidores en la informacion disponible.

## Limitaciones y advertencias
- Sesgos conocidos: no hay documentacion explicita; el modelo procede de entrenamiento sobre datos clinicos en chino e ingles, lo que puede introducir sesgos de poblacion y de protocolo asistencial.
- Riesgo de alucinacion: alto en un dominio donde una descripcion erronea de una lesion puede ser grave; el modelo pierde 5,2 puntos frente al base en apoyo a la decision clinica y 3,5 en clasificacion de enfermedades.
- Limitacion de contexto e idioma: solo soporta chino e ingles; no hay datos de longitud de contexto publicados, lo que impide planificar casos con historiales largos sin comprobacion previa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al tratarse de un modelo medico no substituye la supervision profesional ni el cumplimiento de normativas sanitarias (MDR, HIPAA o equivalentes).
- Caveats de produccion: los resultados de benchmark son de autoevaluacion del autor y corresponden al modelo antes de la cuantizacion; no hay evidencia de que la cuantizacion IQ4_XS preserve el rendimiento medico a nivel de referencia.
- Compatibilidad: el tool calling requiere `--jinja` en llama.cpp y la plantilla correcta; usar el formato incorrecto puede degradar las respuestas.
- Repo cuantizado por un tercero (ggufvault): la responsabilidad sobre la fidelidad del modelo base recae en la fuente, no en el cuantizador.

## Enlaces
- Repositorio GGUF (este modelo): https://huggingface.co/ggufvault/MentX-MedGround-9B-i1-GGUF
- Repositorio de K-quants estaticos: https://huggingface.co/ggufvault/MentX-MedGround-9B-GGUF
- Modelo base: https://huggingface.co/MentX-MedAI/MentX-MedGround-9B
- Linea upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Activos de marca del cuantizador: https://huggingface.co/datasets/ggufvault/brand-assets
