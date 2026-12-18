# mradermacher/Dialog-DCN-1-E4B-GGUF

## Resumen

Dialog-DCN-1-E4B es un modelo de decisión conversacional (decision model) orientado a agentes de voz, desarrollado por PolyAI. Esta ficha corresponde a la versión cuantizada en formato GGUF publicada por mradermacher a partir del modelo base PolyAI/Dialog-DCN-1-E4B. El modelo está etiquetado como perteneciente a la familia Gemma 4 y combina capacidades de audio, habla y toma de decisiones en diálogo, lo que lo sitúa en el nicho de sistemas de voice agents que deben decidir la siguiente acción en una conversación en lugar de generar texto libre.

El nombre "E4B" sugiere una variante de 4.000 millones de parámetros efectivos, aunque los metadatos del Hub reportan 8.189.157.930 parámetros en los pesos completos, lo que apunta a una arquitectura con parámetros totales y activos diferenciados (posiblemente MoE) o a un recuento que incluye componentes adicionales. La ventana de contexto, la composición del entrenamiento y los detalles de arquitectura no están documentados en la información disponible.

Su relevancia actual radica en que ofrece una alternativa cuantizada y ejecutable localmente (GGUF, con opciones desde 3,3 GB en Q2_K hasta 16,4 GB en f16) para integrar decisiones de diálogo en pipelines de agentes de voz, bajo licencia Apache 2.0 y con soporte declarado únicamente para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como familia gemma4) |
| Parametros totales | 8.189.157.930 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas de PolyAI/Dialog-DCN-1-E4B) |

## Arquitectura y entrenamiento

No se ha publicado información detallada sobre la arquitectura interna en la documentación disponible. Las etiquetas del modelo indican que pertenece a la familia Gemma 4 y que está orientado a tareas de decisión en diálogo ("decision-model", "decisions", "voice-agents"), lo que sugiere un modelo diseñado para clasificar o seleccionar acciones en el contexto de una conversación de voz, en lugar de un modelo generativo de propósito general. Los metadatos del Hub registran 8.189.157.930 parámetros en los pesos completos, mientras que el sufijo "E4B" del nombre apunta a 4.000 millones de parámetros efectivos; esta discrepancia es consistente con una arquitectura de mezcla de expertos (MoE) o con un recuento que incluye módulos adicionales, pero no hay confirmación en la información proporcionada.

Tampoco se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de alineación como RLHF o DPO. La model card de la versión cuantizada es únicamente un README de cuantización generado por mradermacher y no incluye detalles del entrenamiento del modelo base. Se indica que las cuantizaciones son estáticas y que no estaban disponibles cuantizaciones ponderadas o con imatrix en el momento de la publicación.

## Capacidades

