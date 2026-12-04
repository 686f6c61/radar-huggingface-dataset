# engenho-ai/KuroCortex-8B

## Resumen

KuroCortex-8B es un modelo de lenguaje derivado de Qwen/Qwen2.5-7B-Instruct, desarrollado por Engenho AI (Brasil) bajo la dirección técnica de João Pedro Capel Ernandes de Melo, como núcleo de la "Linha Kuro". Está orientado a razonamiento lógico, planificación estratégica y orquestación de tareas, y se distribuye principalmente en formato GGUF cuantizado para ejecución local en GPUs de gama baja.

El modelo cuenta con 8.190.735.360 parámetros totales (según los pesos safetensors publicados) y hereda la arquitectura transformer decoder-only de Qwen2.5-7B-Instruct, con licencia Apache 2.0. Soporta portugués (incluido pt-BR), inglés y español, y está etiquetado para text-generation, conversación y razonamiento.

Su relevancia práctica reside en la distribución optimizada para hardware modesto: la versión oficial Q4_K_M ocupa unos 4,68 GB y está pensada para GPUs de 8 GB de VRAM, en particular la AMD Radeon RX 580 mediante Vulkan en llama.cpp, LM Studio, KoboldCpp u Ollama. Es, por tanto, una opción de despliegue local en castellano/portugués para tareas de agente y planificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-7B-Instruct) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (version oficial, 4,68 GB); safetensors en el repo |
| Idiomas soportados | pt (pt-BR), en, es |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de su base Qwen2.5-7B-Instruct, un transformer decoder-only con atencion causal. El modelo declara 8.190.735.360 parametros en safetensors, ligeramente por encima de los 7B nominales del modelo base, lo que sugiere un ajuste fino con posibles modificaciones de cabecera o embeddings, aunque el autor no lo especifica.

Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o SFT. La model card se centra en el uso previsto (razonamiento, planificacion y orquestacion) y en las versiones GGUF optimizadas, sin aportar detalles sobre el proceso de entrenamiento ni innovaciones tecnicas adicionales (no se mencionan decodificacion especulativa, atencion lineal ni modos de pensamiento explicitos).

## Capacidades

- Generacion de texto conversacional multi-turno en portugues, ingles y espanol.
- Razonamiento logico y planificacion estrategica de tareas, segun el uso declarado por el autor.
- Orquestacion de tareas y descomposicion de problemas en pasos (multi-step reasoning), orientada a flujos de agente.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades multilingues limitadas a pt, en y es.
- Capacidades de vision, audio o modo thinking explicito: no disponibles.
- Ejecucion local en CPU/GPU mediante GGUF (llama.cpp, Ollama, LM Studio, KoboldCpp).

## Casos de uso

- Orquestacion de agentes locales: el modelo puede actuar como planificador que descompone una tarea en subtareas y las delega a herramientas o submodelos, gracias a su orientacion declarada a orquestacion y reasoning.
- Asistente conversacional en portugues de Brasil: adecuado para atencion al cliente o soporte interno en pt-BR, uno de sus idiomas principales.
- Despliegue en hardware de gama baja: con Q4_K_M (~4,7 GB) cabe en una GPU de 8 GB como la RX 580 via Vulkan, lo que permite prototipos de IA generativa en equipos de escritorio sin GPU de datacenter.
- Razonamiento y planificacion en entornos con requisitos de privacidad: al ejecutarse localmente con llama.cpp u Ollama, los datos no salen del equipo, util para sectores regulados.
- Generacion de documentacion tecnica y resumenes en espanol e ingles: su cobertura trilingue permite redactar y traducir contenido entre pt, en y es.
- Automatizacion de pipelines internos: integrable via API compatible con endpoints (tag endpoints_compatible) para tareas de clasificacion, extraccion o generacion de borradores en flujos de trabajo.
- Educacion y experimentacion: modelo ligero y de licencia permisiva para investigacion sobre razonamiento y agentes en entornos academicos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~4,7 GB para la cuantizacion oficial Q4_K_M; el repo completo en safetensors ocupa 21,4 GB (requiere ~16-24 GB para carga en precision original).
- GPU objetivo declarada: AMD Radeon RX 580 8 GB (Polaris) mediante Vulkan en llama.cpp con `-ngl 99`.
- Cabe en GPUs de consumo de 8 GB o mas (NVIDIA, AMD e Intel segun el autor); en precision completa requiere GPU de 24 GB o superior (p. ej. RTX 3090/4090, A100).
- Opciones de despliegue: llama.cpp (backend Vulkan recomendado para AMD Polaris), Ollama, LM Studio, KoboldCpp; el tag endpoints_compatible sugiere compatibilidad con APIs de tipo endpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| KuroCortex-8B | 8.190.735.360 | no disponible | Apache 2.0 | safetensors, GGUF | Ajuste de Qwen2.5-7B-Instruct orientado a razonamiento y orquestacion; optimizado para 8 GB VRAM |
| Qwen2.5-7B-Instruct | ~7,6B | 32.768 tokens (segun documentacion publica de Qwen) | Apache 2.0 | safetensors, GGUF | Modelo base; contexto y benchmarks publicados por el autor original |
| Llama 3.1 8B Instruct | ~8B | 128.000 tokens (segun documentacion publica de Meta) | Llama 3.1 Community License | safetensors, GGUF | Alternativa de tamano similar con contexto amplio y licencia con restricciones |

Los datos de contexto y licencia de los modelos comparados provienen de su documentacion publica; no se dispone de comparaciones de rendimiento con KuroCortex-8B en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo, toxicidad o alucinacion para este ajuste concreto.
- Riesgo de alucinacion inherente a los modelos de 7-8B, especialmente en tareas de razonamiento complejo o datos factuales.
- La longitud de contexto no esta documentada; conviene verificar el limite real antes de usarlo en conversaciones largas.
- Cobertura limitada a pt, en y es; el rendimiento en otros idiomas no esta garantizado.
- El autor no documenta el proceso de entrenamiento, el dataset ni si hubo alineacion (RLHF/DPO), lo que dificulta evaluar su calidad frente al modelo base.
- La licencia Apache 2.0 es permisiva para uso comercial, pero al derivar de Qwen2.5-7B-Instruct conviene revisar las condiciones del modelo base.
- La cuantizacion Q4_K_M introduce perdida de precision respecto a los pesos originales; para tareas sensibles se recomienda validar con cuantizaciones mayores o pesos safetensors.
- Modelo con pocas descargas (568) y sin likes, lo que indica escasa validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/engenho-ai/KuroCortex-8B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
