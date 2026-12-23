# ggufvault/Shield-Jev-1.0-9B-GGUF

## Resumen

Shield-Jev-1.0-9B es un modelo multimodal (image-text-to-text) de aproximadamente 9.400 millones de parametros desarrollado por ant-intl, orientado a tareas de gestion de riesgos, cumplimiento normativo (compliance) y toma de decisiones. Esta ficha corresponde a la version cuantizada en GGUF publicada por ggufvault, que facilita su despliegue local en entornos como llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo base se apoya en la arquitectura `Qwen3_5ForConditionalGeneration` y en la linea de trabajo de baselabs/elephant-1.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de 9B con capacidades de vision y razonamiento en hardware de consumo, algo especialmente util para equipos de compliance que necesitan evaluar documentos o imagenes sin enviar datos a servicios en la nube. La cuantizacion se ha realizado con el metodo estatico K-Quant de llama.cpp en los formatos Q6_K, Q5_K_M y Q4_K_M, con un corpus de calibracion hibrido orientado a chat, tool calling, codigo y razonamiento.

El modelo esta etiquetado como `image-text-to-text`, soporta plantilla ChatML compatible con modo thinking y dispone de un archivo mmproj para el proyector de vision. Su licencia es "other", lo que obliga a revisar los terminos del modelo base antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector de vision) |
| Parametros totales | 9,41B (8.953.803.264 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | GGUF (con archivo mmproj para vision) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer multimodal que integra un codificador de vision y un proyector (mmproj) para procesar imagenes y texto conjuntamente. La plantilla de chat es ChatML compatible con modo thinking, con tokens de parada `<|im_end|>` y `<|im_start|>`, y soporta tool calling mediante bloques `<tool_call>`. El modelo base procede de ant-intl/Shield-Jev-1.0-9B, cuya linea de trabajo se remonta a baselabs/elephant-1; la model card menciona un marco denominado CMDA para la arquitectura y el entrenamiento, aunque no se detallan el numero de tokens ni la composicion exacta del dataset.

La version GGUF ha sido calibrada con el corpus `bartowski_v6` (GGUFVault v6 Hybrid), que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla estratificada busca preservar el rendimiento en chat multi-turno, function calling, razonamiento matematico y codigo tras la cuantizacion. No se dispone de informacion sobre si el entrenamiento incluyo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text).
- Procesamiento de imagenes mediante proyector mmproj y tokens especiales `<|vision_start|>`, `<|image_pad|>` y `<|vision_end|>`.
- Soporte de tool calling / function calling con bloques `<tool_call>`.
- Modo thinking (etiquetas think) compatible con la plantilla ChatML.
- Capacidades orientadas a risk management, compliance y decision-making segun las etiquetas del modelo.
- Soporte de conversaciones multi-turno mediante plantilla ChatML.
- Capacidad de codigo y matematicas inferida del corpus de calibracion (gsm8k, python_code_instructions), aunque no se documentan benchmarks especificos.
- Soporte de video en la plantilla Jinja (tokens `<|video_pad|>`), aunque no se detalla si el modelo base lo aprovecha.

## Casos de uso

- Revision de documentos de compliance: el modelo puede analizar capturas o imagenes de formularios, contratos o informes junto con texto para detectar incumplimientos, aprovechando su naturaleza image-text-to-text y su orientacion a risk management.
- Evaluacion de riesgos en pipelines internos: integrado via Ollama o llama.cpp, permite clasificar y priorizar alertas de riesgo en flujos de decision sin enviar datos sensibles a la nube.
- Asistente de toma de decisiones con tool calling: el soporte de `<tool_call>` permite consultar bases de datos o APIs internas de cumplimiento y devolver recomendaciones estructuradas.
- Analisis de imagenes en auditorias: el proyector mmproj permite procesar fotografias de inspecciones, etiquetas o documentos escaneados y extraer informacion relevante para informes.
- Generacion de codigo para automatizacion de controles: su calibracion con python_code_instructions sugiere utilidad para generar scripts de verificacion o parsing de datos de compliance.
- Chat multi-turno de soporte interno: la plantilla ChatML y el modo thinking facilitan conversaciones con contexto acumulado para resolver consultas normativas.
- Despliegue local en estaciones de trabajo: al estar en GGUF, puede ejecutarse en portatiles o equipos sin GPU dedicada mediante llama.cpp, util para entornos con requisitos de privacidad.

## Benchmarks y rendimiento

La model card incluye imagenes de referencia del modelo base (overview_paradigm.png, cmda_framework.png, grc_9b_dual.png) con resultados de "9B overall and pillar results", pero no se proporcionan cifras numericas en texto. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7-8 GB en Q6_K, 6-7 GB en Q5_K_M y 5-6 GB en Q4_K_M, mas el proyector mmproj (unos cientos de MB adicionales).
- GPU recomendadas: RTX 3090, RTX 4090, A100 o H100 para mayor throughput; tambien cabe en GPUs consumer de 8 GB en Q4_K_M.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares; en 8 GB con Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo incluye plantilla Jinja lista para `--jinja`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shield-Jev-1.0-9B (GGUF) | 9,41B | no disponible | Si (vision) | other | GGUF en HF |
| Qwen2.5-VL-7B | 7B | no disponible en esta ficha | Si | Apache 2.0 (segun conocimiento general) | HF |
| Llama 3.2 Vision 11B | 11B | no disponible en esta ficha | Si | Llama license | HF |

Nota: los datos de los modelos comparables no provienen de la informacion proporcionada y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: presente como en cualquier LLM de 9B; en tareas de compliance y decision conviene validacion humana.
- Limitaciones de contexto o idioma: solo ingles (`en`); no se documenta la longitud de contexto.
- Restricciones de licencia: licencia "other"; es imprescindible revisar los terminos del modelo base ant-intl/Shield-Jev-1.0-9B antes de uso comercial.
- Caveats para produccion: la cuantizacion puede degradar ligeramente el rendimiento respecto al modelo base; no hay benchmarks numericos publicados que permitan cuantificar la perdida.
- La model card no detalla el numero de tokens de entrenamiento ni si hubo RLHF/DPO.
- El soporte de video aparece en la plantilla Jinja, pero no se confirma que el modelo lo aproveche en inferencia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Shield-Jev-1.0-9B-GGUF
- Modelo base: https://huggingface.co/ant-intl/Shield-Jev-1.0-9B
- Linea upstream: https://huggingface.co/baselabs/elephant-1
- Variantes iMatrix: https://huggingface.co/ggufvault/Shield-Jev-1.0-9B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
