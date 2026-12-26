# mangaba-ai/brier-v2

## Resumen

Brier v2 es un adaptador LoRA de clasificación de texto en portugués desarrollado por Mangaba AI, orientado a la toma de decisiones tipadas con probabilidades calibradas. Se construye sobre el modelo base Qwen3-4B-Instruct-2507 en cuantización de 4 bits de la comunidad mlx-community, y devuelve respuestas estructuradas (elección entre opciones, puntuación o valor nulo) acompañadas de confianza calibrada.

El modelo resuelve un problema concreto: obtener decisiones de clasificación reproducibles y bien calibradas sobre texto en portugués brasileño, con una interfaz de preguntas tipadas (`choice`, `score`, `noul`) en lugar de generación libre. Es relevante porque introduce métricas de calibración (ECE, escore de Brier) y resistencia a inyección de instrucciones como criterios de evaluación explícitos, algo poco habitual en adaptadores de clasificación.

Según la model card, el proyecto se encuentra en una versión anterior: la versión recomendada actualmente es brier-v5, con licencia comercial y acceso controlado. El tamaño del repositorio es de 0,1 GB y el pipeline declarado es `text-classification`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3-4B-Instruct-2507 (base en 4 bits); LoRA de rango 16, 20 capas, escala 20 |
| Parametros totales | No disponible (adaptador LoRA; el modelo base es de 4B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible de forma explícita; la model card advierte de pérdida de acierto en textos de más de 2.000 tokens |
| Tipos de cuantizacion | Base en 4 bits (mlx-community); el paquete dequantiza y fusiona el LoRA en memoria |
| Idiomas soportados | Portugués (pt, pt-BR) |
| Licencia | Apache-2.0 para los adaptadores publicados; el paquete `brier` es propietario de Mangaba AI desde la versión 5.0.0 |
| Formato de pesos | safetensors (`adaptadores.safetensors`), más `config.json` y `calibracion.json` |

## Arquitectura y entrenamiento

Brier v2 es un adaptador LoRA de rango 16 sobre 20 capas con escala 20, aplicado a Qwen3-4B-Instruct-2507 en cuantización de 4 bits. El mecanismo de inferencia utiliza una máscara de atención en bloques: cada pregunta ve el texto de entrada y a sí misma, y todas las preguntas se procesan en una sola pasada. La lectura de la respuesta se realiza por logits de las etiquetas de las opciones, admitiendo hasta 26 opciones por pregunta de tipo `choice`.

El entrenamiento se realizó por entropía cruzada contra un objetivo suave generado como mayoría de 4 votos de LLMs. El repositorio incluye `calibracion.json` con el umbral del conjunto conformal APS. La model card indica que los conjuntos ASSIN2, B2W y tweetSentBR tienen etiqueta humana y no forman parte del entrenamiento, y que el modelo de referencia Jev (TypeSafe) es un modelo cerrado cuyas respuestas no se usaron en el entrenamiento.

## Capacidades

- Clasificación de texto en portugués con preguntas tipadas: `choice` (hasta 26 opciones), `score` y `noul`.
- Devolución de probabilidades calibradas y nivel de confianza por pregunta.
- Procesamiento de múltiples preguntas sobre el mismo texto en una sola pasada mediante máscara de atención en bloques.
- Calibración conformal mediante umbral APS incluido en el repositorio.
- Resistencia a inyección de instrucciones evaluada en la ficha (16,7 % frente a 21,4 % en la comparación citada).
- Uso previsto en análisis de sentimiento, evaluaciones de producto, datos internos y auditoría en lote.
- No se documentan capacidades de generación libre, tool calling, agentes, visión ni audio.

## Casos de uso

- Análisis de sentimiento en atención al cliente: se envía el texto del cliente con una pregunta `choice` de tres opciones (positivo, neutro, negativo) y se obtiene una etiqueta con probabilidad calibrada, adecuada para umbralizar y enrutar tickets.
- Moderación y triaje de reseñas de producto: la model card cita B2W y evaluación de productos; el modelo permite clasificar opiniones en lote y priorizar revisiones por confianza.
- Auditoría en lote de datos internos: con preguntas `choice` y `score` sobre el mismo documento en una sola pasada, se pueden extraer múltiples etiquetas por registro sin reenviar el texto.
- Detección de fraude y decisión de riesgo: la línea del autor es "Decisão, risco e fraude"; el esquema de preguntas tipadas con confianza calibrada encaja con reglas de decisión que requieren umbrales auditables.
- Encuestas y estudios sociales en portugués brasileño: aplicable a conjuntos como tweetSentBR para clasificar mensajes cortos con etiqueta y grado de confianza.
- Pipelines de etiquetado asistido: como preetiquetador de conjuntos grandes en portugués, con revisión humana limitada a los casos de baja confianza.
- Integración en servicios con baja latencia: la model card reporta aproximadamente 0,3 s en una petición corta con servidor caliente y una mediana de 1,3 s en las peticiones de prueba, adecuado para servicios síncronos.

## Benchmarks y rendimiento

Datos de acierto publicados en la model card, comparados con Jev (TypeSafe) como referencia:

| Conjunto | Brier v2 | Jev (referencia) |
|---|---|---|
| Sintético | 77,5 % | 79,5 % |
| ASSIN2 | 72,8 % | 78,2 % |
| B2W | 65,4 % (mejor calibración, significativa) | 66,8 % |
| tweetSentBR | 72,0 % | 67,6 % |

La model card indica que los intervalos de confianza del 95 % se calcularon por bootstrap pareado, con el mismo tipo de peticiones para ambos modelos, y que el Brier v2 tiene menor ECE que Jev en el conjunto sintético, B2W y tweetSentBR. La comparación de resistencia a inyección citada corresponde al v3 (16,7 % frente a 21,4 % con significancia; 17,5 % frente a 20,5 % en test ciego sin significancia). No se publican resultados de MMLU, HumanEval, GSM8K u otros benchmarks generalistas.

## Requisitos de hardware

- Modelo base de 4B en cuantización de 4 bits; el paquete descarga la base, la dequantiza y fusiona el LoRA en memoria.
- VRAM estimada: no disponible de forma explícita; por el tamaño de la base en 4 bits se espera un rango de unos pocos GB, pero la dequantización en memoria puede aumentar el consumo.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no se confirma en la ficha; el base es de la organización mlx-community, orientada a Apple Silicon.
- Opciones de despliegue: paquete `brier` (instalable con `pip install "brier @ git+https://github.com/Mangaba-ai/brier"`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia reportada: aproximadamente 0,3 s en una petición corta con servidor caliente; mediana de 1,3 s en las peticiones de prueba. El throughput no está disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Brier v2 | LoRA sobre base 4B | No disponible (aviso a partir de 2.000 tokens) | 65,4-77,5 % según conjunto; mejor ECE que Jev en 3 de 4 conjuntos | Apache-2.0 (adaptadores); paquete propietario desde 5.0.0 | Hugging Face, 48 descargas |
| Brier v5 | No disponible | No disponible | Versión recomendada por el autor: más precisa y más resistente a inyección | Comercial, acceso controlado | Hugging Face |
| Jev (TypeSafe) | No disponible | No disponible | 66,8-79,5 %; superior en sintético, ASSIN2 y B2W | Modelo cerrado | No público |
| Qwen3-4B-Instruct-2507 (base) | 4B | No disponible en la información | No evaluado en los conjuntos citados | Apache-2.0 | Hugging Face, mlx-community |

## Limitaciones y advertencias

- La model card declara que ninguna versión de Brier vence a Jev según el criterio fijado previamente (IC95 favorable en acierto y escore de Brier en al menos 2 de 3 conjuntos humanos).
- Los textos largos de más de 2.000 tokens pierden acierto.
- El modelo está entrenado y evaluado solo en portugués; no hay garantías para otros idiomas.
- Es una versión anterior: el propio autor recomienda brier-v5, con licencia comercial y acceso controlado.
- Licencia dual y ambigua para producción: los adaptadores publicados son Apache-2.0, pero el paquete `brier` que los carga es propietario desde la versión 5.0.0; la versión 4.1.0 (etiqueta `ultima-apache-2.0`) sigue bajo Apache-2.0.
- Solo se almacenan los pesos Apache del v2 y del v3; las versiones futuras se distribuirán fuera de este repositorio bajo licencia propietaria.
- Propiedad intelectual: la model card indica que el ajuste y los pesos son de Mangaba AI, con titularidad registrada en nombre del fundador hasta la constitución del CNPJ.
- No hay datos sobre sesgos, alucinación (en sentido generativo) ni comportamiento fuera de los cuatro conjuntos evaluados; el tamaño de las evaluaciones es de n=250 a 1000.
- El formato de inferencia depende de un paquete de terceros con licencia propietaria; no se documentan alternativas abiertas de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/brier-v2
- Repositorio del paquete y resultados: https://github.com/Mangaba-ai/brier
- Licencia del paquete: https://github.com/Mangaba-ai/brier/blob/main/LICENSE
- Modelo base: https://huggingface.co/mlx-community/Qwen3-4B-Instruct-2507-4bit
- Versión recomendada: https://huggingface.co/mangaba-ai/brier-v5
- Colección de la línea Decisión, riesgo y fraude: https://huggingface.co/collections/mangaba-ai/mangaba-ai-decisao-risco-e-fraude-6b0c19cc13450a8df1d30192
- Informe del artículo: https://huggingface.co/spaces/mangaba-ai/brier-artigo
- Planes y licenciamiento: https://brier.mangaba.ia.br/pt#planos
- Sitio del autor: https://mangaba.ia.br
