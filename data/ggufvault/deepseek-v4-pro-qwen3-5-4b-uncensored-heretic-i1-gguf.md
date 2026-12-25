# ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic i1-GGUF es un repositorio de cuantizaciones GGUF de tipo `IQ*` (concretamente `IQ4_NL`, `IQ4_XS` e `IQ3_M`) generadas por el usuario `ggufvault` a partir del modelo base `xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic`. El modelo original pertenece a la estirpe `Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B`, una destilación de 4,54 B de parámetros con arquitectura `Qwen3_5ForConditionalGeneration`, orientada a razonamiento, matemáticas y generación de código.

El interés de este repositorio radica en que ofrece pesos comprimidos con calibración iMatrix (`bartowski_v6`), protegidos con tensores `Q8_0` en capas de salida y embeddings, listos para ejecutarse en `llama.cpp`, Ollama, LM Studio, Jan y Open WebUI. Con 4,54 B de parámetros, las cuantizaciones de 4 y 3 bits permiten desplegar un modelo con capacidad de razonamiento y tool calling en GPU de consumo y en CPU, lo que resulta relevante para equipos que buscan un modelo local sin dependencia de API.

La ficha describe tanto el modelo base como el artefacto cuantizado; debe advertirse que la nomenclatura "DeepSeek-V4-Pro" corresponde al identificador del modelo destilado distribuido por terceros, no a un lanzamiento oficial de DeepSeek, y que la etiqueta "UNCENSORED" implica una reducción deliberada de las capas de rechazo, con los riesgos de seguridad que ello conlleva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer, familia Qwen 3.5) |
| Parametros totales | 4,54 B segun model card; 4.326.350.848 segun metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (calibracion iMatrix); quants K estaticos Q8_0, Q6_K, Q5_K_M, Q4_K_M en el repo hermano `-GGUF` |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repositorio principal, para llama.cpp/Ollama/LM Studio); soporte transformers declarado en metadatos |

Otros datos tecnicos: libreria declarada `transformers`; plantilla de chat ChatML (Qwen / "thinking-ready") de 9.058 caracteres, compatible con `--jinja`; tokens de parada/EOS `<|im_end|>` y `<|im_start|>`; tamano del repositorio 8,1 GB; perfil de cuantizacion `sota_protect` con proteccion `Q8_0` en output/embedding; corpus de calibracion `bartowski_v6` (~20.480 tokens, `--chunks 40 --chunk 512`); pipeline `text-generation`; region `us`; endpoints compatibles declarados.

## Arquitectura y entrenamiento

El modelo base utiliza la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer de 4,54 B de parametros de la familia Qwen 3.5, adaptada para tareas de generacion de texto conversacional con soporte de plantilla ChatML y modo de razonamiento ("thinking"). La model card original, segun los tags del repositorio, indica una cadena de entrenamiento que combina destilacion (`distillation`, `deepseek`), ajuste supervisado (`sft`), posible prediccion multi-token (`mtp`), y destaca especializacion en matematicas (`math`), razonamiento (`reasoning`) y llamadas a herramientas. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

