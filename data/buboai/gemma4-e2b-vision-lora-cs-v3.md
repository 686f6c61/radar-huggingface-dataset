# BuboAI/gemma4-e2b-vision-lora-cs-v3

## Resumen

BuboAI/gemma4-e2b-vision-lora-cs-v3 es un adaptador LoRA en FP16 publicado por BuboAI sobre el modelo base google/gemma-4-E2B-it. El adaptador se ha entrenado para dotar al modelo base de capacidades de tool calling con JSON-Schema de OpenAI, integración con Home Assistant (etiqueta `hyb5`), citas de RAG mediante el marcador `# KNOWLEDGE`, brevedad propia de modo voz y fluidez nativa en checo (cs) e inglés (en). El artefacto está orientado a ejecución en Apple Silicon, con soporte para MLX (mlx-swift-lm con LoRAContainer) y para CoreML Accelerate Neural Engine (ANE) mediante IOSurface.

El adaptador tiene un rango de 32, escala 0.4500 y no emplea rsLoRA. En el repositorio ocupa 2,9 GB, mientras que el adaptador unificado en FP16 ocupa 96,7 MB distribuidos en 410 tensores y 35 capas. El historial de entrenamiento reporta una pérdida de evaluación de 1.3863 en el paso 550, una prueba posterior al entrenamiento con 8 de 9 sondas superadas y un diagnóstico de salud de rango SVD clasificado como HEALTHY_MULTI_SUBSPACE (rango efectivo 13,67 sobre 32, top-1 del 39,4 %, norma de Frobenius de dW de 0.5197).

Su relevancia radica en que permite añadir de forma intercambiable en tiempo de ejecución capacidades de agentes, RAG y tool calling a un modelo pequeño (variante E2B) sin necesidad de reentrenar ni de cuantizar el modelo base, lo que reduce el coste de despliegue en dispositivos con memoria unificada. La etiqueta `vision` en el identificador sugiere soporte multimodal, aunque la model card no detalla la arquitectura ni los datos de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (modelo base google/gemma-4-E2B-it); arquitectura del base no detallada en la informacion disponible |
| Parametros totales | No disponible (adaptador LoRA de 96,7 MB en FP16, 410 tensores, 35 capas) |
| Parametros activos | No aplica (no es un MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador en FP16; no se documentan cuantizaciones del adaptador |
| Idiomas soportados | Checo (cs), ingles (en) segun tags de la model card; el campo de idiomas del repo figura como no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapters.safetensors + adapter_config.json); tambien lora_pack para CoreML ANE y subcarpeta lora_adapter/ para peft |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA, no de un modelo completo. Configuracion: rango `r=32`, `scale=0.4500`, `use_rslora=False`, en precision FP16. Se aplica sobre el modelo base google/gemma-4-E2B-it y se ha afinado sobre `BuboAI/bubo-vlm-sft-v3`. La model card indica que el adaptador esta disenado para ser intercambiable en tiempo de ejecucion, con tres rutas de carga: `mlx-swift-lm` (mediante LoRAContainer, leyendo adapters.safetensors y adapter_config.json en la raiz), `BuboCoreMLRunner` (lora_pack sobre IOSurface del ANE) y Hugging Face `peft` (subcarpeta lora_adapter/).

Las areas de ajuste documentadas son: tool calling con JSON-Schema de OpenAI, integracion con Home Assistant bajo la etiqueta `hyb5`, citas de RAG mediante el marcador `# KNOWLEDGE`, brevedad para modo voz y fluidez nativa en checo e ingles. No se especifican el numero de tokens de entrenamiento, la composicion del dataset de `bubo-vlm-sft-v3` ni si se empleo RLHF o DPO. La model card reporta un diagnostico SVD del adaptador con rango efectivo 13,67 sobre 32, top-1 del 39,4 % y norma de Frobenius 0.5197, clasificado como HEALTHY_MULTI_SUBSPACE, lo que indica que la actualizacion ocupa varios subespacios en lugar de concentrarse en una unica direccion.

## Capacidades

- Tool calling / function calling compatible con JSON-Schema de OpenAI.
- Integracion con Home Assistant (etiqueta `hyb5`) para automatizacion del hogar.
- Citas de fuentes en respuestas de RAG mediante el marcador `# KNOWLEDGE`.
- Modo voz con respuestas breves (Voice Mode brevity).
- Generacion de texto y conversacion en checo (cs) e ingles (en) con fluidez nativa.
- Capacidades de vision inferidas del nombre del modelo (`vision`); la model card no detalla la arquitectura multimodal ni las tareas concretas.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente en la informacion disponible.
- Razonamiento, matematicas y generacion de codigo: no documentados en la informacion disponible.

