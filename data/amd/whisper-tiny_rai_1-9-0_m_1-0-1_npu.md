# amd/whisper-tiny_rai_1.9.0_m_1.0.1_npu

## Resumen

`amd/whisper-tiny_rai_1.9.0_m_1.0.1_npu` es una exportación optimizada del modelo de reconocimiento automático de voz (ASR) `openai/whisper-tiny`, publicada por AMD para su ejecución sobre las NPU (unidades de procesamiento neuronal) de la plataforma Ryzen AI. El modelo no introduce cambios en los pesos de partida de Whisper, sino que se distribuye en formato ONNX cuantizado, empaquetado con la cadena de herramientas RAI (Ryzen AI) en versiones 1.9.0 (runtime) y 1.0.1 (modelo), de modo que pueda desplegarse sobre el motor de inferencia de AMD sin necesidad de reconvertir el modelo original.

El modelo hereda la arquitectura transformer encoder-decoder de Whisper tiny, con aproximadamente 39 millones de parámetros, y está pensado para transcripción de audio en tiempo real o de baja latencia en equipos con CPU Ryzen AI y NPU integrada (por ejemplo, portátiles con arquitectura XDNA/XDNA2). El interés práctico está en la posibilidad de ejecutar ASR local sin GPU dedicada y con consumo energético reducido, algo relevante para aplicaciones de dictado, subtitulado o asistentes de voz en el borde.

La información pública disponible es escasa: el repositorio está sujeto a acceso restringido (gated), no declara idiomas soportados y no incluye datos de benchmarks propios ni detalles adicionales sobre el proceso de cuantización más allá de lo que indican las etiquetas. Por tanto, esta ficha se apoya en las características conocidas del modelo base y en las convenciones de la familia Ryzen AI, marcando explícitamente como "no disponible" todo aquello que no se ha publicado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), exportado a ONNX y optimizado para NPU Ryzen AI |
| Parámetros totales | ~39 millones (heredados de openai/whisper-tiny) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper tiny trabaja con ventanas de audio de 30 s) |
| Tipos de cuantización | cuantización para NPU Ryzen AI (nivel exacto no disponible) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (runtime Ryzen AI); repo de 0,2 GB |
| Modelo base | openai/whisper-tiny |
| Acceso | restringido (gated) en Hugging Face |
| Versiones de toolchain | RAI 1.9.0 / modelo 1.0.1 |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint `openai/whisper-tiny`, un transformer encoder-decoder entrenado por OpenAI sobre aproximadamente 680.000 horas de audio débilmente supervisado, con 39 millones de parámetros y capacidad para transcribir audio de 30 segundos por ventana. Whisper se entrena como un modelo multitarea: transcripción, traducción al inglés y detección de idioma, usando tokens especiales de tarea e idioma. No hay información pública sobre reentrenamiento o ajuste fino adicional por parte de AMD; el trabajo se centra en la exportación a ONNX y la optimización para el compilador y runtime de Ryzen AI.

La innovación relevante no está en el modelo lingüístico sino en el pipeline de despliegue: el paquete incluye los grafos ONNX adaptados a la NPU (operadores soportados, precisión reducida y particionado encoder/decoder), de forma que la inferencia pueda repartirse entre CPU y NPU. No se han publicado detalles sobre el esquema exacto de cuantización (por ejemplo, INT8 frente a otras precisiones), el proceso de calibración ni los datos usados para ello. Tampoco hay información sobre decodificación especulativa ni otras técnicas de aceleración más allá de la propia NPU.

## Capacidades

- Reconocimiento automático de voz (ASR): transcripción de audio a texto en formato de un solo paso, heredado de Whisper tiny.
- Detección de idioma y transcripción multilingüe (según el comportamiento del modelo base; la lista concreta de idiomas no está declarada en la ficha de AMD).
- Traducción de voz al inglés, capacidad nativa de Whisper (tarea `translate`).
- Procesamiento de audio en ventanas de 30 segundos con marcas de tiempo a nivel de segmento (según Whisper tiny).
- Ejecución sobre NPU Ryzen AI con runtime RAI 1.9.0, orientada a inferencia local de baja latencia.
- No se ha documentado soporte de tool calling, function calling, razonamiento multi-paso ni modo thinking.
- No se ha documentado soporte de visión ni audio más allá de la entrada de voz estándar de Whisper.

## Casos de uso

