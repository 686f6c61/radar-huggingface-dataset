# ggufvault/OmniCoder-9B-i1-GGUF

## Resumen

OmniCoder-9B-i1-GGUF es una distribucion cuantizada en formato GGUF del modelo multimodal Tesslate/OmniCoder-9B, generada por ggufvault mediante llama.cpp con calibracion iMatrix. El modelo base es un modelo de generacion imagen-texto de 9,41 B de parametros (8.953.803.264 en los metadatos del Hub) derivado de la linea Qwen3.5 (Qwen/Qwen3.5-9B) y afinado con SFT para tareas de codigo y agentes. Esta version concreta ofrece cuantizaciones IQ4_NL, IQ4_XS e IQ3_M protegidas por tensor, pensadas para ejecucion local.

La relevancia de esta ficha radica en que empaqueta un modelo de codigo con vision en pesos de baja precision que caben en GPU de consumo, con soporte de mmproj para el codificador visual y plantilla de chat ChatML compatible con modo de razonamiento y tool calling. El repositorio ocupa 18,4 GB e incluye los archivos GGUF de las distintas cuantizaciones junto con el proyector multimodal.

El modelo esta publicado bajo licencia Apache 2.0, con fecha de creacion el 15 de diciembre de 2026 y ultima actualizacion el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector de vision) |
| Parametros totales | 9,41 B (8.953.803.264 segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (edicion i1-GGUF con iMatrix; los K-quants estaticos Q8_0, Q6_K, Q5_K_M y Q4_K_M estan en un repositorio aparte) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) con archivo mmproj para vision |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer multimodal que procesa texto e imagenes mediante tokens especiales de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) y tambien admite video (`<|video_pad|>`). El pipeline declarado en el Hub es `image-text-to-text`. La plantilla Jinja2 embebida en el GGUF gestiona contenido multimodal y llamadas a herramientas mediante el bloque `<tools>` y `<tool_call>`, y esta preparada para modo de razonamiento (etiquetas think) con tokens EOS `<|im_end|>` e `<|im_start|>`.

