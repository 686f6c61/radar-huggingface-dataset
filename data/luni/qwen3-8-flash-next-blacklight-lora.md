# Luni/Qwen3.8-Flash-Next-Blacklight-LoRA

## Resumen

Blacklight es un ajuste fino (LoRA) de escritura creativa y roleplay sobre el modelo base Qwen/Qwen3.8-Flash-Next, desarrollado por el usuario Luni como proyecto personal. El objetivo declarado es mejorar la prosa y la disciplina de personaje (ritmo humano, dialogo natural, punto de vista estricto) sin degradar las capacidades de razonamiento, tool calling y memoria de contexto largo del modelo base. El entrenamiento se realizo integramente en una unica RTX 5090.

El modelo base es un MoE de 125B parametros totales con 6B activos y 256k de contexto. Blacklight se distribuye como adaptador LoRA de tronco (~578 MiB) junto con un vector de control de rechazo ortogonal (L17-42) y un perfil calibrado de enrutamiento de expertos para Basalt. El repositorio ocupa 0,6 GB.

Es relevante ahora porque propone un enfoque de ajuste ligero para roleplay y ficcion interactiva orientado a entornos locales de consumo, evitando el sobreajuste de pesos que degrada el razonamiento en otros ajustes comunitarios. El soporte de imagen-texto indicado en el pipeline procede del modelo base multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer) heredada del base; se distribuye como LoRA de tronco |
| Parametros totales | 125B (modelo base); adaptador LoRA ~578 MiB |
| Parametros activos | 6B (modelo base) |
| Longitud de contexto | 256k tokens (262144) |
| Tipos de cuantizacion | BF16 (repo mergeado), NVFP4-DQ8 (.basalt), GGUF (vector) |
| Idiomas soportados | en, de |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador), gguf (vector de control), .prof (perfil Basalt), .basalt (pack) |

## Arquitectura y entrenamiento

Blacklight es un LoRA aplicado sobre el tronco de Qwen3.8-Flash-Next, un MoE de 125B parametros con 6B activos. El autor indica que no se tocan los expertos enrutados, de modo que la inteligencia base y el razonamiento se preservan. Se incorpora ademas un vector de control de rechazo ortogonal denominado Heretic L17-42, aplicado en las capas 17 a 42 en modo proyecto, que actua como control de rechazo sin abliteracion destructiva.

El entrenamiento se realizo sobre ficcion humana curada, roleplay multi-turno 1-a-1, ficcion interactiva con estado y escenas en aleman (forma "du"). Incluye entrenamiento de contexto largo para mantener coherencia en historiales extensos de SillyTavern hasta 256k tokens. Se conserva el modo de razonamiento con etiquetas think, con niveles de esfuerzo none, low, medium y high. El autor no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto creativo y narrativo en ingles y aleman.
- Escritura de ficcion y roleplay con disciplina de punto de vista y de personaje.
- Escenas multijugador/multipersonaje sin intercambio de rasgos ni bucles.
- Razonamiento conmutable por niveles de esfuerzo (none, low, medium, high).
- Tool calling / function calling heredado del modelo base.
- Memoria de contexto largo coherente hasta 256k tokens.
- Capacidad multimodal imagen-texto heredada del base (pipeline image-text-to-text).
- Modo conversacional con personajes y ficcion interactiva con estado.

## Casos de uso

- Roleplay interactivo en SillyTavern: el modelo mantiene historiales de hasta 256k tokens, lo que permite conversaciones extensas con memoria de contexto sin perder coherencia entre turnos.
- Escritura creativa de ficcion a gran escala: el ajuste prioriza ritmo humano y dialogo natural, adecuado para novelas por entregas o guiones narrativos.
- Ficcion interactiva con estado: soporta escenas multijugador y mecánicas de juego de rol con seguimiento de estado entre turnos.
- Asistente de escritura en aleman: entrenado con escenas en forma "du", util para narrativa informal en aleman.
- Generacion de guiones de juego de rol (Game Master): los niveles medium/high de razonamiento permiten tramas complejas.
- Prototipado de bots conversacionales de personaje local: desplegado en Basalt sobre GPU de 24-32 GB con 64-128 GB de RAM a 150-180 tok/s.
- Herramientas con function calling en escenarios de ficcion: mantiene el tool calling del base para integrar acciones estructuradas en la narrativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas de velocidad local: 150-180 tok/s en Basalt sobre una GPU de consumo de 24-32 GB con 64-128 GB de RAM.

## Requisitos de hardware

- El adaptador LoRA (~578 MiB) puede entrenarse y fusionarse en una unica RTX 5090 segun el autor.
- Para el modelo base completo (125B/6B activos) en BF16 el merge ocupa ~250 GB, fuera de GPU de consumo.
- El pack NVFP4-DQ8 (.basalt) ocupa 124 GB y esta pensado para servirse a 150-180 tok/s en una GPU de 24-32 GB + 64-128 GB de RAM.
- Opciones de despliegue: Basalt (motor principal segun la model card), GGUF y EXL3/MLX tras convertir el BF16 mergeado.
- El vector GGUF de control se aplica en capas 17-42 en modo proyecto con escala 1.0.
- Latencia y throughput: 150-180 tok/s reportados por el autor en la configuracion Basalt indicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Blacklight LoRA (este) | 125B MoE (6B activos) | 256k | LoRA roleplay/ficcion | apache-2.0 | LoRA/GGUF/.basalt en HF |
| Qwen3.8-Flash-Next (base) | 125B MoE (6B activos) | 256k | Base generalista | no disponible en la informacion | HF |
| Abliteraciones comunitarias | variado | variado | eliminacion de rechazo | variable | comunidad HF |

La comparativa con otros ajustes de roleplay concretos no esta disponible en la informacion proporcionada; el autor menciona genericamente otras "RP tunes" comunitarias que sobreajustan pesos o aplican abliteracion directa, pero sin datos numericos.

## Limitaciones y advertencias

- Modelo orientado a contenido "uncensored": el vector de rechazo reducido puede generar contenido sensible o no apropiado para produccion.
- Riesgo de alucinacion presente como en cualquier LLM; el roleplay y la prosa libre no garantizan fidelidad factual.
- Idiomas limitados a ingles y aleman; no hay soporte declarado de castellano.
- El LoRA se distribuye sin pesos completos: requiere fusionar con el modelo base, lo que exige infraestructura considerable.
- Documentacion escasa: no se detallan tokens de entrenamiento, composicion del dataset ni evaluaciones formales.
- El recuento de parametros no esta verificado y el tamano del repo (0,6 GB) corresponde solo al adaptador, no al modelo completo.
- La licencia apache-2.0 aplica al adaptador; conviene verificar las condiciones del modelo base Qwen3.8-Flash-Next para uso comercial.
- Es un proyecto personal sin garantia de mantenimiento ni soporte.

## Enlaces

- Adaptador LoRA en Hugging Face: https://huggingface.co/Luni/Qwen3.8-Flash-Next-Blacklight-LoRA
- Repositorio Basalt (mencionado): Luni/Qwen3.8-Flash-Next-Blacklight-Basalt
- Repo mergeado BF16 (mencionado): Luni/Qwen3.8-Flash-Next-Blacklight
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Los resultados de busqueda web devueltos (Lunii) no guardan relacion con este modelo y se descartan.
