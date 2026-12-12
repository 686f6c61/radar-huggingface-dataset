# amekhrishvili/LingDT-Decision-Fast-1.0-GGUF

## Resumen

LingDT-Decision-Fast-1.0-GGUF es una conversión comunitaria a formato GGUF del modelo LingDT-Decision-Fast-1.0 desarrollado por Ant Digital. A diferencia de los modelos generativos convencionales, LingDT es un modelo de decisión no autorregresivo: no produce tokens de salida, sino que calcula directamente respuestas estructuradas (probabilidades, elecciones y puntuaciones) a partir de los estados ocultos del backbone. Está construido sobre Ling-3.0-Tiny, con 7.894.967.459 parámetros totales y aproximadamente 1.300 millones activos por token, lo que lo sitúa en la categoría de modelos de mezcla de expertos (MoE) de tamaño medio.

La relevancia de esta conversión radica en que lleva un modelo de decisión especializado al ecosistema llama.cpp mediante un parche que añade las cabezas de decisión nativas y expone un endpoint `POST /v1/systemone`. Esto permite integrar el modelo en infraestructura de inferencia local ya existente, sin depender de frameworks propietarios. El modelo declara soporte para inglés y chino, una ventana de contexto de 64K tokens y tareas de decisión y extracción estructurada.

El repositorio ocupa 18,9 GB e incluye el backbone cuantizado a Q8_0 junto con las diez cabezas de decisión y extracción preservadas en FP32. La conversión está fijada a una revisión concreta del checkpoint original y a un commit específico de llama.cpp, lo que implica que las compilaciones estándar de llama.cpp no soportan el modelo sin aplicar el parche incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), no autorregresivo con cabezas de decisión |
| Parametros totales | 7.894.967.459 (7,9B) |
| Parametros activos | Aproximadamente 1,3B por token |
| Longitud de contexto | 64K tokens (según el editor original) |
| Tipos de cuantizacion | Q8_0 para el backbone; cabezas de decisión y extracción en FP32; se menciona `llama-quantize` para cuantizaciones adicionales |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | no disponible |
| Formato de pesos | GGUF (archivo único o conjunto de shards numerados) |
| Modelo base | antdigital-ai/LingDT-Decision-Fast-1.0 (revisión `893a6959626db11fe911763c82d0ad3b5cc7c3ba`) |
| Revisión de llama.cpp | `d2640767401fd480bd939b18209b460b57a648a4` (requiere parche `lingdt.patch`) |

## Arquitectura y entrenamiento

LingDT se basa en Ling-3.0-Tiny, un transformer con mezcla de expertos de 7,9B parámetros totales y aproximadamente 1,3B activos por token. La innovación principal es su naturaleza no autorregresiva: en lugar de generar texto token a token, el modelo utiliza diez cabezas de decisión y extracción entrenadas que operan directamente sobre los estados ocultos del backbone. Estas cabezas calculan tres tipos de respuesta estructurada: `noul` (probabilidad binaria de verdadero/falso), `choice` (selección entre hasta 255 candidatos con probabilidades y confianza) y `score` (puntuación en una escala ordenada de 2 a 10 niveles, expresada como índice esperado de nivel).

