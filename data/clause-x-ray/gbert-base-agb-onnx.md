# clause-x-ray/gbert-base-agb-onnx

## Resumen

`clause-x-ray/gbert-base-agb-onnx` es la versión exportada a ONNX y cuantizada a int8 del clasificador de temas legales `clause-x-ray/gbert-base-agb`, desarrollado por el proyecto Clause X-ray. El modelo toma cláusulas de términos y condiciones (AGB, *Allgemeine Geschäftsbedingungen*) en alemán y las clasifica en una de 22 categorías temáticas definidas en `id2label` de `config.json`. Está pensado para ejecutarse localmente con `onnxruntime`, tanto en la aplicación de escritorio de Clause X-ray como en su versión web.

La arquitectura subyacente es GBERT-base (familia BERT, encoder transformer de 12 capas), con una longitud máxima de secuencia de 512 tokens y tokenización mediante `tokenizer.json`. La cuantización dinámica de pesos a int8 reduce el tamaño del repositorio a aproximadamente 0,1 GB, lo que facilita su distribución y ejecución en entornos sin GPU dedicada.

Su relevancia radica en que ofrece una alternativa ligera, reproducible y de código abierto (CC-BY-SA 4.0) para el análisis automático de contratos y condiciones de servicio en alemán, un dominio con poca cobertura de modelos públicos especializados. El propio autor advierte de que no constituye asesoramiento legal y de que el modelo comete errores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GBERT-base (encoder transformer tipo BERT, 12 capas) |
| Parámetros totales | no disponible (modelo base GBERT-base; la versión ONNX está cuantizada a int8) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | int8 (cuantización dinámica de pesos) |
| Idiomas soportados | alemán (de) |
| Licencia | CC-BY-SA 4.0 |
| Formato de pesos | ONNX (opset 17) |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencias basado en GBERT-base, un encoder transformer de la familia BERT preentrenado en alemán. La versión publicada aquí es un artefacto de despliegue: el modelo original `clause-x-ray/gbert-base-agb` se exportó a ONNX (opset 17) y se cuantizó dinámicamente a int8. Las entradas son `input_ids`, `attention_mask` y `token_type_ids` (int64, con forma batch × secuencia, hasta 512 tokens), y la salida es un vector de `logits` sobre las 22 etiquetas temáticas definidas en `id2label`.

Los detalles de entrenamiento (número de tokens, composición del dataset, posible ajuste fino o RLHF/DPO) no están disponibles en la información proporcionada; la model card remite al modelo original para consultar los datos de entrenamiento y las puntuaciones. El repositorio incluye un archivo `export.json` con el tamaño y el SHA-256 de cada fichero, así como las versiones empleadas en la exportación, lo que facilita la verificación de integridad del artefacto.

## Capacidades

- Clasificación de texto en alemán en 22 categorías temáticas de cláusulas de términos y condiciones (AGB).
- Procesamiento de secuencias de hasta 512 tokens por cláusula.
- Inferencia local mediante `onnxruntime`, sin necesidad de GPU.
- Compatible con Text Embeddings Inference y con endpoints compatibles según las etiquetas del repositorio.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es exclusivamente un clasificador.
- Capacidad multilingüe limitada al alemán.

## Casos de uso

- Análisis de contratos y condiciones de servicio: el modelo clasifica cada cláusula en una de las 22 categorías temáticas, permitiendo a un usuario o a una aplicación revisar rápidamente qué tipo de obligaciones, penalizaciones o derechos contiene un documento.
- Aplicación de escritorio de revisión legal: al estar en ONNX int8 con un tamaño de repositorio de 0,1 GB, puede empaquetarse dentro de una app de escritorio y ejecutarse sin conexión con `onnxruntime`.
- Extensión o herramienta web: la versión cuantizada está pensada para descargarse en el navegador y ejecutarse en el cliente, de modo que las cláusulas no salen del dispositivo del usuario.
- Filtrado y enrutamiento de documentos: en un pipeline de gestión documental, el clasificador puede etiquetar automáticamente cláusulas de contratos alemanes para dirigirlas al revisor o al flujo correspondiente.
- Auditoría de términos y condiciones a escala: permite procesar lotes de contratos y generar un inventario de temas presentes en cada documento, útil para equipos de cumplimiento.
- Investigación en procesamiento de lenguaje legal en alemán: sirve como línea base reproducible (con hashes verificables en `export.json`) para comparar clasificadores de cláusulas en un dominio con escasa cobertura pública.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las puntuaciones deben consultarse en el modelo original (`clause-x-ray/gbert-base-agb`) y advierte de que la versión int8 puede diferir de aquel en algunas cláusulas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de un modelo ONNX int8 de aproximadamente 0,1 GB en disco, la inferencia puede ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no disponibles; el artefacto está orientado a ejecución con `onnxruntime` en CPU.
- Compatibilidad con GPU de consumo: previsiblemente sí en cualquier GPU con soporte de ONNX Runtime, aunque no se proporcionan requisitos concretos.
- Opciones de despliegue: `onnxruntime` (escritorio y navegador), Text Embeddings Inference y endpoints compatibles según las etiquetas del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de alternativas comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| clause-x-ray/gbert-base-agb-onnx | no disponible (GBERT-base int8) | 512 tokens | CC-BY-SA 4.0 | ONNX | Clasificador de 22 temas en alemán |
| clause-x-ray/gbert-base-agb | no disponible (GBERT-base) | 512 tokens | CC-BY-SA 4.0 | no disponible | Modelo original sin cuantizar |
| Alternativas | no disponible | no disponible | no disponible | no disponible | No se han identificado modelos comparables en la información disponible |

## Limitaciones y advertencias

- El modelo comete errores; el propio autor indica explícitamente que no constituye asesoramiento legal y que las cláusulas deben verificarse manualmente.
- La cuantización int8 puede provocar diferencias de clasificación respecto al modelo original en algunas cláusulas.
- Solo admite alemán y secuencias de hasta 512 tokens; cláusulas más largas requerirán truncado o segmentación.
- La licencia CC-BY-SA 4.0 impone atribución y *share-alike*: las obras derivadas deben distribuirse bajo la misma licencia, lo que condiciona su uso comercial en productos propietarios.
- No se han publicado métricas de rendimiento ni datos de sesgos en la información disponible.
- Al ser un clasificador de 22 temas, no genera explicaciones ni texto: su salida son logits sobre etiquetas predefinidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/clause-x-ray/gbert-base-agb-onnx
- Modelo original (sin cuantizar): https://huggingface.co/clause-x-ray/gbert-base-agb
