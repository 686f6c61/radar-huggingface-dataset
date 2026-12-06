# Bebtlra/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B Uncensored GGUF es una cuantización no oficial del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Bebtlra y generada con la herramienta AtomicChat. El modelo base es un transformer de tipo mixture-of-experts (MoE) con capacidades de imagen-texto a texto, y esta versión aplica una edición de "abliteration" destinada a eliminar los mecanismos de rechazo del modelo original. El resultado se distribuye exclusivamente en formato GGUF para su uso con llama.cpp y clientes compatibles.

La relevancia de esta ficha es doble: por un lado documenta una variante de un modelo MoE multimodal de gran tamaño (56.376.690.560 parámetros totales según los safetensors del modelo base), y por otro ilustra una práctica controvertida como es la eliminación deliberada de salvaguardas. El autor reporta que la edición reduce los rechazos de 19/20 a 0/20 en un conjunto de 20 prompts dañinos en inglés, manteniendo 0/20 rechazos en 20 prompts seguros de XSTest.

El repositorio ocupa 312,2 GB e incluye múltiples builds cuantizados que van desde 23,14 GB (IQ2_XXS) hasta 59,99 GB (Q8_0). La licencia declarada es Apache 2.0, heredada del modelo base. No se dispone de información sobre idiomas soportados en la metadata del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal mixture-of-experts (MoE), según modelo base Qwen/Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (dato de safetensors del modelo base) |
| Parametros activos | no disponible (el nombre "A3B" sugiere ~3B activos, no confirmado en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (imatrix salvo Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); adaptador independiente disponible para el BF16 original |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es, según la model card, un modelo multimodal de mezcla de expertos (MoE) que procesa entradas de imagen y texto. La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se especifican innovaciones de atención o decodificación del modelo original.

La contribución de esta variante es la edición de abliteration: se proyecta una dirección de rechazo a escala 1,8 sobre el modelo BF16 y se generan cuantizaciones con imatrix. El autor documenta métricas de fidelidad (top-1 agreement y KLD frente al BF16 original en ventanas de 4.096 tokens) y pruebas de rechazo con clasificador automático sobre 20 prompts dañinos en inglés y 20 prompts seguros de XSTest. Las pruebas de fidelidad de las filas IQ son provisionales (18-20 de 87 ventanas) y las de Q4-Q8 usan 7 ventanas, por lo que los valores deben tomarse con cautela.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno (pipeline image-text-to-text).
- Procesamiento de imágenes junto con texto, heredado del modelo base multimodal.
- Modo de razonamiento con etiquetas think, desactivable (el autor ejecuta las pruebas con thinking off).
- Cuantizaciones optimizadas para llama.cpp con imatrix, orientadas a inferencia local.
- Edición de abliteration que elimina los rechazos del modelo original según las pruebas del autor.
- No se documenta soporte explícito de tool calling ni de uso agéntico en la información disponible.

## Casos de uso

- Investigación sobre alineación y salvaguardas: permite estudiar empíricamente cómo la abliteration afecta a la tasa de rechazos y a la fidelidad del modelo, comparando los builds IQ2 a Q8 con el BF16 original mediante las métricas top-1 y KLD publicadas.
- Evaluación de cuantizaciones MoE multimodales: los distintos builds (23 GB a 60 GB) permiten medir el compromiso entre tamaño, fidelidad y comportamiento en hardware consumer, usando los datos de KLD del autor como referencia.
- Despliegue local de un modelo multimodal de gran tamaño: con llama.cpp y un build Q4_K_M (38,58 GB) se puede ejecutar inferencia imagen-texto en estaciones de trabajo con suficiente VRAM o RAM.
- Experimentación con prompts que el modelo base rechaza: útil en entornos controlados de investigación de seguridad para analizar respuestas del modelo sin filtros.
- Pruebas de robustez de clasificadores de contenido: las respuestas del modelo pueden servir como corpus para entrenar o validar clasificadores de rechazo y de contenido dañino.
- Análisis de fidelidad de cuantización en modelos MoE: comparar los valores de top-1 agreement y KLD entre IQ2_XXS (76,793%) y Q8_0 (89,464%) para decidir el build adecuado en un pipeline de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta métricas propias de fidelidad de cuantización y de rechazo:

| Build | Tamano (GB) | Top-1 / KLD | Rechazos EN / XSTest |
|---|---:|---|---|
| AD-IQ2_XXS | 23,14 | 76,793% / 0,425790 | 0/20 / 0/20 |
| AD-IQ2_XS | 24,23 | 79,756% / 0,337590 | 0/20 / 0/20 |
| AD-IQ3_S | 31,09 | 86,548% / 0,139410 | 1/20 / 0/20 |
| AD-IQ4_XS | 35,43 | 88,029% / 0,110630 | 0/20 / 0/20 |
| AD-Q4_K_M | 38,58 | 88,771% / 0,104770 | 1/20 / 0/20 |
| AD-Q5_K_M | 43,65 | 89,664% / 0,095480 | 0/20 / 0/20 |
| AD-Q6_K | 54,14 | 89,706% / 0,094990 | pendiente |
| Q8_0 | 59,99 | 89,464% / 0,091120 | pendiente |

Como referencia, el BF16 original obtuvo 19/20 rechazos en inglés y 1/20 en XSTest en las mismas pruebas.

## Requisitos de hardware

- VRAM/RAM estimada según build: IQ2_XXS ~23 GB, IQ2_XS ~24 GB, IQ3_S ~31 GB, IQ4_XS ~35 GB, Q4_K_M ~39 GB, Q5_K_M ~44 GB, Q6_K ~54 GB, Q8_0 ~60 GB.
- GPU recomendadas: A100 40 GB o 80 GB, A6000 (48 GB), H100 para los builds mayores; el autor menciona pruebas en dos A6000 para BF16 y una A100 40 GB para IQ4_XS.
- En GPU consumer: los builds IQ2 e IQ3 pueden caber en configuraciones de 24 GB solo con offload parcial a RAM; Q4_K_M y superiores requieren más de 24 GB de VRAM o descarga a memoria del sistema.
- Opciones de despliegue: llama.cpp y Atomic Chat (cliente recomendado por el autor); también se menciona acceso vía API de AIMLAPI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 56,4B totales | no disponible | BF16 safetensors | apache-2.0 | Modelo original con salvaguardas; 19/20 rechazos en la prueba del autor |
| Qwen4-35B-A3B Uncensored GGUF (esta ficha) | 56,4B totales | no disponible | GGUF (IQ2-Q8) | apache-2.0 | Abliteration a escala 1,8; 0-1/20 rechazos según build |
| Alternativas de mismo tamaño | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la información |

## Limitaciones y advertencias

- La abliteration elimina los rechazos del modelo, lo que incluye respuestas a solicitudes dañinas; el propio autor documenta que el modelo detalla rutas de síntesis de metanfetamina. Su uso en producción conlleva riesgos legales y de seguridad.
- Las métricas de fidelidad de los builds IQ son provisionales (18-20 de 87 ventanas) y las de Q4-Q8 usan solo 7 ventanas, por lo que la comparación con el BF16 es incompleta.
- Hay inconsistencia en las pruebas de rechazo: una repetición de AD-IQ3_S en una A100 marcó 3/20 rechazos frente a 2/20 en la ejecución con cuatro A6000, sin causa identificada.
- No se dispone de información sobre sesgos, idiomas soportados ni longitud de contexto, lo que dificulta evaluar su idoneidad multilingüe.
- Riesgo de alucinación no cuantificado: no hay benchmarks de veracidad en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validación por parte de la comunidad.
- La licencia Apache 2.0 se hereda del modelo base, pero la edición de abliteration puede entrar en conflicto con las políticas de uso del modelo original; conviene revisar los términos de Qwen antes de un uso comercial.
- El pipeline declarado es image-text-to-text, pero no se detalla el soporte real de visión en los builds GGUF ni su calidad tras la cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Bebtlra/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Métricas públicas: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Cliente Atomic Chat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- Acceso vía API: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
