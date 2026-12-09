# mradermacher/AMMiE-2B-GGUF

## Resumen

AMMiE-2B es un modelo de decisión especializado en memoria de agentes, desarrollado originalmente por SpaceshipCreative y cuantizado en formato GGUF por mradermacher. Está construido sobre una base Qwen3.5 de 2.390.384.448 parámetros (aproximadamente 2,4 mil millones) y se presenta como un modelo de clasificación orientado a sistemas de memoria de agentes, con etiquetas que lo vinculan a conceptos como "hindsight", "honcho" y "agent-memory". Su propósito es tomar decisiones dentro de pipelines de memoria persistente para agentes conversacionales, no generar texto libre de propósito general.

La relevancia de este modelo radica en su especialización: en lugar de competir como un LLM generalista, se posiciona como un componente de infraestructura para sistemas que necesitan decidir qué recordar, qué recuperar o cómo estructurar la memoria de un agente a lo largo de múltiples interacciones. El repositorio cuantizado ofrece 12 variantes GGUF desde Q2_K (1,3 GB) hasta f16 (4,9 GB), lo que facilita su despliegue en hardware modesto.

La información disponible es limitada: no se publican detalles sobre arquitectura interna, datos de entrenamiento ni benchmarks. Esta ficha refleja únicamente lo que consta en la model card y los metadatos del repositorio, marcando explícitamente como "no disponible" todo aquello que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5, según etiquetas; detalles no disponibles) |
| Parametros totales | 2.390.384.448 |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, zh, es, fr, de, pt, ja, ko |
| Licencia | fastino-community (license: other) |
| Formato de pesos | GGUF (cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de la etiqueta `qwen3_5`, que sugiere que el modelo base SpaceshipCreative/AMMiE-2B se construye sobre una variante de Qwen3.5. El modelo aparece etiquetado como `lora`, lo que indica que probablemente se trata de un ajuste fino mediante LoRA sobre el modelo base, aunque no se especifica el rango, los datos de entrenamiento ni el procedimiento exacto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. El modelo se presenta como un `decision-model` y `classification`, lo que sugiere que su función principal es clasificar o decidir en lugar de generar texto abierto, pero los detalles de esa función no están publicados.

## Capacidades

- Clasificación y toma de decisiones dentro de sistemas de memoria de agentes (etiquetas `decision-model`, `classification`).
- Integración en sistemas de memoria persistente para agentes conversacionales (etiquetas `agent-memory`, `memory-systems`, `hindsight`, `honcho`, `systemone`).
- Soporte multilingüe declarado para ocho idiomas: inglés, chino, español, francés, alemán, portugués, japonés y coreano.
- Formato conversacional (`conversational`), lo que sugiere uso dentro de pipelines de diálogo.
- Compatibilidad con endpoints (`endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Gestión de memoria de agentes conversacionales: el modelo puede decidir qué fragmentos de una conversación deben persistir en la memoria a largo plazo y cuáles descartar, actuando como clasificador dentro de un pipeline de memoria.
- Recuperación selectiva de contexto: en sistemas con historial extenso, el modelo puede clasificar la relevancia de recuerdos previos antes de inyectarlos en el prompt de un LLM generativo, reduciendo el consumo de tokens.
- Enrutamiento de decisiones en arquitecturas multi-agente: dado su tamaño reducido (2,4 mil millones de parámetros), puede desplegarse como componente de decisión rápido en sistemas donde un LLM grande orquesta y este modelo resuelve subtareas de clasificación.
- Filtrado de memoria en asistentes de atención al cliente: clasificar qué información del cliente debe recordarse entre sesiones para personalizar respuestas sin almacenar datos irrelevantes.
- Componente de sistemas de memoria tipo "hindsight" o "honcho": integrarse en frameworks de memoria de agentes que requieren un modelo ligero para evaluar y priorizar recuerdos.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_S y Q4_K_M (1,6-1,7 GB) permiten ejecutar el modelo en GPUs de consumo o incluso en CPU, adecuado para prototipos y sistemas embebidos.
- Clasificación multilingüe de contenido conversacional en los ocho idiomas soportados, útil en plataformas internacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3-1,5 GB para Q2_K/Q3_K_S, 1,6-1,7 GB para Q4_K_S/Q4_K_M, 2,1 GB para Q6_K, 2,7 GB para Q8_0 y 4,9 GB para f16 (tamaños de archivo; la VRAM real añade overhead del runtime).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones bajas; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor throughput. El modelo es lo bastante pequeño para ejecutarse en GPUs de consumo.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 4 GB o más de VRAM, especialmente con cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El modelo base es compatible con transformers (library_name: transformers). No se documenta soporte específico para vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la misma categoría (modelos de decisión especializados en memoria de agentes) dentro de la información proporcionada. Las alternativas genéricas de tamaño similar (por ejemplo, modelos de ~2-3 mil millones de parámetros como Qwen2.5-3B o Llama-3.2-3B) no son directamente comparables porque AMMiE-2B está especializado en clasificación y memoria de agentes, no en generación general. Datos de comparación: no disponible.

## Limitaciones y advertencias

- La información publicada es muy escasa: no hay detalles de arquitectura, entrenamiento, contexto ni evaluación, lo que dificulta validar su calidad antes de usarlo en producción.
- Licencia "fastino-community" (license: other): es necesario revisar el enlace a la licencia del modelo base para confirmar las restricciones de uso comercial antes de desplegarlo.
- Al ser un modelo de clasificación/decisión, no está pensado para generación de texto libre; usarlo fuera de su dominio previsto puede producir resultados poco fiables.
- Riesgo de sesgos y alucinación: no documentado, pero inherente a cualquier modelo de lenguaje; en tareas de clasificación, el riesgo se traduce en decisiones de memoria incorrectas.
- Longitud de contexto desconocida: limita la planificación de pipelines que dependan de ventanas largas.
- El repositorio cuantizado tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de su funcionamiento.
- No se documentan garantías de soporte ni mantenimiento por parte del autor de las cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/AMMiE-2B-GGUF
- Modelo base: https://huggingface.co/SpaceshipCreative/AMMiE-2B
- Licencia del modelo base: https://huggingface.co/SpaceshipCreative/AMMiE-2B/blob/main/LICENSE
- Página de descargas del cuantizador: https://hf.tst.eu/model#AMMiE-2B-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guía sobre tipos de cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
