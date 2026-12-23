# drokok/drokok07-bilge-yoruk-ai-9b-GGUF

## Resumen

`drokok07-bilge-yoruk-ai-9b-GGUF` es una publicación de cuantizaciones en formato GGUF del modelo base `BILGEM-AI/Bilge-9B-base`, un modelo de lenguaje de 9.031.693.312 parámetros orientado a generación de texto en turco e inglés. La sube el usuario `drokok` bajo la licencia `bilge-community-1.0` y con acceso restringido (gated), lo que obliga a aceptar condiciones en Hugging Face antes de descargar los pesos.

El interés práctico de esta ficha radica en que ofrece el modelo en GGUF para su uso con `llama.cpp` y Ollama, lo que permite ejecutar un modelo de ~9B en hardware de consumo con cuantizaciones de 4 a 8 bits, algo relevante para desarrolladores que necesitan inferencia local en turco sin depender de APIs en la nube. El repositorio ocupa 30,3 GB, coherente con múltiples variantes de cuantización del mismo modelo.

No se dispone de información sobre la arquitectura interna, el dataset de entrenamiento ni resultados de benchmarks en la información proporcionada, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base tipo transformer, sin detalle publicado en la información disponible) |
| Parametros totales | 9.031.693.312 (~9,03B) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no detalladas; el repo de 30,3 GB sugiere múltiples niveles, típicamente Q2 a Q8) |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF |
| Modelo base | BILGEM-AI/Bilge-9B-base |
| Libreria | gguf |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Tamano del repositorio | 30,3 GB |
| Descargas / likes | 26 / 1 |
| Fecha de creacion | 2026-12-19 |

## Arquitectura y entrenamiento

No se ha publicado en la información disponible la arquitectura concreta del modelo base `BILGEM-AI/Bilge-9B-base`: no consta si emplea atención completa, atención con ventana deslizante, atención lineal ni si usa mezcla de expertos. El recuento de parámetros (9.031.693.312) indica un modelo denso de ~9B, pero no se confirma el detalle de capas, dimensiones ocultas ni cabezas de atención.

Tampoco se dispone de datos sobre el número de tokens de entrenamiento, la composición del corpus, ni si hubo fases de ajuste supervisado, RLHF o DPO. La etiqueta `base-model` sugiere que se trata de un modelo preentrenado sin ajuste instructivo, lo que implica que no está optimizado para seguir instrucciones conversacionales de forma nativa. La publicación de `drokok` es únicamente una conversión a GGUF del modelo base, sin información sobre modificaciones adicionales.

## Capacidades

- Generación de texto en turco e inglés, según los idiomas declarados en los metadatos.
- Modelo base: no se garantiza seguimiento de instrucciones ni formato conversacional; para uso instructivo requeriría ajuste adicional o prompts muy estructurados.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; al ser un modelo base, no hay evidencia de entrenamiento para agentes.
- Capacidades multilingües: limitadas a turco e inglés según las etiquetas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Compatibilidad con `llama.cpp` y Ollama, por el formato GGUF y las etiquetas declaradas.

## Casos de uso

- Inferencia local en turco para prototipos: el formato GGUF permite ejecutar el modelo con `llama.cpp` u Ollama en estaciones de trabajo con GPU de consumo, útil para experimentar con generación de texto en turco sin conexión a servicios externos.
- Fine-tuning posterior en turco: al ser un modelo base de ~9B, puede servir como punto de partida para ajuste supervisado en tareas específicas del turco (clasificación, resumen, generación de titulares) partiendo de los pesos GGUF o del modelo base original.
- Generación de texto en pipelines de investigación: investigadores que necesiten comparar modelos de ~9B en turco pueden usar las cuantizaciones para evaluar calidad y latencia antes de comprometerse con despliegues mayores.
- Relleno y continuación de texto en aplicaciones editoriales: con prompts bien construidos, un modelo base puede completar párrafos o sugerir continuaciones en turco, aunque requerirá validación humana por la ausencia de ajuste instructivo.
- Evaluación comparativa de cuantizaciones: el repositorio con múltiples variantes GGUF (30,3 GB) permite medir el impacto de la cuantización en perplejidad y latencia sobre el mismo modelo base.
- Despliegue en entornos con requisitos de soberanía de datos: al ejecutarse en local y soportar turco, encaja en escenarios donde los datos no pueden salir de la infraestructura propia, siempre que se respete la licencia comunitaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: para un modelo de ~9,03B en GGUF, las cuantizaciones de 4 bits (Q4_K_M) suelen ocupar en torno a 5-6 GB de pesos, más overhead de contexto; las de 8 bits rondan 9-10 GB. Estas cifras son estimaciones basadas en el tamaño de parámetros, no datos publicados en la información disponible.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría esperar viabilidad en RTX 3060 12 GB, RTX 4070/4080, RTX 4090 y GPUs de datacenter (A100, H100) para cuantizaciones mayores o contextos largos.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs con 8-12 GB o más usando cuantizaciones de 4 bits; no confirmado por el autor.
- Opciones de despliegue: `llama.cpp`, Ollama (etiquetas declaradas), y servidores compatibles con GGUF; no consta soporte verificado de vLLM o TGI para este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo en la información proporcionada, por lo que la comparativa se limita a características declaradas.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| drokok07-bilge-yoruk-ai-9b-GGUF | ~9,03B | no disponible | tr, en | bilge-community-1.0 (gated) | GGUF |
| BILGEM-AI/Bilge-9B-base | ~9B (modelo base) | no disponible | tr, en | bilge-community-1.0 | no disponible |
| Alternativas de ~9B multilingües | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada modelos comparables concretos con datos verificables; se indica "no disponible" para evitar comparaciones sin respaldo.

## Limitaciones y advertencias

- Modelo base: al estar etiquetado como `base-model`, no está ajustado para seguir instrucciones; su uso directo en chat o agentes producirá resultados pobres sin ajuste o prompting específico.
- Acceso restringido: el repositorio es gated y exige aceptar condiciones en Hugging Face, lo que condiciona la descarga automatizada y el uso en CI/CD.
- Licencia `bilge-community-1.0`: es una licencia comunitaria con condiciones adicionales; debe revisarse antes de cualquier uso comercial, ya que no se garantiza permiso comercial irrestricto.
- Idiomas limitados a turco e inglés: el rendimiento en castellano u otros idiomas no está respaldado por los metadatos.
- Riesgo de alucinación: no hay datos publicados sobre tasas de alucinación ni evaluaciones de fiabilidad; en un modelo base sin ajuste, el riesgo es elevado en tareas factuales.
- Sesgos conocidos: no disponibles; no se ha publicado información sobre sesgos del modelo base.
- Longitud de contexto desconocida: no se puede planificar el uso en tareas de contexto largo sin verificar la ventana real del modelo base.
- Repositorio de terceros: la conversión GGUF la realiza el usuario `drokok`, no el desarrollador original; conviene validar la fidelidad de la cuantización frente al modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/drokok/drokok07-bilge-yoruk-ai-9b-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
