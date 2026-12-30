# ggufvault/MiniCPM-V-4.6-Thinking-i1-GGUF

## Resumen
MiniCPM-V-4.6-Thinking i1-GGUF es la version cuantizada en formato GGUF del modelo multimodal MiniCPM-V-4.6-Thinking, publicado originalmente por OpenBMB y convertido por ggufvault. Se trata de un modelo de imagen-texto-a-texto con 1.300 millones de parametros (1,30 B) y arquitectura `MiniCPMV4_6ForConditionalGeneration`, pensado para inferencia en dispositivo mediante llama.cpp, Ollama, LM Studio y otros runtimes basados en GGUF.

El modelo resuelve el problema de ejecutar un VLM conversacional y ligero en hardware modesto, ofreciendo cuantizaciones iMatrix (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) que reducen el peso del repositorio a unos 1,7 GB. Es relevante ahora porque permite desplegar analisis de imagenes y razonamiento en modo thinking en portatiles, mini-PC y GPUs de consumo, con licencia Apache 2.0 apta para uso comercial.

La ficha cubre la variante i1-GGUF; los datos de arquitectura, entrenamiento o benchmarks no detallados en la model card se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `MiniCPMV4_6ForConditionalGeneration` (multimodal vision-language, etiqueta `minicpmv4_6`) |
| Parametros totales | 1,30 B (metadatos del Hub: 752.161.600 pesos completos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF iMatrix: `IQ4_NL`, `IQ4_XS`, `IQ3_M` (este repositorio); `Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M` en el repo hermano `ggufvault/MiniCPM-V-4.6-Thinking-GGUF` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) + archivo `mmproj` para la torre de vision |

## Arquitectura y entrenamiento
El modelo sigue la familia MiniCPM-V 4.6 de OpenBMB para tareas de imagen-texto-a-texto, con una arquitectura multimodal que combina codificador visual y modelo de lenguaje bajo la clase `MiniCPMV4_6ForConditionalGeneration`. La variante "Thinking" incorpora modo de razonamiento explicito mediante etiquetas think, y la plantilla de chat es ChatML (estilo Qwen, "Thinking-Ready") con tokens de parada `<|im_end|>` y `<|im_start|>`, lista para `--jinja` en llama.cpp.

Esta publicacion es una cuantizacion, no un entrenamiento nuevo. ggufvault aplico cuantizacion ponderada con iMatrix sobre el checkpoint `openbmb/MiniCPM-V-4.6-Thinking`, usando como corpus de calibracion `bartowski_v6` (mezcla de chat multi-turno, tool calling, CoT matematica y codigo: `calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`). El perfil de cuantizacion es "tensor-protected" (`vlm_mmproj_sota`). Los detalles de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada. Configuracion de generacion por defecto: `temperature=0.7`, `top_p=1.0`, `top_k=0`, `repetition_penalty=1.0`.