La conversión preserva las cabezas originales en FP32 mientras cuantiza el backbone a Q8_0, y añade soporte nativo en llama.cpp mediante un parche que implementa el endpoint `/v1/systemone`. La cabeza de puntero nativa se evalúa en CPU, y los backends GPU quedaron fuera de la validación completada del port según la model card. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Decisión binaria (`noul`): devuelve la probabilidad de que una afirmación sea verdadera, con descripciones opcionales para los estados falso y verdadero.
- Elección entre candidatos (`choice`): selecciona entre hasta 255 opciones con descripciones asociadas, devolviendo la elección, las probabilidades y la confianza.
- Puntuación ordinal (`score`): asigna un nivel en una escala ordenada de 2 a 10 niveles, con leyenda, probabilidades y confianza.
- Extracción estructurada: disponible en el CLI local `llama-lingdt`, según la model card.
- Enrutamiento de agentes: el modelo está etiquetado para `agent-routing` y `structured-prediction`.
- Procesamiento de estado en texto o JSON estructurado como entrada.
- Multilingüe limitado a inglés y chino.
- No genera tokens de salida: `usage.output_tokens` es siempre cero en las respuestas de decisión.
- No se documentan capacidades de tool calling generativo, visión ni audio.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el texto de una incidencia, el modelo puede clasificar el departamento adecuado mediante una pregunta `choice` con criterios como facturación, cuentas o soporte técnico, devolviendo probabilidades y confianza para priorizar la cola.
- Detección de duplicados en atención al cliente: usando una pregunta `noul`, se evalúa si una reclamación describe un cargo duplicado, lo que permite activar flujos de reembolso automáticos sin generar texto adicional.
- Triaje de urgencia: con una pregunta `score` de tres niveles (rutina, requiere investigación, acción inmediata), el modelo asigna un índice esperado de urgencia que puede alimentar sistemas de priorización.
- Moderación de contenido estructurada: clasificación de textos según criterios predefinidos con `choice`, aprovechando la ventana de 64K tokens para evaluar documentos largos completos.
- Validación de formularios y extracción: el CLI `llama-lingdt` permite extraer campos estructurados de documentos en inglés o chino dentro de pipelines de procesamiento por lotes.
- Agentes con routing determinista: integración en arquitecturas de agentes donde la selección de herramienta o siguiente paso se modela como una pregunta `choice` con confianza asociada, evitando la variabilidad de la generación autorregresiva.
- Sistemas de decisión auditables: al devolver probabilidades y confianza en lugar de texto libre, el modelo facilita el registro y la auditoría de decisiones automatizadas en entornos regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 18,9 GB; con backbone Q8_0 y cabezas FP32, la inferencia requiere aproximadamente 9-10 GB para los pesos del backbone más el espacio de las cabezas y el contexto.
- La model card indica que la cabeza de puntero nativa se evalúa en CPU y que los backends GPU quedaron fuera de la validación completada del port.
- GPU recomendadas: no disponible de forma validada; en teoría, cualquier GPU con suficiente VRAM para el backbone Q8_0, como RTX 4090 (24 GB), A100 o H100, aunque el soporte GPU no está validado.
- Cabe en GPU de consumo: probablemente en RTX 4090 y GPUs con 16 GB o más, sujeto a validación del usuario.
- Despliegue: llama.cpp con el parche `lingdt.patch` sobre la revisión `d2640767401fd480bd939b18209b460b57a648a4`; se compilan `llama-server`, `llama-lingdt` y `llama-quantize`. Soporte de CUDA mediante `-DGGML_CUDA=ON` y Metal por defecto en Apple Silicon.
- Configuración de servidor sugerida: `-c 8192 -np 1 -b 1024 -ub 1024 -ngl 0` para CPU; `-ngl 99` para offload completo en GPU si la memoria lo permite.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LingDT-Decision-Fast-1.0-GGUF | 7,9B totales / ~1,3B activos | 64K | Decisión no autorregresiva (MoE) | no disponible | GGUF con parche de llama.cpp |
| LingDT-Decision-Fast-1.0 (original) | 7,9B totales / ~1,3B activos | 64K | Decisión no autorregresiva (MoE) | no disponible | Checkpoint original en Hugging Face |
| Modelos generativos MoE de ~7-8B | ~7-8B totales | Variable | Generación autorregresiva | Variable | Amplia |

La comparación con modelos generativos convencionales no es directa, ya que LingDT no produce texto sino decisiones estructuradas. No se dispone de información sobre otros modelos de decisión comparables en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está disponible, lo que impide confirmar si se permite uso comercial; es imprescindible verificar los términos del modelo base antes de usarlo en producción.
- Requiere una revisión específica de llama.cpp y la aplicación del parche `lingdt.patch`; las compilaciones estándar no soportan el modelo.
- Los backends GPU no están validados según la model card; el rendimiento en GPU puede ser incorrecto o no estar soportado.
- Solo soporta inglés y chino; no hay soporte documentado para castellano ni otros idiomas.
- El modelo no genera texto: no es adecuado para tareas generativas, conversacionales o de resumen.
- Riesgo de alucinación no evaluado en la información disponible; al tratarse de un modelo de decisión, los errores se manifestarán como clasificaciones incorrectas o confianzas mal calibradas.
- Sesgos conocidos: no disponibles.
- El repositorio tiene cero descargas y cero likes, y fue creado en diciembre de 2026, por lo que carece de validación comunitaria.
- La porción de la pregunta empaquetada desde el marcador de cierre de la primera opción hasta el marcador de decisión debe caber en un microbatch, lo que limita el número de candidatos largos procesables simultáneamente.
- El tamaño del repositorio (18,9 GB) y la preservación de cabezas en FP32 aumentan los requisitos de memoria frente a una cuantización completa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/amekhrishvili/LingDT-Decision-Fast-1.0-GGUF
- Modelo base: https://huggingface.co/antdigital-ai/LingDT-Decision-Fast-1.0
- Revisión del modelo base: https://huggingface.co/antdigital-ai/LingDT-Decision-Fast-1.0/tree/893a6959626db11fe911763c82d0ad3b5cc7c3ba
- llama.cpp (revisión fijada): https://github.com/ggml-org/llama.cpp/tree/d2640767401fd480bd939b18209b460b57a648a4
- uv (gestor de paquetes recomendado): https://docs.astral.sh/uv/
