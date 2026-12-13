# biggestlocal/hycean12B

## Resumen

Hycean 12B es un modelo de lenguaje causal de aproximadamente 11.900 millones de parámetros, afinado por el usuario biggestlocal a partir del modelo base `unsloth/gemma-4-12b-it` de Google. Está orientado a generación de código, razonamiento de varios pasos y ejecución autónoma de agentes, y se distribuye bajo licencia Apache 2.0 con pesos en formato GGUF (concretamente la cuantización Q4_K_M como versión principal del repositorio).

El modelo se ha ajustado mediante Fast-GRPO (una variante de optimización de política con recompensas verificables) con diez funciones de recompensa diseñadas para penalizar repeticiones, validar la corrección del código, respetar restricciones de idioma y calibrar la toma de decisiones autónoma. Según la model card, incorpora un ciclo de verificación de código obligatorio mediante la herramienta `execute_code` y declara un contexto nativo de 128K tokens.

Su relevancia actual radica en que es un modelo de tamaño medio (apto para hardware de consumo en cuantización Q4) con un entrenamiento específico para agentes y código, distribuido con licencia permisiva. No obstante, la información pública es escasa: solo declara soporte para turco e inglés, no publica benchmarks y la model card está redactada íntegramente en turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (derivada de Gemma 4 12B); detalles internos no disponibles |
| Parametros totales | 11.907.350.576 (~11,9 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128K tokens (declarado en la model card) |
| Tipos de cuantizacion | GGUF Q4_K_M (versión principal del repo); otras cuantizaciones no disponibles |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | Apache 2.0 (sujeta además a los términos de uso de Gemma 4 de Google) |
| Formato de pesos | GGUF (repo de 68,7 GB, incluye safetensors según metadatos) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura de Gemma 4 12B, un transformer causal con atención por ventanas deslizantes y atención global alternadas (arquitectura propia de la familia Gemma), aunque la model card no detalla la configuración concreta de capas, cabezas ni dimensiones ocultas. El ajuste se realizó con Fast-GRPO, un esquema de aprendizaje por refuerzo con recompensas verificables, sobre diez funciones de recompensa que cubren penalización de repetición, corrección del código, restricciones de idioma y calibración de decisiones autónomas.

La innovación declarada más destacable es la preservación de la plantilla nativa de Gemma (tokens `<turn|>` y `<end_of_turn>`) en lugar de ChatML, con el objetivo de evitar bucles de generación. También se menciona un ciclo obligatorio de verificación de código mediante la herramienta `execute_code` en tareas de matemáticas y programación. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases adicionales de SFT o DPO.

## Capacidades

- Generación de texto conversacional en turco e inglés.
- Generación de código y razonamiento matemático con verificación mediante la herramienta `execute_code`.
- Tool calling / function calling (la model card cita explícitamente `execute_code`).
- Razonamiento de varios pasos y comportamiento orientado a agentes autónomos.
- Planificación de tareas con decisiones calibradas por las recompensas de GRPO.
- Contexto largo de hasta 128K tokens para conversaciones y documentos extensos.
- Mitigación de bucles de repetición mediante plantilla nativa y penalización entrenada.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Generación de código en producción: el modelo puede integrarse en pipelines de CI/CD para proponer parches y validarlos invocando `execute_code`, reduciendo errores antes de la revisión humana.
- Agentes autónomos de resolución de incidencias: con contexto de 128K puede mantener el estado de una tarea larga y decidir los siguientes pasos con la calibración entrenada por GRPO.
- Asistente de programación local: al distribuirse en GGUF Q4_K_M, puede ejecutarse en un portátil o estación de trabajo sin GPU dedicada mediante Ollama o LM Studio.
- Atención al cliente en turco e inglés: conversaciones multi-turno con contexto largo y baja tendencia a la repetición gracias a la plantilla nativa de Gemma.
- Análisis de repositorios y documentación extensa: la ventana de 128K permite procesar varios ficheros o manuales en una sola pasada.
- Automatización de tareas de scripting y administración de sistemas: el modelo puede generar y verificar scripts antes de su ejecución.
- Prototipado de agentes en entornos con requisitos de licencia permisiva: Apache 2.0 facilita la integración en productos comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: en torno a 7-8 GB para los pesos, más overhead de contexto KV; con 128K de contexto la memoria adicional puede ser considerable.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para contexto largo; A100/H100 para despliegues con concurrencia alta.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más para contexto moderado (RTX 3060 12 GB, RTX 4070, RTX 4080).
- Opciones de despliegue: Ollama (Modelfile incluido), LM Studio, llama.cpp y servidores compatibles con GGUF; el repo también incluye etiquetas para text-generation-inference.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hycean 12B | ~11,9 B | 128K (declarado) | Apache 2.0 | GGUF en Hugging Face |
| Gemma 4 12B IT (base) | ~12 B | No disponible | Términos Gemma | Hugging Face |
| Modelos de código de ~12B | No disponible | No disponible | Variable | No disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento real frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Solo declara soporte para turco e inglés; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación inherente a los modelos de ~12B, especialmente en tareas de código sin verificación externa.
- El ciclo de verificación mediante `execute_code` requiere que el entorno de despliegue proporcione dicha herramienta; sin ella, la ventaja declarada desaparece.
- La licencia Apache 2.0 convive con los términos de uso de Gemma 4 de Google, que pueden imponer restricciones adicionales al uso comercial.
- No hay benchmarks publicados ni evaluación independiente; las capacidades declaradas en la model card no están verificadas externamente.
- La model card está en turco, lo que dificulta la adopción por parte de equipos no turcoparlantes.
- El contexto de 128K declarado puede degradar la calidad en los extremos de la ventana y eleva los requisitos de memoria.
- El número de descargas (1623) y de likes (2) sugiere una adopción todavía muy limitada y poca validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/biggestlocal/hycean12B
- Modelo base: https://huggingface.co/unsloth/gemma-4-12b-it
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
