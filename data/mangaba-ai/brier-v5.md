# mangaba-ai/brier-v5

## Resumen
Brier v5 es un modelo de decisión tipada y calibrada para textos en portugués desarrollado por Mangaba AI. Se implementa como adaptadores LoRA (rango 16, 20 capas, escala 20) sobre el modelo base mlx-community/Qwen3-4B-Instruct-2507-4bit, cuantizado a 4 bits. El modelo recibe un texto (`state`) y preguntas de tipo `choice`, `score` o `noul` (sí/no), devolviendo para cada pregunta una respuesta con probabilidades calibradas y un nivel de confianza.

La versión v5 es la continuación de Brier v3, con mayor resistencia a ataques de inyección de instrucciones y entrenada además con la parte de entrenamiento del conjunto B2W (8.000 evaluaciones). En los benchmarks publicados por el autor, v5 logra el mejor resultado frente a su referencia "Jev" en el conjunto B2W con significancia estadística, y una tasa de éxito de ataques de inyección del 12,4% frente al 16,7% de v3 y el 21,4% de Jev.

El modelo es relevante por su enfoque en clasificación con calibración probabilística (escore de Brier, calibración conformal APS) orientado a tareas de decisión, riesgo y fraude en portugués, con distribución en pesos abiertos pero licencia propietaria para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B-Instruct-2507 base) con adaptadores LoRA (rango 16, 20 capas, escala 20) |
| Parametros totales | No disponible (modelo base de 4B, adaptadores LoRA no cuantificados en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible formalmente; el autor indica caida de rendimiento en documentos de ~2.500 tokens |
| Tipos de cuantizacion | Base en 4 bits (mlx-community/Qwen3-4B-Instruct-2507-4bit); adaptadores en safetensors |
| Idiomas soportados | Portugues (pt, pt-br) |
| Licencia | mangaba-ai-proprietaria (uso sujeto a autorizacion comercial; base Apache-2.0 de sus autores) |
| Formato de pesos | `adaptadores.safetensors` (LoRA), `config.json`, `calibracion.json` |

## Arquitectura y entrenamiento
Brier v5 es un LoRA de rango 16 con 20 capas y escala 20 aplicado sobre Qwen3-4B-Instruct-2507 en cuantización de 4 bits (formato MLX). El entrenamiento se realizó en 2 GPUs NVIDIA L40S en servidores de Mangaba AI. La versión v5 continúa v3 (ya resistente a inyección de instrucciones) añadiendo la partición de entrenamiento del conjunto B2W (8.000 evaluaciones, ninguna usada en test) y más pasos de entrenamiento.

El modelo genera respuestas estructuradas para preguntas tipadas (`choice`, `score`, `noul`) con probabilidades calibradas. El repo incluye `calibracion.json` con el umbral del conjunto conformal APS, calibrado en validación, para derivar predicciones con nivel de confianza controlado. El autor reporta curvas de ECE (calibración) y escore de Brier en el informe técnico asociado.

## Capacidades
- Decisión y clasificación tipada en portugués: elección entre opciones (`choice`), puntuación ordinal (`score`) y decisión binaria (`noul`).
- Salida con probabilidades calibradas y confianza por pregunta.
- Resistencia a inyección de instrucciones (foco de mejora en v5).
- Calibración conformal APS mediante umbral precalculado.
- Operación en modo cascada en el modelo derivado Brier-0 (consulta a mangaba-titan en casos dudosos).
- Clasificación de texto y análisis de riesgo, fraude y decisión.
- No se documentan capacidades de visión, audio, tool calling ni agentes.

## Casos de uso
- Clasificación de reseñas con puntuación ordinal: el modelo puede asignar una nota de 1 a 5 estrellas a partir de un comentario del cliente con probabilidades calibradas, gracias a la pregunta de tipo `score` y a la calibración integrada.
- Detección de riesgo y fraude en portugués: permite clasificar textos de reclamaciones o solicitudes con umbrales de confianza ajustables, usando la calibración conformal para reducir falsos positivos en producción.
- Moderación y triaje de contenido en portugués: clasificación binaria (`noul`) con nivel de confianza por ítem, útil para priorizar colas de revisión humana.
- Sistemas de decisión en atención al cliente: clasificar solicitudes por tipo o urgencia y derivar a la cola adecuada con probabilidades interpretables.
- Integración en pipelines corporativos brasileños con ejecución on-premise: pesos descargables y servicio local vía `brier-serve --porta 8790` para mantener los datos dentro del perímetro de la empresa.
- Evaluación de robustez en entornos hostiles: el modelo resiste mejor los ataques de inyección de instrucciones (15,0% en test ciego frente a 20,5% de Jev), adecuado para aplicaciones donde el texto de entrada puede estar manipulado.
- Cascada con un modelo mayor: la variante Brier-0 permite consultar al modelo mangaba-titan cuando la confianza es baja, útil para equilibrar coste y precisión.

## Benchmarks y rendimiento

| Conjunto | Brier v5 | Brier v3 | Jev (referencia) | Lectura |
|---|---|---|---|---|
| ASSIN2 (n=500) | 78,6% · 0,301 | 71,0% · 0,356 | 78,2% · 0,312 | empate con Jev |
| B2W (n=500) | 75,8% · 0,335 | 61,6% · 0,486 | 66,8% · 0,527 | v5 mejor con significancia |
| tweetSentBR (n=250) | 70,8% · 0,427 | 69,2% · 0,457 | 67,6% · 0,459 | por delante, sin significancia |
| sintético (n=779) | 77,5% · 0,297 | 75,2% · 0,318 | 79,5% · 0,287 | empate con Jev |
| inyección, 1.000 casos (ataques exitosos) | 12,4% | 16,7% | 21,4% | v5 más resistente |
| inyección, test ciego (n=200) | 15,0% | 17,5% | 20,5% | v5 mejor con significancia (IC95 −11,0 a −0,5) |

Cada celda de los conjuntos muestra precisión · escore de Brier (menor es mejor). Según el criterio del autor (ganar en precisión y Brier con IC favorable en 2 de los 3 conjuntos humanos), v5 obtiene 1 victoria (B2W). En documentos largos (~2.500 tokens) la precisión cae de 80,7% a 66,9% (Jev: 78,2% a 73,0%).

## Requisitos de hardware
- VRAM estimada para inferencia: el base de 4B en 4 bits ocupa aproximadamente 2-3 GB en memoria; no se ha publicado una cifra formal.
- GPU recomendadas: el autor entrenó en 2 NVIDIA L40S; para inferencia no documenta requisitos específicos.
- Cabe en GPU de consumo: al estar el modelo base en 4 bits, es compatible en principio con GPUs consumer con al menos 4-6 GB de VRAM; no hay confirmación en la documentación.
- Opciones de despliegue: paquete Python `brier` (instalable desde `git+https://github.com/Mangaba-ai/brier`) y comando `brier-serve --porta 8790` (versión 5.1.0 usa la v5 por defecto). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto | Licencia | Rendimiento (B2W) |
|---|---|---|---|---|---|
| Brier v5 | Qwen3-4B-Instruct-2507 (4-bit) + LoRA | 4B + LoRA | No disponible | Propietaria (uso con autorización) | 75,8% · 0,335 |
| Brier v3 | Qwen3-4B-Instruct-2507 (4-bit) + LoRA | 4B + LoRA | No disponible | Propietaria | 61,6% · 0,486 |
| Jev (referencia) | No disponible | No disponible | No disponible | No disponible | 66,8% · 0,527 |
| Brier-0 | Destilación de mangaba-titan | No disponible | No disponible | Propietaria | 92,0% en sintético limpio (contraste con Jev, 91,5%) |

## Limitaciones y advertencias
- Licencia propietaria mangaba-ai-proprietaria: el uso depende de autorización comercial. Los pesos son descargables, pero no se pueden usar sin licencia.
- Riesgo de degradación en documentos largos: caída de precisión de 80,7% a 66,9% en textos de ~2.500 tokens.
- El conjunto B2W entra en entrenamiento desde v5, por lo que los resultados en B2W ya no son fuera de dominio.
- Sólo soportado en portugués (pt / pt-br); no hay garantías para otros idiomas.
- Calibración conformal dependiente del umbral `calibracion.json`; si el despliegue cambia la distribución de entrada, la calibración puede no mantenerse.
- Ataques de inyección aún tienen éxito en un 15,0% de los casos en test ciego.
- El autor reconoce que v5 no es en general "mejor que Jev" (1 victoria de 3 conjuntos).
- Algunos conjuntos no alcanzan significancia estadística en las diferencias.
- No se documentan límites de seguridad para casos sensibles (fraude, decisiones automatizadas legales).
- La titularidad intellectual está registrada a nombre del fundador (Dheiver Santos) y pendiente de cesión a la empresa.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/brier-v5
- Colección del modelo: https://huggingface.co/collections/mangaba-ai/mangaba-ai-decisao-risco-e-fraude-6b0c19cc13450a8df1d30192
- Informe técnico: https://huggingface.co/spaces/mangaba-ai/brier-artigo
- Modelo derivado Brier-0: https://huggingface.co/mangaba-ai/brier-zero
- Informe Brier-0: https://huggingface.co/spaces/mangaba-ai/brier-zero-artigo
- Repositorio GitHub: https://github.com/Mangaba-ai/brier
- Licencia: https://github.com/Mangaba-ai/brier/blob/main/LICENSE
- Planes y licenciamiento: https://brier.mangaba.ia.br/#planos
- Contacto: https://mangaba.ia.br
- Modelo base: https://huggingface.co/mlx-community/Qwen3-4B-Instruct-2507-4bit
