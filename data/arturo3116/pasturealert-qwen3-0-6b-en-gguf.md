# Arturo3116/PastureAlert-Qwen3-0.6B-en-GGUF

## Resumen

PastureAlert Qwen3-0.6B-en-GGUF es la versión cuantizada en formato GGUF del modelo PastureAlert-Qwen3-0.6B-en, un ajuste fino de Qwen3-0.6B orientado a la clasificación y explicación de índices de vegetación, datos de lluvia, calor y manejo de pastizales en la región de Guanacaste (Costa Rica). Lo desarrolla un equipo de cuatro personas (Fabian Diaz, Elias Alvarado, Allan Gonzales y Luis Arturo Arrieta) como proyecto final de la Costa Rica Big Data School 2026 en el CeNAT, y está pensado para ejecutarse en CPU mediante Ollama o llama.cpp.

El modelo resuelve un problema muy concreto: dado un valor de NDVI, datos meteorológicos o información de manejo de una parcela, el modelo explica en inglés si la situación es buena, requiere atención o es crítica, propone una acción concreta y cita la fuente científica. No obstante, la propia model card advierte de que la clasificación real la realizan reglas deterministas (`reglas.json`) en la aplicación PastureAlert, y el modelo se limita a explicar el resultado.

La relevancia de esta ficha es doble: por un lado, documenta un caso de uso de IA aplicada a agricultura y ganadería en Latinoamérica; por otro, sirve como ejemplo de despliegue de un modelo de 596 millones de parámetros en hardware de consumo. Con 0,64 GB en Q8_0, es un modelo que cabe en cualquier portátil moderno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-0.6B, no confirmada) |
| Tipos de cuantizacion | Q8_0 (0,64 GB), F16 (1,2 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-0.6B, un transformer decoder-only de la familia Qwen3 de Alibaba. El modelo ha sido ajustado finamente por el equipo de PastureAlert para una tarea de dominio específico: interpretar índices de vegetación (NDVI), datos de precipitación, estrés térmico y prácticas de manejo de pastizales, siguiendo reglas extraídas de literatura científica. La model card indica que el método de entrenamiento, la evaluación y las limitaciones están documentados en el repositorio del modelo base (Arturo3116/PastureAlert-Qwen3-0.6B-en), no en esta versión GGUF.

La conversión a GGUF se realizó con `convert_hf_to_gguf.py` de llama.cpp en el clúster Kabré (CeNAT). El repositorio incluye un `Modelfile` que fija el system prompt del entrenamiento y desactiva el modo de razonamiento de Qwen3 (las etiquetas think). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto en inglés orientada a un dominio agronómico concreto (pastizales, ganadería, índices de vegetación).
- Interpretación de valores de NDVI, datos de lluvia, calor y manejo de parcelas, con clasificación en tres niveles (Good, Needs attention, Critical) y explicación del razonamiento.
- Propuesta de una acción concreta y cita de la fuente científica cuando existe consenso en la literatura.
- Reconocimiento explícito de ausencia de consenso o de datos fiables ("si no hay consenso o no hay datos fiables, lo dice").
- Conversación multi-turno (pipeline conversational, plantilla de chat de Qwen3 sin razonamiento).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking en la información disponible.
- Capacidad multilingüe limitada al inglés según la etiqueta de idioma del repositorio.

## Casos de uso

- **Consulta agronómica en campo**: un ganadero introduce el NDVI de su parcela en plena estación seca y el modelo devuelve una interpretación del estado del pastizal, una acción recomendada y la fuente científica. Es adecuado porque el modelo ha sido ajustado específicamente para este tipo de entradas y responde con temperatura 0 para maximizar la determinación.
- **Asistente de sobremesa para técnicos agrícolas**: al ejecutarse en CPU con Ollama (`ollama run hf.co/Arturo3116/PastureAlert-Qwen3-0.6B-en-GGUF:Q8_0`), un técnico puede consultar el modelo desde un portátil sin GPU ni conexión a servicios en la nube, algo crítico en explotaciones rurales con conectividad limitada.
- **Generación de explicaciones para informes**: la aplicación PastureAlert calcula los niveles con reglas deterministas y delega en el modelo la redacción de la explicación dirigida al usuario final, lo que reduce el riesgo de que una alucinación del modelo se traduzca en una recomendación errónea.
- **Formación y divulgación**: el modelo puede generar explicaciones didácticas sobre por qué un valor de NDVI bajo en estación seca es preocupante, citando la literatura, para talleres con productores o estudiantes de agronomía.
- **Prototipado rápido de asistentes sectoriales**: sirve como plantilla para equipos que quieran construir un asistente de dominio en agricultura, ganadería o gestión de recursos naturales con un modelo pequeño y desplegable en hardware modesto.
- **Investigación sobre ajuste fino de modelos pequeños**: el par (modelo base + versión GGUF) es un caso de estudio reproducible de cómo un modelo de 0,6B parámetros puede especializarse en un dominio vertical y distribuirse en formato cuantizado para CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM/RAM para inferencia**: aproximadamente 1 GB de RAM para la cuantización Q8_0 (0,64 GB de pesos más overhead de contexto y runtime); alrededor de 1,5-2 GB para F16 (1,2 GB de pesos).
- **GPU recomendadas**: no requiere GPU. Funciona en CPU. Cualquier GPU consumer con más de 2 GB de VRAM puede alojarlo, pero no es el escenario objetivo.
- **¿Cabe en GPU consumer?**: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4060, etc.), aunque el caso de uso declarado es CPU.
- **Opciones de despliegue**: Ollama (recomendado por el autor, con `Modelfile` incluido), llama.cpp (`llama-cli`), y cualquier runtime compatible con GGUF.
- **Latencia y throughput**: no disponibles en la información proporcionada. Al ser un modelo de 0,6B en Q8_0 sobre CPU, se espera una latencia baja por token, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Dominio |
|---|---|---|---|---|---|
| PastureAlert-Qwen3-0.6B-en-GGUF | 596 M | no disponible | Apache 2.0 | GGUF | Agronomía (pastizales, Costa Rica) |
| Qwen3-0.6B (base) | 596 M | no disponible | Apache 2.0 | safetensors, GGUF | Generalista |
| Modelos de dominio agrícola pequeños | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre benchmarks comparativos ni de otros modelos de dominio agronómico directamente comparables en la información proporcionada.

