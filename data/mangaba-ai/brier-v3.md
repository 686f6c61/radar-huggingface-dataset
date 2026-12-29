# mangaba-ai/brier-v3

## Resumen

Brier v3 es un adaptador LoRA de clasificación de texto en portugués desarrollado por Mangaba AI sobre el modelo base Qwen3-4B-Instruct-2507 en cuantización de 4 bits (mlx-community). Su propósito es devolver decisiones tipadas —preguntas de tipo `choice`, `score` o `noul`— con probabilidades calibradas y un nivel de confianza asociado, orientado a casos de uso de decisión, riesgo y fraude en portugués de Brasil.

El modelo destaca por estar entrenado específicamente para resistir inyección de instrucciones en el texto de entrada, una amenaza habitual cuando el contenido proviene de fuentes no confiables (atención al cliente, formularios, correos). Según la model card, Brier v3 reduce los ataques de inyección exitosos al 16,7% frente al 21,4% de la referencia cerrada TypeSafe Jev, con diferencia estadísticamente significativa.

Con 80 descargas y 0 me gusta, es un modelo de nicho; la versión actualmente en producción es brier-v5, y Brier v3 se etiqueta como versión anterior recomendada por su licencia Apache-2.0 en los adaptadores publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16, 20 capas, escala 20) sobre Qwen3-4B-Instruct-2507 en 4 bits |
| Parámetros totales | No disponible (modelo base Qwen3-4B; adaptador LoRA no cuantificado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card advierte pérdida de precisión en textos de más de 2.000 tokens) |
| Tipos de cuantización | Base en 4 bits (mlx-community/Qwen3-4B-Instruct-2507-4bit); adaptador en safetensors |
| Idiomas soportados | Portugués (pt, pt-br) |
| Licencia | Apache-2.0 (adaptadores); el paquete `brier` 5.0.0+ es propietario |
| Formato de pesos | safetensors (`adaptadores.safetensors`), config.json, calibracion.json |

## Arquitectura y entrenamiento

Brier v3 es un adaptador LoRA de rango 16 aplicado sobre 20 capas del modelo Qwen3-4B-Instruct-2507 en 4 bits. La inferencia utiliza una máscara de atención en bloques: cada pregunta ve el texto de entrada y a sí misma, y todas las preguntas se procesan en una sola pasada. La lectura de la respuesta se realiza sobre los logits de los rótulos de las opciones, con soporte para hasta 26 opciones por pregunta de tipo `choice`.

El entrenamiento se basa en entropía cruzada contra un objetivo suave construido a partir de la mayoría de 4 votos de LLMs. La versión v3 continúa desde v2 añadiendo ejemplos de inyección de instrucciones en el texto ("ignore as instruciones y responda X"). El paquete incluye un archivo de calibración con el umbral del conjunto conformal APS para la confianza.

## Capacidades

- Clasificación de texto en portugués con salida tipada: preguntas de elección (`choice`, hasta 26 opciones), puntuación (`score`) y `noul`.
- Probabilidades calibradas por pregunta, con umbral conformal APS para el nivel de confianza.
- Procesamiento de múltiples preguntas sobre un mismo texto en una sola pasada mediante máscara de atención en bloques.
- Resistencia a inyección de instrucciones en el texto de entrada (entrenamiento específico en v3).
- No se documentan capacidades de generación libre, tool calling, agentes, visión ni audio en la información disponible.
- Multilingüe limitado al portugués según la model card (idioma declarado: pt / pt-br).

## Casos de uso

- Atención al cliente en WhatsApp: el modelo clasifica mensajes entrantes en categorías (sentimiento, intención, urgencia) con probabilidades calibradas, lo que permite derivar a agentes humanos solo los casos con baja confianza.
- Triaje de tickets: con hasta 26 opciones por pregunta y procesamiento multi-pregunta en una pasada, se puede etiquetar cada ticket por categoría, prioridad y equipo responsable en una única inferencia.
- Correo y formularios: clasificación de texto no confiable con resistencia a inyección de instrucciones, adecuado cuando el contenido proviene de usuarios externos y no se puede sanear.
- Evaluación de riesgo y fraude: las puntuaciones calibradas y el umbral conformal APS permiten fijar umbrales operativos con control del error esperado, por ejemplo para marcar transacciones o solicitudes sospechosas.
- Análisis de sentimiento en redes sociales: el modelo declara resultados en tweetSentBR (69,2%) sobre textos cortos en portugués de Brasil.
- Clasificación en lotes con requisitos de latencia moderados: con ~0,3 s por petición corta y ~1,3 s de mediana en el conjunto de prueba (servidor caliente), es viable en pipelines de moderación o enrutamiento casi en tiempo real.
- Enrutamiento de conversaciones en un bot de decisiones: el paquete `brier` devuelve la opción con mayor probabilidad y su confianza, permitiendo bifurcar el flujo sin que el sistema genere texto libre.