## Casos de uso

- Asistente de hogar con Home Assistant: el adaptador esta afinado especificamente para la etiqueta `hyb5` y ejecuta llamadas de herramienta en JSON-Schema, lo que permite automatizar rutinas domestico-mediante voz o texto en dispositivos Apple Silicon.
- Asistente de voz en Apple Silicon: el ajuste de Voice Mode brevity y el empaquetado CoreML ANE (lora_pack) permiten desplegar respuestas cortas y de baja latencia en Mac, iPhone o iPad.
- RAG con citacion obligatoria: el marcador `# KNOWLEDGE` fuerza al modelo a citar las fuentes recuperadas, util en bases de conocimiento corporativas o documentacion tecnica en checo e ingles.
- Automatizacion de agentes con herramientas: al soportar JSON-Schema de OpenAI, el modelo puede integrarse en pipelines de agentes que invocan APIs externas (calendario, correo, CRMs) sin reentrenar el base.
- Atencion al cliente en checo e ingles: el ajuste multilingue permite atender consultas en ambas lenguas manteniendo respuestas concisas y con trazabilidad de fuentes.
- Prototipado local en Mac: el adaptador de 96,7 MB se intercambia en tiempo de ejecucion sobre el base Gemma 4 E2B mediante mlx-swift-lm, ideal para desarrollo y pruebas sin GPU dedicada.
- Despliegue hibrido MLX/CoreML: el mismo artefacto se carga en runtime MLX o CoreML, lo que simplifica la portabilidad entre entornos de desarrollo y produccion en el ecosistema Apple.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Los unicos datos de evaluacion disponibles son:

| Metrica | Valor |
|---|---|
| Best eval loss | 1.3863 (step 550) |
| Post-train smoke eval | 8/9 probes superadas |
| SVD eff_rank | 13,67 / 32 |
| SVD top-1 | 39,4 % |
| SVD \|\|dW\|\|_F | 0.5197 |
| SVD health | HEALTHY_MULTI_SUBSPACE |

## Requisitos de hardware

- VRAM: no disponible de forma exacta; el adaptador FP16 ocupa 96,7 MB y los pesos del base Gemma 4 E2B it deben cargarse adicionalmente. El repositorio completo ocupa 2,9 GB.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4) con memoria unificada; el artefacto esta empaquetado para MLX y CoreML ANE. No se documenta soporte para GPU NVIDIA en la model card.
- Compatibilidad con GPU de consumo: disenado para Apple Silicon (Mac, iPhone/iPad con ANE); no se reporta compatibilidad directa con RTX consumer en la informacion disponible.
- Opciones de despliegue: `mlx-swift-lm` (LoRAContainer, raiz adapters.safetensors + adapter_config.json), `BuboCoreMLRunner` (lora_pack ANE), Hugging Face `peft` (subcarpeta lora_adapter/).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA de tool calling y RAG sobre Gemma 4 E2B para Apple Silicon).

## Limitaciones y advertencias

- Es un adaptador LoRA: requiere cargar obligatoriamente el modelo base google/gemma-4-E2B-it; no funciona de forma autonoma.
- Evaluacion limitada: solo se reporta eval loss en step 550, smoke eval 8/9 y metricas SVD; no hay benchmarks estandar publicados.
- Idiomas declarados explicitamente checo e ingles; otras lenguas no estan documentadas y el campo de idiomas del repo figura como no disponible.
- No se documentan sesgos, riesgos de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- La licencia del adaptador es apache-2.0, pero el uso debe respetar tambien la licencia del modelo base google/gemma-4-E2B-it.
- El campo `vision` del nombre no esta respaldado por documentacion tecnica de la model card; no conviene asumir capacidades multimodales hasta verificarlas.
- El adaptador no incluye configuracion de cuantizacion; su despliegue esta pensado para FP16 en runtimes MLX y CoreML.
- Sin uso comercial documentado del autor; verificar disponibilidad comercial frente a las condiciones del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BuboAI/gemma4-e2b-vision-lora-cs-v3
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Dataset SFT (referenciado en la model card): https://huggingface.co/BuboAI/bubo-vlm-sft-v3
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
