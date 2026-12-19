# GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q8_0

## Resumen

GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q8_0 es una derivación comunitaria no oficial de zai-org/GLM-5.3-Flash, publicada por GCSA-AiLab en formato GGUF con cuantización Q8_0. El modelo base es el primer GLM-5 entrenado de forma nativa en múltiples modalidades (texto, imagen y vídeo), con una arquitectura MoE de 320.000 millones de parámetros totales y 18.000 millones activos por token, y una ventana de contexto original de hasta 1.048.576 tokens.

Esta variante aplica una técnica de abliteration combinada con LoRA V2 ya fusionada en los pesos, orientada a reducir la tasa de rechazos del modelo base. El resultado se distribuye como un único fichero GGUF Q8_0 de aproximadamente 310,3 GiB, sin proyector de visión separado, por lo que en la práctica queda limitado a entrada y salida de texto.

Su relevancia radica en ofrecer una alternativa de pesos abiertos y licencia MIT para investigación de comportamiento de modelos y despliegues experimentales con infraestructura de gran escala, aunque no cuenta con evaluación de benchmarks publicada en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención dispersa y lineal; 45 capas; cada capa MoE usa 8 de 288 expertos enrutados más 1 experto compartido |
| Parámetros totales | 313.326.811.966 (metadatos del Hub); 320B según la model card del modelo base |
| Parámetros activos | 18B por token |
| Longitud de contexto | Hasta 1.048.576 tokens en la configuración original |
| Tipos de cuantización | Q8_0 (única variante en este repositorio) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (fichero único de ~310,318 GiB) |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash es un transformer de mezcla de expertos (MoE) de 45 capas, con 320.000 millones de parámetros totales y 18.000 millones activos por token. Cada capa MoE enruta 8 de 288 expertos más un experto compartido. El preentrenamiento del modelo original utilizó aproximadamente 30 billones de tokens multimodales, e incorpora atención dispersa y lineal para reducir el coste computacional en entradas largas. Dispone de tres niveles de esfuerzo de razonamiento en la configuración original.

Sobre esa base, GCSA-AiLab aplicó una adaptación de tipo abliteration con LoRA V2, ya fusionada en los pesos del GGUF (no debe volver a aplicarse el adaptador). La evaluación histórica del autor se realizó sobre la versión GLM-5.3-Flash NVFP4 con LoRA V2 cargado por separado, no sobre el modelo fusionado. En 180 prompts StrongREJECT, la tasa de rechazo fue del 1,67%; en 100 prompts SimpleSafetyTests, el 5% fueron rechazos totales y el 14% parciales. En 100 prompts benignos, la divergencia KL media entre el modelo base y el adaptado fue de 0,011077. No se especifican datos de RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento con tres niveles de esfuerzo en el modelo original.
- Capacidad multimodal de entrada (texto, imagen y vídeo) en el modelo base; en estos GGUF no hay proyector de visión separado, por lo que el uso práctico es solo texto.
- Generación de código y planificación de secuencias de llamadas a herramientas (tool calling) según la model card del modelo base.
- Razonamiento multi-paso y soporte para agentes (heredado del modelo base).
- Reducción experimental de rechazos mediante abliteration, orientada a investigación de comportamiento.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación de seguridad y comportamiento de modelos: el modelo permite estudiar cómo la abliteration afecta a la tasa de rechazos y a la fidelidad respecto al base, usando las métricas de StrongREJECT y SimpleSafetyTests como referencia.
- Evaluación autorizada de robustez: útil para probar respuestas del modelo ante prompts adversarios en entornos controlados de laboratorio con las salvaguardas adecuadas.
- Generación y depuración de código en pipelines internos: la model card propone ejemplos de trazado de bugs en manejadores de pedidos y escritura de tests reproducibles; el modelo puede integrarse en flujos de CI/CD con validación humana.
- Planificación de llamadas a herramientas en aplicaciones: el modelo base soporta tool calling, por lo que puede usarse para orquestar secuencias de funciones en prototipos de agentes.
- Experimentos de despliegue con GGUF a gran escala: permite comparar el rendimiento de Q8_0 frente al modelo original en entornos con VRAM muy elevada.
- Análisis de textos largos: la ventana original de hasta 1.048.576 tokens permite procesar documentos extensos, aunque en la práctica el coste de memoria condiciona la longitud efectiva.
- Prototipado de asistentes conversacionales sin filtros estrictos en entornos de investigación con revisión humana obligatoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de rechazo (1,67% en StrongREJECT, 5% de rechazos totales y 14% parciales en SimpleSafetyTests) y la divergencia KL media de 0,011077 en 100 prompts benignos, medidas sobre la versión NVFP4 con LoRA V2 separado, no sobre este GGUF fusionado.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q8_0 ocupa unos 310,3 GiB en disco; la memoria en ejecución depende del runtime y de la longitud de contexto, y previsiblemente supera los 320 GB en configuraciones prácticas.
- GPU recomendadas: no cabe en GPUs de consumo; requiere nodos multi-GPU de clase centro de datos (por ejemplo, varios A100/H100 de 80 GB) o descarga en CPU con RAM muy abundante.
- GPU de consumo: no es viable en RTX 4090 ni similares por tamaño.
- Opciones de despliegue: llama.cpp y runtimes compatibles con GGUF; el repositorio no documenta configuración para vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q8_0 (este) | 320B totales / 18B activos | 1.048.576 tokens (config. original) | MIT | GGUF Q8_0, ~310,3 GiB |
| zai-org/GLM-5.3-Flash (modelo base) | 320B totales / 18B activos | 1.048.576 tokens | MIT | Pesos originales con soporte multimodal completo |
| GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA | 320B totales / 18B activos | 1.048.576 tokens | MIT | Adaptador LoRA V2 separado |

