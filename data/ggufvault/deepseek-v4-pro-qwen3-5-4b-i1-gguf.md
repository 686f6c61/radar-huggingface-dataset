# ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-i1-GGUF

## Resumen

`ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-i1-GGUF` es la edicion cuantizada en formato GGUF del modelo `Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B`, un modelo de generacion de texto de aproximadamente 4,66 mil millones de parametros construido sobre la arquitectura `Qwen3_5ForConditionalGeneration`. La lineage declarada por el editor es `unsloth/Qwen3.5-4B`, sobre la que el autor original aplico tecnicas de destilacion y ajuste supervisado (SFT) orientadas a razonamiento, matematicas y STEM, con soporte adicional de Multi-Token Prediction (MTP) en el modelo base.

El repositorio lo publica ggufvault, un editor especializado en cuantizaciones GGUF, y su valor reside en ofrecer una version compacta (repo de 2,8 GB) lista para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI. Usa cuantizacion no lineal `IQ4_XS` con matriz de importancia (imatrix) calibrada sobre un corpus hibrido de chat, uso de herramientas, codigo y cadena de pensamiento, lo que reduce el espacio de memoria a cambio de una perdida controlada de calidad frente al modelo original en safetensors.

Es relevante ahora porque industria y comunidad buscan alternativas de 4B a 5B parametros capaces de razonar en local con licencia Apache 2.0, y esta cuantizacion concreta permite desplegar ese perfil en GPU de consumo o incluso CPU con aceleracion, sin coste de licencia ni dependencia de API.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Qwen3_5ForConditionalGeneration`) con Multi-Token Prediction (MTP) en el modelo base |
| Parametros totales | 4,66 B en model card; 4.326.350.848 (4,33 B) en metadatos del Hub para los pesos completos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `IQ4_XS` (iMatrix, perfil tensor-protected `kaggle_27b_q8`, corpus de calibracion `bartowski_v6`) |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion con llama.cpp); el modelo base existe como safetensors |
| Tamano del repositorio | 2,8 GB |
| Plantilla de chat | ChatML estilo Qwen, compatible con modo thinking, con integracion de herramientas (`--jinja`) |
| Tokens EOS / stop | `<|im_end|>`, `<|im_start|>` |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Qwen3.5 (`Qwen3_5ForConditionalGeneration`), un transformer decoder-only con mecanismo de Multi-Token Prediction (MTP) que permite predecir varios tokens futuros en un solo paso y acelerar la generacion. Sobre `unsloth/Qwen3.5-4B` se ha aplicado un proceso combinado de destilacion desde DeepSeek y ajuste supervisado con foco en razonamiento, matematicas y STEM. La model card de la cuantizacion no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo RLHF o DPO; esos datos no estan disponibles.

La cuantizacion `IQ4_XS` se construyo con llama.cpp y una matriz de importancia (imatrix) calibrada sobre un corpus hibrido denominado GGUFVault v6, formado por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Este corpus mezcla chat multi-turno, tool calling, matemáticas con cadena de pensamiento y fragmentos de codigo, con el objetivo de preservar la calidad en esos dominios tras la cuantizacion. Los tensores de salida y de embedding se mantienen en `Q8_0` para limitar la degradacion.

## Capacidades

- Generacion de texto conversacional multilingue (ingles y chino) en modo chat multi-turno.
- Razonamiento explicito con modo thinking, activable mediante la plantilla ChatML de Qwen.
- Razonamiento matematico y de ciencias (STEM) reforzado por el ajuste supervisado del modelo base.
- Generacion y asistencia en codigo, con datos de entrenamiento de instrucciones de Python.
- Soporte de tool calling y function calling via etiquetas `<tool_call>` y bloque `<tools>` en el prompt.
- Capacidad multimodal de imagen y texto en la arquitectura base (pipeline tag `image-text-to-text`, tokens `<|vision_start|>`, `<|image_pad|>` y `<|vision_end|>` en la plantilla); no hay informacion de si la cuantizacion GGUF incorpora los pesos de vision.
- Multi-Token Prediction heredada del modelo base para reducir pasos de decodificacion.
- Compatibilidad con harnesses de agentes que usen el formato ChatML y el bloque de herramientas de Qwen.

## Casos de uso

- Asistente local para desarrollo: el modelo, con modo thinking y tool calling, puede mantener conversaciones tecnicas y consultar APIs o ejecutar funciones en IDE integrados (por ejemplo via Ollama) sin salir de la maquina y sin coste por token.
- Generacion de codigo en pipelines CI/CD: su soporte de `<tool_call>` permite conectar el modelo con herramientas como linters o ejecutores de tests para correccion automatica de PR o relleno de documentacion.
- Tutorizacion de matematicas y STEM: el ajuste SFT sobre gsm8k y datos de reasoning lo hace apto para explicar problemas paso a paso en plataformas de e-learning con desactivacion del modo thinking cuando se quiere una respuesta directa.
- Chatbot de atencion al cliente bilingue (ingles y chino): su plantilla ChatML y compatibilidad con `--jinja` permiten desplegarlo detras de Open WebUI o LM Studio para agentes conversacionales con integracion de herramientas de consulta.
- Automatizacion de tareas sobre documentos: puede resumir, extraer entidades y reescribir textos en entornos de maximo privacidad (sanidad, legal, administracion) donde los modelos en la nube no son admisibles.
- Prototipado de agentes con multiples pasos: la combinacion de MTP y tool calling reduce el coste de iteracion en bucles de planificacion-ejecucion locales, util en pruebas de laboratorio con GPU de consumo.
- Experimentacion academica con tecnicas de cuantizacion: al ser un GGUF publicado con detalle del corpus de calibracion (`bartowski_v6`), sirve de referencia reproducible para estudiar el impacto de `IQ4_XS` frente a `Q4_K_M` y `Q8_0`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks especificos de esta cuantizacion en la informacion disponible. La model card enlaza una figura de resultados del modelo base copiada de `unsloth/Qwen3.5-4B` (`qwen3.5_small_size_score.png`), sin valores numericos textuales extraidos. Tampoco se indican metricas propias de la cuantizacion (perplejidad, KL divergence frente a `Q8_0` o al safetensors original).

## Requisitos de hardware

- VRAM estimada para inferencia en `IQ4_XS` 4 bits: aproximadamente 3 GB a 4 GB para pesos, mas 1 a 2 GB adicionales para cache KV segun longitud de contexto; margen razonable de 6 a 8 GB totales.
- Cabe con holgura en GPUs de consumo: RTX 3060 8 GB, RTX 4060 8 GB, RTX 4070 12 GB, RTX 4090 24 GB; tambien en Apple Silicon con 8 GB de memoria unificada o superior.
- GPU de datacenter (A100, H100, L40S) sobradas para este tamano, utiles solo si se necesita alto throughput en lote.
- Despliegue recomendado: llama.cpp (con soporte iMatrix), Ollama, LM Studio, Jan y Open WebUI, segun los tags de la model card. vLLM y TGI no aparecen como destinos declarados para estos ficheros GGUF.
- Latencia y throughput: no se publican medidas concretas; por el tamano de 4B en 4 bits y el MTP del modelo base cabe esperar generacion en tiempo real en GPUs de consumo, pero se trata de una estimacion no documentada.
- Tambien es viable ejecucion parcial en CPU con llama.cpp a velocidad de lectores de token, util para pruebas sin GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| `ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-i1-GGUF` (este) | 4,66 B | No disponible | Apache 2.0 | GGUF IQ4_XS | Cuantizacion iMatrix con Q8_0 en salida/embedding; calibrada para chat, tool, codigo y CoT |
| `ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-GGUF` | 4,66 B | No disponible | Apache 2.0 | GGUF Q4_K_M, Q5_K_M, Q6_K, Q8_0 | Mismo modelo base con k-quants estandar; mas simple, sin imatrix no lineal |
| `Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B` | 4,66 B | No disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar; mayor calidad pero mayor huella de memoria y requiere runtime con transformadores |
| `unsloth/Qwen3.5-4B` | No disponible | No disponible | No disponible | safetensors | Lineage upstream; base de entrenamiento antes de la destilacion desde DeepSeek |

No se dispone de comparacion de rendimiento numerica con alternativas como Qwen2.5-7B o Llama-3.1-8B en la informacion suministrada; cualquier cifra seria especulativa.

## Limitaciones y advertencias

- La cuantizacion `IQ4_XS` introduce perdida de precision: para tareas sensibles (matematicas avanzadas, codigo compilable) conviene contrastar con la version safetensors o con `Q8_0`.
- El modelo solo declara ingles y chino; su calidad en castellano no esta documentada y no deberia asumirse.
- El modo thinking consume muchos tokens antes de dar la respuesta; en produccion conviene desactivarlo o limitar el presupuesto de generacion.
- El soporte multimodal (imagen y video) aparece en la plantilla ChatML, pero no esta confirmado que los pesos de vision esten integrados en el GGUF; no usar como modelo visual sin validacion previa.
- Como modelo destilado de 4B, existe riesgo de alucinacion en preguntas factuales y de cobertura de conocimiento limitada frente a modelos mas grandes.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero conviene revisar la licencia de los datos de destilacion de DeepSeek declarados por el autor original.
- La licencia de la cuantizacion hereda la del base; el repositorio no declara restricciones adicionales.
- Los parametros totales difieren entre la model card (4,66 B) y los metadatos del Hub (4.326.350.848), probablemente por contar embeddings y/o pesos de vision de forma distinta.
- No hay informacion sobre longitud de contexto soportada, por lo que no debe planificarse para prompts largos sin validar empiricamente.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-i1-GGUF
- Cuantizaciones K-quants estandar: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-GGUF
- Modelo base: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B
- Lineage upstream: https://huggingface.co/unsloth/Qwen3.5-4B
- Perfil del editor: https://huggingface.co/ggufvault
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion `OpenHermes-2.5`: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset `gsm8k`: https://huggingface.co/datasets/openai/gsm8k
- Dataset `python_code_instructions_18k_alpaca`: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
- Figura de benchmarks del modelo base: https://qianwen-res.oss-accelerate-overseas.aliyuncs.com/Qwen3.5/Figures/qwen3.5_small_size_score.png