- Dictado local en portátiles Ryzen AI: el modelo puede transcribir voz a texto en tiempo real usando la NPU, liberando la CPU y reduciendo el consumo frente a una ejecución puramente en CPU o GPU.
- Subtitulado automático de reuniones y videollamadas: al ejecutarse en el propio dispositivo, permite generar subtítulos sin enviar audio a la nube, lo que ayuda a cumplir requisitos de privacidad.
- Asistentes de voz embebidos: integración en aplicaciones de escritorio que necesitan comandos de voz con latencia baja y sin conexión.
- Transcripción de notas de voz en aplicaciones móviles o de borde con hardware AMD: útil cuando no hay GPU dedicada y se busca un consumo energético contenido.
- Preprocesado de audio en pipelines de datos: conversión masiva de clips cortos a texto en estaciones de trabajo con NPU, como paso previo a indexación o búsqueda.
- Prototipado de productos de accesibilidad: subtitulado en vivo para personas con discapacidad auditiva en entornos locales, con la ventaja de no depender de servicios externos.
- Evaluación de la cadena Ryzen AI: servir como modelo de referencia para medir el rendimiento de la NPU en tareas de ASR antes de migrar a modelos Whisper de mayor tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La ficha de Hugging Face no incluye métricas de WER, latencia ni throughput para esta conversión concreta, y tampoco se ofrecen comparaciones con otras implementaciones de Whisper tiny.

## Requisitos de hardware

- Hardware objetivo: NPU integrada en plataformas AMD Ryzen AI (arquitecturas XDNA/XDNA2), con runtime RAI 1.9.0.
- VRAM: no aplica; el modelo está pensado para ejecutarse en NPU/CPU sin GPU dedicada. El repositorio ocupa 0,2 GB, lo que da una idea del espacio en disco necesario.
- GPU dedicadas: no se documenta soporte para A100, H100 ni RTX 4090 en esta distribución; el paquete está orientado a NPU AMD.
- GPU de consumo: no disponible; la ruta prevista es la NPU Ryzen AI, no una GPU discreta.
- Opciones de despliegue: runtime Ryzen AI (RAI) con los grafos ONNX incluidos; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| amd/whisper-tiny_rai_1.9.0_m_1.0.1_npu | ~39 M | ventanas de 30 s (heredado) | apache-2.0 | ONNX para NPU Ryzen AI | Conversión de AMD, acceso restringido, sin benchmarks publicados |
| openai/whisper-tiny | ~39 M | ventanas de 30 s | apache-2.0 | PyTorch / safetensors | Modelo original, ejecutable en CPU/GPU, ampliamente soportado |
| openai/whisper-base | ~74 M | ventanas de 30 s | apache-2.0 | PyTorch / safetensors | Mayor precisión a costa de más cómputo |
| whisper.cpp (tiny) | ~39 M | ventanas de 30 s | MIT (implementación) | GGUF / C++ | Alternativa para CPU sin NPU, muy extendida en el borde |

La comparación con modelos de la misma categoría (ASR ligero) muestra que la propuesta de AMD se diferencia por el soporte nativo de NPU, no por calidad de transcripción, que se mantiene ligada al checkpoint original de Whisper tiny.

## Limitaciones y advertencias

- El acceso al repositorio está restringido: es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- No hay información publicada sobre idiomas soportados ni sobre el impacto de la cuantización en la precisión de transcripción (WER).
- Whisper tiny es el modelo más pequeño de la familia Whisper y presenta una precisión inferior a versiones mayores, especialmente en audio con ruido, acentos marcados o vocabulario técnico.
- Riesgo de alucinación: Whisper puede generar texto inventado en segmentos con silencio, ruido o audio musical; conviene aplicar umbrales de confianza y filtros posteriores.
- Sesgos heredados del corpus de entrenamiento de OpenAI (mayor representación de inglés y de determinados acentos).
- Dependencia de la cadena Ryzen AI y de hardware AMD compatible; no es portable directamente a otras plataformas sin reconversión.
- La licencia apache-2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones de acceso al repositorio y de las licencias del runtime Ryzen AI.
- No apto para aplicaciones críticas sin validación previa: no hay benchmarks ni documentación de robustez para esta conversión concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amd/whisper-tiny_rai_1.9.0_m_1.0.1_npu
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- Repositorio oficial de Whisper: https://github.com/openai/whisper
- Documentación de Ryzen AI: https://ryzenai.docs.amd.com/
