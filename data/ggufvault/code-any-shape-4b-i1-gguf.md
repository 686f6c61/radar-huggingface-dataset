# ggufvault/code-any-shape-4b-i1-GGUF

## Resumen

`ggufvault/code-any-shape-4b-i1-GGUF` es la version cuantizada en formato GGUF (perfil `IQ4_XS` con iMatrix) del modelo `Dyfcalid/code-any-shape-4b`, un modelo de 4.205.751.296 parametros (~4,54B segun la model card) especializado en generacion de codigo para modelado procedural 3D, CAD, Blender y sintesis de programas a partir de descripciones o imagenes. Su linaje arquitectonico procede de `Qwen/Qwen3.5-4B` y utiliza la arquitectura `Qwen3_5ForConditionalGeneration`, con plantilla de chat ChatML preparada para modo thinking y tool calling.

La relevancia de esta ficha radica en que ofrece una via de despliegue local de bajo coste (repo de 2,7 GB) para tareas de codigo geometrico y vision-lenguaje, ejecutable en llama.cpp, Ollama, LM Studio y Jan. El modelo base fue entrenado sobre el dataset `Dyfcalid/CAS-600K` y publicado bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales conocidas.

La cuantizacion ha sido realizada por `ggufvault` mediante llama.cpp con proteccion de tensores de salida y embeddings en `Q8_0`, calibrada con un corpus hibrido (chat, tool calling, code y chain-of-thought). El repo se creo el 20 de diciembre de 2026 y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, linaje Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 (metadatos Hub) / 4,54B (model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (iMatrix, perfil `kaggle_27b_q8`, proteccion Q8_0 en output/embedding); K-quants estandar disponibles en repo separado |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer multimodal con soporte de vision (imagenes y video, segun la plantilla Jinja embebida que incluye tokens `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>` y `<|vision_end|>`). El modelo esta orientado a generacion de codigo y sintesis de programas, con etiquetas especificas para modelado procedural, Blender, CAD y funciones geometricas (`geofunc`).

El entrenamiento del modelo base se realizo sobre el dataset `Dyfcalid/CAS-600K`, del cual no se dispone de detalles de composicion, numero de tokens ni si hubo fases de RLHF o DPO. La cuantizacion IQ4_XS se genero con llama.cpp usando iMatrix y un corpus de calibracion hibrido `bartowski_v6` que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, cubriendo chat multi-turno, tool calling, matematicas con chain-of-thought y fragmentos de codigo. La plantilla de chat ChatML (7.756 caracteres) esta embebida en el GGUF y es compatible con `--jinja`.

## Capacidades

- Generacion de codigo en el dominio de modelado 3D, CAD, Blender y modelado procedural.
- Sintesis de programas a partir de descripciones textuales o entradas visuales (image-to-3d, vision-language).
- Soporte de tool calling / function calling mediante plantilla ChatML con bloque `<tools>` y `<tool_call>`.
- Modo thinking (etiquetas think) preparado en la plantilla de chat.
- Capacidades multimodales de vision: la plantilla admite imagenes y videos en los mensajes (aunque el repo GGUF es de generacion de texto y el soporte real de vision en llama.cpp dependera del runtime).
- Conversacion multi-turno con system prompt.
- Capacidad multilingue limitada al ingles (`language: en`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Generacion de scripts de Blender: el modelo puede producir codigo Python para `bpy` a partir de una descripcion textual de la escena, acelerando la creacion de activos procedurales en pipelines de artistas tecnicos.
- Modelado CAD asistido por lenguaje natural: traduccion de especificaciones geometricas a codigo parametrico (OpenSCAD, scripts CAD) para prototipado rapido en ingenieria.
- Image-to-3D en herramientas locales: combinado con un runtime que soporte vision, permite generar representaciones 3D o scripts generadores a partir de una imagen de referencia, util en diseno de producto y videojuegos.
- Asistente de codigo en IDE local: integrado via Ollama o LM Studio como autocompletado y generacion de funciones para dominios de geometria computacional y graficos.
- Automatizacion de pipelines de sintesis de programas: el soporte de tool calling permite orquestar llamadas a funciones geometricas (`geofunc`) dentro de flujos de agentes para generar y validar modelos 3D.
- Educacion y prototipado en vision-lenguaje: entorno local sin coste de API para experimentar con modelos multimodales de 4B en tareas de descripcion de formas y generacion de codigo asociado.
- Despliegue en entornos sin conectividad: al ser GGUF de 2,7 GB, puede ejecutarse en portatiles y estaciones de trabajo sin GPU dedicada, útil para talleres o entornos air-gapped.

## Benchmarks y rendimiento

La model card incluye una imagen de benchmarks del modelo base `Qwen/Qwen3.5-4B` (figura `qwen3.5_small_size_score.png`), pero no se proporcionan valores numericos en texto. No se han publicado resultados de benchmarks en la informacion disponible para el modelo cuantizado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con cuantizacion IQ4_XS (repo de 2,7 GB), mas overhead de contexto KV.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas; tambien es viable en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; K-quants estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) disponibles en `ggufvault/code-any-shape-4b-GGUF`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/code-any-shape-4b-i1-GGUF | 4,2B / 4,54B | no disponible | Codigo 3D/CAD/Blender, vision-lenguaje | apache-2.0 | GGUF en HF |
| Dyfcalid/code-any-shape-4b | ~4,5B | no disponible | Modelo base sin cuantizar | apache-2.0 | HF (pesos completos) |
| Qwen/Qwen3.5-4B | ~4B | no disponible | Modelo generalista multimodal | no disponible | HF |
| ggufvault/code-any-shape-4b-GGUF | ~4,5B | no disponible | Mismo modelo con K-quants estandar | apache-2.0 | GGUF en HF |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al estar entrenado sobre un dataset especifico (`CAS-600K`) y solo en ingles, es probable que presente sesgos hacia dominios de codigo geometrico y carezca de cobertura en otros idiomas.
- Riesgo de alucinacion: presente como en cualquier modelo generativo de 4B; en generacion de codigo CAD/Blender puede producir APIs inexistentes o geometria no valida, por lo que requiere validacion en produccion.
- Limitaciones de contexto o idioma: solo ingles; longitud de contexto no documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `Dyfcalid/code-any-shape-4b` y del linaje `Qwen3.5-4B` (la model card indica apache-2.0 para el repo cuantizado).
- Caveats para produccion: el repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere baja validacion comunitaria; el soporte de vision en GGUF dependera del runtime (llama.cpp con soporte multimodal); la cuantizacion IQ4_XS introduce perdida de precision respecto al modelo base, especialmente en tareas de codigo estricto.
- El modelo esta orientado a generacion de texto en el pipeline declarado; las capacidades de imagen/video dependen de la plantilla y del runtime, no estan garantizadas en todos los motores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/code-any-shape-4b-i1-GGUF
- Modelo base: https://huggingface.co/Dyfcalid/code-any-shape-4b
- Dataset de entrenamiento: https://huggingface.co/datasets/Dyfcalid/CAS-600K
- Linaje Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante con K-quants estandar: https://huggingface.co/ggufvault/code-any-shape-4b-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