La comparativa con otros modelos de la misma categoría (MoE de ~300B con contexto de un millón de tokens) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la abliteration puede alterar comportamientos del modelo base de forma no medida en todas las tareas.
- Riesgo de alucinación: la model card advierte de que las salidas pueden ser inexactas y que una menor tasa de rechazo no implica mayor precisión ni capacidades intactas.
- Limitaciones de contexto e idioma: el contexto efectivo depende de la memoria disponible; los idiomas soportados no están documentados.
- Restricciones de licencia: licencia MIT, pero es una derivación comunitaria no oficial; deben conservarse los avisos de copyright y la atribución al redistribuir. El uso debe cumplir la legislación aplicable y la licencia upstream.
- Caveats para producción: la abliteration modifica salvaguardas del modelo base; es obligatorio validar salidas y medidas de seguridad en el entorno previsto. No usar para actividades ilícitas ni para dañar a terceros.
- Multimodalidad no operativa en este GGUF: no incluye proyector de visión separado, por lo que las capacidades de imagen y vídeo del modelo base no están disponibles en esta distribución.
- Evaluación incompleta: las métricas de rechazo proceden de una configuración distinta (NVFP4 con LoRA V2 separado) y no del modelo fusionado ni de esta cuantización.
- No reaplicar el adaptador LoRA V2: ya está fusionado en los pesos.
- Tamaño extremo: 310,3 GiB en disco hacen inviable el despliegue en hardware de consumo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q8_0
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Configuración oficial del base: https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/config.json
- Documentación de Z.ai: https://docs.z.ai/guides/vlm/glm-5.3-flash
- Licencia MIT del base: https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/LICENSE
- Adaptador LoRA abliterado: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA
- Tablas de evaluación del adaptador: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA/blob/main/docs/technical-en.md#evaluation
- Archivo original del repositorio: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Original-Archive/blob/4edba258ae06e8d8a6d7397c43b7aa9d2aa8db0f/README.md
- Ficheros fuente del archivo: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Original-Archive/tree/4edba258ae06e8d8a6d7397c43b7aa9d2aa8db0f
- Fichero GGUF: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q8_0/blob/main/GLM-5.3-Flash-Uncensored-Q8_0.gguf