## Limitaciones y advertencias

- **Riesgo de clasificación errónea**: la propia model card advierte de que los niveles (Good / Needs attention / Critical) que produce el modelo pueden ser incorrectos. En la aplicación PastureAlert los calcula `reglas.json` y el modelo solo los explica. No debe usarse el modelo como fuente única de decisión agronómica.
- **Idioma**: solo inglés. No se ha validado su comportamiento en español ni en otros idiomas, lo que limita su uso directo en Costa Rica y en el resto de Latinoamérica sin una capa de traducción.
- **Dominio estrecho**: el ajuste fino está orientado a pastizales de Guanacaste (Costa Rica). Su comportamiento fuera de ese contexto geográfico y climático no está documentado.
- **Tamaño reducido**: con 596 M de parámetros, la capacidad de razonamiento general y de conocimiento factual es limitada; es esperable una mayor tasa de alucinación en preguntas fuera de su dominio.
- **Contexto**: la longitud de contexto no se especifica en la información disponible; conviene verificarla en el repositorio del modelo base antes de usarlo en conversaciones largas.
- **Modo de razonamiento desactivado**: el `Modelfile` apaga las etiquetas think de Qwen3, por lo que no se aprovecha el modo de razonamiento del modelo base.
- **Licencia**: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la idoneidad agronómica de las recomendaciones. Cualquier uso en producción debería validarse con un agrónomo.
- **Madurez**: el repositorio tiene 0 descargas y 0 likes en el momento de la ficha; es un proyecto académico reciente (diciembre de 2026) sin validación externa conocida.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/Arturo3116/PastureAlert-Qwen3-0.6B-en-GGUF
- Modelo base: https://huggingface.co/Arturo3116/PastureAlert-Qwen3-0.6B-en
- llama.cpp (conversor y runtime): https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- Costa Rica Big Data School (CeNAT): no disponible en la información proporcionada
- Paper o blog del proyecto: no disponible en la información proporcionada
