# acoyfellow/spore-grounded

## Resumen

`acoyfellow/spore-grounded` es un clasificador de texto basado en ModernBERT-base (149,6 M de parámetros) afinado para detectar si una afirmación está respaldada por la evidencia proporcionada. El modelo resuelve un problema concreto en sistemas de agentes: distinguir entre respuestas realmente fundamentadas en datos y salidas que exageran, contradicen o rellenan con texto vacío. Clasifica cada par afirmación-evidencia en cuatro categorías: `grounded`, `overstated`, `contradicts` y `filler_slop`.

Es relevante porque la verificación de fundamentación (groundedness) es una pieza crítica en pipelines de agentes que producen informes, resúmenes o acciones basadas en herramientas, donde las alucinaciones sutiles son difíciles de detectar con heurísticas. Con 149,6 M de parámetros, es lo bastante ligero para ejecutarse como filtro en línea con latencias de milisegundos, y su licencia MIT facilita la integración en productos comerciales. El checkpoint v0.1 está entrenado sobre datos contrafactuales sintéticos y de Cloudflare Workers AI, por lo que es un punto de partida de calibración más que un modelo listo para producción estricta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 149.607.940 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha; el ejemplo de uso trunca a 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en fp16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (fp16, ~289 MB) |
| Tarea | text-classification (4 clases) |
| Modelo base | answerdotai/ModernBERT-base |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base`, un encoder transformer de 149,6 M de parámetros, y se ajusta como clasificador de secuencias con cuatro etiquetas. El entrenamiento se realizó sobre 1.231 documentos contrafactuales emparejados (894 de entrenamiento, 169 de validación y 168 de test), generados con datos sintéticos y aumentados mediante Cloudflare Workers AI (`@cf/meta/llama-3.1-8b-instruct-fast`). La partición se hizo estrictamente por `group_id` contrafactual, con verificación de cero solapamientos exactos, de grupo y de casi-duplicados entre conjuntos.

La innovación principal es el diseño de pares contrafactuales: cada grupo contiene variantes de una misma afirmación con evidencia que la respalda, la exagera, la contradice o la rellena con texto vacío, lo que fuerza al modelo a aprender la relación claim-evidencia en lugar de sesgos superficiales. El checkpoint incluye un fichero `calibration.json` con temperatura (0,7479) y umbrales calibrados para tasas de falsos positivos del 1 % y del 0,1 %.

## Capacidades

- Clasificación de pares afirmación-evidencia en cuatro clases: `grounded`, `overstated`, `contradicts` y `filler_slop`.
- Detección de afirmaciones que extrapolan más allá de la evidencia disponible (`overstated`).
- Detección de contradicciones directas con números, códigos de salida o hechos presentes en la evidencia.
- Detección de texto de relleno o adulación genérica sin señal fundamentada (`filler_slop`).
- Salida de probabilidades por clase mediante softmax, adecuada para umbrales configurables.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es exclusivamente un clasificador.

## Casos de uso

- Verificación de informes de agentes: antes de entregar al usuario un resumen generado por un agente, se pasa cada afirmación junto con la salida de las herramientas como evidencia al clasificador; si la etiqueta no es `grounded`, se bloquea o se marca para revisión.
- Control de calidad en pipelines de CI/CD: el ejemplo de la model card muestra cómo validar que un agente que afirma "90/90 test files passed, exit code 0" realmente tiene esa evidencia en la salida de `vitest`; el modelo detecta si el resumen exagera o contradice el código de salida.
- Filtrado de respuestas en atención al cliente automatizada: se compara la respuesta del bot con la documentación recuperada por RAG para descartar afirmaciones no respaldadas antes de enviarlas.
- Auditoría de trazas de agentes: clasificación masiva de pares claim-evidencia almacenados en logs para medir la tasa de fundamentación de un sistema a lo largo del tiempo.
- Detección de slop en resúmenes automáticos: identificar respuestas que solo contienen adulación o relleno sin datos concretos, útil para depurar prompts y modelos generativos.
- Guardarraíl en sistemas multi-agente: un agente verificador consulta este clasificador para decidir si acepta la salida de otro agente antes de propagarla.
- Evaluación de datasets sintéticos: usar el modelo como juez rápido para etiquetar pares claim-evidencia en conjuntos nuevos antes de un etiquetado humano.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 en test held-out | 0,9821 |
| Accuracy en test held-out | 0,9821 |
| TPR calibrado @ 1 % FPR | 0,9921 (umbral 0,3806) |
| TPR calibrado @ 0,1 % FPR | 0,9921 (umbral 0,3806) |
| Temperatura de calibración | 0,7479 |
| Latencia p50 por muestra (Apple Silicon MPS) | 13,4 ms |
| Presets manuales no vistos | 6/6 coincidencia exacta |
| Tamano del dataset | 1.231 documentos (894/169/168) |
| Solapamientos train/val/test | 0 exactos, 0 de grupo, 0 casi-duplicados |

No se han publicado comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 300-400 MB para pesos más activaciones con secuencias de hasta 256 tokens.
- Cabe holgadamente en cualquier GPU de consumo, incluidas RTX 3060, RTX 4060, RTX 4090, así como en CPU y Apple Silicon (MPS).
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification`, exportación a ONNX, y servidores de inferencia estándar compatibles con modelos de clasificación (por ejemplo, TGI o endpoints de inferencia de Hugging Face).
- Latencia medida: 13,4 ms p50 por muestra en Apple Silicon MPS; el throughput no está publicado, pero por el tamaño del modelo se esperan cientos de muestras por segundo en GPU.
- No se recomienda vLLM ni llama.cpp: son motores orientados a generación y este es un clasificador encoder.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| acoyfellow/spore-grounded | 149,6 M | no disponible (ejemplo a 256 tokens) | Clasificación de fundamentación en 4 clases | MIT | Hugging Face |
| answerdotai/ModernBERT-base | 149,6 M | 8.192 tokens | Encoder base para fine-tuning | MIT | Hugging Face |
| Modelos NLI tipo DeBERTa | ~184 M | 512 tokens | Inferencia de entailment/contradicción | MIT/Apache | Hugging Face |

