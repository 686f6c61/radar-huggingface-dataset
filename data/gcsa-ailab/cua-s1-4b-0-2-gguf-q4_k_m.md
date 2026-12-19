# GCSA-AiLab/cua-s1-4b-0.2-GGUF-Q4_K_M

## Resumen

cua-s1-4b-0.2-GGUF-Q4_K_M es una cuantización en formato GGUF (Q4_K_M) del modelo Cua-S1 4B 0.2, un modelo vision-language especializado en computer use publicado por cua-ai y cuantizado por GCSA-AiLab. El modelo parte de Qwen3.5-4B (lenguaje de 4B parámetros y 32 capas, más un codificador de visión de 24 capas) y le incorpora mediante un merge de LoRA multimodal de rango 16 la capacidad de seleccionar el siguiente control o acción a partir de una tarea, una captura de pantalla y un conjunto de candidatos.

La tarea principal no es generar texto libre, sino elegir entre opciones numeradas de controles de interfaz: la aplicación anfitriona numera los controles, ejecuta la acción seleccionada y devuelve una captura nueva para el siguiente paso. El repositorio incluye el modelo cuantizado y el proyector de visión (mmproj) en F16, y ocupa unos 3,179 GiB en disco. Es relevante para desarrolladores que quieran ejecutar agentes de automatización de interfaz en local con hardware modesto, gracias a su tamaño de 4B y a la licencia Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5-4B: 32 capas de lenguaje + codificador de visión de 24 capas; LoRA multimodal fusionada de rango 16) |
| Parámetros totales | 4.205.751.296 (metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos en el modelo base; hasta 1.010.000 con YaRN. Cua no ha publicado un límite probado propio |
| Tipos de cuantización | Q4_K_M (esta variante); el archivo de proyector de visión está en F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (modelo + mmproj F16) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-4B, un transformer multimodal con un modelo de lenguaje de 4B parámetros y 32 capas y un codificador de visión de 24 capas. Cua entrenó adaptadores LoRA separados para texto y para multimodalidad; GCSA-AiLab fusionó el adaptador multimodal (rango 16) en el modelo base, de modo que el resultado es utilizable sin adaptador adicional. La entrada es una tarea, una captura de pantalla y una lista de acciones candidatas, y la salida es el control o acción seleccionada.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card tampoco describe innovaciones técnicas adicionales como decodificación especulativa o atención lineal. Las comprobaciones publicadas se limitan a la conversión y carga del modelo: las variantes GGUF Q4_K_M, Q6_K y Q8_0 identificaron un rectángulo verde en CPU, y las variantes MLX recargaron correctamente en CPU; no se cubrieron inferencia en Apple Metal, benchmarks de computer use ni cambios de calidad tras la cuantización.

## Capacidades

- Selección de controles y acciones de interfaz a partir de capturas de pantalla y una tarea descrita en lenguaje natural.
- Comprensión de imagen y texto (pipeline image-text-to-text) mediante el proyector de visión incluido.
- Razonamiento de un paso por iteración: el bucle de control lo gestiona la aplicación anfitriona, que numera controles, ejecuta la acción y devuelve una captura nueva.
- Conversación multi-turno (etiqueta conversational en el Hub).
- Capacidad de visión para localizar elementos visuales (por ejemplo, identificar un botón concreto en una captura).
- No se documenta soporte de tool calling, function calling, modo thinking ni capacidades de audio.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Automatización de escritorio en local: el modelo recibe la captura de pantalla y la lista numerada de controles, y devuelve el índice del control a pulsar; encaja en entornos con requisitos de privacidad porque todo el procesamiento ocurre en el equipo del usuario.
- Agentes de navegador para tareas repetitivas: la aplicación anfitriona refresca los candidatos cada vez que cambia la interfaz y el modelo elige la siguiente acción, lo que permite flujos como rellenar formularios o cambiar vistas de una aplicación web.
- Pruebas de regresión de interfaz: un pipeline de CI puede usar el modelo para verificar que un botón esperado sigue presente y es seleccionable tras un cambio de UI, comparando la acción elegida con la esperada.
- Asistentes de accesibilidad: dado un objetivo expresado en lenguaje natural y una captura, el modelo señala el control relevante, útil para guiar a usuarios con dificultades motoras o visuales.
- Automatización de aplicaciones de escritorio heredadas sin API: el modelo actúa como capa de decisión sobre capturas, evitando integrar APIs inexistentes.
- Prototipado rápido de agentes computer use: al ser un GGUF de 4B con licencia Apache-2.0, permite iterar en local con llama.cpp u Ollama antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Las únicas comprobaciones registradas son cualitativas: las variantes GGUF Q4_K_M, Q6_K y Q8_0 identificaron un rectángulo verde en CPU, y las variantes MLX recargaron correctamente en CPU. No hay datos de MMLU, HumanEval, GSM8K ni de benchmarks de computer use (como OSWorld o ScreenSpot).

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa unos 3,179 GiB en disco; el consumo real de memoria depende del runtime y de la longitud de contexto, y con el proyector F16 añadido se sitúa por encima de los 3,2 GiB en el caso mínimo.
- GPU recomendadas: no se especifican en la model card. Por tamaño, cabe en GPUs de consumo con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) y en GPUs de datacenter como A100 o H100 sin problema.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 6-8 GB de VRAM para contexto moderado; con contextos muy largos (hasta 262.144 tokens nativos) el consumo de KV cache crece y puede requerir más memoria.
- Opciones de despliegue: llama.cpp y Ollama (formato GGUF con mmproj para visión), y backends que soporten visión de Qwen3.5 cargando el proyector F16 suministrado. No se mencionan vLLM ni TGI para esta variante.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros y licencia.

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| cua-s1-4b-0.2 (GGUF Q4_K_M) | 4,2B | 262.144 nativos (1.010.000 con YaRN) | Apache-2.0 | Computer use multimodal (selección de controles) |
| Qwen3.5-4B (base) | 4B | 262.144 nativos (1.010.000 con YaRN) | Apache-2.0 | Modelo multimodal generalista |
| cua-ai/cua-s1-4b-0.2 (original, sin cuantizar) | 4B | No disponible | Apache-2.0 | Computer use multimodal con adaptador LoRA separado |

