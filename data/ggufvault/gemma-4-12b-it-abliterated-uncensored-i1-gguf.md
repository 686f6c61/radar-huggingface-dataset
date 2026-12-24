# ggufvault/gemma-4-12B-it-abliterated-uncensored-i1-GGUF

## Resumen

`gemma-4-12B-it-abliterated-uncensored-i1-GGUF` es la redistribucion en formato GGUF, cuantizada con matriz de importancia (imatrix), del modelo `OpenYourMind/gemma-4-12B-it-abliterated-uncensored`, a su vez derivado de `google/gemma-4-12B-it`. El modelo base tiene 11,96 mil millones de parametros y pertenece a la familia Gemma 4 en su variante "Unified", con arquitectura `Gemma4UnifiedForConditionalGeneration` (`gemma4_unified`), que cubre texto, vision y audio en un unico modelo.

La relevancia practica de esta publicacion radica en que pone a disposicion de entornos locales (llama.cpp, Ollama, LM Studio, Jan, Open WebUI) una variante "abliterated" y "uncensored", es decir, con las direcciones de rechazo suprimidas mediante la tecnica de abliteration, lo que elimina buena parte de las negativas del modelo base a peticiones que el ajuste de seguridad original rechazaria. El repositorio ocupa 7,4 GB y la unica cuantizacion publicada es `IQ4_NL`, generada con calibracion por matriz de importancia. La licencia es `gemma`, la misma del modelo original de Google.

Se trata de una publicacion reciente (creada el 24 de diciembre de 2026) sin descargas ni "likes" registrados, lo que conviene tener en cuenta al evaluar su soporte comunitario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Gemma4UnifiedForConditionalGeneration` (`gemma4_unified`), transformer multimodal unificado (texto, vision y audio) |
| Parametros totales | 11.907.350.576 (aproximadamente 11,96B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la ficha; la tabla comparativa del modelo base reporta evaluacion con 128k (MRCR v2 a 128k) |
| Tipos de cuantizacion | `IQ4_NL` (imatrix, tensor-locked `sota_protect`); no se publican otras variantes en este repositorio |
| Idiomas soportados | no disponible |
| Licencia | `gemma` |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

## Arquitectura y entrenamiento

El modelo emplea `Gemma4UnifiedForConditionalGeneration`, una arquitectura unificada de la familia Gemma 4 que integra procesado de texto, vision y audio bajo la misma cabecera condicional, frente a los modelos Gemma de generaciones anteriores centrados solo en texto. El repositorio no detalla la composicion exacta de capas ni si incorpora mecanismos hibricos (atencion lineal, SSM) o decodificacion especulativa: esos datos no estan disponibles en la informacion proporcionada.

Sobre el entrenamiento no hay informacion en la model card sobre volumen de tokens, composicion del dataset ni si hubo etapas de RLHF o DPO. Lo que si se detalla es el proceso de cuantizacion: los ficheros se generaron con `llama.cpp` aplicando una matriz de importancia (imatrix) calibrada con el corpus propietario `bartowski_v6` (GGUFVault v6 Hybrid: chat, tool calling, codigo y cadena de pensamiento), combinando `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con 40 fragmentos de 512 tokens (aproximadamente 20.480 tokens de calibracion). El fichero `imatrix.dat` se incluye en el repositorio. La plantilla de chat (formato Gemma 4 Turn, 17.466 caracteres) viene embebida en el GGUF, con tokens de parada `<turn|>` y `<eos>`. Los valores de muestreo por defecto del modelo fuente son `temperature=1.0`, `top_p=0.95`, `top_k=64`.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Capacidades multimodales declaradas en los tags: vision e imagen.
- Capacidades de audio declaradas en los tags (`audio`), coherentes con los resultados de CoVoST y FLEURS que se reportan para el modelo base.
- Tool calling y function calling: la plantilla de chat incluye macros de formateo de parametros JSON, y el tau2 se evalua en la tabla de referencia (69,0% de media en el 12B Unified).
- Razonamiento matematica y de codigo: los scores de AIME 2026, LiveCodeBench v6 y Codeforces ELO del modelo base indican capacidad de resolucion de problemas con cadena de pensamiento.
- Contexto largo: evaluacion reportada con 128k en MRCR v2 (8 needles).
- Variante "abliterated" y "uncensored": el modelo suprime los mecanismos de rechazo del ajuste original.
- Etiquetas think: el modelo base de la comparativa se lista en su version "no think", pero la model card de este repositorio no documenta un modo de razonamiento explicito.

