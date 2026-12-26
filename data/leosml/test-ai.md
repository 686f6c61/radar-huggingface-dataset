# leosml/test-ai

## Resumen

`leosml/test-ai` (nombre interno «Собеседник», "Interlocutor") es un modelo de lenguaje causal de muy pequeño tamaño (18,9 millones de parámetros según la model card; 23.510.784 parámetros según los metadatos del Hub) publicado por el usuario `leosml` el 23 de diciembre de 2026. Está diseñado específicamente para mantener conversaciones cortas en ruso, con soporte limitado de inglés para frases simples, y se distribuye tanto en SafeTensors como en GGUF (FP32, 94,8 MB) para su uso directo en LM Studio, Ollama y llama.cpp.

Su relevancia no reside en el rendimiento, sino en su carácter de experimento reproducible y ligero: un transformer de 8 capas y 6 cabezas de atención con ventana de contexto de 256 tokens, entrenado por continuación de un modelo previo del mismo autor («Диалог») mediante 540 pasos de AdamW. Es un caso de estudio útil para quienes quieren entender el ciclo completo de entrenamiento, empaquetado GGUF y despliegue en CPU con menos de 100 MB de huella en disco.

No hay información pública sobre licencia, ni benchmarks, ni evaluación independiente de calidad: la propia model card advierte de que no se ha realizado ninguna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (attention con máscara causal), 8 capas / 6 cabezas |
| Parametros totales | 18.902.784 según model card; 23.510.784 según metadatos del Hub (discrepancia no aclarada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | FP32 en el GGUF publicado (`test-ai-talk-f32.gguf`); no se distribuyen otras cuantizaciones |
| Idiomas soportados | Ruso (principal) e inglés (limitado a frases simples) |
| Licencia | no disponible |
| Formato de pesos | SafeTensors (`talk/model.safetensors`), GGUF (FP32), PyTorch |

Otros datos técnicos: tamaño de estado oculto 384, tamaño del bloque feed-forward 1.536, tokenizador Byte-level BPE con vocabulario de 12.000 tokens, pipeline `text-generation`, compatibilidad declarada con `llama.cpp`, Ollama y LM Studio.

## Arquitectura y entrenamiento

Se trata de un transformer autoregresivo estándar con máscara de atención causal: 8 capas, 6 cabezas de atención, dimensión oculta 384 y capa feed-forward de 1.536. El tipo de arquitectura declarado en el GGUF es GPT-2 para permitir la compatibilidad con llama.cpp, aunque la model card aclara explícitamente que no se reutilizaron los pesos de GPT-2. El tokenizador es un BPE a nivel de byte con 12.000 tokens.

El entrenamiento consiste en una continuación del modelo local «Диалог» (`context.pt`) del mismo autor, orientado a pares de pregunta y respuesta breves, conversaciones cotidianas y ejemplos con turnos previos. La función de pérdida se calculó únicamente sobre los tokens de la respuesta. La última fase constó de 540 pasos de AdamW con tamaño de lote 16, longitud de secuencia 80 y tasa de aprendizaje 0,00009. No hay información disponible sobre volumen total de tokens de entrenamiento, composición del dataset, ni sobre uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en ruso: continúa un diálogo a partir de los últimos turnos.
- Soporte limitado de inglés para frases sencillas, según la propia model card.
- Gestión manual de historial: el script de ejemplo (`talk.py`) pasa las últimas parejas de turnos completas que caben en 256 tokens (hasta 32 pares almacenados en memoria).
- Decodificación greedy con supresión de repeticiones, hasta 90 tokens nuevos en el ejemplo oficial.
- Plantilla de chat en el GGUF que antepone las palabras «Вопрос» ("Pregunta") y «Ответ» ("Respuesta"); no hay instrucciones de sistema.
- Sin visión, sin audio, sin tool calling, sin modo razonamiento y sin capacidades de agente declaradas.
- Compatibilidad declarada con `endpoints_compatible` en los tags del Hub.

## Casos de uso

- Experimentación educativa con modelos de lenguaje: sirve como banco de pruebas para estudiar el flujo completo de entrenamiento (continuación de un checkpoint previo, función de pérdida sobre tokens de respuesta), conversión a GGUF e inferencia en CPU con llama.cpp, dado su tamaño de 94,8 MB.
- Prototipos de chatbot conversacional en ruso en entornos sin GPU: el GGUF FP32 se carga en Ollama o LM Studio dejando la inferencia en CPU (`lms load --gpu off -c 256`), útil para demostraciones offline.
- Pruebas de integración de pipelines de despliegue: al exponer un pipeline `text-generation` estándar y pesos en SafeTensors y GGUF, permite validar extremo a extremo cómo un servicio interno consume modelos del Hub.
- Simulación de diálogos breves de cortesía para generar datos sintéticos de baja calidad o para pruebas de carga de infraestructura, donde el contenido de la respuesta es irrelevante y solo importa el coste por token.
- Evaluación comparativa de metodologías para medir alucinación en modelos pequeños: con 256 tokens de contexto y entrenamiento en dominios cotidianos, es un sujeto razonable para reproducir experimentos de coherencia temática.
- Desarrollo de interfaces de chat con gestión explícita de historial: el código de ejemplo muestra cómo truncar la historia a las últimas parejas de turnos que caben en contexto, patrón aplicable a otros modelos de ventana reducida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se ha realizado una evaluación independiente de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,5 GB en FP32 (el GGUF pesa 94,8 MB y el repo completo 0,2 GB). Cabe en cualquier GPU consumer, incluida una iGPU.
- GPU recomendadas: ninguna en particular; el ejemplo oficial está pensado para ejecutarse en CPU (`torch.set_num_threads(2)`).
- Cabe en GPU consumer: sí, con amplísimo margen (RTX 3060, RTX 4090, etc. están sobredimensionadas para este modelo).
- Opciones de despliegue:
  - llama.cpp con `test-ai-talk-f32.gguf`.
  - Ollama mediante el `Modelfile` publicado (`ollama create test-ai-talk -f Modelfile`).
  - LM Studio con `lms import test-ai-talk-f32.gguf --user-repo leosml/test-ai-talk-GGUF --copy -y`.
  - Python nativo con `torch`, `tokenizers`, `safetensors` y `huggingface_hub`, cargando `talk/talk.py`, `talk/tokenizer.json` y `talk/model.safetensors`.
- Latencia y throughput estimados: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| leosml/test-ai | 18,9 M (model card) / 23,5 M (metadatos) | 256 tokens | ru, en (limitado) | no disponible | Hugging Face, GGUF, Ollama, LM Studio |
| Modelos comparables de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos públicos de benchmarks ni de modelos de referencia declarados por el autor, por lo que no es posible establecer una comparativa fiable con alternativas concretas.

## Limitaciones y advertencias

- Alucinación: la propia model card advierte de que el modelo puede inventar hechos y equivocarse en cálculos.
- Coherencia: puede confundir el tema de la conversación y repetirse; las conversaciones largas se salen parcialmente del contexto de 256 tokens.
- Contexto extremadamente corto: 256 tokens no permiten instrucciones de sistema ni diálogos extensos; la historia debe truncarse manualmente.
- Idiomas: ruso como idioma principal; el inglés está limitado a frases simples. No hay soporte de castellano.
- Licencia no disponible: al no declararse, no se puede asumir permiso para uso comercial. Cualquier uso en producción requeriría contactar con el autor.
- Discrepancia de parámetros: la model card indica 18,9 M y los metadatos del Hub 23,5 M; conviene verificarlo antes de tomar decisiones de dimensionado o reproducción.
- Reproducibilidad: los resultados pueden variar entre el script Python y LM Studio/Ollama por diferencias en el método de decodificación, según reconoce el autor.
- Evaluación: no hay evaluación independiente ni benchmarks; el único ejemplo de diálogo publicado ilustra un intercambio conocido, no un rendimiento general.
- Repositorio de bajo uso: 34 descargas y 1 like en el momento de la consulta, lo que reduce la evidencia comunitaria sobre su comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/leosml/test-ai
- Carpeta de pesos `talk`: https://huggingface.co/leosml/test-ai/tree/main/talk
- Código de inferencia: https://huggingface.co/leosml/test-ai/blob/main/talk/talk.py
- GGUF FP32: https://huggingface.co/leosml/test-ai/resolve/main/test-ai-talk-f32.gguf
- Modelfile para Ollama: https://huggingface.co/leosml/test-ai/resolve/main/Modelfile
- Repositorio GGUF del autor (referenciado en la model card): https://huggingface.co/leosml/test-ai-talk-GGUF
- Directorio COCO64 (experimento de generación de imágenes, no necesario para chat): https://huggingface.co/leosml/test-ai/tree/main/coco64
- Perfil del autor: https://huggingface.co/leosml