- Toma de decisiones en diálogo conversacional: el modelo está etiquetado como "decision-model" y "decisions", lo que indica que su función principal es seleccionar acciones o respuestas en el contexto de una conversación.
- Procesamiento de audio y habla: las etiquetas "audio" y "speech" sugieren soporte para entradas o tareas relacionadas con voz.
- Agentes de voz: diseñado explícitamente para el caso de uso de "voice-agents", es decir, agentes conversacionales por voz.
- Conversacional: etiqueta "conversational" que indica uso en diálogos multi-turno.
- Soporte multilingüe: limitado al inglés según la etiqueta de idioma.
- Tool calling / function calling: no disponible en la información proporcionada.
- Razonamiento multi-paso y modo thinking: no disponible en la información proporcionada.
- Capacidades de visión: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada por voz: el modelo puede integrarse en un sistema de IVR o agente telefónico para decidir la siguiente acción en la conversación (transferir, consultar, responder) a partir del contexto del diálogo, aprovechando su etiqueta de "voice-agents" y "decision-model".
- Enrutamiento de llamadas en centros de contacto: dado un turno de conversación transcrito, el modelo decide la intención o la acción siguiente, lo que permite clasificar y derivar llamadas a departamentos o agentes humanos.
- Asistentes de voz para reservas y gestión de citas: el modelo puede seleccionar la acción adecuada en cada turno (confirmar, pedir datos, cancelar) dentro de un flujo conversacional controlado.
- Integración en pipelines de agentes conversacionales con GGUF: al estar disponible en cuantizaciones desde 3,3 GB (Q2_K) hasta 5,1 GB (Q4_K_M), puede desplegarse en servidores modestos o en equipos locales mediante llama.cpp u Ollama para prototipado y pruebas de agentes de voz.
- Evaluación de decisiones en diálogo para investigación: investigadores que necesiten comparar políticas de decisión en conversaciones de voz pueden usar el modelo cuantizado en Q8_0 o f16 como referencia reproducible en inglés.
- Sistemas de moderación o control de flujo conversacional: el modelo puede decidir si una conversación debe continuar, escalar o cerrarse, integrado como componente de decisión dentro de un orquestador de agentes.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q3_K_S (3,9 GB) o Q4_K_S (5,0 GB) permiten ejecutar el modelo en GPUs de consumo como una RTX 4090 o incluso en CPU con llama.cpp para cargas de baja concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,3 GB (Q2_K) y 16,4 GB (f16) según la cuantización elegida. Las opciones recomendadas por el autor de la cuantización son Q4_K_S (5,0 GB) y Q4_K_M (5,1 GB), marcadas como "fast, recommended".
- GPU recomendadas: no hay datos específicos del autor; por tamaño, las cuantizaciones Q4_K_M (5,1 GB) caben en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090 o superiores. Las cuantizaciones Q8_0 (8,8 GB) y f16 (16,4 GB) requieren GPUs con al menos 12 GB y 24 GB de VRAM respectivamente, como RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en cuantizaciones desde Q2_K hasta Q6_K (6,9 GB) en GPUs con 8-12 GB de VRAM; Q8_0 y f16 requieren GPUs de gama alta o profesional.
- Opciones de despliegue: llama.cpp y Ollama son las opciones naturales para GGUF; también es compatible con endpoints según la etiqueta "endpoints_compatible". No se menciona soporte de vLLM o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo pertenece a la categoría de modelos de decisión conversacional para agentes de voz, un nicho poco cubierto por modelos de propósito general; no se han encontrado alternativas documentadas en la información disponible para establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dialog-DCN-1-E4B (GGUF) | 8.189.157.930 (metadatos) | no disponible | no disponible | apache-2.0 | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al estar entrenado únicamente en inglés, es probable que presente sesgos culturales y lingüísticos propios de datos en inglés, pero no hay documentación al respecto.
- Riesgo de alucinación: no disponible; al tratarse de un modelo de decisión, el riesgo se manifiesta más en decisiones incorrectas que en texto inventado, pero no hay evaluación publicada.
- Limitaciones de contexto o idioma: el modelo solo declara soporte para inglés ("en"); no se recomienda su uso en castellano u otros idiomas sin evaluación previa. La longitud de contexto no está documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, conviene revisar la licencia del modelo base PolyAI/Dialog-DCN-1-E4B por si impone condiciones adicionales.
- Caveats para producción: las cuantizaciones son estáticas y el autor indica que no había cuantizaciones ponderadas o con imatrix disponibles en el momento de la publicación; las cuantizaciones de baja precisión (Q2_K, Q3_K_M) pueden degradar la calidad de las decisiones. El repositorio ocupa 73,2 GB en total, por lo que conviene descargar solo el archivo de cuantización necesario. No hay benchmarks publicados que permitan estimar la fiabilidad en producción.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/mradermacher/Dialog-DCN-1-E4B-GGUF
- Modelo base: https://huggingface.co/PolyAI/Dialog-DCN-1-E4B
- Página de descarga y visión general de cuantizaciones: https://hf.tst.eu/model#Dialog-DCN-1-E4B-GGUF
- README de referencia sobre uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
