# bkey-inc/bmoni-agent-lfm3

## Resumen

BMONI agent es un paquete de artefactos para inferencia en dispositivo (on-device) publicado por bkey-inc para su aplicación BMONI. No se trata de un modelo entrenado desde cero, sino de un ajuste fino del modelo multimodal LiquidAI/LFM3-Omni-2B orientado a las herramientas de agente propias de la aplicación (denominado internamente "ft6"), distribuido en cuantización Q4_0 en formato GGUF junto con el proyector multimodal original sin modificar.

El repositorio incluye además dos componentes de voz: Silero VAD (detección de actividad de voz) y Pipecat Smart Turn v3.2 (detección de fin de turno), ambos en formato ONNX para ejecución en CPU. El conjunto está pensado para que la app BMONI los descargue en tiempo de ejecución y ejecute un asistente conversacional con voz y visión localmente, sin depender de la nube.

La relevancia es acotada: es un artefacto de distribución de una aplicación concreta, con cero descargas y cero likes en el momento de la consulta, y sin model card técnica descriptiva más allá de la tabla de ficheros y sus hashes. Los metadatos del Hub indican 1.728.801.600 parámetros de pesos completos y un tamaño de repositorio de 1,3 GB, coherente con la cuantización Q4_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la de LiquidAI/LFM3-Omni-2B; no detallada en la model card) |
| Parametros totales | 1.728.801.600 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (GGUF); proyector multimodal en Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (etiqueta `license:other`); componentes de voz con licencias MIT (Silero VAD) y BSD-2-Clause (Smart Turn) |
| Formato de pesos | GGUF (modelo y proyector multimodal), ONNX (VAD y detección de turno); etiqueta `onnx` en el Hub |
| Tamano del repositorio | 1,3 GB |
| Modelo base | LiquidAI/LFM3-Omni-2B |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni del ajuste. Por los metadatos se sabe que parte de LiquidAI/LFM3-Omni-2B, un modelo multimodal de la familia LFM3 de Liquid AI, y que bkey-inc ha aplicado un ajuste fino ("ft6") sobre las herramientas de agente de BMONI. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otra etapa de alineación.

El paquete incorpora un proyector multimodal tomado sin modificar de LiquidAI/LFM3-Omni-2B-GGUF, lo que confirma que la capacidad de visión se conserva respecto al modelo base. Los dos modelos ONNX de voz (Silero VAD y Pipecat Smart Turn v3.2) son componentes de terceros que no forman parte del transformer y se ejecutan en CPU para segmentar audio y detectar el final del turno de habla. No hay información sobre innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto conversacional, heredada del modelo base LFM3-Omni-2B.
- Entrada multimodal de imagen mediante el proyector multimodal incluido.
- Entrada de audio y flujo de voz: el paquete integra VAD (Silero) y detección de fin de turno (Smart Turn v3.2) para construir un pipeline de voz completo.
- Uso como agente con las herramientas propias de BMONI: el ajuste ft6 está orientado a las tool calls de la aplicación, aunque la model card no enumera qué herramientas son ni su esquema.
- Ejecución local en dispositivo: los formatos GGUF y ONNX permiten inferencia sin conexión.
- Capacidades multilingües: no disponible.
- Modo de razonamiento explícito (thinking): no disponible.

## Casos de uso