La diferencia clave frente a ModernBERT-base es que `spore-grounded` está especializado en pares claim-evidencia con cuatro clases operativas, mientras que el base requiere fine-tuning. Frente a modelos NLI genéricos, añade la clase `filler_slop` y calibración explícita para umbrales de FPR bajos.

## Limitaciones y advertencias

- El checkpoint v0.1 se entrenó con datos sintéticos y de Workers AI de aproximadamente 1.200-1.500 documentos; el propio autor advierte que para producción con 0,1 % de FPR estricto hay que ampliar con tráfico real y recalibrar sobre al menos 2.000 ejemplos de validación limpios.
- El rendimiento reportado (Macro-F1 0,9821) procede de un conjunto de test pequeño (168 documentos) y de distribución sintética; no garantiza generalización a dominios reales.
- No hay información sobre sesgos por idioma ni sobre el rendimiento fuera del inglés, ya que los idiomas soportados no están documentados.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos/negativos en la clasificación cuando la evidencia es ambigua o muy larga y se trunca a 256 tokens.
- La longitud de contexto efectiva no está documentada; el ejemplo de uso trunca a 256 tokens, por lo que evidencias extensas pueden perder información relevante.
- Licencia MIT: permite uso comercial sin restricciones, pero no hay garantías ni soporte del autor.
- El modelo no genera texto ni ejecuta acciones; debe integrarse como componente de un pipeline mayor.

## Enlaces

- Hugging Face: https://huggingface.co/acoyfellow/spore-grounded
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Cloudflare Workers AI (referenciado en el entrenamiento): https://ai.cloudflare.com/