El modelo original Tesslate/OmniCoder-9B procede de Qwen/Qwen3.5-9B y fue afinado con SFT orientado a codigo y agentes. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion de ggufvault se realizo con llama.cpp y un perfil iMatrix con proteccion por tensor (`sota_protect`), calibrado sobre un corpus hibrido `bartowski_v6` que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40`, `--chunk 512` (aproximadamente 20.480 tokens de calibracion).

## Capacidades

- Generacion de texto y razonamiento en cadena con modo de pensamiento (etiquetas think) en la plantilla ChatML.
- Generacion y comprension de codigo, heredada del afinado SFT de OmniCoder sobre base Qwen3.5.
- Resolucion de problemas matematicos (el modelo base reporta resultados en AIME 2025).
- Comprension de imagenes mediante el proyector multimodal mmproj, con tokens de imagen en la plantilla.
- Entrada de video a nivel de plantilla (tokens `<|video_pad|>`), aunque no se detalla la capacidad efectiva.
- Soporte de tool calling y function calling con el formato `<tools>` / `<tool_call>`.
- Uso en flujos de agente y razonamiento multi-paso.
- Capacidad conversacional multi-turno.
- Capacidad multilingue limitada: el campo de idiomas solo declara ingles.

## Casos de uso

- Asistente de programacion local: ejecutado con llama.cpp u Ollama en una estacion de trabajo, el modelo completa codigo y responde preguntas tecnicas sin salida a la nube, aprovechando las cuantizaciones IQ4 para reducir la huella de VRAM.
- Revision de capturas de pantalla y diagramas de arquitectura: al ser un modelo image-text-to-text con mmproj, puede describir una captura de error o un diagrama y proponer cambios de codigo a partir de ella.
- Agente con herramientas en pipelines de CI/CD: el formato `<tool_call>` permite invocar funciones como ejecutar tests, leer archivos o consultar APIs dentro de un bucle de agente.
- Automatizacion de atencion al cliente tecnica: conversaciones multi-turno con plantilla ChatML y modo de pensamiento para diagnosticos paso a paso.
- Generacion de tests y documentacion a partir de fragmentos de codigo, con la cuantizacion IQ4_NL como compromiso entre calidad y tamano.
- Prototipado de aplicaciones multimodales en entornos sin GPU de datacenter: al existir variantes IQ3_M e IQ4_XS, el modelo puede desplegarse en portatiles y equipos de escritorio.
- Evaluacion comparativa de cuantizaciones: el repositorio permite medir la degradacion de IQ3_M frente a IQ4_XS e IQ4_NL sobre el mismo modelo base.

## Benchmarks y rendimiento

Los unicos resultados disponibles son los reportados por el modelo base Tesslate/OmniCoder-9B y copiados en esta model card. No hay mediciones especificas de las cuantizaciones GGUF de este repositorio.

| Benchmark | Resultado (modelo base) |
|---|---:|
| AIME 2025 (pass@1) | 83,8 |
| AIME 2025 (pass@3) | 86,4 |
| AIME 2025 (pass@5) | 90 |
| AIME 2025 (Pass Rate) | 28,1 |

No se han publicado resultados de benchmarks de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 18,4 GB, pero cada archivo GGUF se carga de forma independiente; con IQ4_NL o IQ4_XS el peso ronda los 5-6 GB y con IQ3_M baja de unos 5 GB, a lo que hay que sumar la cache KV y el proyector mmproj para vision.
- GPU recomendadas: GPU de 8-12 GB de VRAM para IQ4_NL e IQ4_XS; 16 GB o mas para margen con contexto largo y vision activa.
- Compatibilidad con GPU de consumo: si, cabe en RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090 con las cuantizaciones IQ4 e IQ3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card; el repositorio se marca como compatible con endpoints.
- Throughput y latencia: no disponible en la informacion proporcionada.
- Para vision es necesario cargar el archivo mmproj junto con el GGUF; sin el, el modelo funciona solo con texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/OmniCoder-9B-i1-GGUF (este) | 9,41 B | no disponible | apache-2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) + mmproj | Cuantizacion iMatrix de OmniCoder-9B, multimodal |
| ggufvault/OmniCoder-9B-GGUF | 9,41 B | no disponible | apache-2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | K-quants estaticos del mismo modelo base |
| Tesslate/OmniCoder-9B | 9,41 B | no disponible | apache-2.0 | safetensors (transformers) | Modelo original sin cuantizar |
| Qwen/Qwen3.5-9B | no disponible | no disponible | no disponible | no disponible | Modelo de linea Qwen3.5 del que deriva OmniCoder |

## Limitaciones y advertencias

- El campo de idiomas solo declara ingles; el rendimiento en castellano no esta garantizado.
- No se ha publicado la longitud de contexto del modelo en la informacion disponible, por lo que no se puede planificar el tamano de la ventana sin consultar el modelo base.
- Las cuantizaciones IQ3_M e IQ4_XS introducen perdida de precision respecto al modelo original; para codigo y matematicas conviene validar con evaluaciones propias.
- Existe riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en respuestas de codigo no verificadas.
- La licencia apache-2.0 permite uso comercial, pero debe revisarse tambien la licencia del modelo base Tesslate/OmniCoder-9B y de Qwen/Qwen3.5-9B, no detalladas aqui.
- La vision depende de cargar correctamente el mmproj; no se especifica la resolucion maxima de imagen soportada.
- El repositorio muestra 0 likes y unas 2.904 descargas en el momento de la consulta; es una cuantizacion de terceros, no oficial del autor del modelo base.
- No se han publicado mediciones de calidad de las propias cuantizaciones frente al modelo en precision completa.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/OmniCoder-9B-i1-GGUF
- Modelo base: https://huggingface.co/Tesslate/OmniCoder-9B
- Variante con K-quants estaticos: https://huggingface.co/ggufvault/OmniCoder-9B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Linea Qwen3.5: https://huggingface.co/Qwen/Qwen3.5-9B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Assets de marca de ggufvault: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