- Asistente de voz en la app BMONI: el paquete está diseñado exactamente para esto; Silero VAD detecta cuándo habla el usuario y Smart Turn v3.2 decide cuándo ha terminado el turno, lo que permite conversaciones por voz naturales sin pulsar botones.
- Asistente conversacional sin conexión: al distribuirse en GGUF Q4_0 con un tamaño de repo de 1,3 GB, puede ejecutarse en el dispositivo del usuario y mantener la conversación fuera de la nube, útil en entornos con conectividad limitada o requisitos de privacidad.
- Descripción de imágenes en local: el proyector multimodal permite pasar imágenes al modelo para tareas de captioning o respuesta a preguntas visuales dentro de la app.
- Automatización de tareas mediante las herramientas de BMONI: el ajuste ft6 está especializado en las tool calls de la aplicación, de modo que el modelo puede invocar acciones internas (consultas, comandos) en lugar de limitarse a responder texto.
- Prototipado de pipelines de voz con llama.cpp: los ficheros GGUF y los ONNX de voz son reutilizables para montar un asistente de voz completo en local con componentes estándar del ecosistema.
- Evaluación de ajustes finos sobre LFM3-Omni-2B: sirve como referencia de cómo un tercero adapta el modelo base a un conjunto cerrado de herramientas y lo empaqueta para distribución móvil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 1,3 GB en total, de los cuales el GGUF Q4_0 del modelo ronda 1 GB; la inferencia completa cabe holgadamente en 2-3 GB de memoria, incluyendo el proyector multimodal y el contexto.
- GPU recomendadas: al ser un modelo de ~1,7 mil millones de parámetros en Q4_0, puede ejecutarse en GPU de consumo modestas (RTX 3060, RTX 4060, GPUs integradas con suficiente memoria compartida) y en CPU. No se dispone de datos de rendimiento para A100/H100, donde el modelo estaría infrautilizado.
- Cabe en GPU de consumo: sí, con margen amplio; también en dispositivos móviles de gama alta mediante backends GGUF.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio) para el GGUF; ONNX Runtime para los modelos de voz; el Hub indica compatibilidad con endpoints (`endpoints_compatible`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bmoni-agent-lfm3 | ~1,73 B | no disponible | Sí (imagen y audio vía pipeline) | LFM Open License v1.0 | GGUF + ONNX en Hugging Face |
| LiquidAI/LFM3-Omni-2B | ~2 B (nominal) | no disponible | Sí | LFM Open License v1.0 | Pesos originales en Hugging Face |
| Qwen2.5-Omni-3B (referencia de categoría) | ~3 B | no disponible en esta ficha | Sí (texto, imagen, audio) | según variante | Pesos y GGUF comunitarios |

La comparación con alternativas de la misma categoría (modelos omni pequeños para dispositivo) no puede completarse con datos verificados en la información proporcionada; los datos de la fila de Qwen2.5-Omni-3B son orientativos de categoría y no se han contrastado aquí.

## Limitaciones y advertencias

- Artefacto específico de una aplicación: el ajuste ft6 está entrenado para las herramientas de BMONI; fuera de ese contexto su comportamiento en tool calling puede degradarse.
- Documentación mínima: la model card no describe arquitectura, contexto, idiomas ni dataset de entrenamiento, lo que dificulta evaluar su calidad antes de usarlo.
- Licencia LFM Open License v1.0: es una licencia propia con posibles restricciones de uso comercial; hay que revisar el fichero LICENSE antes de integrarlo en productos.
- Componentes con licencias distintas: Silero VAD es MIT y Smart Turn v3.2 es BSD-2-Clause; deben conservarse sus avisos de licencia al redistribuir.
- Riesgo de alucinación: inherente a los modelos de ~2 B de parámetros, especialmente en tareas de razonamiento o datos factuales.
- Cuantización Q4_0: introduce pérdida de precisión respecto a los pesos originales del modelo base; no hay evaluación publicada del impacto.
- Idiomas y sesgos: no disponibles; no se puede asumir un buen rendimiento en castellano sin evaluarlo.
- Sin tracción verificable: cero descargas y cero likes en el momento de la consulta, sin benchmarks ni evaluaciones de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bkey-inc/bmoni-agent-lfm3
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- GGUF del modelo base (origen del proyector multimodal): https://huggingface.co/LiquidAI/LFM3-Omni-2B-GGUF
- Silero VAD: https://github.com/snakers4/silero-vad
- Pipecat Smart Turn: https://github.com/pipecat-ai/smart-turn
