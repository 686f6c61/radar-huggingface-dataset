# ggufvault/Affine-I-9B-i1-GGUF

## Resumen

Affine-I-9B-i1-GGUF es la edicion cuantizada en formato GGUF del modelo Affine-I-9B, publicada por ggufvault el 20 de diciembre de 2026. El modelo original lo desarrolla affine-sn120 y su linaje procede de XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, es decir, un destilado de la familia Qwen3.5 orientado a razonamiento, codigo y uso como agente. Esta variante concreta emplea cuantizacion no lineal de la familia IQ (concretamente IQ4_XS) generada con llama.cpp e iMatrix, pensada para ejecucion local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo resuelve el problema de desplegar un LLM de unos 9.000 millones de parametros en hardware modesto sin perder demasiada calidad en tareas de codigo, llamadas a herramientas y razonamiento multi-paso. La arquitectura es Qwen3_5ForConditionalGeneration, la misma del modelo base, y admite entrada multimodal (image-text-to-text) segun las etiquetas del Hub, aunque el pipeline declarado es text-generation.

Es relevante ahora porque combina tres tendencias de 2026: modelos destilados con capacidad de agente, cuantizaciones IQ con proteccion de tensores de salida y embeddings, y distribucion en GGUF lista para consumidores. El repo ocupa 6,1 GB y acumula 1.144 descargas en sus primeros dias, con licencia MIT que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer decoder-only, multimodal image-text-to-text segun etiquetas) |
| Parametros totales | 8.953.803.264 (metadatos Hub) / 9.410 millones declarados en la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (etiqueta long-context, sin cifra concreta) |
| Tipos de cuantizacion | IQ4_XS (edicion i1-GGUF con iMatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M en repo separado ggufvault/Affine-I-9B-GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (repo: 6,1 GB); libreria declarada transformers |

## Arquitectura y entrenamiento

La arquitectura es Qwen3_5ForConditionalGeneration, el bloque de generacion condicional de la familia Qwen3.5, que soporta entrada de texto e imagen mediante tokens especiales de vision y audio definidos en la plantilla Jinja embebida (`<|vision_start|>`, `<|image_pad|>`, `<|mimo_audio_start|>`). El modelo base Affine-I-9B desciende de XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, un destilado SFT de Qwen3.5-9B entrenado por XiaomiMiMo para tareas de codigo, ciberseguridad, automatizacion y uso de herramientas. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

La cuantizacion i1-GGUF se ha realizado con llama.cpp usando iMatrix y un perfil de proteccion de tensores (`kaggle_27b_q8`, corpus de referencia `bartowski_v6`). El corpus de calibracion es un mix hibrido de chat, tool calling, codigo y cadena de pensamiento compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los tensores de salida y de embedding se mantienen en Q8_0 para reducir degradacion. La plantilla de chat es ChatML con soporte de razonamiento (etiquetas think), de 3.915 caracteres, compatible con `--jinja`, y usa `<|im_end|>` y `<|im_start|>` como tokens de parada. Los valores por defecto de generacion son temperature=0.6, top_p=0.95 y top_k=20.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento con modo thinking (etiquetas think en la plantilla) y cadenas de pensamiento destiladas del modelo MiMo.
- Generacion y edicion de codigo, con enfasis en tareas de ingenieria de software (SWE Verified, SWE Pro).
- Tool calling y function calling mediante bloques `<tool_call>` con argumentos JSON.
- Uso como agente: razonamiento multi-paso, automatizacion y ejecucion en terminal (Terminal Bench, AutomationBench, Toolathlon).
- Capacidades de ciberseguridad evaluadas en MiMo Cyber.
- Entrada multimodal image-text-to-text segun etiquetas del Hub y tokens de vision/audio en la plantilla (no confirmado en el pipeline declarado, que es text-generation).
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de programacion local en IDE: el modelo puede integrarse via Ollama o LM Studio para autocompletado, refactorizacion y explicacion de codigo, aprovechando su entrenamiento en SWE Verified (61,1 avg@3) y su formato de pesos GGUF de 6,1 GB que cabe en GPU de consumo.
- Agente de automatizacion de terminal: con soporte de tool calling y un rendimiento de 37,1 avg@1 en Terminal Bench 2.1, puede ejecutar comandos, interpretar salidas y corregir errores en bucles multi-paso.
- Orquestacion de herramientas en pipelines internos: el bloque `<tool_call>` y la plantilla Jinja con `--jinja` permiten conectar el modelo a APIs REST, bases de datos o scripts mediante function calling en llama.cpp u Ollama.
- Atencion al cliente automatizada: la plantilla ChatML y el soporte conversacional permiten gestionar dialogos multi-turno; la ventana de contexto exacta no esta publicada, pero la etiqueta long-context sugiere contextos extendidos.
- Analisis de documentacion tecnica y QA sobre repositorios: combinando razonamiento y codigo, el modelo puede responder preguntas sobre bases de codigo o manuales tecnicos con temperature=0.6 y top_p=0.95 como ajustes recomendados.
- Evaluacion de seguridad y analisis de ciberseguridad: el linaje MiMo incluye entrenamiento en tareas de cyber (31,3 avg@3 en MiMo Cyber mini), util para triaje de alertas o analisis de configuraciones en entornos controlados.
- Prototipado de agentes de escritorio con entrada de imagen: si se confirma el soporte multimodal, el modelo puede procesar capturas de pantalla junto a texto para tareas de automatizacion visual (MiMo Visual Coding 64,0 avg@1 en el modelo base).

## Benchmarks y rendimiento

Los datos proceden de la model card y corresponden al modelo base MiMo-V2.6-Distill-Qwen-9B antes de la cuantizacion, copiados de XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B. No hay benchmarks especificos de la version IQ4_XS.

| Dominio | Benchmark | Metrica | Qwen3.5-9B | MiMo-V2.6-Distill-Qwen-9B (SFT) |
|---|---|---|---|---|
| Codigo | SWE Verified | avg@3 | 60,0 | 61,1 |
| Codigo | SWE Pro | avg@3 | 32,0 | 44,6 |
| Codigo | MiMo Code (mini) | avg@3 | 19,5 | 51,6 |
| Ciberseguridad | MiMo Cyber (mini) | avg@3 | 5,7 | 31,3 |
| General | AutomationBench v1.0.6 | avg@1 | 5,0 | 30,3 |
| General | Terminal Bench 2.1 | avg@1 | 27,0 | 37,1 |
| General | Toolathlon-Verified | avg@1 | 25,9 | 35,2 |
| General | OfficeQA | avg@1 | 9,0 | 19,5 |
| General | JobBench | avg@1 | 2,6 | 18,3 |
| General | MiMo General (mini) | avg@1 | 28,5 | 62,2 |
| Visual | MiMo Visual Coding (mini) | avg@1 | 61,7 | 64,0 |

## Requisitos de hardware

- VRAM estimada para IQ4_XS: aproximadamente 5,0-5,5 GB de pesos mas overhead de contexto (unos 0,5-1,5 GB segun longitud), en torno a 6-7 GB totales.
- GPU recomendadas: RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090; en datacenter, A10, L4, A100 y H100.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM con IQ4_XS; con cuantizaciones mayores del repo Q4_K_M o Q5_K_M se recomienda 10-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (mencionados en la model card); tambien compatible con vLLM y TGI si se dispone de version GGUF o safetensors del modelo base.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/Affine-I-9B-i1-GGUF | 8,95-9,41 B | no disponible | MIT | GGUF IQ4_XS | Esta ficha; cuantizacion iMatrix |
| ggufvault/Affine-I-9B-GGUF | 8,95-9,41 B | no disponible | MIT | GGUF Q8_0/Q6_K/Q5_K_M/Q4_K_M | K-quants estaticos del mismo base |
| affine-sn120/Affine-I-9B | ~9,41 B | no disponible | MIT (segun este repo) | safetensors | Modelo base sin cuantizar |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | ~9 B | no disponible | no disponible | no disponible | Origen del linaje; cifras de benchmark |
| Qwen3.5-9B | ~9 B | no disponible | no disponible | no disponible | Referencia de comparacion en la model card |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de seguridad; al ser un destilado de un modelo con capacidades de ciberseguridad, puede producir respuestas sensibles si no se aplican filtros.
- Riesgo de alucinacion inherente a modelos de 9 B en tareas de codigo y agentes; las cifras de benchmark son del modelo base sin cuantizar y la cuantizacion IQ4_XS introduce degradacion adicional no medida.
- No se especifica la longitud maxima de contexto real, solo la etiqueta long-context; conviene validar limites en produccion.
- Los idiomas soportados no estan documentados; no se garantiza rendimiento en castellano ni en idiomas distintos del ingles.
- La entrada multimodal solo aparece como etiqueta y como tokens en la plantilla; el pipeline declarado es text-generation, por lo que no se debe asumir soporte de vision operativo sin validacion.
- Licencia MIT, sin restricciones de uso comercial, pero se recomienda revisar la licencia del modelo base affine-sn120/Affine-I-9B y del origen XiaomiMiMo por si imponen condiciones adicionales.
- La funcion de chat requiere `--jinja` en llama.cpp para interpretar correctamente la plantilla y los tokens `<|im_end|>`/`<|im_start|>`.
- Los tensores de salida y embedding se mantienen en Q8_0, lo que reduce pero no elimina la perdida de calidad frente al modelo en safetensors.

## Enlaces

- Repo Hugging Face: https://huggingface.co/ggufvault/Affine-I-9B-i1-GGUF
- Repo de K-quants: https://huggingface.co/ggufvault/Affine-I-9B-GGUF
- Modelo base: https://huggingface.co/affine-sn120/Affine-I-9B
- Linaje upstream: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Organizacion ggufvault: https://huggingface.co/ggufvault
- Asset de marca: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
- llama.cpp: https://github.com/ggml-org/llama.cpp
