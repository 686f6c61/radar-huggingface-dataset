# mahiru0612/mini-ocr-qwen3vl-2b-v4-ablation_p1_5050

## Resumen

mini-ocr-qwen3vl-2b-v4-ablation_p1_5050 es un adaptador LoRA (PEFT) publicado por el usuario mahiru0612 sobre el modelo base Qwen/Qwen3-VL-2B-Instruct. Se trata de un ajuste fino orientado a tareas de OCR y extracción de texto a partir de imágenes, a juzgar por el nombre del repositorio, aunque la model card no documenta explícitamente el objetivo, los datos ni el procedimiento de entrenamiento. El repositorio contiene únicamente los pesos del adaptador (0,3 GB en formato safetensors), no el modelo completo.

El modelo base, Qwen3-VL-2B-Instruct, es un modelo multimodal de la familia Qwen3-VL desarrollada por Alibaba, con aproximadamente 2.000 millones de parámetros y capacidad de procesamiento de visión y lenguaje. El adaptador hereda por tanto la arquitectura transformer del base y añade una capa de pesos de bajo rango entrenados para la tarea específica de OCR. El sufijo "ablation_p1_5050" sugiere que forma parte de un barrido de ablación con una configuración concreta (posiblemente proporción 50/50 de datos o de módulos adaptados), pero no hay documentación que lo confirme.

La relevancia de esta ficha es limitada: se trata de un artefacto de investigación sin métricas publicadas, sin licencia declarada y sin descargas. Resulta útil únicamente como referencia para quienes quieran reproducir o inspeccionar un experimento de ajuste fino de OCR sobre Qwen3-VL-2B. No se recomienda su uso en producción sin una evaluación propia y sin aclarar la licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal Qwen3-VL-2B-Instruct |
| Parametros totales | No disponible para el adaptador; el base tiene ~2.000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base, no documentada aquí) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con la librería PEFT (versión 0.22.0 según la model card) sobre Qwen/Qwen3-VL-2B-Instruct. No se especifican el rango, el alpha, los módulos objetivo ni la proporción de parámetros entrenables. El nombre del repositorio incluye "ablation_p1_5050", lo que apunta a un experimento de ablación con una configuración concreta, pero la model card no describe la hipótesis ni las variantes comparadas.

No hay información sobre el conjunto de datos de entrenamiento, el número de tokens, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan hiperparámetros, régimen de precisión (fp16, bf16, etc.) ni infraestructura de cómputo. Toda la sección de entrenamiento de la model card está marcada como "[More Information Needed]".

## Capacidades

- Generación de texto y, presumiblemente, extracción de texto desde imágenes (OCR), dado el nombre del repositorio; no confirmado en la documentación.
- Procesamiento multimodal heredado del base Qwen3-VL-2B-Instruct (visión y lenguaje).
- Soporte de tool calling y function calling: no documentado para este adaptador; el base lo soporta según su propia model card.
- Razonamiento multi-paso y uso como agente: no documentado para este adaptador.
- Capacidades multilingües: no documentadas; dependen del base.
- Modo de razonamiento con etiquetas think: no documentado para este adaptador.

## Casos de uso

- Extracción de texto en documentos escaneados: el adaptador se aplicaría sobre el base para digitalizar facturas, albaranes o formularios, aprovechando el ajuste específico de OCR. Requiere validación propia al no haber métricas.
- Digitalización de archivos históricos: para proyectos de preservación documental donde se necesite transcribir texto impreso a partir de imágenes, con revisión humana posterior.
- Preprocesado en pipelines de RAG: convertir PDFs e imágenes en texto indexable antes de la recuperación, usando el adaptador como paso de OCR dentro de un pipeline mayor.
- Investigación en ajuste fino multimodal: sirve como punto de partida o referencia para reproducir experimentos de LoRA sobre Qwen3-VL-2B en tareas de visión-lenguaje.
- Evaluación comparativa de ablaciones: útil para quienes quieran contrastar configuraciones de entrenamiento (el sufijo "ablation" sugiere este propósito), midiendo diferencias de calidad en OCR.
- Prototipado en entornos con recursos limitados: al ser un adaptador sobre un modelo de 2B, puede ejecutarse en GPUs de consumo, lo que facilita pruebas rápidas antes de escalar a modelos mayores.
- Automatización de lectura de matrículas o etiquetas: en escenarios industriales o logísticos, con la cautela de que no hay datos de precisión publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un adaptador sobre un modelo de ~2B, el base en fp16 requiere aproximadamente 4-5 GB; en cuantización de 4 bits, en torno a 1,5-2 GB. El adaptador añade una fracción mínima (0,3 GB en disco).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para inferencia local; A100 o H100 si se despliega a escala o se entrena.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 8 GB o más en fp16, y en GPUs de 4-6 GB con cuantización.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; llama.cpp u Ollama si se fusiona el adaptador con el base y se convierte a GGUF; vLLM o TGI para servir el modelo fusionado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mini-ocr-qwen3vl-2b-v4-ablation_p1_5050 | ~2B (base) + LoRA | No disponible | No disponible | Hugging Face, 0 descargas | Adaptador de investigación sin métricas |
| Qwen/Qwen3-VL-2B-Instruct | ~2B | No disponible en esta ficha | Según el modelo base (consultar su card) | Hugging Face, ampliamente disponible | Modelo base multimodal oficial |
| Alternativas OCR especializadas (p. ej. modelos dedicados de OCR) | Variable | Variable | Variable | Variable | No se dispone de datos concretos en la información proporcionada |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La model card está prácticamente vacía: no hay información sobre datos, entrenamiento, evaluación ni uso previsto.
- No se declara licencia, lo que impide determinar si el uso comercial está permitido; además, la licencia del adaptador debe ser compatible con la del modelo base Qwen3-VL-2B-Instruct.
- Sin métricas de OCR publicadas: no hay evidencia de que el adaptador mejore al base en ninguna tarea concreta.
- Riesgo de alucinación inherente al modelo base, especialmente en la transcripción de texto poco legible o en imágenes de baja calidad.
- Posibles sesgos heredados del base y de los datos de ajuste, no documentados.
- Idiomas soportados no especificados; el rendimiento en castellano u otros idiomas distintos del inglés o chino es desconocido.
- Cero descargas y cero likes: no hay señal de validación por parte de la comunidad.
- El repositorio contiene solo el adaptador; es necesario descargar el modelo base por separado y cargarlo con PEFT.
- No apto para producción sin una evaluación exhaustiva propia y sin aclarar la licencia.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/mahiru0612/mini-ocr-qwen3vl-2b-v4-ablation_p1_5050
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Paper de referencia citado en la model card (Lacoste et al., 2019, sobre impacto ambiental): https://arxiv.org/abs/1910.09700
- Librería PEFT: https://github.com/huggingface/peft