## Limitaciones y advertencias

- El modelo está especializado en selección de acciones sobre controles numerados; no está pensado para generación de texto libre ni para razonamiento general.
- La aplicación anfitriona debe numerar los controles, ejecutar la acción y enviar una captura nueva; el modelo no ejecuta acciones por sí mismo.
- Los candidatos deben refrescarse cada vez que cambia la interfaz; usar candidatos obsoletos produce selecciones incorrectas.
- Riesgo de alucinación: no hay datos publicados sobre tasas de error o de rechazo; la model card indica que el registro público no ofrece resultados comparables de refusal.
- No se han publicado resultados de benchmarks de computer use ni de calidad tras la cuantización; las comprobaciones solo cubrieron identificación de un rectángulo verde en CPU.
- No se ha verificado la inferencia en Apple Metal; las variantes MLX solo se comprobaron en carga sobre CPU.
- Idiomas soportados: no disponibles; no se puede asumir un rendimiento multilingüe concreto.
- Licencia Apache-2.0: permite uso comercial, pero deben conservarse los avisos de licencia, copyright y atribución al redistribuir, y respetarse los términos del software de runtime.
- El contexto de 262.144 tokens es una capacidad del modelo base; Cua no ha publicado un límite probado específico para la tarea de computer use.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-Q4_K_M
- Modelo original: https://huggingface.co/cua-ai/cua-s1-4b-0.2
- Configuración del adaptador multimodal: https://huggingface.co/cua-ai/cua-s1-4b-0.2/blob/main/multimodal/adapter_config.json
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Configuración de Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/config.json
- Repositorio de archivo GGUF/MLX: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX-Archive
- Registro de conversión y comprobaciones: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX-Archive/blob/main/docs/en.md#conversion-and-checks
- Guía original: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX-Archive/blob/8126d80c5b8870a788955afd229ea1758c3afc7d/README.md
- Archivos fuente: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX-Archive/tree/8126d80c5b8870a788955afd229ea1758c3afc7d
- Licencia Apache-2.0: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-Q4_K_M/blob/main/LICENSE
- Código Cua-S1: https://github.com/trycua/cua/tree/main/libs/cua-s1
- Provenance: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX-Archive/blob/8126d80c5b8870a788955afd229ea1758c3afc7d/provenance.json
