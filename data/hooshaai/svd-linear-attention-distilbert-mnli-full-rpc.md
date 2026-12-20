# Hooshaai/svd-linear-attention-distilbert-mnli-full-rpc

## Resumen

`Hooshaai/svd-linear-attention-distilbert-mnli-full-rpc` es un checkpoint de clasificación de texto basado en DistilBERT (`distilbert-base-uncased`) al que se le ha aplicado una factorización por descomposición en valores singulares (SVD) de las proyecciones de atención lineal (Q, K, V, O). Lo publica Hooshaai como parte de una línea de trabajo sobre compresión post-entrenamiento y atención eficiente, y está etiquetado para la tarea MNLI del conjunto GLUE.

El objetivo declarado es reducir la huella estructurada del backbone mediante truncamiento de subespacios en las matrices de proyección, manteniendo la estabilidad numérica en FP16 mediante una asignación simétrica de valores singulares (raíz cuadrada de sigma). El modelo se distribuye en formato PyTorch (`weights.pt`) y se carga con la librería `transformers` para inferencia de clasificación de secuencias.

Es relevante ahora como ejemplo de técnica de compresión aplicada a un transformer encoder pequeño: DistilBERT tiene 6 capas, 12 cabezas y dimensión oculta 768, lo que lo hace desplegable en CPU y GPU de gama baja, y la factorización SVD es una vía práctica para reducir parámetros sin reentrenamiento completo. No obstante, la propia model card no reporta métricas finales medidas ni número de parámetros tras la compresión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder): 6 capas, 12 cabezas, dimension oculta 768; proyecciones de atencion factorizadas por SVD |
| Parametros totales | 66.955.779 antes de la factorizacion; despues: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base usa habitualmente 512 tokens, dato no confirmado en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`weights.pt`); el repositorio se etiqueta como compatible con `text-embeddings-inference` y endpoints |

## Arquitectura y entrenamiento

El backbone es DistilBERT base uncased, un transformer encoder de 6 capas con 12 cabezas de atención y dimensión oculta de 768, afinado para clasificación de secuencias sobre la tarea MNLI de GLUE. Sobre ese backbone se aplica una etapa de factorización: las matrices de proyección de la atención lineal (Q, K, V y O) se descomponen mediante SVD y se truncan a un rango adaptativo, con asignación simétrica de la raíz cuadrada de los valores singulares para preservar la estabilidad numérica en FP16 sin perder rango de representación.

La model card indica que el checkpoint ha pasado una verificación ("PASS") y que la representación se conserva, pero no detalla el número de tokens de entrenamiento, la composición del dataset más allá de la referencia a GLUE, ni si hubo etapas de ajuste adicionales (RLHF/DPO no aplican a un encoder de clasificación). Tampoco se especifica el rango SVD final ni el ratio de compresión efectivo: la tabla declara un ratio de 1,00x, lo que sugiere que la reducción de parámetros no se materializó o no se midió.

## Capacidades

- Clasificación de secuencias de texto en inglés (pipeline `text-classification`), orientada a inferencia de implicación textual (MNLI).
- Extracción de representaciones contextuales mediante el encoder DistilBERT subyacente.
- Ejecución en CPU y GPU con PyTorch y la librería `transformers`.
- Compatibilidad declarada con `text-embeddings-inference` y endpoints gestionados de Hugging Face.
- No se documentan capacidades de generación de texto, razonamiento multi-paso, tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Clasificación de pares de frases para detección de implicación, contradicción o neutralidad en pipelines de moderación de contenido y verificación de afirmaciones, aprovechando la tarea MNLI para la que está ajustado.
- Enrutado de consultas en un sistema de atención al cliente: clasificar la intención o la relación entre la consulta del usuario y una respuesta candidata antes de derivar a un modelo generativo mayor.
- Filtrado de duplicados semánticos y agrupación de documentos por relación textual en procesos de ingesta de datos, usando el encoder como extractor de representaciones.
- Evaluación automática de respuestas en entornos de anotación: puntuar si una respuesta es consistente con una premisa de referencia en inglés.
- Servicio de inferencia ligero en CPU para entornos con recursos limitados (contenedores, edge), dado el tamaño reducido de DistilBERT y su formato PyTorch estándar.
- Componente de preprocesado en pipelines de RAG: clasificar la relación entre fragmentos recuperados y la pregunta para descartar contextos irrelevantes antes de la generación.
- Prototipado de técnicas de compresión: servir como referencia reproducible para comparar el efecto de la factorización SVD en un encoder pequeño frente al modelo denso.

