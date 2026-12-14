# acoyfellow/grounded

## Resumen

`acoyfellow/grounded` es un clasificador de texto basado en `answerdotai/ModernBERT-base` afinado para detectar si una afirmación (claim) está respaldada por la evidencia proporcionada. El modelo devuelve una de cuatro etiquetas: `grounded` (toda afirmación concreta coincide con la evidencia), `overstated` (extrapola o salta pruebas), `contradicts` (contradice números, códigos de salida o hechos) y `filler_slop` (relleno genérico o adulación sin señal verificable). Está pensado como filtro de seguridad para agentes: permite comprobar automáticamente que las respuestas de un LLM no inventan ni exageran resultados antes de entregarlas al usuario o de ejecutar acciones.

El checkpoint tiene unos 149,6 millones de parámetros, se distribuye en `safetensors` en fp16 (~289 MB) y se entrenó sobre 1.231 documentos contrafactuales emparejados (894 de entrenamiento, 169 de validación, 168 de test), con verificación de cero solapamientos exactos, por grupo y por casi-duplicados. La evaluación reportada por el autor es de Macro-F1 0,9821 en test retenido y TPR calibrado de 0,9921 a 1 % y 0,1 % de FPR, con una latencia p50 de 13,4 ms en Apple Silicon (MPS). Es relevante ahora porque la verificación de "groundedness" es una pieza habitual en pipelines de agentes con tool calling, y este modelo ofrece una alternativa pequeña, rápida y de licencia MIT frente a usar un LLM juez mucho más caro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, base) |
| Parametros totales | 149.607.940 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso trunca a 256 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16) |
| Idiomas soportados | no disponible (la model card no declara idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (fp16, ~289 MB) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de clasificación de secuencias sobre `answerdotai/ModernBERT-base`, un encoder transformer con atención de contexto largo y optimizaciones de eficiencia (RoPE, atención con FlashAttention, padding alternativo). La cabeza de clasificación produce cuatro logits correspondientes a `grounded`, `overstated`, `contradicts` y `filler_slop`. La entrada esperada en el ejemplo de la model card es un texto con dos bloques etiquetados, `CLAIM:` y `EVIDENCE:`, truncado a 256 tokens.

El entrenamiento se realizó sobre grupos contrafactuales emparejados (misma evidencia, afirmaciones variadas) y se aumentó con datos generados mediante Cloudflare Workers AI (`@cf/meta/llama-3.1-8b-instruct-fast`). El split se hizo estrictamente por `group_id` de contrafactual, con comprobación de `exact_overlaps=0`, `group_overlaps=0` y `near_dup_overlaps=0`. El autor publica además una temperatura de calibración de 0,7479 y un umbral de 0,38063606090351293 para el punto de operación reportado. No se documentan detalles sobre RLHF, DPO ni número total de tokens de entrenamiento.

## Capacidades

- Clasificación de texto en cuatro clases orientadas a verificación de afirmaciones frente a evidencia.
- Detección de afirmaciones exageradas o no verificadas (`overstated`).
- Detección de contradicciones con números, códigos de salida o hechos presentes en la evidencia (`contradicts`).
- Detección de relleno y adulación sin señal verificable (`filler_slop`).
- Diseñado para entradas con estructura `CLAIM:` + `EVIDENCE:`, típicas de salidas de agentes con tool calling y logs de ejecución.
- Puntuación calibrada con temperatura y umbral publicados, apta para fijar un punto de operación con FPR bajo.
- No dispone de generación de texto, tool calling, capacidades multimodales ni modo de razonamiento extendido: es un clasificador, no un generador.

## Casos de uso

- Verificación de salidas de agentes antes de responder al usuario: el modelo recibe la afirmación del agente y la evidencia recuperada (logs, resultados de tests, salidas de herramientas) y filtra respuestas `overstated`, `contradicts` o `filler_slop` antes de mostrarlas.
- Control de calidad en pipelines de CI/CD: tras ejecutar tests o builds, se compara el resumen generado por un LLM con la salida real del comando y se bloquea la publicación si el clasificador detecta contradicción con el código de salida o el recuento de tests.
- Filtrado de resúmenes de documentación técnica: se contrasta un resumen generado con los fragmentos fuente para evitar afirmaciones no respaldadas en documentación de API o guías internas.
- Evaluación automática de RAG: se puntúa cada respuesta del sistema frente a los chunks recuperados, usando la probabilidad de `grounded` como métrica de fidelidad por muestra.
- Moderación de respuestas en atención al cliente: se detecta relleno adulador o promesas no respaldadas por la base de conocimiento antes de enviar la respuesta.
- Auditoría de informes generados: se revisan resúmenes de incidencias o postmortems comparando las cifras y conclusiones con los datos de monitorización adjuntos.
- Señal de recompensa o filtro en entrenamiento: al ser un modelo pequeño y rápido (13,4 ms p50 en MPS), puede usarse para etiquetar grandes volúmenes de pares claim/evidence y construir datasets de preferencia o descarte.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (conjunto de test retenido de 168 documentos):

| Metrica | Valor |
|---|---|
| Macro-F1 (test retenido) | 0,9821 |
| Accuracy (test retenido) | 0,9821 |
| TPR @ 1 % FPR | 0,9921 |
| TPR @ 0,1 % FPR | 0,9921 |
| Umbral calibrado | 0,38063606090351293 |
| Temperatura de calibracion | 0,7479 |
| Latencia p50 por muestra (Apple Silicon MPS) | 13,4 ms |
| Presets manuales no vistos | 6/6 coincidencia exacta |

No se han publicado comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,3-0,6 GB para los pesos, más overhead de activaciones; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor reporta latencias en Apple Silicon (MPS). No se documentan mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, en modelos como RTX 3060, RTX 4060, RTX 4090 y similares, así como en CPU.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` (ejemplo oficial); al ser un encoder ModernBERT, es compatible con motores de inferencia que soporten esa arquitectura. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 13,4 ms p50 por muestra en Apple Silicon MPS según el autor; no se reporta throughput agregado ni latencias en otras plataformas.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. Como referencia estructural, el modelo base `answerdotai/ModernBERT-base` comparte arquitectura y tamaño (~149 M de parámetros), pero es un modelo de representación general sin la cabeza de clasificación de groundedness ni el entrenamiento contrafactual específico de este checkpoint.

## Limitaciones y advertencias

- El propio autor advierte que la v0.1 se entrenó sobre datasets contrafactuales sintéticos y de Workers AI (~1,2k-1,5k documentos), por lo que para enforcement en producción a 0,1 % de FPR recomienda ampliar con tráfico real específico del dominio y recalibrar con al menos 2.000 ejemplos de validación limpios.
- El conjunto de test es pequeño (168 documentos), de modo que las métricas reportadas tienen un intervalo de confianza amplio.
- La entrada del ejemplo se trunca a 256 tokens; evidencias largas (logs extensos, documentos completos) pueden perder información relevante si no se segmentan.
- No se declaran idiomas soportados; el entrenamiento y los ejemplos están en inglés, por lo que el rendimiento en castellano no está verificado.
- Es un clasificador: no genera explicaciones ni justifica la etiqueta asignada, solo devuelve la clase y la probabilidad.
- Licencia MIT: permite uso comercial sin restricciones adicionales conocidas, pero no hay garantías de idoneidad para producción.
- Riesgo de falsos positivos y negativos en dominios alejados de la distribución de entrenamiento (logs de tests y evidencia técnica estructurada).
- No se documentan sesgos específicos; al depender de datos generados por un LLM (Llama 3.1 8B Instruct vía Workers AI), puede heredar sesgos de ese generador.

## Enlaces

- Hugging Face: https://huggingface.co/acoyfellow/grounded
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Cloudflare Workers AI (generador usado en el aumento de datos): https://developers.cloudflare.com/workers-ai/
