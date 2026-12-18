# alphawolfdev/Sundance-26B-A4B-it-qat-DPO

## Resumen

Sundance-26B-A4B-it-qat-DPO es un ajuste fino (fine-tune) orientado a escritura creativa y roleplay, desarrollado por el usuario alphawolfdev. Se construye sobre el modelo base `alphawolfdev/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2`, una variante del modelo Gemma de 26B de parámetros con arquitectura MoE (A4B indica aproximadamente 4B de parámetros activos por token) y cuantización QAT (quantization-aware training) en formato Q4_0. El resultado es un modelo especializado en narrativa de época, con especial afinidad por escenarios del siglo XIX (frontera americana, western, salones, campamentos mineros), entrenado mediante DPO sobre el modelo base.

El modelo se presenta como bilingüe inglés-español y con capacidad de mantener razonamiento paso a paso (chain of thought) antes de generar la respuesta, lo que ayuda a mantener coherencia de personajes y detalles de escena en conversaciones multi-turno. Su relevancia radica en ser un ejemplo de fine-tuning especializado (roleplay narrativo y contenido para adultos) sobre una arquitectura MoE eficiente en cómputo, con versiones GGUF listas para ejecutar en GPUs de 16 GB mediante offload de capas MoE a CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4, variante A4B) |
| Parametros totales | 26B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | ~4B (según el sufijo A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QAT Q4_0; GGUF Q4_0 y Q4_0-Q8_0 |
| Idiomas soportados | inglés, español |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo principal), GGUF (versiones compactas) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma 4 en configuración MoE (mixture of experts) con aproximadamente 26B de parámetros totales y ~4B activos por token, entrenada con quantization-aware training (QAT) en Q4_0. El ajuste se realizó mediante DPO (Direct Preference Optimization) sobre el modelo base `gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2`, que a su vez es una variante "uncensored/heretic" del modelo Gemma 4 26B-A4B-it.

El entrenamiento de estilo narrativo combinó tres colecciones literarias de 4.000 muestras cada una: Timberline (literatura de frontera del siglo XIX en inglés y español), Penny (Irish Penny Journal del siglo XIX, prosa y folclore victoriano) y Nifty (literatura adulta en inglés y español). El modelo conserva la capacidad de chain of thought (etiquetas think), lo que le permite planificar motivaciones de personajes y mantener consistencia de escena antes de redactar la respuesta. No se dispone de datos sobre número total de tokens de entrenamiento, composición exacta del dataset ni detalles del proceso de RLHF/DPO.

## Capacidades

- Generación de texto narrativo y escritura creativa con voz de época (siglo XIX, frontera americana, western).
- Roleplay orientado a personajes, con mantenimiento de voz y consistencia en conversaciones multi-turno.
- Razonamiento paso a paso mediante chain of thought (etiquetas think) para planificar escenas y motivaciones.
- Bilingüe inglés y español, con diálogo y narración naturales en ambos idiomas.
- Temática adulta y contenido sin filtros (NSFW), orientado a audiencias mayores de 18 años.
- Adaptación a otros géneros narrativos: misterio, gótico, aventura, romance, ficción contemporánea o especulativa.
- No se documenta soporte explícito de tool calling, function calling ni uso como agente multi-paso.

## Casos de uso

- Roleplay conversacional de época: el modelo mantiene personajes y escenas del siglo XIX (salones, campamentos mineros, rutas de caravanas) en conversaciones multi-turno, gracias a su entrenamiento específico en literatura de frontera y su cadencia narrativa pausada.
- Escritura creativa asistida: generación de relatos, cartas, entradas de diario y diálogos con sabor decimonónico, aprovechando las colecciones Timberline y Penny del dataset de ajuste.
- Ficción para adultos: redacción de narrativa romántica o dramática con temas maduros sin rechazos rígidos, gracias al componente Nifty del entrenamiento.
- Generación de contenido bilingüe: producción de escenas y diálogos en inglés y español, útil para proyectos de localización narrativa o ficción bilingüe.
- Prototipado de personajes para juegos de rol o narrativos: definición y mantenimiento de voces de personaje con planificación previa mediante chain of thought.
- Experimentación en investigación sobre fine-tuning con DPO y QAT en arquitecturas MoE: el modelo sirve como caso de estudio de ajuste especializado sobre Gemma 4 26B-A4B con cuantización Q4_0.
- Despliegue local en GPU de consumo: mediante las versiones GGUF Q4_0 (~14,4 GB) y Q4_0-Q8_0 (~15,4 GB), ejecutables en GPUs de 16 GB con offload parcial de capas MoE a CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~14,4 GB para la versión GGUF Q4_0 y ~15,4 GB para Q4_0-Q8_0; el repo principal en safetensors ocupa 51,6 GB.
- GPUs recomendadas: no se especifican modelos concretos; el autor indica que las versiones compactas caben en GPUs de 16 GB.
- En GPU de 16 GB: añadir `--n-cpu-moe 3` (o `4`) en `llama-server` / `llama.cpp` para dejar ~1,2–1,6 GB de VRAM libre para contextos largos y conversaciones multi-turno, con pérdida de velocidad mínima.
- Opciones de despliegue: llama.cpp / llama-server (con soporte de offload MoE a CPU); no se documentan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.
- Ajustes de muestreo recomendados por el autor: `temp 1.0`, `top-k 64`, `top-p 0.95`, `min-p 0.05`, `repeat-penalty 1.05`, `repeat-last-n 64`; DRY sampling desactivado (0) cuando el chain of thought está activo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sundance-26B-A4B-it-qat-DPO | 26B totales / ~4B activos (MoE) | no disponible | Roleplay y narrativa de época, NSFW, EN/ES | no disponible | Hugging Face (repo + GGUF) |
| Modelo base: gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2 | 26B / ~4B activos | no disponible | Base uncensored sobre Gemma 4 | no disponible | Hugging Face |
| Gemma 4 26B-A4B-it (original) | 26B / ~4B activos | no disponible | Modelo instructivo general | no disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Contenido para adultos: el modelo fue entrenado parcialmente con literatura adulta y está marcado como `not-for-all-audiences`; requiere control de acceso y políticas de uso para mayores de 18 años.
- Riesgo de alucinación: como todo modelo generativo, puede inventar detalles históricos o de personajes; no se han publicado evaluaciones de fidelidad factual.
- Sesgos: el entrenamiento con literatura del siglo XIX puede reproducir estereotipos y lenguaje de época potencialmente ofensivo.
- Licencia no disponible: la ausencia de licencia explícita impide confirmar condiciones de uso comercial; debe verificarse antes de cualquier despliegue en producción.
- Recuento de parámetros no verificado: el tamaño de 26B proviene del nombre del modelo y no ha sido confirmado por el autor.
- Contexto desconocido: no se documenta la longitud máxima de contexto, lo que limita la planificación de despliegues con ventanas largas.
- Idioma: solo inglés y español; el rendimiento en otros idiomas no está garantizado.
- Especialización estrecha: el ajuste está orientado a narrativa y roleplay; su rendimiento en tareas técnicas, código o razonamiento matemático no está documentado.
- Modelo recién publicado: 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat-DPO
- Versión completa (según la model card): https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat-DPO-DPO
- Versiones GGUF (según la model card): https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat-DPO-DPO-DPO-GGUF
- Modelo base: https://huggingface.co/alphawolfdev/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2
