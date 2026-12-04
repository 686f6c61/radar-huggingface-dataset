# keizodev/tuzuri-0.1b-demo

## Resumen

Tuzuri-0.1B Demo es un espacio de demostración publicado en Hugging Face por el usuario keizodev que ejecuta en CPU el modelo de lenguaje TuzuriLM 140M, un transformer de aproximadamente 138 millones de parámetros orientado a conversación en japonés. El espacio no contiene los pesos del modelo: descarga el repositorio `keizodev/tuzurillm` y realiza inferencia con una implementación nativa en PyTorch, sin soporte de la librería `transformers`. La licencia declarada es MIT tanto para los artefactos del modelo como para el código.

El modelo se presenta explícitamente como experimental y el autor advierte de que no debe usarse en producción ni para decisiones importantes. Se trata, por tanto, de una pieza de investigación y demostración de escala reducida (clase 0,1B), no de un modelo competitivo frente a los LLM actuales de uso general. Su relevancia es limitada y circunscrita al ámbito de los modelos pequeños en japonés y a la experimentación con inferencia en CPU.

La información pública disponible es muy escasa: no se detallan la arquitectura interna, los datos de entrenamiento, la longitud de contexto, los idiomas soportados más allá del japonés mencionado en la descripción, ni resultados de benchmarks. Esta ficha refleja únicamente lo que puede verificarse en la model card y en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles); implementación nativa en PyTorch, no compatible con `transformers` |
| Parametros totales | 138.437.376 (clase 0,1B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la demo ejecuta los pesos en CPU) |
| Idiomas soportados | japonés (según la descripción de la demo); otros idiomas no disponibles |
| Licencia | MIT (modelo y código) |
| Formato de pesos | no disponible (pesos alojados en `keizodev/tuzurillm`, no incluidos en el Space) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo más allá de identificarlo como TuzuriLM 140M y señalar que se ejecuta mediante una implementación propia en PyTorch, sin integración con `transformers`. No se especifican el número de capas, la dimensión del modelo, el mecanismo de atención, la tokenización ni la composición del vocabulario. Tampoco se indica si emplea técnicas como atención lineal, decodificación especulativa o arquitecturas híbridas.

No hay información sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF, DPO u otras fases de alineación. El autor clasifica el modelo como experimental y orientado a diálogo en japonés, pero no aporta detalles sobre el corpus ni sobre el proceso de ajuste conversacional.

## Capacidades

- Generación de texto conversacional en japonés, según la descripción de la demo.
- Diálogo multi-turno: la demo se presenta como un espacio de conversación, aunque no se especifica la gestión de contexto.
- Inferencia en CPU: el modelo está pensado para ejecutarse sin GPU mediante PyTorch nativo.
- No hay información sobre tool calling, function calling ni soporte de agentes.
- No hay información sobre capacidades de código, matemáticas, visión o audio.
- No hay información sobre modo de razonamiento (thinking) ni etiquetas think.
- Capacidades multilingües: no disponibles; solo se menciona el japonés.

## Casos de uso

- Demostración educativa de inferencia en CPU: el Space sirve para ilustrar cómo desplegar un modelo pequeño de PyTorch sin `transformers`, útil en docencia y experimentación con infraestructura mínima.
- Pruebas de concepto de diálogo en japonés: permite validar pipelines de conversación a pequeña escala antes de migrar a modelos mayores.
- Investigación sobre modelos de menos de 200 millones de parámetros: sirve como referencia para estudiar el comportamiento de LLM de escala reducida en tareas de generación de texto.
- Evaluación de implementaciones nativas en PyTorch: útil para comparar el rendimiento de código propio frente a librerías estándar en entornos sin GPU.
- Prototipado de interfaces Gradio: la demo incluye una app Gradio 6.33.0 sobre Python 3.12 que puede reutilizarse como plantilla para otros modelos.
- Entornos con recursos muy limitados: al ejecutarse en CPU, puede integrarse en dispositivos sin acelerador para pruebas de latencia y viabilidad.
- No se recomienda su uso en atención al cliente, generación de código en producción ni tareas que requieran fiabilidad, dado el carácter experimental del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para la demo, que se ejecuta en CPU; para inferencia en GPU, un modelo de 138 millones de parámetros en fp32 ocuparía aproximadamente 0,55 GB de pesos, aunque este dato no está confirmado en la documentación.
- GPU recomendadas: no disponibles; cualquier GPU consumer moderna podría alojar los pesos, pero no hay datos oficiales de compatibilidad.
- Cabe en GPU consumer: previsiblemente sí por tamaño, aunque no hay confirmación del autor.
- Opciones de despliegue: PyTorch nativo (requisito de la implementación); no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparación rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo experimental: el autor advierte explícitamente de que no debe usarse en producción ni para decisiones importantes.
- Ausencia de benchmarks: no hay evidencia publicada sobre calidad, sesgos o robustez.
- Idiomas: solo se documenta el japonés; el comportamiento en castellano u otros idiomas es desconocido.
- Contexto: se desconoce la longitud máxima de contexto, lo que impide garantizar conversaciones largas.
- Compatibilidad: no es compatible con `transformers`, lo que limita su integración en ecosistemas estándar y requiere código propio.
- Pesos no incluidos en el Space: la demo descarga el modelo desde otro repositorio, lo que añade una dependencia externa.
- Licencia MIT: permite uso comercial, pero el carácter experimental y la falta de documentación desaconsejan su explotación en entornos reales.
- Riesgo de alucinación y sesgos: no evaluado ni documentado por el autor.

## Enlaces

- Espacio de demostración en Hugging Face: https://huggingface.co/keizodev/tuzuri-0.1b-demo
- Repositorio del modelo: https://huggingface.co/keizodev/tuzurillm