## Casos de uso

- Asistente conversacional local para uso privado: el modelo corre en llama.cpp, Ollama o LM Studio sin salida a servicios externos, y la variante abliterada permite conversaciones sobre temas sensibles que el ajuste de seguridad original bloquearia. Apropiado para usuarios que priorizan control sobre el contenido generado.
- Procesado de documentos con vision: los resultados del modelo base en OmniDocBench 1.5 (0,164 de distancia de edicion media) y MATH-Vision (79,7%) lo hacen usable para extraccion estructurada de contenido en imagenes, tablas y formulas, siempre que el runtime seleccionado soporte la parte multimodal del GGUF.
- Codigo asistido con razonamiento: LiveCodeBench v6 del 72,0% y Codeforces ELO de 1659 en el modelo base lo sitúan como opcion para autocompletado, explicacion de codigo y resolucion de problemas de programacion en editoriales locales o entornos sin conexion.
- Investigacion sobre seguridad en LLM: la abliteration es objeto de estudio academico; esta publicacion permite reproducir experimentos de supresion de rechazo comparando comportamientos frente al modelo original.
- Desarrollo de agentes con tool calling: la plantilla embebida soporta la convencion de llamadas a funciones del formato Gemma 4 Turn, de modo que puede integrarse en flujos multi-paso con herramientas externas en runtimes compatibles.
- Traduccion y transcripcion de audio: los tags declaran soporte de audio y el modelo base reporta CoVoST de 38,5 y FLEURS de 0,069, por lo que es viable para tareas de traduccion de voz en despliegues locales, con la salvedad de que la cuantizacion a 4 bits puede degradar los modulos multimodales.
- Evaluacion de cuantizaciones: al publicarse junto al fichero `imatrix.dat` y la metodologia de calibracion, sirve de base para comparar calidad IQ4_NL frente a cuantizaciones mayores en un modelo de casi 12B.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo base `google/gemma-4-12B-it` antes de la cuantizacion, copiados en la model card. No hay mediciones especificas de la version GGUF `IQ4_NL` ni de la variante abliterated.

| Benchmark | Gemma 4 12B Unified | Gemma 4 26B A4B | Gemma 4 31B | Gemma 4 E4B | Gemma 3 27B (no think) |
|---|---|---|---|---|---|
| MMLU Pro | 77,2% | 82,6% | 85,2% | 69,4% | 67,6% |
| AIME 2026 sin herramientas | 77,5% | 88,3% | 89,2% | 42,5% | 20,8% |
| LiveCodeBench v6 | 72,0% | 77,1% | 80,0% | 52,0% | 29,1% |
| Codeforces ELO | 1659 | 1718 | 2150 | 940 | 110 |
| GPQA Diamond | 78,8% | 82,3% | 84,3% | 58,6% | 42,4% |
| Tau2 (media de 3) | 69,0% | 68,2% | 76,9% | 42,2% | 16,2% |
| HLE sin herramientas | 5,2% | 8,7% | 19,5% | - | - |
| BigBench Extra Hard | 53,0% | 64,8% | 74,4% | 33,1% | 19,3% |
| MMMLU | 83,4% | 86,3% | 88,4% | 76,6% | 70,7% |
| MMMU Pro | 69,1% | 73,8% | 76,9% | 52,6% | 49,7% |
| OmniDocBench 1.5 (menor es mejor) | 0,164 | 0,149 | 0,131 | 0,181 | 0,365 |
| MATH-Vision | 79,7% | 82,4% | 85,6% | 59,5% | 46,0% |
| MedXPertQA MM | 48,7% | 58,1% | 61,3% | 28,7% | - |
| CoVoST | 38,5 | - | - | 35,54 | - |
| FLEURS (menor es mejor) | 0,069 | - | - | 0,08 | - |
| MRCR v2 8 needles 128k | 43,4% | 44,1% | 66,4% | 25,4% | 13,5% |