## Benchmarks y rendimiento

La model card incluye una tabla con valores de referencia, pero las métricas medidas del modelo comprimido figuran como no disponibles. Los únicos datos numéricos son los del baseline denso.

| Metrica | Valor medido | Baseline (denso) | Impacto declarado |
|---|---|---|---|
| Accuracy | no disponible | ~82,00 % | Validado (PASS) |
| F1 | no disponible | ~0,8190 | Representacion preservada |
| Rango SVD | adaptativo | 768 (completo) | Subespacio truncado |
| Ratio de compresion | 1,00x | 1,00x | Reduccion de huella estructurada |
| Parametros (antes) | 66.955.779 | 66.955.779 | Modelo denso completo |
| Parametros (despues) | no disponible | 66.955.779 | Backbone factorizado |
| VRAM pico | no disponible | 420,0 MB | Sobreparte de memoria minimizada |
| Throughput | no disponible | baseline | Tasa de inferencia optimizada |

No se han publicado resultados de benchmarks medidos para el modelo factorizado en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma medida; el baseline denso declara 420,0 MB de VRAM pico.
- GPU recomendadas: no se especifican; por el tamano del backbone (6 capas, 768 de dimension oculta) es viable en cualquier GPU consumer moderna e incluso en CPU.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 4 GB o menos de VRAM, aunque no hay medicion confirmada del checkpoint factorizado.
- Opciones de despliegue: `transformers` con PyTorch (carga mediante `hf_hub_download` y `torch.load`), `text-embeddings-inference` y endpoints de Hugging Face; no se documenta soporte de GGUF, llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-mnli-full-rpc | 66.955.779 antes de factorizar; despues no disponible | no disponible | Clasificacion (MNLI/GLUE) | MIT | Hugging Face |
| distilbert/distilbert-base-uncased | ~66,9 M | 512 tokens (habitual) | Encoder general, fine-tuning | Apache 2.0 | Hugging Face |
| Modelos DistilBERT ajustados a MNLI (p. ej. variantes de la comunidad) | ~66,9 M | 512 tokens (habitual) | Clasificacion (MNLI) | variable segun autor | Hugging Face |

La comparativa se limita a la familia DistilBERT porque la informacion proporcionada no incluye resultados de rendimiento del checkpoint factorizado que permitan contrastarlo con alternativas de otros tamanos.

## Limitaciones y advertencias

- La model card no reporta accuracy ni F1 medidos tras la factorizacion; la verificacion "PASS" no viene acompanada de cifras reproducibles.
- El ratio de compresion declarado es 1,00x y el numero de parametros posteriores figura como no disponible, por lo que no hay evidencia de reduccion efectiva del modelo.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Es un modelo de clasificacion, no un generador: no admite tool calling, agentes ni razonamiento multi-paso.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas en dominios alejados de MNLI.
- La licencia MIT permite uso comercial, pero el modelo deriva de `distilbert-base-uncased` (Apache 2.0), cuyas condiciones deben respetarse igualmente.
- El repositorio tiene 0,0 GB de tamano declarado y 1 descarga, lo que sugiere que los pesos pueden no estar completos o no haber sido validados por terceros; conviene verificar la integridad del checkpoint antes de usarlo en produccion.
- La carga se realiza con `torch.load` sobre `weights.pt`, lo que requiere precaucion de seguridad al tratarse de un archivo pickle.
- No se documentan cuantizaciones ni formatos alternativos de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-mnli-full-rpc
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset GLUE: https://huggingface.co/datasets/glue
- Licencia MIT: https://opensource.org/licenses/MIT
- Cita declarada en la model card: Hoosha AI Research Team, "Unified SVD Linear Attention and Post-Training Factorization in Large Language Models", arXiv preprint, 2026 (sin enlace proporcionado)
