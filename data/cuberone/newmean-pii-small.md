# cuberone/Newmean-PII-Small

## Resumen

Newmean PII Small for Dabbed es una redistribución del modelo `newmean-ai/pii-small` en formato ONNX cuantizado a Q4, publicada por el usuario `cuberone` como subset sin modificaciones del release original. El modelo resuelve una tarea concreta de procesamiento de lenguaje natural: el etiquetado de tokens (token classification) para detectar información personal identificable (PII) en texto reconocido. Su propósito práctico es servir como componente de privacidad en la aplicación Dabbed para macOS, que señala posibles datos personales en texto OCR antes de que el usuario comparta una imagen.

Según la model card del autor, se utiliza el modelo ONNX Q4 y el tokenizador web originales sin fine-tuning ni conversión adicional, con un tamaño combinado de 7.922.830 bytes (aproximadamente 7,9 MB). El modelo se distribuye bajo licencia Apache 2.0 y pertenece al pipeline `token-classification` de Hugging Face. No se dispone de información sobre arquitectura interna, número de parámetros, contexto ni idiomas soportados en la información proporcionada.

La relevancia actual del modelo radica en su tamaño reducido y su formato ONNX, que permiten ejecutar detección de PII en local en equipos de escritorio sin depender de servicios en la nube, un patrón cada vez más demandado para aplicaciones de privacidad.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de token classification, base `newmean-ai/pii-small`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4 (ONNX cuantizado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la información proporcionada. Los metadatos indican que se trata de un modelo de `token-classification` derivado de `newmean-ai/pii-small`, distribuido en formato ONNX cuantizado a Q4. La model card señala explícitamente que no se realizó fine-tuning ni conversión adicional por parte de `cuberone`: se trata de un subset sin modificar del release original de newmean.ai.

Tampoco se documentan en la información disponible los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) ni innovaciones técnicas específicas. El paquete incluye el modelo ONNX Q4 y el tokenizador web original, con un total combinado de 7.922.830 bytes. Para detalles sobre el entrenamiento y créditos de terceros, la model card remite al README, LICENSE y NOTICE del modelo original.

## Capacidades

- Etiquetado de tokens para detección de información personal identificable (PII) en texto.
- Procesamiento de texto reconocido por OCR (el caso de uso declarado es señalar PII en texto reconocido en macOS).
- Ejecución local mediante modelo ONNX cuantizado, sin dependencia de servicios externos.
- Integración con el SDK de Newmean según la model card.
- Capacidades multilingües: no disponible.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible (el pipeline es token classification, no generación).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Protección de privacidad en capturas de pantalla en macOS: Dabbed ejecuta el modelo sobre el texto OCR de una imagen antes de compartirla y señala posibles datos personales, gracias al formato ONNX Q4 de bajo peso (7,9 MB combinados con el tokenizador).
- Redacción previa de documentos antes de enviarlos por correo: el modelo puede etiquetar nombres, direcciones u otros identificadores en el texto extraído para que el usuario los revise o elimine.
- Anonimización en pipelines de OCR: integrado como paso de token classification tras un motor OCR, permite marcar entidades sensibles antes de almacenar o indexar el texto.
- Cumplimiento de RGPD en flujos internos: al ejecutarse en local con ONNX, facilita detectar PII sin enviar documentos a servicios en la nube, reduciendo la superficie de exposición de datos.
- Filtrado de logs y transcripciones: el modelo puede preprocesar transcripciones o registros para señalar fragmentos con posible información personal antes de su archivado.
- Componente de aplicaciones de escritorio multiplataforma: al estar en ONNX, puede desplegarse con runtimes como ONNX Runtime en Windows, Linux y macOS sin GPU dedicada, dado el reducido tamaño del artefacto.
- Revisión asistida de imágenes compartidas: la propia model card recomienda revisar la imagen original antes de compartirla, de modo que el modelo actúa como una segunda capa de aviso y no como garantía.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto combinado (modelo ONNX Q4 más tokenizador) ocupa 7.922.830 bytes, por lo que es apto para ejecución en CPU.
- GPU recomendadas: no disponible; no se requieren GPU para el caso de uso declarado (ejecución local en Mac mediante el SDK de Newmean).
- Compatibilidad con GPU de consumo: previsiblemente sí por el tamaño reducido del artefacto, aunque no se documenta en la información disponible.
- Opciones de despliegue: ONNX Runtime (formato nativo del artefacto) y el SDK de Newmean citado en la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Newmean PII Small for Dabbed (`cuberone`) | no disponible | no disponible | ONNX Q4 | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| `newmean-ai/pii-small` (original) | no disponible | no disponible | no disponible | Apache 2.0 (según la model card del subset) | Hugging Face, release original con revisión fijada |
| Otras alternativas de detección de PII | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer comparativas de rendimiento con modelos de la misma categoría.

## Limitaciones y advertencias

- La model card advierte de que el reconocimiento y la detección pueden pasar por alto contenido sensible y también señalar texto inocuo (falsos negativos y falsos positivos).
- El modelo actúa como aviso, no como garantía: el autor recomienda revisar la imagen original antes de compartirla.
- No se dispone de información sobre sesgos, idiomas soportados ni calidad por dominio.
- Riesgo de alucinación: no aplica en sentido generativo, pero la clasificación puede producir etiquetas incorrectas.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse el LICENSE y el NOTICE del modelo original, incluidos los créditos de terceros.
- Es un subset sin modificar de un release concreto (`1c272b3335bb8ed24efcccab41fff6e761707d31`); conviene fijar esa revisión para reproducibilidad.
- El repositorio figura con 0 descargas y 0 likes y un tamaño de 0.0 GB en los metadatos, lo que puede indicar que los archivos pesados se almacenan de forma externa o que el artefacto está referenciado y no alojado directamente.
- No se documentan parámetros, contexto ni requisitos de hardware, lo que limita la evaluación técnica independiente.

## Enlaces

- Hugging Face: https://huggingface.co/cuberone/Newmean-PII-Small
- Modelo base: https://huggingface.co/newmean-ai/pii-small
- Release original (revisión fijada): https://huggingface.co/newmean-ai/pii-small/tree/1c272b3335bb8ed24efcccab41fff6e761707d31
- Model card original: https://huggingface.co/newmean-ai/pii-small/blob/1c272b3335bb8ed24efcccab41fff6e761707d31/README.md
