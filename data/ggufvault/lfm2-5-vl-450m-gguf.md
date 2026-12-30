# ggufvault/LFM2.5-VL-450M-GGUF

## Resumen

LFM2.5-VL-450M es un modelo multimodal de vision y lenguaje (image-text-to-text) desarrollado por LiquidAI, orientado a despliegue en dispositivos edge. Esta ficha corresponde a la version cuantizada en GGUF publicada por ggufvault, que facilita su ejecucion local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo parte de la familia LFM2.5, con 449 millones de parametros y una arquitectura `Lfm2VlForConditionalGeneration` (`lfm2_vl`). Su relevancia radica en que ofrece capacidades multimodales (comprension de imagen, OCR, conteo, grounding visual) en un tamano muy reducido, lo que permite inferencia en hardware de consumo y en entornos sin GPU dedicada.

La cuantizacion estatica se ofrece en cuatro niveles (Q8_0, Q6_K, Q5_K_M y Q4_K_M) con proyector multimodal `mmproj`, calibrados con un corpus hibrido de chat, tool calling, codigo y razonamiento. Soporta ocho idiomas, incluido el castellano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2VlForConditionalGeneration (`lfm2_vl`), multimodal vision-lenguaje |
| Parametros totales | 449M (354.483.968 parametros de pesos segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (GGUF estatico); iQuants IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | en, ja, ko, fr, es, de, ar, zh |
| Licencia | other |
| Formato de pesos | GGUF (con fichero `mmproj` para vision) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `Lfm2VlForConditionalGeneration`, propia de la familia LFM2-VL de LiquidAI, que combina un encoder de vision con un modelo de lenguaje de la familia LFM2 (linea upstream LFM2.5-350M). La plantilla de chat es ChatML (estilo Qwen, preparada para modo thinking), con tokens de parada `<|im_end|>` e `<|im_start|>` y soporte de tool calling mediante bloques `<tools>` y `<tool_call>`.

No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La cuantizacion GGUF se realizo con llama.cpp y un corpus de calibracion denominado `bartowski_v6` (GGUFVault v6 Hybrid), que mezcla `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de cubrir chat multiturno, tool calling, matematicas con cadena de pensamiento y codigo.

## Capacidades

- Comprension de imagen y texto (image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y razonamiento multimodal.
- OCR y lectura de texto en imagenes (OCRBench reportado).
- Conteo de objetos (CountBench) y grounding visual / referencias por coordenadas (RefCOCO-M).
- Razonamiento multimodal y evaluacion de instrucciones visuales (MM-IFEval, MMVet, BLINK).
- Tool calling / function calling mediante plantilla ChatML con bloques `<tools>` y `<tool_call>`.
- Soporte de modo thinking (plantilla "Thinking-Ready").
- Multilingue en ocho idiomas: ingles, japones, coreano, frances, espanol, aleman, arabe y chino.
- Optimizado para despliegue edge en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistente visual en dispositivos edge: el modelo cabe en CPU o GPU de consumo y puede procesar imagenes enviadas por el usuario para responder preguntas sobre ellas en tiempo real, sin depender de la nube.
- Digitalizacion y extraccion de texto de documentos: mediante capacidades OCR (OCRBench 684) puede extraer texto de capturas, recibos o formularios y devolverlo estructurado.
- Accesibilidad: descripcion automatica de imagenes para personas con discapacidad visual, integrada en aplicaciones de escritorio o moviles con llama.cpp.
- Analisis de imagenes en comercio electronico: clasificacion y descripcion de productos a partir de fotografias, con conteo de articulos (CountBench 73.31).
- Automatizacion con agentes visuales: combinando tool calling y comprension de imagenes, el modelo puede invocar funciones (por ejemplo, abrir una URL o registrar un objeto detectado) en flujos multi-paso.
- Filtrado y moderacion de contenido visual: verificacion de presencia de objetos o personas (POPE 86.93) en pipelines de moderacion previos a publicacion.
- Prototipado rapido de aplicaciones multimodales: gracias a su licencia permisiva en la practica (other, ver advertencias) y a su reducido tamano, es util para pruebas de concepto en portatiles.

## Benchmarks y rendimiento

Datos copiados de la model card del modelo base LiquidAI/LFM2.5-VL-450M (cifras previas a la cuantizacion):

| Modelo | MMStar | RealWorldQA | MMBench (dev en) | MMMU (val) | POPE | MMVet | BLINK | InfoVQA (val) | OCRBench | MM-IFEval | MMMB | CountBench | RefCOCO-M |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LFM2.5-VL-450M | 43.00 | 58.43 | 60.91 | 32.67 | 86.93 | 41.10 | 43.92 | 43.02 | 684 | 45.00 | 68.09 | 73.31 | 81.28 |
| LFM2-VL-450M | 40.87 | 52.03 | 56.27 | 34.44 | 83.79 | 33.85 | 42.61 | 44.56 | 657 | 33.09 | 54.29 | 47.64 | - |
| SmolVLM2-500M | 38.20 | 49.90 | 52.32 | 34.10 | 82.67 | 29.90 | 40.70 | 24.64 | 609 | 11.27 | 46.79 | 61.81 | - |

| Modelo | GPQA | MMLU Pro | IFEval | Multi-IF | BFCLv4 |
|---|---|---|---|---|---|
| LFM2.5-VL-450M | 25.66 | 19.32 | 61.16 | 34.63 | 21.08 |
| LFM2-VL-450M | 23.13 | 17.22 | 51.75 | 26.21 | - |
| SmolVLM2-500M | 23.84 | 13.57 | 30.14 | 6.82 | - |

No se han publicado resultados de benchmarks especificos para la version cuantizada en GGUF; las cifras anteriores corresponden al modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~449M de parametros, la huella es muy reducida. En Q8_0 se situa aproximadamente en 0,5-0,7 GB (mas el proyector `mmproj`); en Q4_K_M alrededor de 0,3-0,4 GB. Cifras estimadas, no confirmadas en la model card.
- GPU recomendadas: cualquier GPU moderna con 2 GB o mas de VRAM es suficiente; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en cualquier RTX, GTX o iGPU con memoria suficiente, e incluso en Raspberry Pi o moviles con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y transformers (etiqueta `transformers` presente en el repo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-VL-450M (GGUF de ggufvault) | 449M | no disponible | other | Si (vision) | Hugging Face (GGUF) |
| LFM2-VL-450M | 450M | no disponible | other | Si (vision) | Hugging Face |
| SmolVLM2-500M | 500M | no disponible | no disponible en la informacion | Si (vision) | Hugging Face |

En los benchmarks del modelo base, LFM2.5-VL-450M supera a LFM2-VL-450M y a SmolVLM2-500M en la mayoria de tareas (MMStar, RealWorldQA, MMBench, POPE, MMVet, OCRBench, MM-IFEval, IFEval, Multi-IF), con excepciones puntuales como MMMU (val) e InfoVQA (val), donde LFM2-VL-450M obtiene valores ligeramente superiores.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al tratarse de un modelo pequeno (449M), es previsible una mayor tasa de errores en tareas complejas.
- Riesgo de alucinacion: elevado en relacion con modelos de mayor tamano; en tareas de descripcion visual y OCR conviene validar las salidas.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el modelo esta entrenado en ocho idiomas, pero el rendimiento puede degradarse en idiomas distintos o en registros muy tecnicos.
- Restricciones de licencia: la licencia es "other"; debe revisarse la licencia original de LiquidAI antes de uso comercial en produccion, ya que puede incluir condiciones adicionales.
- Caveat de cuantizacion: los resultados de benchmark corresponden al modelo base sin cuantizar; las versiones Q4_K_M y Q5_K_M pueden perder precision en tareas sensibles (OCR, conteo).
- Requiere fichero `mmproj` adicional para el soporte de vision; sin el, el modelo solo operara en modo texto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-30, por lo que no ha sido validado por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/LFM2.5-VL-450M-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-450M
- Linea upstream: https://huggingface.co/LiquidAI/LFM2.5-350M
- Repo iQuants (separado): https://huggingface.co/ggufvault/LFM2.5-VL-450M-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