## Capacidades
- Procesamiento de imagen y texto en un unico prompt (pipeline `image-text-to-text`).
- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Modo de razonamiento (thinking) activable por defecto mediante `enable_thinking` en la plantilla Jinja.
- Soporte de tool calling / function calling segun la plantilla de prompt documentada (`<tools>` y `<tool_call>`).
- Soporte de entradas con imagenes y videos en el contenido del mensaje (la plantilla admite `image_pad` y `video_pad`; las imagenes/videos no estan permitidos en el mensaje de sistema).
- Ligero para inferencia local en dispositivo (etiquetas `On-Device Model`, `lightweight`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Audio: no disponible.

## Casos de uso
- Asistente de accesibilidad en dispositivos de consumo: describe imagenes y responde preguntas sobre ellas ejecutandose en CPU/GPU modesta con GGUF; el peso reducido (~1,7 GB de repo) facilita despliegues locales sin nube.
- Revision de capturas y documentos en escritorio (LM Studio, Ollama o Jan): el usuario sube una captura y el modelo extrae texto, explica errores o resume el contenido en conversaciones multi-turno.
- Automatizacion de soporte con imagenes: como VLM conversacional con tool calling, puede recibir una foto de producto o incidencia y decidir llamar a herramientas con el esquema JSON de `<tool_call>`.
- Razonamiento guiado en modo thinking para tareas escolares o analisis de diagramas: activando `enable_thinking`, el modelo expone su cadena de razonamiento antes de dar la respuesta final.
- Preprocesamiento ligero en pipelines de datos: clasificar o describir lotes de imagenes en un servidor sin GPU dedicada mediante llama.cpp u Ollama.
- Prototipado de agentes multimodales on-device: al ser Apache 2.0 y ejecutable en entorno local, sirve para pruebas de integracion de agentes que combinan vision, chat y herramientas sin coste de API.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia graficas de evaluacion del modelo base (`thinking.png`, `instruct.png`, `throughput.png`) en el repositorio de GitHub de OpenBMB, pero sin cifras en texto en la informacion proporcionada.

## Requisitos de hardware
- VRAM estimada: coherente con un modelo de ~1,3 B en GGUF; el tamaño del repositorio completo es de 1,7 GB, por lo que una cuantizacion individual de 3-4 bits deberia ocupar del orden de 0,5-1 GB junto con el archivo `mmproj`.
- GPU recomendadas: no disponible; por tamano, cualquier GPU con 2-4 GB de VRAM deberia ser suficiente, pero no hay datos oficiales en la informacion proporcionada.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060, RTX 4060 o superiores; no hay confirmacion oficial en la ficha.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (mencionados en la model card); el repositorio tambien declara compatibilidad `endpoints_compatible` y `transformers`.
- Latencia y throughput: no disponibles; la model card enlaza una grafica de throughput del modelo base sin cifras en el texto.

## Comparativa con modelos similares
No se han publicado datos comparativos detallados en la informacion proporcionada. Comparacion parcial basada en datos disponibles:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ggufvault/MiniCPM-V-4.6-Thinking-i1-GGUF (esta ficha) | 1,30 B | no disponible | Apache 2.0 | GGUF iMatrix (IQ4_NL, IQ4_XS, IQ3_M) |
| ggufvault/MiniCPM-V-4.6-Thinking-GGUF | 1,30 B (modelo base) | no disponible | Apache 2.0 | GGUF K-Quants (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| openbmb/MiniCPM-V-4.6-Thinking | 1,30 B (modelo base) | no disponible | Apache 2.0 | Checkpoint original en transformers |

Rendimiento comparado: no disponible en la informacion proporcionada.

## Limitaciones y advertencias
- Es una cuantizacion: las variantes `IQ3_M` e `IQ4_XS` introducen perdida de precision frente al checkpoint original; para tareas sensibles conviene usar K-Quants superiores (Q6_K, Q8_0).
- Riesgo de alucinacion tipico de modelos de 1,3 B en tareas visuales o de razonamiento complejo; no disponible medicion oficial de tasas de error.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; la plantilla ChatML sugiere soporte de conversacion general, pero no hay confirmacion de cobertura multilingue.
- Longitud de contexto: no disponible, lo que limita el diseño de aplicaciones con ventanas largas o multiples imagenes.
- Uso comercial permitido por licencia Apache 2.0, siempre que se cumplan las condiciones de la licencia.
- La cuantizacion es de terceros (ggufvault), no oficial de OpenBMB; la exactitud puede variar respecto al modelo base.
- No se deben dejar imagenes o videos en el mensaje de sistema segun la plantilla Jinja (lanzaria una excepcion).

## Enlaces
- Repositorio HF de esta cuantizacion: https://huggingface.co/ggufvault/MiniCPM-V-4.6-Thinking-i1-GGUF
- Repositorio hermano K-Quants: https://huggingface.co/ggufvault/MiniCPM-V-4.6-Thinking-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.6-Thinking
- Repositorio GitHub de MiniCPM-V: https://github.com/openbmb/MiniCPM-V
- Grafica de evaluacion (modelo base): https://raw.githubusercontent.com/openbmb/MiniCPM-V/main/assets/minicpmv4.6/thinking.png
- Grafica de evaluacion instruct (modelo base): https://raw.githubusercontent.com/openbmb/MiniCPM-V/main/assets/minicpmv4.6/instruct.png
- Grafica de throughput (modelo base): https://raw.githubusercontent.com/openbmb/MiniCPM-V/main/assets/minicpmv4.6/throughput.png
- Proyecto llama.cpp: https://github.com/ggml-org/llama.cpp
- Asset de marca ggufvault: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