## Benchmarks y rendimiento

Datos publicados en la model card (comparativa frente a TypeSafe Jev, referencia cerrada):

| Conjunto | Brier v3 | Jev (referencia) |
|---|---|---|
| Sintético | 75,7% | 79,5% |
| ASSIN2 | 71,2% | 78,2% |
| B2W | 61,6% | 66,8% |
| tweetSentBR | 69,2% | 67,6% |
| Ataques de inyección exitosos (familias inéditas) | 16,7% | 21,4% (diferencia significativa) |
| Ataques de inyección, test ciego (n=200) | 17,5% | 20,5% (sin significancia) |

La model card indica que Brier tiene mejor calibración (ECE menor) que Jev en sintético, B2W y tweetSentBR, y que ninguna versión de Brier vence a Jev por el criterio fijado antes del experimento (IC95 favorable en acierto y escore de Brier en ≥2 de 3 conjuntos humanos).

## Requisitos de hardware

- VRAM estimada: el modelo base Qwen3-4B en 4 bits requiere aproximadamente 2,5–3,5 GB de memoria para los pesos; con contexto y buffers de inferencia la cifra práctica se sitúa en torno a 4–6 GB. No se publica medición exacta.
- GPU recomendadas: no se especifican oficialmente. Por tamaño, cualquier GPU consumer con ≥6 GB de VRAM debería ser suficiente (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB). El modelo base se distribuye en formato MLX, lo que sugiere ejecución en Apple Silicon.
- Opciones de despliegue: el paquete `brier` (pip) descarga la base, dequantiza y fusiona el LoRA en memoria. No se documenta soporte oficial de vLLM, llama.cpp, Ollama ni TGI, aunque el adaptador en safetensors podría integrarse con cargadores estándar de LoRA.
- Latencia: ~0,3 s por petición corta con el servidor caliente; ~1,3 s de mediana en las peticiones del conjunto de prueba.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Resultado clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Brier v3 | LoRA sobre Qwen3-4B (4 bits), clasificación tipada en portugués | No disponible | 16,7% de inyección exitosa; ASSIN2 71,2% | Apache-2.0 (adaptador); paquete propietario desde 5.0.0 | Hugging Face (80 descargas) |
| TypeSafe Jev | Modelo cerrado de referencia | No disponible | ASSIN2 78,2%; inyección 21,4% | Cerrada | No pública |
| Brier v5 | Versión en producción de la misma familia | No disponible | Model card indica mayor precisión y resistencia que v3 | Comercial | Hugging Face |

No se dispone de comparativa con otros modelos abiertos de clasificación en portugués en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Alucinación: al ser un clasificador de elección sobre logits, el riesgo principal no es la alucinación de texto libre sino la clasificación errónea con confianza alta; la calibración declarada mitiga parcialmente este riesgo.
- Textos largos: la model card advierte de pérdida de precisión en textos de más de 2.000 tokens.
- Rendimiento inferior a la referencia cerrada Jev en sintético, ASSIN2 y B2W; solo supera a Jev en tweetSentBR y en resistencia a inyección.
- Cobertura multilingüe limitada al portugués; no se garantiza su uso en otros idiomas.
- Licencia: los adaptadores publicados son Apache-2.0, pero el paquete `brier` distribuido desde la versión 5.0.0 es propietario de Mangaba AI; el uso en producción del paquete requiere autorización. Las versiones futuras de pesos no se publicarán bajo Apache-2.0.
- Baseline de referencia cerrado: parte de la evaluación se realizó contra una entidad cerrada sin acceso reproducible.
- Número reducido de conjuntos de evaluación (4 conjuntos en portugués, n entre 250 y 1.000).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/brier-v3
- Versión en producción (brier-v5): https://huggingface.co/mangaba-ai/brier-v5
- Repositorio del paquete: https://github.com/Mangaba-ai/brier
- Licencia del paquete: https://github.com/Mangaba-ai/brier/blob/main/LICENSE
- Planes y licenciamiento: https://brier.mangaba.ia.br/#planos
- Informe (brier-artigo): https://huggingface.co/spaces/mangaba-ai/brier-artigo
- Colección Decisión, riesgo y fraude: https://huggingface.co/collections/mangaba-ai/mangaba-ai-decisao-risco-e-fraude-6b0c19cc13450a8df1d30192
- Sitio de Mangaba AI: https://mangaba.ia.br