Los valores de CoVoST y FLEURS del 12B Unified llevan un asterisco en la fuente original cuya nota a pie no aparece en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con pesos de 11,96B en ~4 bits (`IQ4_NL`), los ficheros rondan los 6-7 GB (el repositorio completo ocupa 7,4 GB). La inferencia completa en GPU manteniendo todos los pesos residentes exige aproximadamente 7-9 GB de VRAM, mas overhead de contexto KV; con ventanas de 128k el consumo de KV crece de forma notable y puede requerir offload a CPU o dejar parte de las capas en RAM.
- GPU recomendadas: para uso comodo, RTX 4090 (24 GB), RTX 3090, RTX 4080, o GPUs de datacenter como A100 o H100 si se necesita mayor contexto y longitud de lote. En GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4070) cabe completamente, con margen para contextos moderados.
- Consumer GPU: si, cabe en la mayoria de GPUs modernas de 8 GB o mas a 4 bits, incluida RTX 4060 8 GB con contexto reducido; tambien es viable en Apple Silicon con 16 GB de memoria unificada.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (mencionados en la model card). vLLM y TGI no se citan para este formato.
- Latencia y throughput: no disponible; no se publican cifras de tokens por segundo ni de latencia para esta cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Gemma 4 12B Unified IQ4_NL, abliterated) | 11,96B | evaluacion a 128k; limite exacto no disponible | Heredado del 12B Unified (MMLU Pro 77,2%, LiveCodeBench 72,0%); no medido tras abliteration ni cuantizacion | `gemma` | GGUF en Hugging Face |
| Gemma 4 12B Unified (Google, oficial) | 12B | no disponible en esta ficha | 77,2% MMLU Pro; 72,0% LiveCodeBench v6; 69,1% MMMU Pro | `gemma` | Pesos oficiales en Hugging Face |
| Gemma 4 26B A4B | 26B totales (MoE, activos no disponibles) | no disponible | 82,6% MMLU Pro; 77,1% LiveCodeBench v6; 68,2% Tau2 | `gemma` | Pesos oficiales |
| Gemma 4 31B | 31B | no disponible | 85,2% MMLU Pro; 80,0% LiveCodeBench v6; 76,9% Tau2 | `gemma` | Pesos oficiales |
| Gemma 3 27B (no think) | 27B | no disponible | 67,6% MMLU Pro; 29,1% LiveCodeBench v6 | `gemma` | Pesos oficiales |

La comparativa con modelos de otros fabricantes del mismo tamano (Qwen, Llama, Mistral) no esta disponible en la informacion proporcionada. La ventaja diferencial de esta publicacion es la supresion de rechazos y el empaquetado GGUF listo para runtimes locales; su desventaja es que no existen mediciones publicadas de como la abliteration y la cuantizacion IQ4_NL afectan a los benchmarks del modelo base.

## Limitaciones y advertencias

- La abliteration elimina o reduce los mecanismos de rechazo del ajuste original: el modelo respondera con mucha mas facilidad a peticiones daninas, juridicamente sensibles o eticamente cuestionables. No es un modelo de seguridad por defecto.
- Riesgo de alucinacion propio de modelos de 12B, especialmente en tareas de conocimiento factual (un 5,2% en HLE sin herramientas es muy bajo) y en contextos largos (MRCR v2 a 128k del 43,4%).
- No hay datos sobre el impacto de la cuantizacion IQ4_NL en la calidad; los benchmarks de la tabla son del modelo base sin cuantizar. Se recomienda validar en el dominio de uso antes de produccion.
- Los modulos multimodal (vision, audio) estan declarados en los tags, pero no se documenta si funcionan bajo llama.cpp con esta cuantizacion ni con que clientes.
- Idiomas soportados: no disponible. Aunque los resultados de MMMLU indican multilingueidad del modelo base, la ficha no enumera idiomas explicitos.
- Longitud de contexto maxima oficial: no disponible; no asumir 128k sin verificar en el runtime.
- Licencia `gemma`: conlleva obligaciones y restricciones de uso comercial propias de la licencia de Google, distintas de una licencia open source permisiva. Debe revisarse antes de desplegar en produccion.
- Publicacion sin historial: 0 descargas, 0 likes y creada el mismo dia de consulta; el soporte y la trazabilidad de los ficheros no estan contrastados por la comunidad.
- El modelo hereda los sesgos del modelo base, previsiblemente amplificados en dominios sensibles al haber deshabilitado los rechazos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-4-12B-it-abliterated-uncensored-i1-GGUF
- Modelo base (abliterated): https://huggingface.co/OpenYourMind/gemma-4-12B-it-abliterated-uncensored
- Modelo original de Google: https://huggingface.co/google/gemma-4-12B-it
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Fichero de calibracion: https://huggingface.co/ggufvault/gemma-4-12B-it-abliterated-uncensored-i1-GGUF/resolve/main/imatrix.dat
- llama.cpp: https://github.com/ggml-org/llama.cpp
