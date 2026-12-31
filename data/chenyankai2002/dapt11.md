# ChenYanKai2002/DAPT11

## Resumen

DAPT11 es un checkpoint de investigación derivado de Qwen3.8-27B (27.781 millones de parámetros) publicado por el usuario ChenYanKai2002 en Hugging Face el 30 de diciembre de 2026. El modelo ha sido sometido a preentrenamiento continuado de parámetros completos (DAPT, *domain-adaptive pretraining*) sobre lo que el autor denomina corpus versión 1 de materiales para semiconductores, y se detiene en el paso 740, es decir, una única pasada sobre el corpus, antes de cualquier fase de ajuste supervisado.

El resultado es un modelo multimodal de tipo imagen-texto-a-texto (pipeline `image-text-to-text`, arquitectura `qwen3_5`) orientado a terminología, unidades y razonamiento propios del ámbito de la ciencia de materiales y la industria de semiconductores. Es relevante porque ejemplifica el patrón de especialización de bajo coste mediante fine-tuning continuado sobre un modelo base generalista de 27B, conservando la licencia Apache 2.0 y la infraestructura de inferencia de transformers.

Se trata de un artefacto de investigación con 0 descargas y 0 *likes* en el momento de redactar esta ficha, sin resultados de evaluación publicados; debe tratarse como un checkpoint experimental, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo `qwen3_5` (image-text-to-text) |
| Parámetros totales | 27.781.427.952 (27,78 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors de precisión nativa) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (18 shards + índice de pesos) |
| Modelo base | Qwen/Qwen3.8-27B |
| Tamaño del repositorio | 55,6 GB |
| Librería | transformers |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a la familia `qwen3_5` de Qwen, un transformer multimodal capaz de procesar entradas de imagen y texto. DAPT11 no introduce cambios estructurales: el autor ha actualizado los pesos del modelo de lenguaje mediante preentrenamiento continuado de parámetros completos sobre el corpus de semiconductores versión 1. El checkpoint publicado corresponde al paso 740, tras una sola pasada sobre dicho corpus, y es explícitamente anterior a la fase de ajuste supervisado.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del corpus, la receta de optimización (tasa de aprendizaje, *warmup*, política de decaimiento) ni el reparto entre texto e imagen durante el preentrenamiento. Tampoco se indica si se aplicó RLHF, DPO u otro método de alineación posterior, lo que resulta coherente con un checkpoint pre-SFT. El repositorio incluye el tokenizador, la plantilla de chat y la configuración del modelo, y el autor recomienda usar la plantilla suministrada para inferencia de texto.

## Capacidades

- Generación de texto y razonamiento generalista heredados del modelo base Qwen3.8-27B.
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`).
- Vocabulario y conocimiento especializados en ciencia de materiales y semiconductores adquiridos mediante preentrenamiento continuado.
- Inferencia conversacional mediante plantilla de chat suministrada en el repositorio.
- Compatibilidad con *endpoints* de Hugging Face (etiqueta `endpoints_compatible`).
- Soporte de *tool calling*, agentes, modo de razonamiento extendido o capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Consulta técnica especializada en semiconductores: el modelo puede responder preguntas sobre procesos de fabricación, tipos de obleas y materiales empleados en litografía, aprovechando el vocabulario del corpus de preentrenamiento continuado. Requiere validación humana de cada respuesta.
- Extracción y normalización de unidades en documentación de materiales: útil para convertir y chequequear magnitudes (espesores en nanómetros, densidades, temperaturas de proceso) en fichas técnicas, siempre con verificación independiente de los cálculos, como advierte el propio autor.
- Prototipado de asistentes de investigación en ciencia de materiales: al estar bajo Apache 2.0, puede servir de base para experimentos académicos de adaptación adicional (SFT, LoRA) en laboratorios que no puedan usar modelos cerrados.
- Generación de borradores de descripciones experimentales: producción de texto inicial para protocolos, resúmenes de literatura o notas de laboratorio que un investigador revisa y corrige después.
- Análisis asistido de figuras y gráficas: al aceptar entradas de imagen, puede describir curvas de caracterización (por ejemplo, diagramas de difracción o curvas corriente-voltaje) y proponer interpretaciones preliminares sujetas a revisión.
- Investigación sobre preentrenamiento continuado de dominio: este checkpoint sirve como referencia reproducible (paso 740, corpus v1) para estudiar cómo evoluciona el modelo por etapas de DAPT antes de SFT.
- Base para experimentos comparativos de adaptación de dominio: permite contrastar el efecto de distintos corpus o pasos de preentrenamiento continuado frente al Qwen3.8-27B original bajo la misma infraestructura de transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye evaluaciones cuantitativas (MMLU, HumanEval, GSM8K ni benchmarks de materiales) y el autor advierte explícitamente de que el modelo puede cometer errores en razonamiento científico, unidades, cálculos y recomendaciones experimentales.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (BF16 aproximado): en torno a 56 GB solo para pesos, más KV cache y activaciones; se requiere al menos una GPU de 80 GB (A100 80GB, H100 80GB) o un despliegue shardeado en varias GPU.
- Cuantización a 8 bits: aproximadamente 28 GB de pesos, viable en una GPU de 40-48 GB (A6000, L40S) con margen para el contexto.
- Cuantización a 4 bits: aproximadamente 14-16 GB de pesos, lo que permite ejecución en GPU de consumo como RTX 4090 (24 GB) con contexto moderado; no hay confirmación en la información disponible de que el repositorio publique pesos GGUF o AWQ listos para usar.
- Repositorio completo: 55,6 GB en disco, repartidos en 18 shards de safetensors.
- Opciones de despliegue: transformers (librería declarada), endpoints de Hugging Face (etiqueta `endpoints_compatible`); vLLM, llama.cpp, Ollama o TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Estado |
|---|---|---|---|---|---|
| ChenYanKai2002/DAPT11 | 27,78 B | no disponible | Sí (imagen-texto) | Apache 2.0 | Checkpoint de investigación, 0 descargas |
| Qwen/Qwen3.8-27B | 27 B (según nombre) | no disponible | no disponible | no disponible en la información | Modelo base oficial |
| Otros modelos de 27B con especialización de dominio | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa posible en la información proporcionada es con su modelo base, Qwen/Qwen3.8-27B: DAPT11 conserva su arquitectura y licencia Apache 2.0, pero incorpora preentrenamiento continuado sobre corpus de semiconductores sin fase de SFT posterior.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo puede cometer errores en razonamiento científico, unidades, cálculos y recomendaciones experimentales; toda conclusión debe contrastarse con evidencia primaria y cálculos independientes.
- Es un checkpoint pre-SFT (paso 740, una pasada): no ha pasado por ajuste supervisado ni alineación, por lo que el formato de respuesta y la obediencia a instrucciones no están garantizados.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible, aunque hereda los del modelo base Qwen3.8-27B.
- Riesgo de alucinación en terminología técnica y cifras experimentales, especialmente peligroso en un dominio donde los errores de unidades pueden tener consecuencias materiales.
- Idiomas soportados y longitud de contexto no publicados; se recomienda la plantilla de chat del repositorio para evitar formatos inesperados.
- Licencia Apache 2.0 del upstream incluida en el archivo LICENSE; parece permitir uso comercial, pero el autor indica que se trata de un checkpoint modificado de forma independiente y no avala su fiabilidad.
- Sin resultados de benchmarks ni usuarios que lo hayan validado (0 descargas, 0 likes); no se aconseja su uso en producción sin evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/ChenYanKai2002/DAPT11
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