El artefacto cuantizado usa cuantizacion no lineal `IQ*` con calibracion iMatrix sobre el corpus `bartowski_v6`, compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con mezcla estratificada de chat multi-turno, llamadas a herramientas, cadena de pensamiento matematica y codigo. Los tensores de salida y embeddings se mantienen en `Q8_0` para reducir la degradacion de calidad.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento en modo "thinking" (etiquetas think) sobre problemas complejos.
- Matematicas y razonamiento de cadena de pensamiento, con `openai/gsm8k` en el corpus de calibracion.
- Generacion de codigo, con datos de `python_code_instructions_18k_alpaca` en la calibracion.
- Soporte de tool calling / function calling: la plantilla incluye bloque `<tools>` y salida `<tool_call>` con JSON `{name, arguments}`.
- Capacidad de agentes en multiples pasos mediante encadenamiento de llamadas a herramientas.
- Multilingue en en, zh, ko, ja, es, ru.
- Compatibilidad con motores `llama.cpp`, Ollama, LM Studio, Jan y Open WebUI, y con el flag `--jinja`.
- La plantilla embebida contempla marcadores de vision (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`); no obstante, no se documenta en esta ficha que el modelo cuantizado tenga capacidades reales de vision.

## Casos de uso

- Asistente de razonamiento local en estacion de trabajo: ejecutando la variante IQ4_NL en llama.cpp u Ollama, el modelo resuelve problemas matematicos paso a paso usando la cadena de pensamiento activada por la plantilla ChatML.
- Generacion de codigo en editores locales: integrado en LM Studio o Jan con el bloque `<tool_call>`, el modelo puede invocar herramientas de linting, ejecucion de tests o consulta de ficheros durante una sesion de programacion.
- Agentes de automatizacion con function calling: la plantilla con `<tools>` y `<tool_call>` permite construir agentes de multiples pasos que llaman a APIs internas (calendario, correo, bases de datos) en entornos sin acceso a Internet.
- Asistencia al cliente bilingue en espanol e ingles: la cobertura de seis idiomas permite gestionar conversaciones multi-turno en castellano en herramientas de chat con backend Olama, siempre que se controle el efecto de la etiqueta "UNCENSORED" sobre el filtrado de contenido sensible.
- Procesamiento de documentacion tecnica multilingue: el modelo puede traducir y resumir documentacion en zh, ja, ko y ru hacia espanol o ingles en pipelines internos con `llama.cpp` en servidor CPU.
- Prototipado rapido de aplicaciones conversacionales en un portatil: las variantes IQ3_M e IQ4_XS reducen el uso de RAM hasta niveles compatibles con 8-16 GB, permitiendo desplegar un asistente de chat experimental sin GPU dedicada.
- Evaluacion comparativa de cuantizaciones: el repositorio permite que investigadores comparen la degradacion de calidad entre IQ4_NL, IQ4_XS e IQ3_M frente a los quants K, usando un corpus de calibracion comun y reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (sin contexto adicional; el contexto no se especifica): IQ4_NL e IQ4_XS en torno a 2,5-3 GB de pesos; IQ3_M en torno a 2 GB. La huella completa con KV cache dependera de la longitud de contexto configurada.
- GPU recomendadas: cualquier GPU con al menos 4 a 6 GB de VRAM para IQ4_NL (RTX 3060, RTX 4060, RTX 2070, portatiles con GPU dedicada); RTX 4090, A100 o H100 sobredimensionadas para este tamano, utiles si se sirven muchas peticiones concurrentes.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM para las variantes IQ4; IQ3_M puede ejecutarse ademas con offload parcial o completo a CPU en 8-16 GB de RAM.
- Opciones de despliegue: llama.cpp (repositorio diseñado para ello), Ollama, LM Studio, Jan, Open WebUI; endpoints compatibles con API declarados en los metadatos.
- Latencia y throughput estimados: no disponibles; dependen del tamaño de contexto, del backend y de la GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF (este) | 4,54 B | no disponible | Apache-2.0 | Hugging Face (GGUF) | Cuantizacion IQ* calibrada con iMatrix |
| ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF | 4,54 B | no disponible | Apache-2.0 | Hugging Face (GGUF) | Quants K estaticos Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic | 4,54 B | no disponible | Apache-2.0 | Hugging Face (pesos base) | Modelo base del que se derivan las cuantizaciones |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B | no disponible | no disponible | no disponible | Hugging Face | Linaje original segun la model card |

## Limitaciones y advertencias

- El identificador "DeepSeek-V4-Pro" no corresponde a un lanzamiento oficial de DeepSeek; se trata de una destilacion de terceros, por lo que la atribucion comercial puede inducir a error.
- La etiqueta "UNCENSORED" y el sufijo "heretic" indican una reduccion deliberada de las salvaguardas de rechazo; el modelo puede producir contenido sensible o inapropiado y no deberia exponerse sin moderacion en aplicaciones publicas.
- Riesgo de alucinacion no evaluado: no hay datos publicados de benchmarks ni de tasas de alucinacion en la informacion disponible.
- La longitud de contexto no esta documentada en el repositorio; cualquier despliegue de produccion debe validar empiricamente el limite soportado y el impacto del KV cache en memoria.
- El soporte de vision se insinua en la plantilla Jinja pero no esta confirmado como capacidad efectiva del modelo cuantizado.
- La cuantizacion IQ3_M introduce mayor degradacion de calidad que IQ4_NL/IQ4_XS; para tareas matematicas o de codigo se recomienda IQ4.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe asumir la responsabilidad sobre el comportamiento del modelo sin filtros de seguridad.
- El repositorio tiene 0 likes y unas 3.474 descargas en el momento de crear la ficha; es un artefacto de terceros sin validacion externa publicada.

## Enlaces

- Repositorio principal: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Linaje original: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B
- Repositorio hermano con quants K estaticos: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Proyecto llama.cpp: https://github.com/ggml-org/llama.cpp
